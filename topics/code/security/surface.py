"""
surface.py: three measurements of a system's exposure. The system is the bike-share service of
threats.py, in two versions; all values are illustrative.

Part 1  the attack surface: entry points, channels and untrusted data, weighted by privilege and access
Part 2  a bill of materials: direct and transitive dependencies, and which carry known vulnerabilities
Part 3  a verification checklist: verdicts, evidence and coverage
Part 4  reconciling: threats predicted against findings measured

    python3 surface.py
"""

# ---- Part 1: attack surface, after Manadhata and Wing (2011) ---------------------------
# A resource contributes damage potential / effort. Damage potential rises with the privilege
# the code runs with; effort rises with the access rights an attacker needs to reach it.
PRIVILEGE = {"user": 1, "service": 3, "admin": 5}          # privilege of the code behind the entry point
ACCESS = {"anonymous": 1, "rider": 2, "operator": 4, "internal": 5}   # rights needed to reach it
CHANNEL = {"http": 1, "https": 1, "radio": 2, "sql": 3}    # damage potential by kind of channel

# (name, privilege, access needed)
METHODS_V1 = [
    ("POST /signin", "service", "anonymous"), ("POST /signup", "service", "anonymous"),
    ("POST /rides/unlock", "service", "rider"), ("POST /rides/end", "service", "rider"),
    ("GET /rides/history", "service", "rider"), ("GET /health", "service", "anonymous"),
    ("GET /debug/config", "admin", "anonymous"), ("POST /admin/refund", "admin", "operator"),
    ("POST /admin/override", "admin", "operator"), ("POST /admin/import", "admin", "anonymous"),
    ("lock: status report", "service", "anonymous"),
]
# (name, kind, access needed)
CHANNELS_V1 = [("gateway, port 443", "https", "anonymous"), ("admin console, port 8443", "https", "anonymous"),
               ("debug, port 8080", "http", "anonymous"), ("lock radio link", "radio", "anonymous"),
               ("database, port 5432", "sql", "anonymous")]
# (name, privilege of the code that reads it, access needed to write it)
DATA_V1 = [("rider profile fields", "service", "rider"), ("uploaded import file", "admin", "anonymous"),
           ("lock status messages", "service", "anonymous")]

# Version 2: the debug endpoint and port are removed, the import needs an operator, the admin
# console and the database are reachable from inside only.
METHODS_V2 = [m for m in METHODS_V1 if m[0] != "GET /debug/config"]
METHODS_V2 = [(n, p, "operator") if n == "POST /admin/import" else (n, p, a) for n, p, a in METHODS_V2]
CHANNELS_V2 = [("gateway, port 443", "https", "anonymous"), ("admin console, port 8443", "https", "internal"),
               ("lock radio link", "radio", "anonymous"), ("database, port 5432", "sql", "internal")]
DATA_V2 = [("rider profile fields", "service", "rider"), ("uploaded import file", "admin", "operator"),
           ("lock status messages", "service", "anonymous")]

# ---- Part 2: dependencies ---------------------------------------------------------------
# package -> the packages it depends on directly
DEPENDS = {
    "ride-service": ["web-framework 5.2", "json-lib 2.9", "db-driver 42.1", "geo-utils 1.4", "log-lib 2.14"],
    "web-framework 5.2": ["http-core 4.4", "json-lib 2.9", "template-engine 3.0", "log-lib 2.14"],
    "http-core 4.4": ["tls-lib 1.1", "codec 1.9"],
    "json-lib 2.9": [],
    "db-driver 42.1": ["tls-lib 1.1"],
    "geo-utils 1.4": ["math-lib 3.6", "xml-parser 2.7"],
    "log-lib 2.14": ["config-loader 1.2"],
    "template-engine 3.0": ["expr-lang 2.0"],
    "tls-lib 1.1": [], "codec 1.9": [], "math-lib 3.6": [], "xml-parser 2.7": [],
    "config-loader 1.2": ["yaml-parser 1.26"], "expr-lang 2.0": [], "yaml-parser 1.26": [],
}
# known vulnerabilities: package -> (identifier, severity score 0-10, fixed in)
ADVISORIES = {
    "log-lib 2.14": ("ADV-2021-001", 10.0, "2.17"),
    "xml-parser 2.7": ("ADV-2022-014", 7.5, "2.9"),
    "yaml-parser 1.26": ("ADV-2022-031", 9.8, "2.0"),
    "codec 1.9": ("ADV-2020-007", 5.3, "1.13"),
}

# ---- Part 3: a verification checklist ---------------------------------------------------
# (requirement, verdict, evidence) for the bike-share sign-in and session handling
CHECKLIST = [
    ("passwords of at least 12 characters are accepted", "pass", "sign-up accepted a 64-character password"),
    ("passwords are checked against a list of breached passwords", "fail", "'password1' was accepted at sign-up"),
    ("repeated failed sign-ins are slowed or blocked", "fail", "200 failed attempts in 60 s, none refused"),
    ("session tokens are generated with at least 64 bits of randomness", "pass", "token is 128 random bits (source: token.py)"),
    ("the session cookie is marked Secure and HttpOnly", "pass", "Set-Cookie header observed"),
    ("sessions end on sign-out, at the server", "fail", "old token still accepted after sign-out"),
    ("every request for a ride record checks that the rider owns it", "fail", "rider A read rider B's ride by changing the number"),
    ("administrative functions require a second factor", "not checked", "no operator account available to the reviewers"),
    ("all traffic uses TLS", "pass", "port 80 redirects; no plain-text service found"),
    ("biometric sign-in follows the platform's guidance", "not applicable", "the service offers none"),
]

