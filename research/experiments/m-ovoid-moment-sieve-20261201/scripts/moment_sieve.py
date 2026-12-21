"""Moment sieve for m-ovoids of W(3,q).

For an m-ovoid S (|S| = m(q^2+1), every line exactly m points) the plane
intersections take two values:
  k1 = 1 + (q+1)(m-1)   for the |S| planes p^perp with p in S,
  k2 = m(q+1)           for the other planes.
Summing C(|S cap pi|, j) over the Pi = q^3+q^2+q+1 planes counts j-subsets of S
weighted by the number of planes containing them, which depends only on the
collinearity type of the j-subset.  This gives exact necessary conditions.
"""

from __future__ import annotations

import json
from fractions import Fraction
from math import comb
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(parents=True, exist_ok=True)


def sieve(q: int, m: int) -> dict:
    v = m * (q * q + 1)
    k1 = 1 + (q + 1) * (m - 1)
    k2 = m * (q + 1)
    pi = q**3 + q * q + q + 1
    a = v  # derived from the first moment
    m1 = a * k1 + (pi - a) * k2
    m1_expected = v * (q * q + q + 1)
    m2 = a * comb(k1, 2) + (pi - a) * comb(k2, 2)
    m2_expected = comb(v, 2) * (q + 1)
    m3 = a * comb(k1, 3) + (pi - a) * comb(k2, 3)
    t3 = Fraction(m3 - comb(v, 3), q)
    t3_lb = pi * comb(m, 3)
    m4 = a * comb(k1, 4) + (pi - a) * comb(k2, 4)
    # lower bound on coplanar 4-subsets: those containing >=3 points on one line
    lb4 = pi * (comb(m, 3) * (v - m) + comb(m, 4))
    flags = []
    if m1 != m1_expected:
        flags.append("moment1")
    if m2 != m2_expected:
        flags.append("moment2")
    if t3.denominator != 1:
        flags.append("t3_not_integer")
    if t3 < t3_lb:
        flags.append("t3_below_forced")
    if t3 > comb(v, 3):
        flags.append("t3_above_total")
    return {
        "q": q,
        "m": m,
        "v": v,
        "k1": k1,
        "k2": k2,
        "planes": pi,
        "moment1_ok": m1 == m1_expected,
        "moment2_ok": m2 == m2_expected,
        "t3": str(t3),
        "t3_integral": t3.denominator == 1,
        "t3_lower_bound": t3_lb,
        "t3_lower_bound_ok": t3 >= t3_lb,
        "M4": m4,
        "M4_lower_bound_naive": lb4,
        "M4_lower_bound_ok": m4 >= lb4,
        "flags": flags,
    }


def main() -> None:
    rows = []
    for q in (3, 5, 7, 9, 11):
        for m in range(1, q + 2):
            r = sieve(q, m)
            rows.append(r)
            tag = ",".join(r["flags"]) if r["flags"] else "ok"
            print(
                f"q={q:2d} m={m:2d} v={r['v']:4d} k1={r['k1']:3d} k2={r['k2']:3d} "
                f"t3={r['t3']:>12s} int={str(r['t3_integral']):5s} "
                f"lb_ok={str(r['t3_lower_bound_ok']):5s} M4={r['M4']:>12d} "
                f"H4={str(r['M4_lower_bound_ok']):5s} -> {tag}"
            )
    flagged = [r for r in rows if r["flags"]]
    print("\nflagged (q,m):", [(r["q"], r["m"], r["flags"]) for r in flagged])
    (OUT / "moment_sieve.json").write_text(
        json.dumps({"rows": rows, "flagged": flagged}, indent=1, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print("wrote", OUT / "moment_sieve.json")


if __name__ == "__main__":
    main()
