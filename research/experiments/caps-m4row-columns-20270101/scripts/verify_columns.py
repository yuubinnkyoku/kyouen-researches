#!/usr/bin/env python3
"""Fail-closed verifier for the COLUMNS census (caps-m4row-columns-20270101).

Subcommands (each prints PASS/FAIL and exits 0/1):
  meta      structural checks + published-table internal consistency
  band V    full independent recompute of every board for v=V
            (contiguity, k_hi=a+1, exact zero positions, positivity,
             record match, staircase match)   V in 1..4
  laws      regression pins + closed forms + dictionary checks
            against the published census (trusted after `band`)
  xcheck    independent-path spot checks (direct per-cell finite
            difference, not the in-place table) at staircase boundaries
  tamper    8 in-memory mutations, each must break its gate
  all       meta, band 1..4, laws, xcheck  (~2 min)

Usage: python3 verify_columns.py <subcommand> [args]
"""
import copy
import json
import sys
from math import comb, floor

CENSUS_PATH = "../output/columns_census.json"
WINDOWS = {1: (6, 345), 2: (6, 575), 3: (6, 405), 4: (6, 450)}
E2 = [28, 30, 25, 27, 29, 31, 26]          # K8442 v=2 residue table, j mod 7
K8401_A2 = [6, 6, 19, 27, 35, 43, 50, 58, 66, 73, 81, 89, 97, 104, 112,
            120, 128, 135, 143, 151, 158, 166, 174, 182, 189, 197]
K8401_A3 = [6, 32, 50, 67, 85, 102, 120, 137, 155]
K8440_F2 = [17, 24, 31, 38, 44, 51, 58, 64, 71, 78, 85, 91, 98, 105, 112,
            118, 125, 132, 138, 145, 152, 159, 165, 172, 179, 185, 192,
            199, 206, 212, 219, 226, 232, 239]   # j = 2..35
K8440_F3 = [31, 48, 64, 81, 97, 114, 130, 147]   # j = 1..8


def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r


def NumL_a(a, t, v):
    N = t * (v + 1)
    tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6


def column(a, v):
    arr = [NumL_a(a, t, v) for t in range(a + 2)]
    col = [arr[0]]
    n = a + 2
    for _ in range(1, n):
        for i in range(n - 1):
            arr[i] = arr[i + 1] - arr[i]
        n -= 1
        col.append(arr[0])
    return col


def diff_direct(k, a, v):
    """Independent path: per-cell finite difference, no difference table."""
    return sum((-1) ** (k - i) * comb(k, i) * NumL_a(a, i, v)
               for i in range(k + 1))


def load(path=CENSUS_PATH):
    with open(path) as f:
        return json.load(f)


def stair_map(c, v):
    return {j: A for j, A in c["staircase"][str(v)]}


def front_map(c, v):
    return {j: k for j, k in c["frontier"][str(v)]}


# ---------- gate: meta ----------

def check_meta(c):
    m = c["meta"]
    if m["kit"] != "caps-m4row-columns-20270101":
        return False, "kit name"
    for v, (alo, ahi) in WINDOWS.items():
        w = m["windows"][str(v)]
        if w != [alo, ahi]:
            return False, f"window v={v}"
        recs = c["boards"][str(v)]
        if [r[0] for r in recs] != list(range(alo, ahi + 1)):
            return False, f"board a-range v={v}"
    n = sum(len(c["boards"][str(v)]) for v in WINDOWS)
    if m["boards"] != n or n != 1755:
        return False, "board count"
    cells = sum(r[0] + 2 for v in WINDOWS for r in c["boards"][str(v)])
    if m["cells"] != cells or cells != 412425:
        return False, "cell count"
    # derived tables consistent with boards
    for v in WINDOWS:
        recs = c["boards"][str(v)]
        A = {}
        for a, k_lo, _ng, _zb in recs:
            if k_lo is None:
                continue
            for j in range(1, a + 1 - k_lo + 1):
                A.setdefault(j, a)
        if c["staircase"][str(v)] != [[j, A[j]] for j in sorted(A)]:
            return False, f"staircase consistency v={v}"
        F = {j - 1: A[j] - (j - 1) for j in sorted(A) if j - 1 >= 1}
        if c["frontier"][str(v)] != [[j, F[j]] for j in sorted(F)]:
            return False, f"frontier consistency v={v}"
    # v=4 negativity set
    neg4 = [r[0] for r in c["boards"]["4"] if r[2] > 0]
    if neg4 != list(range(6, 18)):
        return False, "v4 negative set"
    for r in c["boards"]["4"]:
        if r[2] > 0 and r[1] < r[0]:
            return False, "v4 j*<=1"
    return True, "structure, counts, derived tables, v4 set"


