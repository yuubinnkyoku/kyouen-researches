#!/usr/bin/env python3
"""Direct (non-table) boundary pins for the k=601..673 census
(Addendum 6). Verifies, via the direct diff path (no shared table),
the expected signs at:
  - the first w jump of the range (k=604, w=139)
  - the first depth2 onset (k=602, d2=89) and depth3 onset (k=609, d3=36)
  - the third-transition candidate k=628 (d2=93: the current law holds,
    no transition; pinned at both boundary rows)
  - the range endpoints (k=673: w=155, d2=99, d3=39)
Fail-closed. Deterministic.
"""
import json
import os
import sys
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))


def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r


def NumL_a(a, t, v):
    N = t * (v + 1); tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6


def diff_direct(k, a, v):
    c = [(-1) ** (k - j) * comb(k, j) for j in range(k + 1)]
    s = 0
    for j in range(k + 1):
        s += c[j] * NumL_a(a, j, v)
    return s


def sign(d):
    return -1 if d < 0 else (0 if d == 0 else 1)


# (k, a, v, expected sign, label)
PINS = [
    (604, 604 + 139, 1, -1, "w(604)=139 band last row neg"),
    (604, 604 + 140, 1, 1, "w(604) band end +1 non-neg"),
    (602, 602 + 89, 2, -1, "d2(602)=89 last row neg"),
    (602, 602 + 90, 2, 1, "d2(602) boundary +1 non-neg"),
    (609, 609 + 36, 3, -1, "d3(609)=36 last row neg"),
    (609, 609 + 37, 3, 1, "d3(609) boundary +1 non-neg"),
    (628, 628 + 93, 2, -1, "d2(628)=93 (current law, NO transition): row j=93 neg rules out flipped law 92"),
    (628, 628 + 94, 2, 1, "d2(628) boundary +1 non-neg"),
    (673, 673 + 155, 1, -1, "w(673)=155 band last row neg"),
    (673, 673 + 156, 1, 1, "w(673) band end +1 non-neg"),
    (673, 673 + 99, 2, -1, "d2(673)=99 last row neg"),
    (673, 673 + 100, 2, 1, "d2(673) boundary +1 non-neg"),
    (673, 673 + 39, 3, -1, "d3(673)=39 last row neg"),
    (673, 673 + 40, 3, 1, "d3(673) boundary +1 non-neg"),
]


def main():
    results = []
    failures = []
    for k, a, v, exp, label in PINS:
        d = diff_direct(k, a, v)
        s = sign(d)
        ok = s == exp
        results.append({"k": k, "a": a, "v": v, "sign": s,
                        "expect": exp, "ok": ok, "label": label,
                        "digits": len(str(abs(d)))})
        if not ok:
            failures.append(label)
        print("%s k=%d a=%d v=%d sign=%d expect=%d %s"
              % (label, k, a, v, s, exp, "OK" if ok else "FAIL"),
              flush=True)
    out = {"tool": "pins_k601_673.py",
           "path": "direct (non-table) diff",
           "pins": results,
           "verdict": "PASS" if not failures else "FAIL",
           "failures": failures}
    dest = os.path.join(HERE, "..", "output", "pins_k601_673.json")
    with open(dest, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("verdict:", out["verdict"], "| failures:", len(failures))
    print("wrote", dest)
    if failures:
        sys.exit(1)


if __name__ == "__main__":
    main()
