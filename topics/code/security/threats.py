"""
threats.py: threat modeling as bookkeeping. The system is a campus bike-share service; every
cost and rating is illustrative.

Part 1  the data-flow diagram as data: elements, flows, trust boundaries
Part 2  STRIDE per element: how many candidate threats, and where to start
Part 3  ranking threats by likelihood and impact
Part 4  an attack tree: the cheapest way to ride without paying
Part 5  the same tree after mitigations: where the cheapest attack moves

    python3 threats.py
"""

# ---- the data-flow diagram -------------------------------------------------------------
# kind: E external entity, P process, S data store. zone: the trust zone the element is in.
ELEMENTS = {
    "Rider (phone app)":  ("E", "internet"),
    "Bike lock":          ("E", "devices"),
    "Payment provider":   ("E", "third party"),
    "Operator":           ("E", "staff"),
    "API gateway":        ("P", "service"),
    "Ride service":       ("P", "service"),
    "Billing service":    ("P", "service"),
    "Admin console":      ("P", "service"),
    "Accounts store":     ("S", "service"),
    "Rides store":        ("S", "service"),
    "Audit log":          ("S", "service"),
}
LOGS = {"Audit log"}     # repudiation applies to a data store only when it is a log
FLOWS = [
    ("F1", "Rider (phone app)", "API gateway", "sign in; unlock and end-ride requests"),
    ("F2", "API gateway", "Accounts store", "credential and token checks"),
    ("F3", "API gateway", "Ride service", "authenticated requests"),
    ("F4", "Ride service", "Bike lock", "unlock command"),
    ("F5", "Bike lock", "Ride service", "lock status and position"),
    ("F6", "Ride service", "Rides store", "ride records"),
    ("F7", "Ride service", "Billing service", "ride ended: amount due"),
    ("F8", "Billing service", "Payment provider", "charge the rider's card"),
    ("F9", "Operator", "Admin console", "sign in; overrides and refunds"),
    ("F10", "Admin console", "Ride service", "override unlock; refund"),
    ("F11", "Ride service", "Audit log", "who did what, when"),
]
STRIDE = {
    "S": ("Spoofing", "authentication"),
    "T": ("Tampering", "integrity"),
    "R": ("Repudiation", "non-repudiation"),
    "I": ("Information disclosure", "confidentiality"),
    "D": ("Denial of service", "availability"),
    "E": ("Elevation of privilege", "authorization"),
}
APPLIES = {"E": "SR", "P": "STRIDE", "S": "TID", "F": "TID"}   # STRIDE per element (Shostack, 2014)

# ---- ranked threats --------------------------------------------------------------------
# (threat, element, STRIDE letter, likelihood 1-3, impact 1-3)
THREATS = [
    ("replay of a captured unlock command", "F4", "T", 3, 2),
    ("sign-in with passwords leaked from another site", "Rider (phone app)", "S", 3, 2),
    ("operator issues refunds to an accomplice and denies it", "Operator", "R", 1, 3),
    ("rider positions read from the rides store", "Rides store", "I", 2, 3),
    ("flood of unlock requests exhausts the ride service", "Ride service", "D", 2, 2),
    ("a rider's token accepted for the admin console's override", "Admin console", "E", 1, 3),
    ("lock reports a false position to end a ride early", "F5", "T", 2, 1),
    ("card details exposed in the billing service's logs", "Billing service", "I", 1, 3),
]

# ---- the attack tree -------------------------------------------------------------------
# A node is ("OR" | "AND", name, children) or ("LEAF", name, cost in dollars of effort and equipment).
TREE = ("OR", "ride without paying", [
    ("OR", "use another rider's account", [
        ("LEAF", "try passwords leaked from other sites", 20),
        ("LEAF", "phish one rider's password", 50),
    ]),
    ("AND", "replay an unlock command", [
        ("LEAF", "record the radio message that unlocks a bike", 100),
        ("LEAF", "send it again (the command carries no counter)", 5),
    ]),
    ("AND", "forge an unlock command", [
        ("LEAF", "work out the command format", 200),
        ("LEAF", "extract the key shared by all locks from one lock", 500),
    ]),
    ("OR", "abuse the operator's override", [
        ("LEAF", "bribe an operator", 300),
        ("LEAF", "steal an operator's session", 400),
    ]),
    ("LEAF", "sign up with a stolen card number", 30),
    ("LEAF", "cut the lock", 40),
])
# Mitigations: leaf name -> new cost (None removes the leaf: the attack is no longer possible).
MITIGATIONS = [
    ("rate limiting and a second sign-in factor", {"try passwords leaked from other sites": 2000, "phish one rider's password": 600}),
    ("a counter in every unlock command", {"send it again (the command carries no counter)": None}),
    ("card verification with the provider at sign-up", {"sign up with a stolen card number": 400}),
]


