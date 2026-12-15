"""
summarize.py: a short reading of the component scanner's report. Lab 5, CSS 555.

    python3 summarize.py out/components.json

Counts the findings by severity and by kind of component (operating-system packages, Java
libraries, anything else), and lists the findings in Java libraries with the version that
fixes each.
"""
import json
import sys


def main():
    report = json.load(open(sys.argv[1]))
    kinds = {}                      # kind of component -> severity -> count
    java = {}                       # (library, version) -> list of (severity, id, fixed version)
    files = {}                      # library file -> findings
    for result in report.get("Results", []):
        if result.get("Class") == "os-pkgs":
            kind = "operating-system packages"
        elif result.get("Type") in ("jar", "pom", "gradle"):
            kind = "Java libraries"
        else:
            kind = f"other packages ({result.get('Type', 'unknown')})"
        for v in result.get("Vulnerabilities") or []:
            by = kinds.setdefault(kind, {})
            by[v["Severity"]] = by.get(v["Severity"], 0) + 1
            if kind == "Java libraries":
                where = (v.get("PkgPath") or result.get("Target", "")).split("/")[-1]
                files[where] = files.get(where, 0) + 1
                key = (v["PkgName"].split(":")[-1], v["InstalledVersion"])
                java.setdefault(key, []).append((v["Severity"].lower(), v["VulnerabilityID"], v.get("FixedVersion", "none")))
    meta = report.get("Metadata", {})
    print(f"image: {report.get('ArtifactName')}; operating system: "
          f"{meta.get('OS', {}).get('Family')} {meta.get('OS', {}).get('Name')}")
    total = 0
    for kind, by in sorted(kinds.items()):
        n = sum(by.values())
        total += n
        print(f"  {kind:26s} {n:4d}   " + ", ".join(f"{s.lower()} {c}" for s, c in sorted(by.items())))
    print(f"  {'all':26s} {total:4d}")
    print(f"Java library files with findings: {len(files)}; the five with the most:")
    for name, n in sorted(files.items(), key=lambda kv: -kv[1])[:5]:
        print(f"  {n:3d}  {name}")
    print("Findings in Java libraries (library and installed version; then severity, identifier, fixed in):")
    for (name, version), items in sorted(java.items()):
        print(f"  {name} {version}")
        for severity, ident, fixed in sorted(set(items)):
            print(f"      {severity:8s} {ident:16s} fixed in {fixed}")


if __name__ == "__main__":
    main()
