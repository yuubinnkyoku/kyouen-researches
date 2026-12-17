"""Does a smooth cubic surface exist in characteristic 3?

The F_3 sample of K2602 (2000 random forms with coefficients in {0,1,2}) found none smooth.
But that is a statement about the *small field*, not about characteristic 3.  A smooth cubic
over Q reduces to a smooth cubic modulo all but finitely many primes, so: take random integer
cubics, check smoothness at a large prime (a proxy for characteristic 0), then reduce mod 3
and check again.  If most reductions stay smooth, smooth cubic surfaces do exist in
characteristic 3 and K2602's conclusion is wrong.
"""
import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
for path in (HERE,):
    if path in sys.path:
        sys.path.remove(path)
    sys.path.insert(0, path)

import exact_smooth  # noqa: E402

MONO = [(a, b, c, d) for a in range(4) for b in range(4) for c in range(4) for d in range(4)
        if a + b + c + d == 3]


def form_mod(coeffs, p):
    out = {}
    for e, c in zip(MONO, coeffs):
        r = c % p
        if r:
            out[e] = r
    return out


def main(samples=60, proxy=101, seed=7):
    rng = random.Random(seed)
    rows = []
    smooth0 = smooth3 = 0
    for _ in range(samples):
        coeffs = [rng.randrange(-4, 5) for _ in MONO]
        if not any(coeffs):
            continue
        f_proxy = form_mod(coeffs, proxy)
        if not exact_smooth.is_smooth(f_proxy, proxy):
            continue
        smooth0 += 1
        f3 = form_mod(coeffs, 3)
        if not f3:
            rows.append({"coeffs": coeffs, "smooth_mod_3": False, "note": "vanishes"})
            continue
        ok = exact_smooth.is_smooth(f3, 3)
        smooth3 += 1 if ok else 0
        rows.append({"coeffs": coeffs, "smooth_mod_3": ok})
    return {"samples": samples, "smooth_over_proxy": smooth0,
            "smooth_mod_3": smooth3, "rows": rows}


if __name__ == "__main__":
    out = main()
    print("smooth at p=%d (proxy for char 0): %d" % (101, out["smooth_over_proxy"]))
    print("of those, smooth mod 3:", out["smooth_mod_3"])
    for r in out["rows"][:10]:
        print("   ", r["coeffs"], "->", r["smooth_mod_3"])
    with open(os.path.join(HERE, "output", "char3_reduction.json"), "w", encoding="utf-8",
              newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
