"""
history.py: what a repository's history says about the cost of change.

    python3 history.py PATH_TO_REPOSITORY [--rev v1.4.2] [--json FILE]
                       [--ext .java] [--under /src/main/] [--depth 2] [--strip TEXT,TEXT] [--sample-fixes 20]

  --ext     count only files with this extension            (default .java)
  --under   count only files whose path contains this text  (default /src/main/; use "" for all)
  --depth   a module is the first DEPTH directories of a path (default 2, as in services/auth)
  --strip   texts removed from module and package names, separated by commas (default: the
            reference app's prefixes; use "" for none)
  --sample-fixes N   also print N commits that Part 5 counted as fixes, chosen at random with a
            fixed seed, so that the rule can be checked by reading them

Part 1  the history: commits, years, authors
Part 2  change frequency: which files change, and how unevenly
Part 3  hotspots: files that are both large and often changed
Part 4  change coupling: files and modules that change together
Part 5  fixes: where the commits that repair defects land
Part 6  structure against history: the stable packages, and whether they stay still
Part 7  what a module average hides

It reads `git log` and nothing else. Only files that still exist at the revision are counted;
renames are followed. Lines are counted without blank lines and comments (C-style, or # for
.py, .rb and .sh files). Commits that touch more than
MAX_FILES files (mass renames, license headers) are left out of the coupling analysis.
No author names are printed.
"""
import json
import random
import re
import subprocess
import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

MAX_FILES = 30          # larger commits say little about which files belong together
MIN_SHARED = 5          # a pair must have changed together at least this often to be listed
FIX = re.compile(r"\b(fix(e[sd])?|bug|defect|fault|hotfix|repair(ed)?|broken|crash(es|ed)?)\b", re.I)


def git(repo, *args):
    out = subprocess.run(["git", "-c", "core.quotepath=false", "-C", str(repo)] + list(args),
                         capture_output=True, text=True, errors="replace")
    if out.returncode != 0:
        sys.exit(out.stderr.strip())
    return out.stdout


DEPTH, UNDER = 2, "/src/main/"
STRIP = ["tools.descartes.teastore.", "services/", "utilities/", "interfaces/"]     # the reference app's prefixes


def stripped(name):
    for text in STRIP:
        name = name.replace(text, "")
    return name


def module_of(path):
    """The first DEPTH directories of the path: services/billing/src/Main.java -> services/billing."""
    parts = path.split("/")[:-1]
    return stripped("/".join(parts[:DEPTH])) if parts else "(root)"


def share(part, whole):
    """part / whole as a percentage, or 0 when there is nothing to divide by."""
    return 100 * part / whole if whole else 0.0


def package_of(path):
    m = re.search(r"src/main/java/(.+)/[^/]+$", path)
    if m:
        return stripped(m.group(1).replace("/", "."))
    return "/".join(path.split("/")[:-1])


def wanted(path, ext):
    return path.endswith(ext) and UNDER in path


def lines_of(repo, rev, path):
    text = git(repo, "show", f"{rev}:{path}")
    if path.endswith((".py", ".rb", ".sh")):
        text = re.sub(r"^\s*#[^\n]*", "", text, flags=re.M)
    else:
        text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
        text = re.sub(r"//[^\n]*", "", text)
    return sum(1 for line in text.splitlines() if line.strip())


def read_log(repo, rev, ext):
    """
    A list of commits, newest first: (hash, year, author, subject, [paths]).

    Files are renamed and moved over the years. Each path is translated to the name the file
    has at the revision, by following the renames git detects, so that a file's history
    before a move still counts for it. A rename that leaves the content untouched is not
    counted as a change.
    """
    raw = git(repo, "log", rev, "--no-merges", "-M50%", "--name-status", "--date=format:%Y",
              "--format=%x01%H%x02%ad%x02%ae%x02%s")
    commits, now = [], {}                  # now[path at some earlier time] = path at the revision
    for block in raw.split("\x01")[1:]:
        head, _, rest = block.partition("\n")
        h, year, author, subject = head.split("\x02", 3)
        paths = []
        for line in rest.split("\n"):
            parts = line.split("\t")
            if len(parts) < 2:
                continue
            status, path = parts[0], parts[-1]
            current = now.get(path, path)
            if status.startswith("R"):
                now[parts[1]] = current    # older commits know the file by its old name
                if status == "R100":
                    continue
            if wanted(current, ext):
                paths.append(current)
        commits.append((h, int(year), author, subject, paths))
    return commits