# ---------- gate: band V ----------

def check_board(c, v, a):
    """Recompute one board and compare with the published record.
    Returns (ok, detail). Full structural assertions included."""
    recs = c["boards"][str(v)]
    pub = next(r for r in recs if r[0] == a)
    col = column(a, v)
    negs = [k for k in range(a + 2) if col[k] < 0]
    k_lo = negs[0] if negs else None
    zeros_below = sum(1 for k in range(a + 2)
                      if col[k] == 0 and (not negs or k < negs[0]))
    if pub[1] != k_lo or pub[2] != len(negs) or pub[3] != zeros_below:
        return False, f"record mismatch a={a}"
    if negs:
        if negs != list(range(k_lo, a + 2)):
            return False, f"contiguity a={a}"
        if negs[-1] != a + 1:
            return False, f"k_hi a={a}"
    M = (a - 1) // (v + 1)
    for k in range(a + 2):
        if k <= M and col[k] != 0:
            return False, f"structural zero a={a} k={k}"
        if M < k and (k_lo is None or k < k_lo) and col[k] <= 0:
            return False, f"positivity a={a} k={k}"
    return True, ""


def check_band(c, v):
    recs = c["boards"][str(v)]
    for r in recs:
        ok, detail = check_board(c, v, r[0])
        if not ok:
            return False, detail
    # staircase from recomputed records
    A = {}
    for a, k_lo, _ng, _zb in recs:
        if k_lo is None:
            continue
        for j in range(1, a + 1 - k_lo + 1):
            A.setdefault(j, a)
    if c["staircase"][str(v)] != [[j, A[j]] for j in sorted(A)]:
        return False, "staircase mismatch"
    return True, f"v={v}: {len(recs)} boards recomputed"


# ---------- gate: laws ----------

def check_pins(c):
    A2 = stair_map(c, 2)
    if [A2[j] for j in range(1, 27)] != K8401_A2:
        return False, "K8401 pins v=2"
    A3 = stair_map(c, 3)
    if [A3[j] for j in range(1, 10)] != K8401_A3:
        return False, "K8401 pins v=3"
    return True, "K8401 staircase pins 26+9"


