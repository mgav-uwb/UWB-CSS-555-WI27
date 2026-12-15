"""
structure.py: structural metrics for a Java code base, from its source text alone.

    python3 structure.py PATH_TO_REPOSITORY [--prefix tools.descartes.teastore]

Part 1  inventory: modules (build units), files, lines of code
Part 2  dependencies between modules, as a dependency structure matrix; and the calls
        between services at run time, which imports do not show
Part 3  packages: afferent and efferent coupling, instability, abstractness, distance
Part 4  cycles among packages
Part 5  classes: size, decision points, fan-in, fan-out
Part 6  propagation cost: how much of the system a change can reach

With --json FILE it also writes the package and module data, for drawing figures.

It reads `package` and `import` lines and scans each file for the names of the types in its
own package. It does not compile anything, so it misses dependencies written with a fully
qualified name in the body and those made by reflection. Test code (src/test) is left out.
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

DECISION = re.compile(r"\b(if|for|while|case|catch)\b|&&|\|\||\?(?!>)")
METHOD = re.compile(r"^\s*(?:(?:public|protected|private|static|final|abstract|synchronized|default)\s+)+"
                    r"(?:<[^>]+>\s+)?[\w<>\[\],.? ]+\s+(\w+)\s*\([^;{]*\)\s*(?:throws\s+[\w., ]+)?\s*\{", re.M)
TYPE = re.compile(r"^\s*(?:public\s+|final\s+|abstract\s+)*(class|interface|enum|@interface)\s+(\w+)", re.M)


STRING = r'"(?:\\.|[^"\\\n])*"'
COMMENT_OR_STRING = re.compile(r"/\*.*?\*/|//[^\n]*|" + STRING, re.S)


def strip_comments(text):
    """Remove comments. A string literal is matched first and kept, so "http://..." is not cut at its //."""
    return COMMENT_OR_STRING.sub(lambda m: m.group(0) if m.group(0).startswith('"') else "", text)


class Source:
    """One .java file: its package, its top-level type, its imports, its size."""

    def __init__(self, path, root):
        raw = path.read_text(encoding="utf-8", errors="replace")
        code = strip_comments(raw)
        self.path = path
        rel = path.relative_to(root).parts
        self.module = rel[1] if len(rel) > 2 and rel[0] in ("services", "utilities", "interfaces") else rel[0]
        m = re.search(r"^\s*package\s+([\w.]+)\s*;", code, re.M)
        self.package = m.group(1) if m else ""
        self.name = path.stem
        self.fqn = f"{self.package}.{self.name}"
        self.imports = re.findall(r"^\s*import\s+(?:static\s+)?([\w.]+(?:\.\*)?)\s*;", code, re.M)
        self.loc = sum(1 for line in code.splitlines() if line.strip())
        self.decisions = len(DECISION.findall(code))
        self.methods = len(METHOD.findall(code))
        t = TYPE.search(code)
        self.kind = t.group(1) if t else "class"
        self.abstract = self.kind == "interface" or bool(
            re.search(r"^\s*(?:public\s+)?abstract\s+class\s+" + re.escape(self.name) + r"\b", code, re.M))
        self.calls = re.findall(r"\bService\.([A-Z]+)\b", code)   # TeaStore names a remote service this way
        # every capitalized word after the package and import lines, the class header included
        # (extends, implements), with string literals removed
        body = re.sub(r"^\s*(?:package|import)\s[^;]*;", "", code, flags=re.M)
        body = re.sub(STRING, '""', body)
        self.words = set(re.findall(r"\b[A-Z]\w*\b", body)) - {self.name}
        self.uses = set()           # project classes this one depends on (fully qualified names)