def crosses(flow):
    return ELEMENTS[flow[1]][1] != ELEMENTS[flow[2]][1]


def candidates():
    """Every (element or flow, STRIDE letter) pair the per-element table allows."""
    out = []
    for name, (kind, _) in ELEMENTS.items():
        letters = APPLIES[kind] + ("R" if name in LOGS else "")
        out += [(name, c) for c in letters]
    for f in FLOWS:
        out += [(f[0], c) for c in APPLIES["F"]]
    return out


def cheapest(node, changed=None):
    """(cost, list of leaves) of the cheapest attack; (None, []) if impossible."""
    changed = changed or {}
    kind, name = node[0], node[1]
    if kind == "LEAF":
        cost = changed.get(name, node[2])
        return (cost, [name]) if cost is not None else (None, [])
    results = [cheapest(c, changed) for c in node[2]]
    if kind == "OR":
        possible = [r for r in results if r[0] is not None]
        return min(possible, key=lambda r: r[0]) if possible else (None, [])
    if any(r[0] is None for r in results):
        return (None, [])
    return (sum(r[0] for r in results), [leaf for r in results for leaf in r[1]])


def show(node, changed=None, depth=0):
    cost, _ = cheapest(node, changed)
    label = "impossible" if cost is None else f"${cost}"
    kind = "" if node[0] == "LEAF" else f" ({node[0]})"
    print(f"  {'  ' * depth}{node[1]}{kind}: {label}")
    if node[0] != "LEAF":
        for c in node[2]:
            show(c, changed, depth + 1)


def check_threats():
    """Every ranked threat must name a category that STRIDE per element allows for its element."""
    kinds = {name: kind for name, (kind, _) in ELEMENTS.items()}
    kinds.update({f[0]: "F" for f in FLOWS})
    for text, element, letter, _, _ in THREATS:
        allowed = APPLIES[kinds[element]] + ("R" if element in LOGS else "")
        assert letter in allowed, f"{letter} does not apply to {element}: {text}"


def main():
    check_threats()
    kinds = {"E": "external entities", "P": "processes", "S": "data stores"}
    print("Part 1: the data-flow diagram")
    for k, label in kinds.items():
        names = [n for n, (kind, _) in ELEMENTS.items() if kind == k]
        print(f"  {len(names)} {label}: " + ", ".join(names))
    zones = sorted({z for _, z in ELEMENTS.values()})
    print(f"  {len(FLOWS)} data flows; {len(zones)} trust zones: " + ", ".join(zones))
    cross = [f for f in FLOWS if crosses(f)]
    print(f"  flows that cross a trust boundary: {len(cross)}")
    for f in cross:
        print(f"    {f[0]:4s} {f[1]} -> {f[2]}: {f[3]}  [{ELEMENTS[f[1]][1]} | {ELEMENTS[f[2]][1]}]")
    print()

    print("Part 2: STRIDE per element")
    c = candidates()
    per = {}
    for name, (kind, _) in ELEMENTS.items():
        per[kind] = per.get(kind, 0) + len(APPLIES[kind]) + (1 if name in LOGS else 0)
    print(f"  external entities {per['E']}, processes {per['P']}, data stores {per['S']}, data flows {3 * len(FLOWS)}: {len(c)} candidate threats")
    for letter, (name, prop) in STRIDE.items():
        print(f"    {letter}  {name:24s} violates {prop:16s} {sum(1 for _, l in c if l == letter):3d} candidates")
    edge = {f[0] for f in cross} | {n for f in cross for n in (f[1], f[2])}
    first = [x for x in c if x[0] in edge]
    print(f"  candidates on boundary-crossing flows and the elements at their ends: {len(first)} of {len(c)}")
    print()

    print("Part 3: threats ranked by likelihood x impact (each rated 1 to 3)")
    for t in sorted(THREATS, key=lambda t: (-t[3] * t[4], -t[4], t[0])):
        print(f"  {t[3] * t[4]}  (L{t[3]} I{t[4]})  {STRIDE[t[2]][0]:23s} {t[1]:16s} {t[0]}")
    print()

    print("Part 4: attack tree, cost of the cheapest attack at each node")
    show(TREE)
    cost, path = cheapest(TREE)
    print(f"  cheapest attack: ${cost}: " + " + ".join(path))
    print()

    print("Part 5: after mitigations, applied one after another")
    changed = {}
    for name, change in MITIGATIONS:
        changed.update(change)
        cost, path = cheapest(TREE, changed)
        print(f"  + {name}")
        print(f"      cheapest attack: ${cost}: " + " + ".join(path))
    print("  the tree after all three:")
    show(TREE, changed)


if __name__ == "__main__":
    main()
