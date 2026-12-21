#!/usr/bin/env python3
"""
Complete factorization parametrization of the 3xm q=5 circle-template equation
  2V^2 = U^2 + W^2 + 8
via (V-X)(V+X) = Y^2+4 with X=(U+W)/2, Y=(U-W)/2.

For every Y >= 1 and every same-parity factorization Y^2+4 = d*e (d <= e):
  X = (e-d)/2, V = (e+d)/2, U = X+Y, W = X-Y   (gives U > W)
plus the horizontal reflection (W,V,U) (gives U < W; the equation is symmetric
in U,W and reflection across the board midline swaps row 0 and row 2).

Verification against the K1658-lineage catalog (catalogs_q5_ext.json, m=4..45):
  (a) signature-set equality: catalog 6-point-circle signatures == parametrized
      set (with reflection), zero missing, zero extra, at every m;
  (b) per-signature counting formula: count(sig) == m - max(U,V,W) at every m.

Output: complete_parametrization_verification.json
"""
import json
import sys
from collections import Counter

CATALOG = sys.argv[1] if len(sys.argv) > 1 else "catalogs_q5_ext.json"
OUT = sys.argv[2] if len(sys.argv) > 2 else "complete_parametrization_verification.json"


def parametrized_sigs(m):
    """All (U,V,W) with U,V,W >= 1, 2V^2=U^2+W^2+8, max <= m-1, via the
    complete factorization parametrization including reflection."""
    sigs = set()
    ymax = 2 * m  # generous bound: U-W = 2Y <= 2(m-1)
    for Y in range(1, ymax + 1):
        n = Y * Y + 4
        for d in range(1, int(n ** 0.5) + 1):
            if n % d != 0:
                continue
            e = n // d
            if (d + e) % 2 != 0:
                continue  # need same parity
            X = (e - d) // 2
            V = (e + d) // 2
            U = X + Y
            W = X - Y
            if W < 1 or U < 1:
                continue
            if max(U, V, W) > m - 1:
                continue
            sigs.add((U, V, W))
            sigs.add((W, V, U))  # horizontal reflection
    return sigs


def catalog_sigs(cat, m):
    cnt = Counter()
    for c in cat[str(m)]["circles"]:
        n = len(c[0]) + len(c[1]) + len(c[2])
        if n == 6:
            s = (c[0][1] - c[0][0], c[1][1] - c[1][0], c[2][1] - c[2][0])
            cnt[s] += 1
    return cnt


def main():
    cat = json.load(open(CATALOG))["three_row_q5"]
    per_m = []
    all_ok = True
    for m in range(4, 46):
        cnt = catalog_sigs(cat, m)
        param = parametrized_sigs(m)
        missing = sorted(set(cnt) - param)
        extra = sorted(param - set(cnt))
        formula_bad = []
        for s, c in cnt.items():
            if c != m - max(s):
                formula_bad.append([list(s), c, m - max(s)])
        ok = not missing and not extra and not formula_bad
        all_ok = all_ok and ok
        per_m.append({
            "m": m,
            "catalog_sigs": len(cnt),
            "parametrized_sigs": len(param),
            "n6c": sum(cnt.values()),
            "missing": [list(s) for s in missing],
            "extra": [list(s) for s in extra],
            "per_sig_formula_violations": formula_bad,
            "status": "OK" if ok else "FAIL",
        })
        print(f"m={m:2d}: sigs={len(cnt):3d} n6c={sum(cnt.values()):4d} "
              f"missing={len(missing)} extra={len(extra)} "
              f"formula={'OK' if not formula_bad else 'FAIL'} {per_m[-1]['status']}")

    out = {
        "claim": ("Complete factorization parametrization of 2V^2=U^2+W^2+8: "
                  "for each Y>=1 and each same-parity factorization Y^2+4=d*e (d<=e), "
                  "X=(e-d)/2, V=(e+d)/2, U=X+Y, W=X-Y, plus horizontal reflection (W,V,U), "
                  "generates exactly the catalog 6-point-circle signature set at every m=4..45, "
                  "and per-signature count == m - max(U,V,W)."),
        "catalog": "catalogs_q5_ext.json (three_row_q5, K1658 lineage, m=4..45)",
        "range": [4, 45],
        "per_m": per_m,
        "all_ok": all_ok,
    }
    json.dump(out, open(OUT, "w"), indent=1)
    print("ALL OK" if all_ok else "SOME FAILURES")
    print(f"wrote {OUT}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