def load(root, prefix):
    files = [p for p in sorted(root.rglob("*.java")) if "/src/test/" not in p.as_posix() and "/e2e-tests/" not in p.as_posix()]
    sources = [Source(p, root) for p in files]
    sources = [s for s in sources if s.package.startswith(prefix)]
    by_fqn = {s.fqn: s for s in sources}
    by_package = defaultdict(list)
    for s in sources:
        by_package[s.package].append(s)
    for s in sources:
        for imp in s.imports:
            if imp.endswith(".*"):
                for other in by_package.get(imp[:-2], []):
                    if other.name in s.words:
                        s.uses.add(other.fqn)
            elif imp in by_fqn:
                s.uses.add(imp)
            elif imp.rsplit(".", 1)[0] in by_fqn:           # static import of a member
                s.uses.add(imp.rsplit(".", 1)[0])
        for other in by_package[s.package]:                  # same package: no import needed
            if other is not s and other.name in s.words:
                s.uses.add(other.fqn)
    return sources, by_fqn, by_package


def short(name, prefix):
    return name[len(prefix) + 1:] if name.startswith(prefix + ".") else name


def components(nodes, edges):
    """Strongly connected components (Tarjan), largest first; only those with more than one node."""
    index, low, on, stack, out, counter = {}, {}, set(), [], [], [0]

    def visit(v):
        index[v] = low[v] = counter[0]
        counter[0] += 1
        stack.append(v)
        on.add(v)
        for w in sorted(edges.get(v, ())):
            if w not in index:
                visit(w)
                low[v] = min(low[v], low[w])
            elif w in on:
                low[v] = min(low[v], index[w])
        if low[v] == index[v]:
            comp = []
            while True:
                w = stack.pop()
                on.discard(w)
                comp.append(w)
                if w == v:
                    break
            if len(comp) > 1:
                out.append(sorted(comp))
    for v in sorted(nodes):
        if v not in index:
            visit(v)
    return sorted(out, key=lambda c: (-len(c), c))