def percentile(sorted_values, q):
    return sorted_values[min(len(sorted_values) - 1, int(q * len(sorted_values)))]


def main():
    args = sys.argv[1:]
    global DEPTH, STRIP, UNDER
    opts = {"--rev": "HEAD", "--ext": ".java", "--json": None, "--under": UNDER, "--depth": str(DEPTH),
            "--strip": ",".join(STRIP), "--sample-fixes": "0"}
    for k in list(opts):
        if k in args:
            opts[k] = args[args.index(k) + 1]
            del args[args.index(k):args.index(k) + 2]
    if not args:
        sys.exit(__doc__)
    repo, rev, ext = Path(args[0]), opts["--rev"], opts["--ext"]
    DEPTH, UNDER = int(opts["--depth"]), opts["--under"]
    STRIP = [t for t in opts["--strip"].split(",") if t]

    commits = read_log(repo, rev, ext)
    alive = {p for p in git(repo, "ls-tree", "-r", "--name-only", rev).split("\n") if wanted(p, ext)}
    if not alive:
        sys.exit(f"no files ending in {ext} with {UNDER!r} in their path at {rev}; see --ext and --under")
    code_commits = [c for c in commits if any(p in alive for p in c[4])]
    if not code_commits:
        sys.exit(f"no commit up to {rev} changes a counted file; is this a shallow clone?")

    # ---- Part 1
    print(f"Part 1: the history up to {rev}")
    years = Counter(c[1] for c in commits)
    print(f"  commits (merges left out): {len(commits)}; of these, {len(code_commits)} change a {ext} file that still exists")
    print(f"  authors: {len({c[2] for c in commits})}")
    print("  commits per year: " + ", ".join(f"{y}: {years[y]}" for y in sorted(years)))
    print()

    # ---- Part 2
    revs = Counter()
    for c in code_commits:
        for p in set(c[4]):
            if p in alive:
                revs[p] += 1
    for p in alive:
        revs.setdefault(p, 0)
    counts = sorted(revs.values())
    total = sum(counts)
    print("Part 2: change frequency (commits per file)")
    print(f"  files: {len(alive)}; median {percentile(counts, 0.5)}, 90th percentile {percentile(counts, 0.9)}, most {counts[-1]}")
    running, n = 0, 0
    for v in sorted(counts, reverse=True):
        running += v
        n += 1
        if running >= total / 2:
            break
    print(f"  half of all file changes fall on {n} files, {100 * n / len(alive):.0f}% of the files")
    never = sum(1 for v in counts if v <= 1)
    print(f"  files changed at most once since they were added: {never} ({100 * never / len(alive):.0f}%)")
    print()

    # ---- Part 3
    size = {p: lines_of(repo, rev, p) for p in alive}
    print("Part 3: hotspots (commits x lines of code)")
    print(f"  {'file':34s} {'module':16s} commits  lines   score")
    hot = sorted(alive, key=lambda p: (-revs[p] * size[p], p))
    for p in hot[:8]:
        print(f"  {Path(p).stem:34s} {module_of(p):16s} {revs[p]:7d} {size[p]:6d} {revs[p] * size[p]:7d}")
    big = sorted(alive, key=lambda p: (-size[p], p))[:10]
    often = sorted(alive, key=lambda p: (-revs[p], p))[:10]
    print(f"  of the 10 largest files, {len(set(big) & set(often))} are also among the 10 most changed")
    quiet = [p for p in big if revs[p] <= percentile(counts, 0.5)]
    print("  large but quiet (among the 10 largest, changed no more than the median file): "
          + (", ".join(f"{Path(p).stem} ({size[p]} lines, {revs[p]} commits)" for p in quiet) or "none"))
    print()

    # ---- Part 4
    print(f"Part 4: change coupling (commits touching at most {MAX_FILES} files)")
    together, small = Counter(), 0
    small_revs = Counter()                 # commits per file, among the commits used here
    mod_commits, mod_together = Counter(), Counter()
    for c in code_commits:
        files = sorted({p for p in c[4] if p in alive})
        mods = sorted({module_of(p) for p in files})
        if len(files) > MAX_FILES:
            continue
        small += 1
        for p in files:
            small_revs[p] += 1
        for m in mods:
            mod_commits[m] += 1
        for a, b in combinations(mods, 2):
            mod_together[(a, b)] += 1
        for a, b in combinations(files, 2):
            together[(a, b)] += 1
    print(f"  commits used: {small} of {len(code_commits)}")
    multi = sum(1 for c in code_commits if 1 < len({module_of(p) for p in c[4] if p in alive}) and len({p for p in c[4] if p in alive}) <= MAX_FILES)
    print(f"  commits that touch more than one module: {multi} ({share(multi, small):.0f}%)")
    print("  modules that change together (share of the less-changed module's commits that also touch the other):")
    rows = []
    for (a, b), n in mod_together.items():
        rows.append((n / min(mod_commits[a], mod_commits[b]), n, a, b))
    for frac, n, a, b in sorted(rows, reverse=True)[:8]:
        print(f"    {a:16s} {b:16s} {n:4d} commits together, {100 * frac:3.0f}%   ({mod_commits[a]} and {mod_commits[b]} commits)")
    print(f"  pairs of files in different modules that changed together at least {MIN_SHARED} times:")
    pairs = []
    for (a, b), n in together.items():
        if n >= MIN_SHARED and module_of(a) != module_of(b):
            pairs.append((n / min(small_revs[a], small_revs[b]), n, a, b))
    for frac, n, a, b in sorted(pairs, reverse=True)[:8]:
        print(f"    {Path(a).stem} ({module_of(a)})  +  {Path(b).stem} ({module_of(b)}): {n} times, "
              f"{100 * frac:.0f}% of the less-changed file's commits")
    if not pairs:
        print("    none")
    same = sum(1 for (a, b), n in together.items() if n >= MIN_SHARED and module_of(a) == module_of(b))
    print(f"  pairs with at least {MIN_SHARED} shared commits: {same} inside one module, {len(pairs)} across modules")
    top = hot[0]
    partners = sorted(((n, b if a == top else a) for (a, b), n in together.items() if top in (a, b)), reverse=True)[:5]
    print(f"  what changes with the top hotspot, {Path(top).stem} ({small_revs[top]} of the commits used):")
    for n, q in partners:
        print(f"    {Path(q).stem:28s} {module_of(q):14s} {n:3d} times ({share(n, small_revs[top]):.0f}% of its commits)")
    print()

    # ---- Part 5
    print("Part 5: fixes (commits whose message matches fix, bug, defect, fault, broken, crash, repair)")
    fixes = [c for c in code_commits if FIX.search(c[3])]
    print(f"  fix commits: {len(fixes)} of {len(code_commits)} ({share(len(fixes), len(code_commits)):.0f}%)")
    fix_revs, mod_fix, mod_size = Counter(), Counter(), Counter()
    for c in fixes:
        for p in set(c[4]):
            if p in alive:
                fix_revs[p] += 1
        for m in {module_of(p) for p in c[4] if p in alive}:
            mod_fix[m] += 1
    mod_all = Counter()
    for c in code_commits:
        for m in {module_of(p) for p in c[4] if p in alive}:
            mod_all[m] += 1
    for p in alive:
        mod_size[module_of(p)] += size[p]
    print(f"  {'module':18s} lines  commits  fix commits  fixes per 1000 lines")
    for m in sorted(mod_size, key=lambda m: (-mod_fix[m] / max(1, mod_size[m]), m)):
        if mod_size[m] >= 200:
            print(f"  {m:18s} {mod_size[m]:5d} {mod_all[m]:8d} {mod_fix[m]:12d} {1000 * mod_fix[m] / mod_size[m]:21.1f}")
    top_fix = sorted(alive, key=lambda p: (-fix_revs[p], -revs[p], p))[:10]
    in_fix = sum(fix_revs[p] for p in top_fix)
    print(f"  the 10 files with the most fixes ({100 * 10 / len(alive):.0f}% of files) receive {100 * in_fix / max(1, sum(fix_revs.values())):.0f}% of all fix changes")
    print(f"  of those 10, {len(set(top_fix) & set(hot[:10]))} are among the 10 hotspots of Part 3")
    print("  most fixed: " + ", ".join(f"{Path(p).stem} ({fix_revs[p]})" for p in top_fix[:5]))
    sample = int(opts["--sample-fixes"])
    if sample:
        print(f"  {min(sample, len(fixes))} of the fix commits, chosen at random: read each and decide whether it repairs a defect")
        for c in random.Random(555).sample(fixes, min(sample, len(fixes))):
            print(f"    {c[0][:8]}  {c[3][:90]}")
    print()

    # ---- Part 6
    print("Part 6: packages that many depend on: do they stay still?")
    pk_revs, pk_files, pk_last, pk_changes = Counter(), Counter(), {}, Counter()
    for c in code_commits:
        for pk in {package_of(p) for p in c[4] if p in alive}:
            pk_revs[pk] += 1
            pk_last[pk] = max(pk_last.get(pk, 0), c[1])
    for p in alive:
        pk_files[package_of(p)] += 1
        pk_changes[package_of(p)] += revs[p]
    # commits per file: the mean, over a package's files, of the commits that changed each file
    med = percentile(sorted(pk_changes[pk] / pk_files[pk] for pk in pk_files), 0.5)
    print(f"  commits per file (mean over the package's files), median over all packages: {med:.1f}")
    pk_fix = Counter()
    for c in fixes:
        for pk in {package_of(p) for p in c[4] if p in alive}:
            pk_fix[pk] += 1
    watch = [pk for pk in ("entities", "registryclient", "registryclient.loadbalancers", "persistence.repository",
                           "webui.servlet", "image.setup") if pk in pk_files]
    if not watch:                          # another system: its six most-changed packages
        watch = sorted(pk_files, key=lambda pk: (-pk_revs[pk], pk))[:6]
    for pk in watch:
        if pk in pk_files:
            print(f"    {pk:30s} {pk_files[pk]:3d} files, {pk_revs[pk]:4d} commits, {pk_changes[pk] / pk_files[pk]:5.1f} per file, "
                  f"{pk_fix[pk]:2d} fix commits, last changed {pk_last.get(pk, 0)}")

    print()

    # ---- Part 7
    print("Part 7: what an average hides (lines per file, by module)")
    print(f"  {'module':18s} files   mean  largest   share of the module's commits that touch its largest file")
    for m in sorted(mod_size, key=lambda m: -mod_size[m]):
        files = sorted((p for p in alive if module_of(p) == m), key=lambda p: (-size[p], p))
        if len(files) >= 5:
            top_file = files[0]
            print(f"  {m:18s} {len(files):5d} {mod_size[m] / len(files):6.0f} {size[top_file]:8d}   "
                  f"{Path(top_file).stem}: {share(revs[top_file], mod_all[m]):.0f}%")

    if opts["--json"]:
        Path(opts["--json"]).write_text(json.dumps({
            "rev": rev,
            "years": {str(y): years[y] for y in sorted(years)},
            "files": [{"name": Path(p).stem, "module": module_of(p), "package": package_of(p), "commits": revs[p],
                       "lines": size[p], "fixes": fix_revs[p]} for p in sorted(alive)],
            "packages": [{"name": pk, "files": pk_files[pk], "commits": pk_revs[pk], "changes": pk_changes[pk], "fixes": pk_fix[pk],
                          "last": pk_last.get(pk, 0)} for pk in sorted(pk_files)],
            "module_commits": dict(mod_commits),
            "module_together": [[a, b, n] for (a, b), n in sorted(mod_together.items())],
        }, indent=1) + "\n")


if __name__ == "__main__":
    main()
