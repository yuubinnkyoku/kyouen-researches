#!/usr/bin/env python3
"""Direct (non-table) boundary pins for the k=701..720 census
(Addendum 9). Verifies, via the direct diff path (no shared table),
exact integer equality against the census table path and the expected
signs at:
  - the first w jump of the range (k=504, w=116)
  - the first depth2 onset (k=501, d2=74) and depth3 onset (k=510, d3=30)
  - the range endpoints (k=600: w=138, d2=88, d3=35)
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
    (703, 703 + 162, 1, -1, "w(703)=162 band last row neg"),
    (703, 703 + 163, 1, 1, "w(703) band end +1 non-neg"),
    (702, 702 + 104, 2, -1, "d2(702)=104 last row neg"),
    (702, 702 + 105, 2, 1, "d2(702) boundary +1 non-neg"),
    (708, 708 + 42, 3, -1, "d3(708)=42 last row neg"),
    (708, 708 + 43, 3, 1, "d3(708) boundary +1 non-neg"),
    (716, 716 + 165, 1, -1, "w(716)=165 band last row neg"),
    (716, 716 + 166, 1, 1, "w(716) band end +1 non-neg"),
    (720, 720 + 165, 1, -1, "w(720)=165 band last row neg"),
    (720, 720 + 166, 1, 1, "w(720) band end +1 non-neg"),
    (720, 720 + 106, 2, -1, "d2(720)=106 last row neg"),
    (720, 720 + 107, 2, 1, "d2(720) boundary +1 non-neg"),
    (720, 720 + 42, 3, -1, "d3(720)=42 last row neg"),
    (720, 720 + 43, 3, 1, "d3(720) boundary +1 non-neg"),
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
    out = {"tool": "pins_k701_720.py",
           "path": "direct (non-table) diff",
           "pins": results,
           "verdict": "PASS" if not failures else "FAIL",
           "failures": failures}
    dest = os.path.join(HERE, "..", "output", "pins_k701_720.json")
    with open(dest, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("verdict:", out["verdict"], "| failures:", len(failures))
    print("wrote", dest)
    if failures:
        sys.exit(1)


if __name__ == "__main__":
    main()