# ---- Part 4: predicted against measured -------------------------------------------------
PREDICTED = ["replayed unlock command", "leaked passwords reused", "rider positions read", "flood of unlock requests",
             "rider token used for override", "card details in logs", "refunds denied afterwards", "false position ends ride"]
# finding -> the predicted threat it confirms, or None if nobody predicted it
FOUND = {
    "no limit on failed sign-ins": "leaked passwords reused",
    "ride records readable across riders": "rider positions read",
    "unlock message accepted twice": "replayed unlock command",
    "session survives sign-out": None,
    "debug endpoint publishes configuration": None,
    "log library with a critical known vulnerability": None,
}
NOT_TESTED = {"refunds denied afterwards": "needs an operator account", "card details in logs": "needs access to the logs"}


def method_value(privilege, access):
    return PRIVILEGE[privilege] / ACCESS[access]


def surface(methods, channels, data):
    m = sum(method_value(p, a) for _, p, a in methods)
    c = sum(CHANNEL[k] / ACCESS[a] for _, k, a in channels)
    d = sum(method_value(p, a) for _, p, a in data)
    return m, c, d


def closure(pkg, seen=None):
    seen = set() if seen is None else seen
    for d in DEPENDS[pkg]:
        if d not in seen:
            seen.add(d)
            closure(d, seen)
    return seen


def path_to(pkg, target):
    """The shortest chain of dependencies from pkg to target (breadth first)."""
    queue, visited = [(pkg,)], {pkg}
    while queue:
        trail = queue.pop(0)
        if trail[-1] == target:
            return trail
        for d in DEPENDS[trail[-1]]:
            if d not in visited:            # a dependency cycle must not loop for ever
                visited.add(d)
                queue.append(trail + (d,))
    return None


def main():
    print("Part 1: attack surface (damage potential / effort, summed)")
    print("  version   entry points  value    channels  value    untrusted data  value")
    for name, (ms, cs, ds) in (("1", (METHODS_V1, CHANNELS_V1, DATA_V1)), ("2", (METHODS_V2, CHANNELS_V2, DATA_V2))):
        m, c, d = surface(ms, cs, ds)
        print(f"  {name:7s}   {len(ms):12d}  {m:5.1f}    {len(cs):8d}  {c:5.1f}    {len(ds):14d}  {d:5.1f}")
    anon1 = [n for n, _, a in METHODS_V1 if a == "anonymous"]
    anon2 = [n for n, _, a in METHODS_V2 if a == "anonymous"]
    print(f"  entry points open to anyone: {len(anon1)} in version 1, {len(anon2)} in version 2")
    top = sorted(METHODS_V1, key=lambda x: -method_value(x[1], x[2]))[:3]
    print("  largest contributions in version 1: " + "; ".join(f"{n} ({method_value(p, a):.1f})" for n, p, a in top))
    print()

    print("Part 2: dependencies of the ride service")
    direct = DEPENDS["ride-service"]
    every = closure("ride-service")
    print(f"  direct: {len(direct)}   all, including transitive: {len(every)}   transitive only: {len(every) - len(direct)}")
    hits = sorted((p for p in every if p in ADVISORIES), key=lambda p: -ADVISORIES[p][1])
    print(f"  components with a known vulnerability: {len(hits)}")
    for p in hits:
        ident, score, fixed = ADVISORIES[p]
        chain = " -> ".join(path_to("ride-service", p))
        how = "direct" if p in direct else "transitive"
        print(f"    {score:4.1f}  {p:18s} {ident}  fixed in {fixed}  ({how})  {chain}")
    print(f"  of these, declared by the team itself: {sum(1 for p in hits if p in direct)}")
    print()

    print("Part 3: verification checklist")
    counts = {}
    for _, verdict, _ in CHECKLIST:
        counts[verdict] = counts.get(verdict, 0) + 1
    print("  " + ", ".join(f"{k}: {v}" for k, v in counts.items()))
    applicable = len(CHECKLIST) - counts.get("not applicable", 0)
    checked = applicable - counts.get("not checked", 0)
    print(f"  applicable {applicable}; checked {checked} ({100 * checked / applicable:.0f}% coverage); passed {counts['pass']} of {checked} checked")
    for req, verdict, evidence in CHECKLIST:
        if verdict == "fail":
            print(f"    FAIL  {req}: {evidence}")
    print()

    print("Part 4: predicted threats against measured findings")
    confirmed = sorted({v for v in FOUND.values() if v})
    surprises = [k for k, v in FOUND.items() if v is None]
    untested = [p for p in PREDICTED if p in NOT_TESTED]
    not_found = [p for p in PREDICTED if p not in confirmed and p not in NOT_TESTED]
    print(f"  predicted {len(PREDICTED)}; findings {len(FOUND)}")
    print(f"  predicted and found ({len(confirmed)}): " + "; ".join(confirmed))
    print(f"  predicted, tested, not found ({len(not_found)}): " + "; ".join(not_found))
    print(f"  predicted, not tested ({len(untested)}): " + "; ".join(f"{p} ({NOT_TESTED[p]})" for p in untested))
    print(f"  found, not predicted ({len(surprises)}): " + "; ".join(surprises))


if __name__ == "__main__":
    main()
