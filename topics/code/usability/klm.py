"""
klm.py: predictive models of use. No users are involved; the numbers come from a model.

Part 1  the keystroke-level model: operators and their times
Part 2  one task, two designs: checkout with and without stored details
Part 3  what the prediction is sensitive to: typing skill, mental preparations, system response
Part 4  Fitts's law: time to point at a target
Part 5  Hick's law: time to choose among alternatives
Part 6  how many problems do n evaluators find?

    python3 klm.py
"""
import math

# Operator times in seconds, from Card, Moran and Newell (1980).
K_BY_SKILL = {"best typist (135 wpm)": 0.08, "good typist (90 wpm)": 0.12, "average skilled typist (55 wpm)": 0.20,
              "average non-secretary typist (40 wpm)": 0.28, "typing random letters": 0.50, "unfamiliar with the keyboard": 1.20}
OPS = {
    "K": 0.28,    # press a key (average non-secretary typist)
    "P": 1.10,    # point with a mouse at a target on the screen
    "B": 0.10,    # press or release a mouse button (a click is BB)
    "H": 0.40,    # move the hands between keyboard and mouse
    "M": 1.35,    # mentally prepare for the next step
}

# A step is (description, operators). "K*16" means sixteen keystrokes. "R2.0" is a system response of 2.0 s.
CHECKOUT_FORM = [
    ("decide to check out; point at the cart icon; click", "M P BB"),
    ("wait for the cart page", "R0.5"),
    ("find and click Proceed to checkout", "M P BB"),
    ("wait for the order form", "R0.5"),
    ("click the first name field", "M P BB"),
    ("hands to keyboard; type first name (6)", "H K*6"),
    ("tab; type last name (8)", "K K*8"),
    ("tab; recall and type street address (18)", "K M K*18"),
    ("tab; type city and postal code (16)", "K K*16"),
    ("hands to mouse; choose card type from a list", "H M P BB P BB"),
    ("click the card number field", "P BB"),
    ("hands to keyboard; read the card; type the number (16)", "H M K*16"),
    ("tab; type the expiry date (5)", "K K*5"),
    ("hands to mouse; find and click Confirm", "H M P BB"),
    ("wait for the confirmation page", "R1.0"),
]
CHECKOUT_STORED = [
    ("decide to check out; point at the cart icon; click", "M P BB"),
    ("wait for the cart page", "R0.5"),
    ("find and click Proceed to checkout", "M P BB"),
    ("wait for the order page, details filled in", "R0.5"),
    ("check the stored address and card", "M M"),
    ("find and click Confirm", "M P BB"),
    ("wait for the confirmation page", "R1.0"),
]


def expand(ops):
    """'H K*6' -> ['H', 'K', 'K', 'K', 'K', 'K', 'K']; 'BB' -> ['B', 'B']; 'R0.5' stays one item."""
    out = []
    for tok in ops.split():
        if tok.startswith("R"):
            out.append(tok)
        elif "*" in tok:
            op, n = tok.split("*")
            out += [op] * int(n)
        else:
            out += list(tok)
    return out


def klm(task, times=OPS, response_scale=1.0):
    """Total time and the count of each operator."""
    total, counts = 0.0, {}
    for _, ops in task:
        for op in expand(ops):
            if op.startswith("R"):
                total += float(op[1:]) * response_scale
                counts["R"] = counts.get("R", 0) + 1
            else:
                total += times[op]
                counts[op] = counts.get(op, 0) + 1
    return total, counts


def share(task, times=OPS):
    """Seconds spent in each kind of operator."""
    out = {}
    for _, ops in task:
        for op in expand(ops):
            key = "R" if op.startswith("R") else op
            out[key] = out.get(key, 0.0) + (float(op[1:]) if key == "R" else times[op])
    return out


def fitts(distance, width, a=0.10, b=0.15):
    """Fitts's law, Shannon form: time = a + b log2(D / W + 1). a and b are fitted per device; these are illustrative."""
    return a + b * math.log2(distance / width + 1)


def hick(n, b=0.15):
    """Hick's law: time to choose among n equally likely alternatives, b log2(n + 1)."""
    return b * math.log2(n + 1)


def found(n, p):
    """Share of problems found by n evaluators, if each finds a given problem with probability p, independently."""
    return 1 - (1 - p) ** n


def main():
    print("Part 1: operators (seconds)")
    for op, name in (("K", "press a key"), ("P", "point at a target with the mouse"), ("B", "press or release the mouse button"),
                     ("H", "move hands between keyboard and mouse"), ("M", "mentally prepare")):
        print(f"  {op}  {OPS[op]:4.2f}  {name}")
    print("  R  the system's response time, measured or assumed")
    print()

    print("Part 2: checking out an order, two designs")
    for name, task in (("A: the user fills in an order form", CHECKOUT_FORM), ("B: details stored from an earlier order", CHECKOUT_STORED)):
        t, c = klm(task)
        s = share(task)
        ops = ", ".join(f"{c[k]} {k}" for k in ("K", "P", "B", "H", "M", "R") if k in c)
        print(f"  {name}")
        print(f"    operators: {ops}")
        print(f"    predicted time for a practiced user, no errors: {t:.1f} s")
        print("    of which: " + ", ".join(f"{k} {s[k]:.1f} s ({100 * s[k] / t:.0f}%)" for k in ("K", "M", "P", "H", "B", "R") if k in s))
    ta, tb = klm(CHECKOUT_FORM)[0], klm(CHECKOUT_STORED)[0]
    print(f"  design B saves {ta - tb:.1f} s per order, {100 * (ta - tb) / ta:.0f}%")
    print()

    print("Part 3: sensitivity of the design A prediction")
    for skill, k in K_BY_SKILL.items():
        t = klm(CHECKOUT_FORM, dict(OPS, K=k))[0]
        print(f"  K = {k:4.2f} ({skill}): {t:5.1f} s")
    for m in (0.6, 1.35, 2.0):
        print(f"  M = {m:4.2f}: {klm(CHECKOUT_FORM, dict(OPS, M=m))[0]:5.1f} s")
    for scale in (1, 4):
        print(f"  system responses x{scale}: {klm(CHECKOUT_FORM, response_scale=scale)[0]:5.1f} s")
    print()

    print("Part 4: Fitts's law, time = a + b log2(D / W + 1), with a = 0.10 s, b = 0.15 s per bit")
    print("  distance  width   index of difficulty   time")
    for d, w in ((100, 100), (400, 100), (400, 25), (800, 25), (800, 12)):
        print(f"  {d:6d}px {w:4d}px   {math.log2(d / w + 1):12.2f} bits      {fitts(d, w):4.2f} s")
    print()

    print("Part 5: Hick's law, time = b log2(n + 1), with b = 0.15 s per bit")
    for n in (2, 4, 8, 16, 32):
        print(f"  {n:2d} alternatives: {hick(n):4.2f} s")
    print(f"  one menu of 32: {hick(32):.2f} s; two levels of 6 and 6 (36 items): {2 * hick(6):.2f} s plus a second pointing action")
    print()

    print("Part 6: share of the problems found by n evaluators, each finding a given problem with probability p")
    print("     p     n=1    n=2    n=3    n=5    n=10   n=15")
    for p in (0.20, 0.31, 0.51):
        print(f"  {p:4.2f}  " + "  ".join(f"{100 * found(n, p):4.0f}%" for n in (1, 2, 3, 5, 10, 15)))


if __name__ == "__main__":
    main()
