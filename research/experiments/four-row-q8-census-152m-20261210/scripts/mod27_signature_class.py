#!/usr/bin/env python3
"""mod27_signature_class.py — full classification of possible mod-27 signature
classes for 4-row 8-point circle templates, plus necessary conditions for the
unobserved class (19,0,0,19).

Facts established:
 (C1) The two exact chord equations a^2-2b^2+c^2=-8, b^2-2c^2+d^2=-8 force, mod 27:
      sa - 2sb + sc = 19, sb - 2sc + sd = 19 (mod 27)   [since -8 = 19 mod 27]
 (C2) The solutions in S^4 (S = squares mod 27) are EXACTLY 4 classes:
      (1,9,9,1), (10,9,0,10), (10,0,9,10), (19,0,0,19).
      => the census observation "3 classes" is 3 of exactly 4 possible classes;
         (19,0,0,19) is the unique unobserved class, not excluded mod 27.
 (C3) Necessary conditions for (19,0,0,19): b^2 = c^2 = 0 mod 27 -> 9|b, 9|c
      -> b^2 = c^2 = 0 mod 81; then eq1 mod 81: a^2 = -8 = 73 mod 81,
      roots {37, 44} mod 81; same for d. So a,d in {37,44} mod 81.
 (C4) 3-adic lift: the system is solvable mod 3^e for e=1..5 with the
      (19,0,0,19) mod-27 projection (brute force below) -> no local
      3-adic obstruction; realizability by an actual template is OPEN.
"""
S = sorted({(x * x) % 27 for x in range(27)})
sol = [t for sa in S for sb in S for sc in S for sd in S
       if (sa - 2 * sb + sc) % 27 == 19 and (sb - 2 * sc + sd) % 27 == 19
       for t in [(sa, sb, sc, sd)]]
print("C2: solution classes:", sol)
assert set(sol) == {(1,9,9,1), (10,9,0,10), (10,0,9,10), (19,0,0,19)}

# C3
roots81 = [x for x in range(81) if (x * x) % 81 == 73]
print("C3: roots of x^2 = 73 mod 81:", roots81)
assert roots81 == [37, 44]

# C4: 3-adic solvability up to 3^5 = 243 with mod-27 projection (19,0,0,19)
# variables: a, d mod 243; b, c = 9B, 9C with B, C mod 27 (b,c mod 243)
found = []
for a in range(243):
    if a % 3 == 0 or (a * a) % 27 != 19:
        continue
    for d in range(243):
        if d % 3 == 0 or (d * d) % 27 != 19:
            continue
        for B in range(27):
            b = 9 * B
            if (b * b) % 27 != 0:
                continue
            for C in range(27):
                c = 9 * C
                if (c * c) % 27 != 0:
                    continue
                if (a * a - 2 * b * b + c * c + 8) % 243 == 0 and \
                   (b * b - 2 * c * c + d * d + 8) % 243 == 0:
                    found.append((a, b, c, d))
print(f"C4: solutions mod 243 with sig27=(19,0,0,19): {len(found)}")
if found:
    a, b, c, d = found[0]
    print("   witness mod 243:", (a, b, c, d))
    print("   check sig27:", (a*a % 27, b*b % 27, c*c % 27, d*d % 27))
    print("   a mod 81 =", a % 81, " d mod 81 =", d % 81, " (both in {37,44}:", (a % 81) in roots81 and (d % 81) in roots81, ")")

# C5: EXPLICIT Z_3 point -> 3-adic solvability PROVED (not just mod 243).
# Set (b, c) = (0, 9): the system reduces to a^2 = -89, d^2 = 154.
# Both -89 and 154 are congruent to 1 mod 3, so both have square roots in
# Z_3 (Hensel). Newton/Hensel-lift the mod-243 roots to 3^12 as a machine
# check; the Z_3 point (sqrt(-89), 0, 9, sqrt(154)) solves the chord
# equations EXACTLY over Z_3 with sig27 = (19, 0, 0, 19).
def sqrt3_lift(m, x0, k):
    """Lift x^2 = m from a root mod 243 to a root mod 3^k (x0 not divisible by 3)."""
    mod = 243
    x = x0 % mod
    assert (x * x - m) % mod == 0, "seed root fails mod 243"
    while mod < 3 ** k:
        mod *= 3
        base = mod // 3
        for t in range(3):
            cand = x + t * base
            if (cand * cand - m) % mod == 0:
                x = cand
                break
        else:
            raise AssertionError("Hensel lift failed")
    return x, mod

a3, mod12 = sqrt3_lift(-89, 37, 12)
d3, mod12b = sqrt3_lift(154, 37, 12)
assert mod12 == mod12b == 3 ** 12
assert (a3 * a3 - 2 * 0 * 0 + 9 * 9 + 8) % mod12 == 0
assert (0 * 0 - 2 * 9 * 9 + d3 * d3 + 8) % mod12 == 0
sig = (a3 * a3 % 27, 0, 81 % 27, d3 * d3 % 27)
assert sig == (19, 0, 0, 19)
print("C5: explicit Z_3 point: (b, c) = (0, 9), a^2 = -89, d^2 = 154")
print(f"   machine check: a = {a3}, d = {d3} solve the system mod 3^12")
print("   sig27 =", sig, "-> 3-adic solvability PROVED (no local obstruction at 3)")