def reach(start, edges):
    """Everything reachable from start by following edges, start included."""
    seen, todo = {start}, [start]
    while todo:
        for w in edges.get(todo.pop(), ()):
            if w not in seen:
                seen.add(w)
                todo.append(w)
    return seen


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    prefix, json_out = "tools.descartes.teastore", None
    if "--prefix" in sys.argv:
        prefix = sys.argv[sys.argv.index("--prefix") + 1]
        args = [a for a in args if a != prefix]
    if "--json" in sys.argv:
        json_out = sys.argv[sys.argv.index("--json") + 1]
        args = [a for a in args if a != json_out]
    root = Path(args[0]).resolve()
    sources, by_fqn, by_package = load(root, prefix)
    if not sources:
        sys.exit(f"no Java sources with package prefix {prefix} under {root}")

    # ---- Part 1
    print("Part 1: inventory")
    modules = sorted({s.module for s in sources})
    print(f"  {'module':28s} files  packages   lines of code")
    for m in modules:
        ms = [s for s in sources if s.module == m]
        print(f"  {short(m, prefix):28s} {len(ms):5d}  {len({s.package for s in ms}):8d}   {sum(s.loc for s in ms):13d}")
    print(f"  {'total':28s} {len(sources):5d}  {len(by_package):8d}   {sum(s.loc for s in sources):13d}")
    print()

    # ---- Part 2
    print("Part 2: dependencies between modules (a row depends on a column; the number counts class-to-class uses)")
    dep = defaultdict(int)
    for s in sources:
        for u in s.uses:
            if by_fqn[u].module != s.module:
                dep[(s.module, by_fqn[u].module)] += 1
    fan_in = {m: sum(1 for (a, b) in dep if b == m) for m in modules}
    order = sorted(modules, key=lambda m: (-fan_in[m], m))     # most depended-upon first
    names = [short(m, prefix) for m in order]
    print("  " + " " * 27 + "".join(f"{i + 1:>5d}" for i in range(len(order))))
    for i, m in enumerate(order):
        cells = "".join("    ." if a == m else (f"{dep[(m, a)]:5d}" if (m, a) in dep else "     ") for a in order)
        print(f"  {i + 1:2d} {names[i]:24s}{cells}".rstrip())
    above = sum(v for (a, b), v in dep.items() if order.index(a) < order.index(b))
    print(f"  uses above the diagonal (a module depending on one listed after it): {above}")
    mod_edges = defaultdict(set)
    for (a, b) in dep:
        mod_edges[a].add(b)
    cyc = components(modules, mod_edges)
    print("  cycles among modules: " + ("none" if not cyc else "; ".join(", ".join(short(m, prefix) for m in c) for c in cyc)))

    calls = defaultdict(int)
    for s in sources:
        for target in s.calls:
            t = f"{prefix}.{target.lower()}"
            if t in modules and t != s.module:
                calls[(s.module, t)] += 1
    if calls:
        print("  calls between services at run time (places in the code that name a remote service):")
        for (a, b), n in sorted(calls.items(), key=lambda kv: (kv[0][0], -kv[1])):
            print(f"    {short(a, prefix):16s} -> {short(b, prefix):14s} {n:3d}")
        print()

    # ---- Part 3
    print("Part 3: packages (Ca = classes outside that depend on the package; Ce = classes inside that depend on other packages)")
    print("  I = Ce / (Ca + Ce); A = abstract types / types; D = |A + I - 1|")
    ca, ce = defaultdict(set), defaultdict(set)
    pkg_edges = defaultdict(set)
    for s in sources:
        for u in s.uses:
            p = by_fqn[u].package
            if p != s.package:
                ce[s.package].add(s.fqn)
                ca[p].add(s.fqn)
                pkg_edges[s.package].add(p)
    rows, isolated = [], []
    for p, ss in by_package.items():
        a, e = len(ca[p]), len(ce[p])
        abst = sum(1 for s in ss if s.abstract) / len(ss)
        if a + e == 0:                      # no dependency in either direction: I is undefined
            isolated.append(p)
            continue
        inst = e / (a + e)
        rows.append((abs(abst + inst - 1), p, len(ss), a, e, inst, abst))
    print(f"  {'package':40s} types   Ca   Ce      I      A      D")
    for d, p, n, a, e, inst, abst in sorted(rows, key=lambda r: (-r[3], r[1]))[:8]:
        print(f"  {short(p, prefix):40s} {n:5d} {a:4d} {e:4d}   {inst:4.2f}   {abst:4.2f}   {d:4.2f}")
    print("  (the eight packages with the most classes depending on them)")
    for d, p, n, a, e, inst, abst in sorted(rows, key=lambda r: (-r[3], r[1]))[:2]:
        mods = {by_fqn[f].module for f in ca[p]} - {by_package[p][0].module}
        print(f"  {short(p, prefix)}: its {a} dependents are in {len(mods)} other modules")
    edge = sorted((r for r in rows if r[5] == 1.0), key=lambda r: (-r[4], r[1]))[:3]
    print("  most outgoing, nothing incoming: " + ", ".join(f"{short(r[1], prefix)} (Ce {r[4]}, D {r[0]:.2f})" for r in edge))
    stable_concrete = [r for r in rows if r[5] <= 0.3 and r[6] <= 0.3 and r[3] >= 5]
    print("  stable and concrete (I <= 0.3, A <= 0.3, Ca >= 5): "
          + ", ".join(f"{short(r[1], prefix)} (D {r[0]:.2f})" for r in sorted(stable_concrete, key=lambda r: -r[0])))
    print(f"  packages with Ca + Ce = 0 (I and D undefined, left out): {len(isolated)}"
          + (": " + ", ".join(short(p, prefix) for p in sorted(isolated)) if isolated else ""))
    print()

    # ---- Part 4
    print("Part 4: cycles among packages")
    cycles = components(by_package.keys(), pkg_edges)
    if not cycles:
        print("  none")
    for c in cycles:
        print(f"  {len(c)} packages: " + ", ".join(short(p, prefix) for p in c))
        for p in c:
            for q in sorted(pkg_edges[p]):
                if q in c:
                    n = sum(1 for s in by_package[p] for u in s.uses if by_fqn[u].package == q)
                    print(f"      {short(p, prefix)} -> {short(q, prefix)}: {n} uses")
    print(f"  packages in a cycle: {sum(len(c) for c in cycles)} of {len(by_package)}")
    print()

    # ---- Part 5
    print("Part 5: classes")
    used_by = defaultdict(set)
    for s in sources:
        for u in s.uses:
            used_by[u].add(s.fqn)
    locs = sorted(s.loc for s in sources)
    print(f"  lines of code per class: median {locs[len(locs) // 2]}, 90th percentile {locs[int(0.9 * len(locs))]}, largest {locs[-1]}")
    top = sorted(sources, key=lambda s: -s.loc)[:8]
    share = sum(s.loc for s in top) / sum(s.loc for s in sources)
    print(f"  the 8 largest of {len(sources)} classes hold {100 * share:.0f}% of the code")
    print(f"  {'class':34s} {'module':16s}  lines  methods  decisions  fan-in  fan-out")
    for s in top:
        print(f"  {s.name:34s} {short(s.module, prefix):16s} {s.loc:6d} {s.methods:8d} {s.decisions:10d} {len(used_by[s.fqn]):7d} {len(s.uses):8d}")
    print("  highest fan-in (classes that depend on it):")
    for s in sorted(sources, key=lambda s: (-len(used_by[s.fqn]), s.name))[:5]:
        mods = len({by_fqn[u].module for u in used_by[s.fqn]})
        print(f"    {s.name:32s} {short(s.module, prefix):16s} fan-in {len(used_by[s.fqn]):3d}, from {mods} modules;"
              f" {s.loc} lines, {s.methods} methods, {s.decisions} decisions, fan-out {len(s.uses)}")
    print("  highest fan-out (project classes it depends on):")
    for s in sorted(sources, key=lambda s: (-len(s.uses), s.name))[:5]:
        print(f"    {s.name:32s} {short(s.module, prefix):16s} fan-out {len(s.uses):3d}")
    print()

    # ---- Part 6
    print("Part 6: propagation cost (share of all classes that depend, directly or through others, on a class; averaged)")
    uses = {s.fqn: s.uses for s in sources}
    n = len(sources)
    direct = sum(len(u) for u in uses.values()) + n
    closure = {f: reach(f, uses) for f in uses}
    total = sum(len(c) for c in closure.values())
    print(f"  direct dependencies only: {100 * direct / (n * n):.1f}% of all pairs of classes")
    print(f"  with indirect dependencies (propagation cost): {100 * total / (n * n):.1f}%")
    widest = max(sources, key=lambda s: len(closure[s.fqn]))
    print(f"  the class that depends on the most others: {widest.name}, on {len(closure[widest.fqn]) - 1} of {n - 1}")
    dependents = defaultdict(int)
    for f, c in closure.items():
        for g in c:
            if g != f:
                dependents[g] += 1
    most = max(sources, key=lambda s: dependents[s.fqn])
    print(f"  the class the most others depend on: {most.name}, {dependents[most.fqn]} of {n - 1}")
    for m in ("webui", "image", "persistence"):
        inside = [s for s in sources if short(s.module, prefix) == m]
        if inside:
            k = len(inside)
            own = {s.fqn for s in inside}                    # the module's own dependency graph
            local = {f: uses[f] & own for f in own}
            t = sum(len(reach(f, local)) for f in own)
            print(f"  inside {m} alone: {100 * t / (k * k):.1f}%")

    if json_out:
        data = {
            "prefix": prefix,
            "modules": [short(m, prefix) for m in order],
            "module_uses": [[short(a, prefix), short(b, prefix), v] for (a, b), v in sorted(dep.items())],
            "service_calls": [[short(a, prefix), short(b, prefix), v] for (a, b), v in sorted(calls.items())],
            "packages": [{"name": short(p, prefix), "module": short(by_package[p][0].module, prefix), "types": k,
                          "ca": a, "ce": e, "I": round(inst, 3), "A": round(abst, 3), "D": round(d, 3)}
                         for d, p, k, a, e, inst, abst in sorted(rows, key=lambda r: r[1])],
            "isolated_packages": [short(p, prefix) for p in sorted(isolated)],
            "package_uses": [[short(p, prefix), short(q, prefix),
                              sum(1 for s in by_package[p] for u in s.uses if by_fqn[u].package == q)]
                             for p in sorted(pkg_edges) for q in sorted(pkg_edges[p])],
            "package_cycles": [[short(p, prefix) for p in c] for c in cycles],
            "class_lines": sorted(s.loc for s in sources),
            "largest": [s.name for s in top[:3]],
        }
        Path(json_out).write_text(json.dumps(data, indent=1) + "\n")


if __name__ == "__main__":
    main()