def check_frontier_tables(c):
    F1 = front_map(c, 1)
    for j in range(5, 31):
        if F1[j] != -(-(13 * j) // 3) + 1:
            return False, f"K8440 CONJ-FRONT1 table j={j}"
    F2 = front_map(c, 2)
    if [F2[j] for j in range(2, 36)] != K8440_F2:
        return False, "K8440 v=2 table j=2..35"
    F3 = front_map(c, 3)
    if [F3[j] for j in range(1, 9)] != K8440_F3:
        return False, "K8440 v=3 table j=1..8"
    return True, "K8440 published frontier tables 26+34+8"


def check_cf1(c):
    A1 = stair_map(c, 1)
    for j in range(6, 66):
        if A1[j] != -(-(13 * (j - 1)) // 3) + j:
            return False, f"v=1 staircase CF j={j}"
    if [A1[1], A1[2], A1[3], A1[5]] != [6, 6, 11, 22]:
        return False, "v=1 exception values"
    return True, "v=1 staircase CF 60/60 (j in [6,65]) + exceptions"


def check_law2(c):
    A2 = stair_map(c, 2)
    if A2[1] != 6 or A2[2] != 6:
        return False, "v=2 exception values"
    for i in range(3, 76):
        r = (i - 1) % 7
        e = 32 if (r == 2 and 16 <= i - 1 <= 51) else E2[r]
        if A2[i] != (54 * (i - 1) + e) // 7:
            return False, f"v=2 staircase e-law i={i}"
    for m in range(1, 11):
        if A2[7 * m - 1] != 54 * m - 11 or A2[7 * m] != 54 * m - 4:
            return False, f"LAW-COLA m={m}"
    return True, "v=2 e-law 73/73 + LAW-COLA m=1..10"


def check_law3(c):
    A3 = stair_map(c, 3)
    if A3[1] != 6:
        return False, "v=3 exception value"
    for j in range(2, 24):
        if A3[j] != -(-(35 * j - 6) // 2):
            return False, f"v=3 staircase CF j={j}"
    return True, "v=3 staircase CF 22/22 (j in [2,23])"


def check_v4(c):
    A4 = stair_map(c, 4)
    if A4.get(1) != 6 or len(A4) != 1:
        return False, "v=4 staircase"
    if c["frontier"]["4"] != []:
        return False, "v=4 frontier nonempty"
    return True, "v=4: A_1=6 only, frontier empty"


def check_dictionary(c):
    for v in (1, 2, 3):
        A = stair_map(c, v)
        F = front_map(c, v)
        for j, kf in F.items():
            if kf != A[j + 1] - j:
                return False, f"dictionary v={v} j={j}"
    F1 = front_map(c, 1)
    if F1[1] != 5 or F1[2] != 9:
        return False, "v=1 floor-cap entries"
    if front_map(c, 2)[1] != 5:
        return False, "v=2 floor-cap entry"
    for j in range(5, 65):
        if F1[j] != -(-(13 * j) // 3) + 1:
            return False, f"CONJ-FRONT1 j={j}"
    F2 = front_map(c, 2)
    for j in range(2, 75):
        r = j % 7
        e = 32 if (r == 2 and 16 <= j <= 51) else E2[r]
        if F2[j] != (47 * j + e) // 7:
            return False, f"K8442 v=2 law j={j}"
    F3 = front_map(c, 3)
    for j in range(1, 23):
        if F3[j] != -(-(33 * j + 29) // 2):
            return False, f"K8442 v=3 regime-1 law j={j}"
    return True, ("dictionary identity + floor caps (5,9,5) + "
                  "CONJ-FRONT1 60/60 + v2 law 73/73 + v3 regime1 22/22")


# ---------- gate: xcheck ----------

def check_xcheck(c):
    cells = [(1, 6), (1, 33), (1, 65), (2, 3), (2, 40), (2, 75),
             (3, 2), (3, 12), (3, 23)]
    for v, j in cells:
        A = stair_map(c, v)[j]
        if diff_direct(A + 1 - j, A, v) >= 0:
            return False, f"xcheck v={v} j={j} at A_j"
        if A - 1 >= 6 and diff_direct(A - j, A - 1, v) < 0:
            return False, f"xcheck v={v} j={j} below A_j"
    # v=4 j=1 slice: d_a(0)|(a,4) < 0 iff a in {6,7};
    # top cell c_a = d_{a+1}: negative iff 6 <= a <= 17 (T0-BAND-VANISH side)
    for a in (6, 7, 8, 17, 18):
        d = diff_direct(a, a, 4)
        if (a in (6, 7) and d >= 0) or (a in (8, 17, 18) and d < 0):
            return False, f"xcheck v=4 j=1 a={a}"
    for a in (6, 17):
        if diff_direct(a + 1, a, 4) >= 0:
            return False, f"xcheck v=4 top a={a}"
    if diff_direct(19, 18, 4) <= 0:
        return False, "xcheck v=4 top positivity a=18"
    # v=2 j=2 exception boundary (A_2 = 6, domain floor)
    if diff_direct(5, 6, 2) >= 0:
        return False, "xcheck v=2 j=2 boundary"
    return True, "direct finite-difference spot checks 9 cells + v4 + exception"


# ---------- gate: tamper ----------

def check_tamper(c):
    t1 = copy.deepcopy(c)
    t1["boards"]["2"][13][1] = 16          # a=19 k_lo 17 -> 16
    t2 = copy.deepcopy(c)
    t2["staircase"]["2"][25][1] = 196      # A_26 197 -> 196
    t3 = copy.deepcopy(c)
    A1 = dict(t3["staircase"]["1"]); A1[6] = 29
    t3["staircase"]["1"] = [[j, A1[j]] for j in sorted(A1)]
    t4 = copy.deepcopy(c)
    F1 = dict(t4["frontier"]["1"]); F1[5] = 24
    t4["frontier"]["1"] = [[j, F1[j]] for j in sorted(F1)]
    t5 = copy.deepcopy(c)
    F3 = dict(t5["frontier"]["3"]); F3[8] = 148
    t5["frontier"]["3"] = [[j, F3[j]] for j in sorted(F3)]
    t6 = copy.deepcopy(c)
    t6["meta"]["boards"] = 1754
    t7 = copy.deepcopy(c)
    for r in t7["boards"]["4"]:
        if r[0] == 100:
            r[2] = 1; r[1] = 100
    t8 = copy.deepcopy(c)
    for r in t8["boards"]["1"]:
        if r[0] == 100:
            r[3] = r[3] + 1
    cases = [
        (t1, lambda x: check_board(x, 2, 19), "board record"),
        (t2, check_pins, "K8401 pins"),
        (t3, check_cf1, "v=1 CF"),
        (t4, check_dictionary, "dictionary/frontier v=1"),
        (t5, check_dictionary, "dictionary/frontier v=3"),
        (t6, check_meta, "meta count"),
        (t7, check_meta, "meta v4 set"),
        (t8, lambda x: check_board(x, 1, 100), "zeros_below"),
    ]
    for i, (mut, fn, name) in enumerate(cases, 1):
        ok, _detail = fn(mut)
        if ok:
            return False, f"tamper {i} ({name}) NOT detected"
    return True, "tamper 8/8 detected"


# ---------- dispatch ----------

def run(sub, args):
    c = load()
    if sub == "meta":
        ok, d = check_meta(c)
    elif sub == "band":
        ok, d = check_band(c, int(args[0]))
    elif sub == "laws":
        results = [check_pins(c), check_frontier_tables(c), check_cf1(c),
                   check_law2(c), check_law3(c), check_v4(c),
                   check_dictionary(c)]
        bad = [d for ok_, d in results if not ok_]
        ok = not bad
        d = "; ".join(d for ok_, d in results)
    elif sub == "xcheck":
        ok, d = check_xcheck(c)
    elif sub == "tamper":
        ok, d = check_tamper(c)
    elif sub == "all":
        ok, d = check_meta(c)
        if ok:
            for v in (1, 2, 3, 4):
                ok, d = check_band(c, v)
                print(f"  band {v}: {'PASS' if ok else 'FAIL'} {d}")
                if not ok:
                    break
        if ok:
            ok = run("laws", [])
            if ok:
                ok = run("xcheck", [])
        if ok:
            print("all: PASS meta + band 1..4 + laws + xcheck")
        return ok
    else:
        print(f"unknown subcommand: {sub}")
        return False
    print(f"{sub}: {'PASS' if ok else 'FAIL'} {d}")
    return ok


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    sub = sys.argv[1]
    try:
        ok = run(sub, sys.argv[2:])
    except Exception as e:
        print(f"{sub}: FAIL exception {type(e).__name__}: {e}")
        sys.exit(1)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
