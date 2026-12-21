#!/usr/bin/env python3
"""mod27_families_exclusion.py — the unobserved signature class (19,0,0,19)
is subject to a SLOPE-LEVEL obstruction, which excludes all four known families.

GENERAL THEOREM (mod-9 slope obstruction): if a q=8 template has signature
(19,0,0,19), then its slope (A,B) (normal form, g = gcd(A,3)) satisfies
    9 | A/g   or   9 | B.
Proof: the signature forces 9 | b and 9 | c, i.e.
    (A/g)M = 0 (mod 9)   and   B L = 0 (mod 9)          [2 invertible mod 9]
If 9 does not divide A/g then 3 | M (so M^2 = 0 mod 9); if 9 does not divide
B then 3 | L (so L^2 = 0 mod 9). If both hold, the family equation
Q M^2 - P L^2 = 8 gives 0 = 8 (mod 9), a contradiction. QED.

The four known slopes (9,1), (47,6), (53,12), (181273,40152) have
A/g = 3, 47, 53, 181273 and B = 1, 6, 12, 40152 — none divisible by 9 —
so NONE of the four known infinite families can ever produce (19,0,0,19).
Verified below per slope plus a direct check on members.
"""
from math import gcd

SLOPES = {'9/1': (9, 1), '47/6': (47, 6), '53/12': (53, 12), '181273/40152': (181273, 40152)}

def fam_params(A, B):
    g = gcd(A, 3)
    P = A * A - B * B
    Q = (A * A - 9 * B * B) // (g * g)
    return g, P, Q

print("per-slope modular exclusion of (19,0,0,19):")
for name, (A, B) in SLOPES.items():
    g, P, Q = fam_params(A, B)
    Ag = (A // g) % 9
    Bm = B % 9
    Pm, Qm = P % 9, Q % 9
    # conditions: Ag*M = 0 mod 9, Bm*L = 0 mod 9
    # derive M mod 9 and L mod 9 constraints
    # solve  Ag*M=0 (mod9): M multiple of 9/gcd(Ag,9)
    import math
    dM = math.gcd(Ag, 9); dL = math.gcd(Bm, 9)
    Mmult = 9 // dM    # M = 0 mod Mmult
    Lmult = 9 // dL    # L = 0 mod Lmult
    # then M^2 mod 9 and L^2 mod 9 are 0 unless Mmult or Lmult is 3 (then M^2 in {0,9,..} mod 27? careful)
    # We evaluate: possible (M^2 mod 9, L^2 mod 9) under the divisibility, then check Q*M^2-P*L^2=8 mod 9.
    Mposs = sorted({((0 if M % 9 == 0 else M) ** 2) % 9 for M in range(0, 9, Mmult)})
    Lposs = sorted({((L) ** 2) % 9 for L in range(0, 9, Lmult)})
    ok = any((Qm * m2 - Pm * l2) % 9 == 8 for m2 in Mposs for l2 in Lposs)
    print(f"  {name}: g={g}  (A/g)M=0 mod9 -> M=0 mod {Mmult};  BL=0 mod9 -> L=0 mod {Lmult}"
          f"  P={Pm} Q={Qm} mod 9  achievable (QM^2-PL^2=8 mod 9): {ok}")
    assert not ok, f"{name}: exclusion FAILED"

# direct sanity: no small member of any family has the signature
def members91(n):
    Ms, Ls = [1, 19], [0, 6]
    for _ in range(n):
        Ms.append(38 * Ms[-1] - Ms[-2]); Ls.append(38 * Ls[-1] - Ls[-2])
    return [(Ms[k], Ls[k]) for k in range(1, n + 1)]

def sig_of(a, b, c, d):
    return tuple(x * x % 27 for x in (a, b, c, d))

count = 0
for M, L in members91(8):
    a, b, c, d = 9 * L - M, 3 * M - L, 3 * M + L, 9 * L + M
    assert sig_of(a, b, c, d) != (19, 0, 0, 19)
    count += 1
print(f"direct check: none of 9/1 members 1..{count} has sig (19,0,0,19)")
for name, W in [('47/6', (445465, 715719, 908883, 1067653)),
                ('53/12', (98119, 1096275, 1547259, 1893727)),
                ('181273/40152', (5371183, 43796547, 61704339, 75476575))]:
    assert sig_of(*W) != (19, 0, 0, 19)
    print(f"direct check: member 1 of {name} has sig {sig_of(*W)}")

# general slope-level obstruction check for the four known slopes
print()
print("slope-level obstruction (9 | A/g or 9 | B required for (19,0,0,19)):")
for name, (A, B) in SLOPES.items():
    g2 = gcd(A, 3)
    cond = (A // g2) % 9 == 0 or B % 9 == 0
    print(f"  {name}: A/g = {A//g2}, B = {B} -> 9|A/g or 9|B: {cond} (must be False)")
    assert not cond
print("SLOPE-LEVEL OBSTRUCTION: all four known slopes excluded")
print("ALL FAMILY EXCLUSIONS PASS")
