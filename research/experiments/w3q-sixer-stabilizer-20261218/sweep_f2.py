"""Exhaustive sweep of all cubic forms over F_2, looking for three specific classes.

There are exactly 2^20 cubic forms in four variables over F_2 (20 monomials of degree 3), so
an exhaustive sweep is feasible.  Each target class fixes its point-count sequence, and the
first few counts are cheap (15, 85 and 585 points), which prunes the sweep before the
expensive F_16 count:

    class                         #X(F2)  #X(F4)  #X(F8)  #X(F16)
    (2, 2^12 1^3, t=-1)              3      45      57     369
    (6, 6^4 3,   t=-1)               3      21      57     273
    (4, 4^6 1^3, t= 3)              11      13      89     369

If nothing matches, those three classes do not occur at all over F_2 (not merely rarely),
which is a stronger statement than the sampling of K2594 could make.
"""
import itertools
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
R130 = os.path.join(os.path.dirname(HERE), "w3q-arithmetic-defect-20261217")
for path in (R130, HERE):
    if path in sys.path:
        sys.path.remove(path)
    sys.path.insert(0, path)

import census  # noqa: E402
import cubic  # noqa: E402

# (n2, n4, n8) -> the (n16, class key) to check
TARGETS = {
    (3, 45, 57): (369, "order 2, type 2^12 1^3, t=-1"),
    (3, 21, 57): (273, "order 6, type 6^4 3, t=-1"),
    (11, 13, 89): (369, "order 4, type 4^6 1^3, t=3"),
}


def coeffs_of(bits, F):
    """The cubic with the given 20-bit coefficient vector, as a field coefficient dict."""
    out = {}
    for i, e in enumerate(census.MONO):
        if (bits >> i) & 1:
            out[e] = F.one
    return out


def main(limit=None):
    F2, F4, F8, F16 = (census.field(q) for q in (2, 4, 8, 16))
    total = 2 ** len(census.MONO)
    if limit:
        total = min(total, limit)
    t0 = time.time()
    n2_count = n4_count = n8_count = 0
    hits = []
    for bits in range(1, total):
        c2 = coeffs_of(bits, F2)
        n2 = cubic.count_points(F2, c2)
        n2_count += 1
        if n2 not in (3, 11):
            continue
        c4 = coeffs_of(bits, F4)
        n4 = cubic.count_points(F4, c4)
        n4_count += 1
        if (n2, n4) not in {(3, 45), (3, 21), (11, 13)}:
            continue
        c8 = coeffs_of(bits, F8)
        n8 = cubic.count_points(F8, c8)
        n8_count += 1
        key = (n2, n4, n8)
        if key not in TARGETS:
            continue
        want16, label = TARGETS[key]
        c16 = coeffs_of(bits, F16)
        n16 = cubic.count_points(F16, c16)
        smooth = cubic.is_smooth(F2, c2, extensions=3)
        hits.append({"bits": bits, "label": label, "counts": [n2, n4, n8, n16],
                     "expected": want16, "match": n16 == want16, "smooth": smooth})
        print("candidate bits=%d counts=%s expected16=%d smooth=%s"
              % (bits, [n2, n4, n8, n16], want16, smooth), flush=True)
    return {"total": total, "reached_f4": n4_count, "reached_f8": n8_count,
            "hits": hits, "seconds": round(time.time() - t0, 1)}


if __name__ == "__main__":
    out = main()
    print(json.dumps({k: v for k, v in out.items() if k != "hits"}, indent=1))
    print("hits:", len(out["hits"]))
    for h in out["hits"]:
        print("   ", h)
    with open(os.path.join(HERE, "output", "sweep_f2.json"), "w", encoding="utf-8",
              newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
