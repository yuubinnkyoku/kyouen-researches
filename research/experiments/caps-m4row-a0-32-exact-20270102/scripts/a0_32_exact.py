#!/usr/bin/env python3
"""a0_32_exact.py - exact integer confirmation of a0(32) = 110, the BASE
threshold for the future T32-EXACT kit (caps m4 row), plus forward watch
items a0(33..36).

a0(k) is the certificate BASE of the T-kits: the first integer A >= 3
holding BOTH published inequalities

    cond1:  k^(A-2) <= (k-1)^(A-1)
    cond2:  (k-1)^A  <  k^(A-1)

Definition source: the published t2829 xcheck kit
(research/experiments/caps-m4row-t2829exact-xcheck-20270102, commit
43d3a117), function a0_first, together with its published table
a0(5..29) = 8,10,13,16,19,22,26,29,33,36,40,43,47,51,55,59,63,67,71,
75,79,84,88,92,96 and the published a0(30)=101 (T30-EXACT kit K8485,
commit cb12cd7c) and a0(31)=105 (exact-checked in the 0145z session,
recorded in the T30 kit README T31 outlook).

This script closes the remaining half of the resume item "a0(31)/a0(32)
strict integer confirmation before T31/T32" (a0(31) was independently
confirmed by the T30 xcheck kit, commit 72d95669).

Two deliberately different implementations cross-check every value:
  A. the published upward scan from A=3 (exact integer powers);
  B. a Fraction-based rational comparison with a binary search over
     A in [3, 8k] (no shared code path with A: the conditions are
     evaluated as exact rational ratios against 1, and the search
     order is different).
A float-log bracket is additionally recorded for every boundary (the
boundaries are nowhere near ambiguous in float, but the accepted
evidence is the exact integer comparison only).

Layers:
  1. published table reproduction: a0(5..29) all 25 values,
     a0(30)=101, a0(31)=105, both implementations.
  2. NEW RESULT: a0(32)=110 with the full boundary detail
     (A=109: cond1 holds, cond2 fails; A=110: both hold).
  3. forward watch items a0(33..36) = 114, 119, 123, 128 (recorded as
     observations for the T33+ kit builders; not consumed anywhere).
  4. NEXP pattern a0(k)-k for k=27..36 (the published "N = a0(k)-k is
     the minimal E_N pass" pattern; predictions 61..92).
  5. fail-closed tamper test: an altered expected a0(32) literal must
     be detected.

11x11 empty board UNKNOWN. Verdicts NOT consumed. WIN/LOSS adjudication
is the chain owner's prerogative.
"""

import json
import sys
from fractions import Fraction

# published a0 table, k=5..29 (t2829 xcheck kit, commit 43d3a117)
PUB_BASES = {5: 8, 6: 10, 7: 13, 8: 16, 9: 19, 10: 22, 11: 26,
             12: 29, 13: 33, 14: 36, 15: 40, 16: 43, 17: 47,
             18: 51, 19: 55, 20: 59, 21: 63, 22: 67, 23: 71,
             24: 75, 25: 79, 26: 84, 27: 88, 28: 92, 29: 96}
A0_30 = 101   # T30-EXACT kit K8485 (cb12cd7c)
A0_31 = 105   # 0145z session, T30 kit README T31 outlook
A0_32 = 110   # NEW (this experiment)
WATCH = {33: 114, 34: 119, 35: 123, 36: 128}  # forward watch items


def require(cond, msg):
    if not cond:
        print("FAIL: %s" % msg)
        sys.exit(1)


# --- implementation A: the published upward scan (exact integers) ---
def a0_scan(k):
    A = 3
    while True:
        if (k ** (A - 2) <= (k - 1) ** (A - 1)
                and (k - 1) ** A < k ** (A - 1)):
            return A
        A += 1


# --- implementation B: Fraction ratios + binary search over [3, 8k] ---
def cond1_frac(k, A):
    # k^(A-2) <= (k-1)^(A-1)  <=>  ratio <= 1
    return Fraction(k ** (A - 2), (k - 1) ** (A - 1)) <= 1


def cond2_frac(k, A):
    # (k-1)^A < k^(A-1)  <=>  ratio < 1
    return Fraction((k - 1) ** A, k ** (A - 1)) < 1


def a0_binary(k):
    lo, hi = 3, 8 * k
    require(cond2_frac(k, hi), "B: cond2 not true at hi=%d for k=%d" % (hi, k))
    require(cond1_frac(k, lo), "B: cond1 not true at lo=3 for k=%d" % k)
    # smallest A with cond2, provided cond1 still holds there
    while lo < hi:
        mid = (lo + hi) // 2
        if cond2_frac(k, mid):
            hi = mid
        else:
            lo = mid + 1
    require(cond1_frac(k, lo), "B: cond1 fails at first cond2 A for k=%d" % k)
    return lo


