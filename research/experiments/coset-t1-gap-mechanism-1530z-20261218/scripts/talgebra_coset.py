#!/usr/bin/env python3
"""Coset T-algebra identity verification (machine check of the hand-proved A1-A5).

For m odd (|B| >= 5), B = type-c coset of the circle x^2+y^2=m^2 (x = 0 mod 4, y odd),
A = type-d coset (x odd, y = 0 mod 4), T(x,y) = (x-y, x+y), rho = 90-deg rotation:
  A1  rho(B) = A
  A2  T^2(B) = 2*rho(B) = 2A          (T^2(x,y) = (-2y, 2x))
  A3  W(T(B)) = D(B)                  (definitional bijection)
  A4  D(T(B)) = 2*W(B)
  A5  T^4(B) = 4B
Output: outputs/talgebra-coset.json
"""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kyouen_lib import spf_sieve, coset_B, circle_points, spans

def main():
    spf = spf_sieve(3000)
    ms = [m for m in range(5, 3000, 2)]
    recs, bad = [], 0
    for m in ms:
        B = coset_B(m, spf)
        if len(B) < 5: continue
        A = sorted([(x, y) for (x, y) in circle_points(m, spf) if x % 2 == 1])
        rhoB = sorted([(-y, x) for (x, y) in B])
        TB = sorted([(x - y, x + y) for (x, y) in B])
        T2B = sorted([(u - v, u + v) for (u, v) in [(x - y, x + y) for (x, y) in B]])
        T4B = sorted([(-2 * v, 2 * u) for (u, v) in T2B])  # T^4 = T^2 o T^2
        W, D = spans(B)
        Wt, Dt = spans([(x - y, x + y) for (x, y) in B])
        two_A = sorted([(2 * x, 2 * y) for (x, y) in A])
        four_B = sorted([(4 * x, 4 * y) for (x, y) in B])
        checks = {
            "rho_B_eq_A": rhoB == A,
            "T2B_eq_2A": T2B == two_A,
            "W_TB_eq_D": Wt == D,
            "D_TB_eq_2W": Dt == 2 * W,
            "T4B_eq_4B": T4B == four_B,
        }
        ok = all(checks.values())
        if not ok: bad += 1
        recs.append({"m": m, "|B|": len(B), "W": W, "D": D, "checks": checks})
    out = {"classes": len(recs), "violations": bad, "records": recs}
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "outputs", "talgebra-coset.json")
    json.dump(out, open(path, "w"), indent=1)
    print(f"coset T-algebra: {len(recs)} classes, violations: {bad}")
    print("output:", path)

if __name__ == "__main__":
    main()
