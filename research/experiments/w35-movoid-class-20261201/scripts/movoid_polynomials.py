"""m-ovoid census polynomials for W(3,q) and the t3 closed form check."""

from __future__ import annotations

import json
from fractions import Fraction
from math import comb
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(parents=True, exist_ok=True)

census = {
    "2": {"points": 15, "counts": {"0": 1, "1": 6, "2": 6, "3": 1}},
    "3": {"points": 40, "counts": {"0": 1, "2": 432, "4": 1}},
    "4": {"points": 85, "counts": {"0": 1, "1": 120, "2": 28800, "3": 28800, "4": 120, "5": 1}},
    "5": {
        "points": 156,
        "counts": {"0": 1, "2": 4950000, "3": 605800000, "4": 4950000, "6": 1},
    },
}


def t3_formula(q: int, m: int) -> int:
    return m * (m - 1) * (q - 1) * (q * q + 1) * (m * q - m + q + 2) // 6


def t3_definition(q: int, m: int) -> Fraction:
    v = m * (q * q + 1)
    k1 = 1 + (q + 1) * (m - 1)
    k2 = m * (q + 1)
    pi = q**3 + q * q + q + 1
    m3 = v * comb(k1, 3) + (pi - v) * comb(k2, 3)
    return Fraction(m3 - comb(v, 3), q)


def main() -> None:
    print("t3 closed form check:")
    ok = True
    for q in (3, 5, 7, 9, 11):
        for m in range(1, q + 2):
            a = t3_formula(q, m)
            b = t3_definition(q, m)
            if Fraction(a) != b:
                ok = False
                print("  MISMATCH", q, m, a, b)
    print("  all match:", ok)

    print("\ncensus polynomials:")
    polys = {}
    for q, rec in census.items():
        n = int(q)
        total = sum(rec["counts"].values())
        # complement symmetry N_m = N_{q+1-m}
        sym = all(
            rec["counts"].get(str(m), 0) == rec["counts"].get(str(n + 1 - m), 0)
            for m in range(0, n + 2)
        )
        size_ok = all(
            int(m) * (n * n + 1) <= rec["points"] for m in rec["counts"]
        )
        polys[q] = {
            "counts": rec["counts"],
            "total": total,
            "complement_symmetric": sym,
            "sizes_ok": size_ok,
        }
        terms = " + ".join(
            f"{c}x^{m}" if m != "1" else f"{c}x"
            for m, c in sorted(rec["counts"].items(), key=lambda t: int(t[0]))
        )
        print(f"  W(3,{q}): P = {terms}   P(1) = {total}   complement-symmetric={sym}")

    # the 8192 comparison
    ratio = 605800000 / 8192
    print(f"\n605,800,000 / 8,192 = {ratio:.3f}; fraction = {8192/605800000*100:.5f}%")

    (OUT / "movoid_polynomials.json").write_text(
        json.dumps(
            {
                "t3_closed_form_matches_definition": ok,
                "polynomials": polys,
                "ratio_total_over_8192": ratio,
            },
            indent=1,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )
    print("wrote", OUT / "movoid_polynomials.json")


if __name__ == "__main__":
    main()