def boundary(k, A):
    """Full boundary detail at A-1 and A, exact + float bracket."""
    out = {}
    for X in (A - 1, A):
        c1 = k ** (X - 2) <= (k - 1) ** (X - 1)
        c2 = (k - 1) ** X < k ** (X - 1)
        # float-log bracket (diagnostic only; evidence is exact)
        f1 = (X - 2) * __import__("math").log(k) <= (X - 1) * __import__("math").log(k - 1)
        f2 = X * __import__("math").log(k - 1) < (X - 1) * __import__("math").log(k)
        out[X] = {"cond1": c1, "cond2": c2, "float_cond1": f1, "float_cond2": f2}
    return out


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else "a0_32_exact.json"
    checks = 0
    report = {"a0_table": {}, "nexp": {}, "boundary_32": None}

    # layer 1: published table, both implementations
    for k, want in sorted(PUB_BASES.items()):
        a, b = a0_scan(k), a0_binary(k)
        require(a == want, "a0(%d) scan=%d want %d" % (k, a, want))
        require(b == want, "a0(%d) binary=%d want %d" % (k, b, want))
        checks += 2
        report["a0_table"][k] = a
    for k, want in ((30, A0_30), (31, A0_31)):
        a, b = a0_scan(k), a0_binary(k)
        require(a == want, "a0(%d) scan=%d want %d" % (k, a, want))
        require(b == want, "a0(%d) binary=%d want %d" % (k, b, want))
        checks += 2
        report["a0_table"][k] = a

    # layer 2: NEW a0(32)=110 with boundary detail
    a, b = a0_scan(32), a0_binary(32)
    require(a == A0_32, "a0(32) scan=%d want %d" % (a, A0_32))
    require(b == A0_32, "a0(32) binary=%d want %d" % (b, A0_32))
    checks += 2
    report["a0_table"][32] = a
    bd = boundary(32, A0_32)
    require(bd[A0_32 - 1]["cond1"] and not bd[A0_32 - 1]["cond2"],
            "a0(32) boundary at A-1: want cond1 hold, cond2 fail")
    require(bd[A0_32]["cond1"] and bd[A0_32]["cond2"],
            "a0(32) boundary at A: want both hold")
    require(bd[A0_32 - 1]["float_cond2"] == bd[A0_32 - 1]["cond2"]
            and bd[A0_32]["float_cond2"] == bd[A0_32]["cond2"],
            "a0(32) float bracket disagrees with exact at boundary")
    checks += 4
    report["boundary_32"] = {str(X): bd[X] for X in (A0_32 - 1, A0_32)}

    # layer 3: forward watch items a0(33..36), both implementations
    for k, want in sorted(WATCH.items()):
        a, b = a0_scan(k), a0_binary(k)
        require(a == want, "watch a0(%d) scan=%d want %d" % (k, a, want))
        require(b == want, "watch a0(%d) binary=%d want %d" % (k, b, want))
        checks += 2
        report["a0_table"][k] = a

    # layer 4: NEXP pattern a0(k)-k for k=27..36
    for k in range(27, 37):
        report["nexp"][k] = a0_scan(k) - k
        require(a0_scan(k) - k == a0_binary(k) - k, "nexp mismatch k=%d" % k)
        checks += 1

    # layer 5: fail-closed tamper (altered expected literal detected)
    detected = False
    try:
        require(a0_scan(32) == A0_32 + 1, "tamper: altered a0(32) literal")
    except SystemExit:
        detected = True
    require(detected, "tamper test did not fail closed")
    checks += 1

    result = {
        "all_pass": True,
        "total_checks": checks,
        "new_result": "a0(32)=110 (A=109: cond1 holds, cond2 fails; A=110: both hold)",
        "forward_watch_items": {str(k): WATCH[k] for k in sorted(WATCH)},
        "nexp_predictions": {str(k): report["nexp"][k] for k in sorted(report["nexp"])},
        "implementations": "A: published upward scan (exact ints); B: Fraction ratios + binary search [3,8k]",
        "published_sources": {
            "table_k5_29": "t2829 xcheck kit (43d3a117)",
            "a0_30": "T30-EXACT kit K8485 (cb12cd7c)",
            "a0_31": "0145z session / T30 xcheck (72d95669)",
        },
        "report": report,
        "note": "11x11 empty board UNKNOWN; verdicts NOT consumed; WIN/LOSS adjudication is the chain owner's prerogative",
    }
    with open(out_path, "w") as f:
        json.dump(result, f, indent=1, sort_keys=True)
        f.write("\n")
    print("ALL PASS %d checks; a0(32)=%d; watch a0(33..36)=%s"
          % (checks, A0_32, [WATCH[k] for k in sorted(WATCH)]))


if __name__ == "__main__":
    main()
