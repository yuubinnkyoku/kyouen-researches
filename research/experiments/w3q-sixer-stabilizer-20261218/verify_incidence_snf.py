#!/usr/bin/env python
"""Independent verification of K3087: SNF / cokernel torsion of 11 incidence maps.

Repo is treated as strictly READ-ONLY.  All outputs are written to
C:\\Users\\yuubi\\zeta_round13\\.

Run:  python -B verify_incidence_snf.py

Independence:
  * 27 lines / intersection form come from the shared model e6.py (as allowed).
  * tritangent planes are re-enumerated exhaustively as 3-cliques of the meeting
    graph (checked against the experiment helper tritangent_planes()).
  * sixers are re-enumerated exhaustively over all C(27,6)=296010 6-subsets
    (checked against the experiment helper sixers()).
  * double sixes are re-enumerated over ALL unordered pairs of sixers with the
    two-sided "each line meets exactly 5 lines of the other sixer" condition
    (checked against the partners[] construction used by incidence_snf.py).
  * all 11 matrices are built afresh from these objects.
  * SNF invariant factors are computed by sympy 1.14
    sympy.polys.matrices.normalforms.invariant_factors (a different algorithm
    from the pure-Python target routine); for 8 maps we additionally verify the
    full decomposition S*M*T=D and |det S|=|det T|=1 with sys.dont_write_bytecode=True.
  * ranks over Q (DomainMatrix.rank), ranks mod p, and the target script's own
    invariant_factors() routine are cross-checks.
  * optional W(E6)-equivariance is checked on all 6 generators of e6.generators().
"""
import hashlib
import itertools
import json
import math
import os
import platform
import sys
import time
from collections import Counter
from datetime import datetime, timezone

sys.dont_write_bytecode = True

REPO = r"C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches"
EXP = os.path.join(REPO, "research", "experiments", "w3q-sixer-stabilizer-20261218")
E6DIR = os.path.join(REPO, "research", "experiments", "w3q-e6-trace-set-20261217")
OUTDIR = r"C:\Users\yuubi\zeta_round13"
for _p in (E6DIR, EXP):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import e6  # noqa: E402
from sixer_fixed_counts import sixers as helper_sixers  # noqa: E402
from tritangent_fixed_counts import tritangent_planes as helper_planes  # noqa: E402

import sympy  # noqa: E402
from sympy.polys.domains import ZZ  # noqa: E402
from sympy.polys.matrices import DomainMatrix  # noqa: E402
from sympy.polys.matrices.normalforms import (  # noqa: E402
    invariant_factors,
    smith_normal_decomp,
)

T_START = time.time()
CHECKS = {}


def check(name, ok, detail=None):
    CHECKS[name] = bool(ok)
    if not ok:
        print("FAIL", name, detail if detail is not None else "", flush=True)
    return bool(ok)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ---------------------------------------------------------------------------
# 0. files, hashes
# ---------------------------------------------------------------------------
FILES = {
    "incidence_snf.py": os.path.join(EXP, "incidence_snf.py"),
    "output/incidence_snf.json": os.path.join(EXP, "output", "incidence_snf.json"),
    "output/incidence_snf.log": os.path.join(EXP, "output", "incidence_snf.log"),
    "incidence_operators.py": os.path.join(EXP, "incidence_operators.py"),
    "output/incidence_operators.json": os.path.join(EXP, "output", "incidence_operators.json"),
    "e6.py": os.path.join(E6DIR, "e6.py"),
    "sixer_fixed_counts.py": os.path.join(EXP, "sixer_fixed_counts.py"),
    "tritangent_fixed_counts.py": os.path.join(EXP, "tritangent_fixed_counts.py"),
}
hashes = {k: sha256(v) for k, v in FILES.items()}
print("hashes recorded; target json sha256 =", hashes["output/incidence_snf.json"], flush=True)

with open(FILES["output/incidence_snf.json"], encoding="utf-8") as fh:
    claimed_json = json.load(fh)

# Claimed invariants exactly as stated in the task message (also in K3087).
EXPECTED = {
    "L->P": [1] * 21,
    "L->DS": [1] * 6 + [2] * 14 + [4],
    "S->L": [1] * 21 + [3] * 5 + [18],
    "S->P": [1] * 15 + [3] * 5 + [18],
    "P->DS": [2] * 15 + [6] * 5 + [36],
    "I135->P": [1] * 45,
    "F135->P": [1] * 21,
    "F135->L": [1] * 27,
    "SF432->P": [1] * 21,
    "SF432->L": [1] * 27,
    "SF432->S": [1] * 72,
}
DIMS = {
    "L->P": (27, 45),
    "L->DS": (27, 36),
    "S->L": (72, 27),
    "S->P": (72, 45),
    "P->DS": (45, 36),
    "I135->P": (135, 45),
    "F135->P": (135, 45),
    "F135->L": (135, 27),
    "SF432->P": (432, 45),
    "SF432->L": (432, 27),
    "SF432->S": (432, 72),
}
CLAIMED_COKER_FREE = {
    "L->P": 24, "L->DS": 15, "S->L": 0, "S->P": 24, "P->DS": 15,
    "I135->P": 0, "F135->P": 24, "F135->L": 0,
    "SF432->P": 24, "SF432->L": 0, "SF432->S": 0,
}
CLAIMED_RANK = {
    "L->P": 21, "L->DS": 21, "S->L": 27, "S->P": 21, "P->DS": 21,
    "I135->P": 45, "F135->P": 21, "F135->L": 27,
    "SF432->P": 21, "SF432->L": 27, "SF432->S": 72,
}
CLAIMED_KERNEL = {
    "L->P": 6, "L->DS": 6, "S->L": 45, "S->P": 51, "P->DS": 24,
    "I135->P": 90, "F135->P": 114, "F135->L": 108,
    "SF432->P": 411, "SF432->L": 405, "SF432->S": 360,
}
EXPECTED_ROW_SUM = {
    "L->P": 5, "L->DS": 16, "S->L": 6, "S->P": 30, "P->DS": 48,
    "I135->P": 1, "F135->P": 5, "F135->L": 1,
    "SF432->P": 5, "SF432->L": 1, "SF432->S": 1,
}
EXPECTED_COL_SUM = {
    "L->P": 3, "L->DS": 12, "S->L": 16, "S->P": 48, "P->DS": 60,
    "I135->P": 3, "F135->P": 15, "F135->L": 5,
    "SF432->P": 48, "SF432->L": 16, "SF432->S": 6,
}

# ---------------------------------------------------------------------------
# 1. independent object construction
# ---------------------------------------------------------------------------
obj = {}
t0 = time.time()
ls = e6.lines()
meet = e6.meet_matrix()
srg_ok, srg_rep = e6.srg_check()
obj["lines"] = len(ls)
obj["lines_distinct"] = len(set(ls))
obj["srg_ok"] = bool(srg_ok)
obj["srg_report"] = srg_rep
check("lines_27_distinct", len(ls) == 27 and len(set(ls)) == 27)
check("meet_srg", srg_ok)
check("meet_diag_minus_one", all(meet[i][i] == -1 for i in range(27)))
check("meet_symmetric", all(meet[i][j] == meet[j][i] for i in range(27) for j in range(27)))

# planes: all 3-subsets that are pairwise meeting
planes_scan = [frozenset(c) for c in itertools.combinations(range(27), 3)
               if all(meet[a][b] == 1 for a, b in itertools.combinations(c, 2))]
helper_pl = [frozenset(p) for p in helper_planes()]
h = e6.h_class()
line_index = {tuple(v): i for i, v in enumerate(ls)}
planes_h = set()
for i, j in itertools.combinations(range(27), 2):
    if meet[i][j] == 1:
        v = tuple(h[k] - ls[i][k] - ls[j][k] for k in range(7))
        k = line_index.get(v)
        if k is not None:
            planes_h.add(frozenset((i, j, k)))
planes = sorted(planes_scan, key=lambda s: sorted(s))
plane_idx = {p: i for i, p in enumerate(planes)}
obj["planes"] = len(planes)
obj["planes_helper_equal"] = set(planes) == set(helper_pl)
obj["planes_h_formula_equal"] = set(planes) == planes_h
check("planes_45", len(planes) == 45 and len(set(planes)) == 45)
check("planes_helper_equal", set(planes) == set(helper_pl))
check("planes_h_formula_equal", set(planes) == planes_h)
check("plane_each_line_in_5", all(sum(1 for P in planes if l in P) == 5 for l in range(27)) and
      all(len(P) == 3 for P in planes))

# sixers: exhaustive scan of all 6-subsets that are pairwise skew (meet == 0)
skew_mask = [sum(1 << j for j in range(27) if j != i and meet[i][j] == 0) for i in range(27)]
sixers_scan = []
for comb in itertools.combinations(range(27), 6):
    cm = 0
    for i in comb:
        cm |= 1 << i
    ok = True
    for i in comb:
        if (cm ^ (1 << i)) & ~skew_mask[i]:
            ok = False
            break
    if ok:
        sixers_scan.append(frozenset(comb))
sixers = sorted(sixers_scan, key=lambda s: sorted(s))
helper_sx = [frozenset(s) for s in helper_sixers()]
obj["sixers"] = len(sixers)
obj["sixers_helper_equal"] = set(sixers) == set(helper_sx)
obj["sixers_each_line_in_16"] = all(
    sum(1 for S in sixers if l in S) == 16 for l in range(27))
obj["sixers_distinct"] = len(set(sixers)) == len(sixers)
check("sixers_72", len(sixers) == 72 and len(set(sixers)) == 72)
check("sixers_helper_equal", set(sixers) == set(helper_sx))
check("sixers_each_line_in_16", obj["sixers_each_line_in_16"])
check("sixers_pairwise_skew", all(all(meet[a][b] == 0 for a, b in itertools.combinations(S, 2))
                                   for S in sixers))

# double sixes: ALL unordered pairs of sixers satisfying both-side 5-meeting condition
ds_pairs = []
partner_counts = [0] * 72
for i in range(72):
    S = sixers[i]
    for j in range(i + 1, 72):
        T = sixers[j]
        if S & T:
            continue
        if all(sum(1 for t in T if meet[e][t] == 1) == 5 for e in S) and \
           all(sum(1 for s in S if meet[s][t] == 1) == 5 for t in T):
            ds_pairs.append((i, j))
            partner_counts[i] += 1
            partner_counts[j] += 1
ds = sorted([frozenset(sixers[i] | sixers[j]) for i, j in ds_pairs], key=lambda s: sorted(s))
obj["ds"] = len(ds)
obj["ds_pairs"] = len(ds_pairs)
obj["ds_partner_counts"] = partner_counts
obj["ds_all_partner_count_1"] = set(partner_counts) == {1}
obj["ds_size_12"] = all(len(D) == 12 for D in ds)
obj["ds_each_sixer_in_one"] = all(sum(1 for D in ds if S <= D) == 1 for S in sixers)
obj["ds_each_line_in_16"] = all(sum(1 for D in ds if l in D) == 16 for l in range(27))
obj["ds_initial_condition_examples"] = [
    [sum(1 for t in sixers[j] if meet[e][t] == 1) for e in sixers[i]][:6]
    for i, j in ds_pairs[:3]
]

# replicate target script's partners[] construction and compare its set of D
partners = {}
for i, S in enumerate(helper_sx):
    for j, T in enumerate(helper_sx):
        if i != j and all(sum(1 for t in T if meet[e][t] == 1) == 5 for e in S):
            partners[i] = j
            break
    assert i in partners
ds_partner_pairs = sorted(set(tuple(sorted((i, partners[i]))) for i in partners))
ds_partner = [helper_sx[a] | helper_sx[b] for a, b in ds_partner_pairs]
obj["ds_partner_rule_equal"] = (
    set(ds_partner) == set(ds) and set(ds_partner_pairs) == set(ds_pairs)
    and all(partners[partners[i]] == i for i in partners))
check("ds_36", len(ds) == 36 and len(set(ds)) == 36)
check("ds_partner_unique", obj["ds_all_partner_count_1"])
check("ds_size_12", obj["ds_size_12"])
check("ds_each_sixer_in_one", obj["ds_each_sixer_in_one"])
check("ds_each_line_in_16", obj["ds_each_line_in_16"])
check("ds_partner_rule_equal_scan", obj["ds_partner_rule_equal"])

# derived domains
intpairs = [(i, j) for i in range(27) for j in range(i + 1, 27) if meet[i][j] == 1]
intpair_idx = {p: i for i, p in enumerate(intpairs)}
flags = [(l, k) for k, P in enumerate(planes) for l in sorted(P)]
flag_idx = {p: i for i, p in enumerate(flags)}
sflags = [(s, l) for s, S in enumerate(sixers) for l in sorted(S)]
sflag_idx = {p: i for i, p in enumerate(sflags)}
obj["intpairs"] = len(intpairs)
obj["flags"] = len(flags)
obj["sflags"] = len(sflags)
obj["intpairs_distinct"] = len(set(intpairs)) == len(intpairs)
obj["flags_distinct"] = len(set(flags)) == len(flags)
obj["sflags_distinct"] = len(set(sflags)) == len(sflags)
obj["each_intpair_unique_plane"] = all(
    sum(1 for P in planes if a in P and b in P) == 1 for a, b in intpairs)
obj["each_plane_has_3_intpairs"] = all(
    sum(1 for a, b in intpairs if a in P and b in P) == 3 for P in planes)
obj["skew_pairs"] = sum(1 for i, j in itertools.combinations(range(27), 2) if meet[i][j] == 0)
check("intpairs_135", len(intpairs) == 135 and obj["intpairs_distinct"])
check("flags_135", len(flags) == 135 and obj["flags_distinct"])
check("sflags_432", len(sflags) == 432 and obj["sflags_distinct"])
check("each_intpair_unique_plane", obj["each_intpair_unique_plane"])
check("each_plane_has_3_intpairs", obj["each_plane_has_3_intpairs"])
print("objects built in %.2fs" % (time.time() - t0), flush=True)

# ---------------------------------------------------------------------------
# 2. build all 11 matrices from scratch (rows=domain, cols=target)
# ---------------------------------------------------------------------------
M = {}
M["L->P"] = [[1 if l in planes[k] else 0 for k in range(45)] for l in range(27)]
M["L->DS"] = [[1 if l in D else 0 for D in ds] for l in range(27)]
M["S->L"] = [[1 if l in S else 0 for l in range(27)] for S in sixers]
M["S->P"] = [[len(S & P) for P in planes] for S in sixers]
M["P->DS"] = [[len(P & D) for D in ds] for P in planes]
M["I135->P"] = [[1 if (a in P and b in P) else 0 for P in planes] for a, b in intpairs]
M["F135->P"] = [[1 if l in Q else 0 for Q in planes] for l, k in flags]
M["F135->L"] = [[1 if l == m else 0 for m in range(27)] for l, k in flags]
M["SF432->P"] = [[1 if l in Q else 0 for Q in planes] for s, l in sflags]
M["SF432->L"] = [[1 if l == m else 0 for m in range(27)] for s, l in sflags]
M["SF432->S"] = [[1 if s == t else 0 for t in range(72)] for s, l in sflags]

mat_info = {}
for name, mat in M.items():
    m, n = len(mat), len(mat[0])
    rowsums = sorted(set(sum(r) for r in mat))
    colsums = sorted(set(sum(mat[i][j] for i in range(m)) for j in range(n)))
    dist = dict(sorted(Counter(v for row in mat for v in row).items()))
    mat_info[name] = {
        "shape": [m, n], "dims_ok": (m, n) == DIMS[name],
        "row_sums": rowsums, "col_sums": colsums,
        "row_sum_ok": rowsums == [EXPECTED_ROW_SUM[name]],
        "col_sum_ok": colsums == [EXPECTED_COL_SUM[name]],
        "entry_distribution": dist,
        "row_sum": EXPECTED_ROW_SUM[name], "col_sum": EXPECTED_COL_SUM[name],
    }
    check(name + "_dims", (m, n) == DIMS[name])
    check(name + "_row_sums", rowsums == [EXPECTED_ROW_SUM[name]])
    check(name + "_col_sums", colsums == [EXPECTED_COL_SUM[name]])

# structural checks for redundant maps
struct = {}
# F135->P and SF432->P rows are L->P rows repeated (5 / 16 times per line)
for big, mult, line_pos in (("F135->P", 5, 0), ("SF432->P", 16, 1)):
    objs = flags if big == "F135->P" else sflags
    ok_rows = all(M[big][i] == M["L->P"][objs[i][line_pos]] for i in range(len(objs)))
    counts = Counter(objs[i][line_pos] for i in range(len(objs)))
    struct[big] = {"equals_L_to_P_row_for_line": ok_rows,
                   "multiplicity_per_line": sorted(set(counts.values()))}
    check(big + "_rows_repeat_LP", ok_rows and set(counts.values()) == {mult})
for big, unit_col, mult in (("F135->L", "l", 5), ("SF432->L", "l", 16), ("SF432->S", "s", 6)):
    objs = flags if big == "F135->L" else sflags
    ok_rows = True
    for i in range(len(objs)):
        row = M[big][i]
        if big == "F135->L":
            idx = objs[i][0]
        elif big == "SF432->L":
            idx = objs[i][1]
        else:
            idx = objs[i][0]
        if row[idx] != 1 or sum(row) != 1:
            ok_rows = False
            break
    unit_indices = [o[0] for o in objs] if big != "SF432->L" else [o[1] for o in objs]
    counts = Counter(unit_indices)
    struct[big] = {"unit_rows": ok_rows,
                   "multiplicity_per_column": sorted(set(counts.values()))}
    check(big + "_unit_rows", ok_rows and set(counts.values()) == {mult})
# I135->P rows are unit rows, 3 per plane
ok_ip = all(sum(r) == 1 for r in M["I135->P"])
ip_col_counts = Counter(M["I135->P"][i].index(1) for i in range(135))
struct["I135->P"] = {"unit_rows": ok_ip,
                     "multiplicity_per_plane": sorted(set(ip_col_counts.values()))}
check("I135->P_unit_rows", ok_ip and set(ip_col_counts.values()) == {3})

print("matrices built/checked in %.2fs" % (time.time() - t0), flush=True)

# ---------------------------------------------------------------------------
# 3. SNF via sympy invariant_factors, ranks, cokernel structure
# ---------------------------------------------------------------------------


def to_dm(mat):
    return DomainMatrix([[ZZ(v) for v in row] for row in mat],
                        (len(mat), len(mat[0])), ZZ)


def primary_from_factors(invs):
    """p-primary elementary divisor multiplicities from invariant factors."""
    out = {}
    for d in invs:
        if d <= 1:
            continue
        x = d
        p = 2
        while p * p <= x:
            e = 0
            while x % p == 0:
                x //= p
                e += 1
            if e:
                out.setdefault(p, {})
                out[p][p ** e] = out[p].get(p ** e, 0) + 1
            p += 1
        if x > 1:
            out.setdefault(x, {})
            out[x][x] = out[x].get(x, 0) + 1
    return out


def norm_primary(d):
    """Normalise JSON string-keyed primary dict -> {int: {int: int}}."""
    if not d:
        return {}
    out = {}
    for p, sub in d.items():
        out[int(p)] = {int(q): int(c) for q, c in sub.items()}
    return out


def rank_mod_p(mat, p):
    """Rank of mat over F_p by straightforward Gaussian elimination."""
    A = [[v % p for v in row] for row in mat]
    m, n = len(A), len(A[0])
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if A[i][c]:
                piv = i
                break
        if piv is None:
            continue
        if piv != r:
            A[r], A[piv] = A[piv], A[r]
        pr = A[r]
        inv = pow(pr[c], p - 2, p)
        if inv != 1:
            pr = [(x * inv) % p for x in pr]
            A[r] = pr
        for i in range(r + 1, m):
            f = A[i][c]
            if f:
                row = A[i]
                A[i] = [(row[j] - f * pr[j]) % p for j in range(n)]
        r += 1
        if r == m:
            break
    return r


snf = {}
rank_over_q = {}
modp_ranks = {}
for name, mat in M.items():
    m, n = len(mat), len(mat[0])
    dm = to_dm(mat)
    t = time.time()
    inv_all = [int(x) for x in invariant_factors(dm)]
    t_snf = time.time() - t
    nz = [d for d in inv_all if d != 0]
    zeros = [d for d in inv_all if d == 0]
    # sanity on returned form
    zeros_trailing = inv_all == nz + [0] * (len(inv_all) - len(nz))
    positive = all(d > 0 for d in nz)
    div_ok = all(nz[i + 1] % nz[i] == 0 for i in range(len(nz) - 1))
    nondecreasing = nz == sorted(nz)
    rank = len(nz)
    rank_q = int(dm.rank())
    rank_over_q[name] = rank_q
    torsion = [d for d in nz if d > 1]
    torsion_order = math.prod(torsion) if torsion else 1
    prim = primary_from_factors(nz)
    t = time.time()
    rows = M["L->P"]
    # modular ranks (independent of SNF); expected = # invariant factors not divisible by p
    mp = {}
    for p in (2, 3, 5, 7, 1000003):
        r = rank_mod_p(mat, p)
        pred = sum(1 for d in nz if d % p != 0)
        mp[str(p)] = {"rank_mod_p": r, "predicted_from_snf": pred, "ok": r == pred}
    modp_ranks[name] = mp
    snf[name] = {
        "shape": [m, n],
        "rank": rank,
        "rank_over_Q_independent": rank_q,
        "rank_matches_rank_over_Q": rank == rank_q,
        "invariant_factors_all": inv_all,
        "invariant_factors_nonzero": nz,
        "nilpotent_zero_entries": len(zeros),
        "zeros_trailing": zeros_trailing,
        "all_positive": positive,
        "nondecreasing": nondecreasing,
        "divisibility_d_i_divides_d_i_plus_1": div_ok,
        "torsion_factors": torsion,
        "torsion_order": torsion_order,
        "torsion_primary": {str(p): {str(q): c for q, c in sub.items()} for p, sub in prim.items()},
        "torsion_primary_int": prim,
        "cokernel_free_rank": n - rank,
        "kernel_rank": m - rank,
        "matches_expected_invariants": nz == EXPECTED[name],
        "matches_expected_coker_free": (n - rank) == CLAIMED_COKER_FREE[name],
        "matches_expected_rank": rank == CLAIMED_RANK[name],
        "snf_seconds": round(t_snf, 4),
        "modp_ranks": mp,
        "invariants_match_expected_json_flag": None,
    }
    check(name + "_snf_invariants_expected", nz == EXPECTED[name])
    check(name + "_snf_divisibility", div_ok and positive and nondecreasing and zeros_trailing)
    check(name + "_rank_expected", rank == CLAIMED_RANK[name])
    check(name + "_rank_q_eq_snf", rank == rank_q)
    check(name + "_coker_free_expected", (n - rank) == CLAIMED_COKER_FREE[name])
    check(name + "_kernel_rank_expected", (m - rank) == CLAIMED_KERNEL[name])
    check(name + "_modp_ranks", all(v["ok"] for v in mp.values()))
    print("%-10s rank %2d cokerfree %2d inv %-34s torsion_order %s  (snf %.3fs)" % (
        name, rank, n - rank,
        (str(nz) if len(nz) <= 30 else "1^%d" % len(nz) if set(nz) == {1} else str(nz[:6]) + "..."),
        torsion_order, t_snf), flush=True)

# ---------------------------------------------------------------------------
# 4. full Smith decomposition check (S*M*T=D, det S=det T=+-1)
#    For 8 maps with <=135 rows; 432-row maps use structural reduction instead.
# ---------------------------------------------------------------------------
FULL_DECOMP = ["L->P", "L->DS", "S->L", "S->P", "P->DS", "I135->P", "F135->P", "F135->L"]
decomp = {}
for name in FULL_DECOMP:
    mat = M[name]
    m, n = len(mat), len(mat[0])
    dm = to_dm(mat)
    t = time.time()
    D, S, T = smith_normal_decomp(dm)
    t_dec = time.time() - t
    Dlist = D.to_list()
    diag = [int(Dlist[i][i]) for i in range(min(m, n))]
    offdiag_zero = all(Dlist[i][j] == 0 for i in range(m) for j in range(n) if i != j)
    smv_eq_d = bool(S * dm * T == D)
    detS = abs(int(S.det()))
    detT = abs(int(T.det()))
    ok = (smv_eq_d and offdiag_zero and diag == snf[name]["invariant_factors_all"]
          and detS == 1 and detT == 1)
    decomp[name] = {
        "performed": True, "S_M_T_equals_D": smv_eq_d, "D_offdiagonal_zero": offdiag_zero,
        "D_diag_equals_invariant_factors_all": diag == snf[name]["invariant_factors_all"],
        "abs_det_S": detS, "abs_det_T": detT, "unimodular": detS == 1 and detT == 1,
        "seconds": round(t_dec, 3), "ok": ok,
    }
    check(name + "_full_smith_decomposition", ok)
    print("full SNF decomposition %-10s ok=%s  (%.2fs)" % (name, ok, t_dec), flush=True)
for name in M:
    if name not in FULL_DECOMP:
        decomp[name] = {
            "performed": False,
            "reason": "432-row/72-col map: sympy full smith_normal_decomp (432x432 U) is very slow; "
                      "invariant_factors used directly (<0.05 s) + row-repetition structural reduction checked",
            "ok": None,
        }

# ---------------------------------------------------------------------------
# 5. target script's own pure-Python invariant_factors on our matrices
# ---------------------------------------------------------------------------
import incidence_snf as target_snf  # noqa: E402  (module import only; main not run)

target_algo = {}
for name, mat in M.items():
    t = time.time()
    inv2 = target_snf.invariant_factors(mat)
    dt = time.time() - t
    ok = inv2 == snf[name]["invariant_factors_nonzero"]
    target_algo[name] = {"ok": ok, "seconds": round(dt, 3),
                         "result": inv2 if len(inv2) <= 30 else "len=%d" % len(inv2)}
    check(name + "_target_pure_python_invariant_factors", ok)
    print("target pure-python SNF %-10s matches sympy: %s (%.2fs)" % (name, ok, dt), flush=True)

# ---------------------------------------------------------------------------
# 6. compare against target JSON (output/incidence_snf.json) and task claims
# ---------------------------------------------------------------------------
json_cmp = {}
for name in EXPECTED:
    jm = claimed_json["maps"][name]
    s = snf[name]
    exp_primary = primary_from_factors(EXPECTED[name])
    exp_torsion = [d for d in EXPECTED[name] if d > 1]
    exp_order = math.prod(exp_torsion) if exp_torsion else 1
    c = {
        "domain": jm["domain"] == DIMS[name][0],
        "target": jm["target"] == DIMS[name][1],
        "rank": jm["rank"] == s["rank"],
        "invariant_factors": jm["invariant_factors"] == s["invariant_factors_nonzero"],
        "torsion_factors": jm["torsion_factors"] == s["torsion_factors"],
        "torsion_order": jm["torsion_order"] == s["torsion_order"],
        "torsion_primary": norm_primary(jm["torsion_primary"]) == s["torsion_primary_int"],
        "cokernel_free_rank": jm["cokernel_free_rank"] == s["cokernel_free_rank"],
        "kernel_rank": jm["kernel_rank"] == s["kernel_rank"],
        "invariants_match_expected_field": jm["invariants_match_expected"] is True,
        "json_invariants_equal_task": jm["invariant_factors"] == EXPECTED[name],
        "json_torsion_primary_from_task": norm_primary(jm["torsion_primary"]) == exp_primary,
        "json_torsion_order_from_task": jm["torsion_order"] == exp_order,
        "computed_matches_task": s["invariant_factors_nonzero"] == EXPECTED[name],
    }
    json_cmp[name] = c
    check(name + "_json_all_fields_match", all(c.values()))
    s["invariants_match_expected_json_flag"] = jm["invariants_match_expected"] is True
    # also apply checks keyed like target JSON
    check(name + "_invariants", s["matches_expected_invariants"])
    check(name + "_divisibility", s["divisibility_d_i_divides_d_i_plus_1"])

json_checks_all = all(claimed_json["checks"].values()) if claimed_json["checks"] else False
check("json_checks_all_true", json_checks_all and len(claimed_json["checks"]) == 22)
check("json_map_set_exact", set(claimed_json["maps"]) == set(EXPECTED))
check("json_torsion_primary_normalised_consistent",
      all(json_cmp[n]["torsion_primary"] for n in EXPECTED))

# group summaries computed from our invariants
summary = {}
for name in EXPECTED:
    nz = snf[name]["invariant_factors_nonzero"]
    tors = snf[name]["torsion_factors"]
    prim = snf[name]["torsion_primary_int"]
    # readable p-primary group from primary counts
    parts = []
    for p in sorted(prim):
        for q in sorted(prim[p], reverse=True):
            cnt = prim[p][q]
            parts.append("(Z/%d)^%d" % (q, cnt) if cnt > 1 else "Z/%d" % q)
    summary[name] = {
        "shape": snf[name]["shape"],
        "rank": snf[name]["rank"],
        "cokernel_free_rank": snf[name]["cokernel_free_rank"],
        "kernel_rank": snf[name]["kernel_rank"],
        "torsion_group": " + ".join(parts) if parts else "trivial",
        "torsion_order": snf[name]["torsion_order"],
        "invariant_factors_nonzero": nz,
        "invariant_factor_exponent_summary": (
            ["1^%d" % nz.count(1)] if set(nz) == {1} else
            ["%d^%d" % (d, nz.count(d)) for d in sorted(set(nz))]),
    }

# ---------------------------------------------------------------------------
# 7. optional W(E6)-equivariance spot check on all generators and all 11 maps
# ---------------------------------------------------------------------------
def induced_perm(g, sets_):
    idx = {s: i for i, s in enumerate(sets_)}
    out = []
    for s in sets_:
        img = frozenset(g[x] for x in s)
        if img not in idx:
            return None
        out.append(idx[img])
    return out


gens = e6.generators()
perm_types = {}
for gi, g in enumerate(gens):
    pm = {"lines": list(g)}
    pm["planes"] = induced_perm(g, planes)
    pm["sixers"] = induced_perm(g, sixers)
    pm["ds"] = induced_perm(g, ds)
    ip = []
    for a, b in intpairs:
        x, y = g[a], g[b]
        ip.append(intpair_idx[(min(x, y), max(x, y))])
    pm["intpairs"] = ip
    pm["flags"] = [flag_idx[(g[l], pm["planes"][k])] for l, k in flags]
    pm["sflags"] = [sflag_idx[(pm["sixers"][s], g[l])] for s, l in sflags]
    perm_types[gi] = pm

ROWTYPE = {
    "L->P": ("lines", "planes"), "L->DS": ("lines", "ds"),
    "S->L": ("sixers", "lines"), "S->P": ("sixers", "planes"),
    "P->DS": ("planes", "ds"), "I135->P": ("intpairs", "planes"),
    "F135->P": ("flags", "planes"), "F135->L": ("flags", "lines"),
    "SF432->P": ("sflags", "planes"), "SF432->L": ("sflags", "lines"),
    "SF432->S": ("sflags", "sixers"),
}
equiv = {}
for name, mat in M.items():
    rt, ct = ROWTYPE[name]
    m, n = len(mat), len(mat[0])
    ok_all = True
    mism = 0
    for gi, g in enumerate(gens):
        rp = perm_types[gi][rt]
        cp = perm_types[gi][ct]
        for i in range(m):
            ri = rp[i]
            row = mat[i]
            row_r = mat[ri]
            for j in range(n):
                if row[j] != row_r[cp[j]]:
                    mism += 1
                    ok_all = False
                    break
            if not ok_all:
                break
        if not ok_all:
            break
    equiv[name] = {"n_generators": len(gens), "all_ok": ok_all, "mismatches": mism}
    check(name + "_we6_equivariant_generators", ok_all)
print("W(E6) equivariance checked on %d generators: all_ok=%s" % (
    len(gens), all(v["all_ok"] for v in equiv.values())), flush=True)

# ---------------------------------------------------------------------------
# 8. final hash/status and JSON output
# ---------------------------------------------------------------------------
hashes_after = {k: sha256(v) for k, v in FILES.items()}
check("repo_files_unchanged_by_verification", hashes_after == hashes)

all_ok = all(CHECKS.values())
failed = [k for k, v in CHECKS.items() if not v]
verdict = "CONFIRMED - no discrepancies" if all_ok else "DISCREPANCY: " + ", ".join(failed)

results = {
    "title": "Independent verification of K3087 incidence SNF / cokernel torsion",
    "verdict": verdict,
    "all_checks_true": all_ok,
    "n_checks": len(CHECKS),
    "failed_checks": failed,
    "checks": CHECKS,
    "meta": {
        "date_utc": datetime.now(timezone.utc).isoformat(),
        "python": sys.version,
        "platform": platform.platform(),
        "sympy": sympy.__version__,
        "repo": REPO,
        "experiment_dir": EXP,
        "report_dir": OUTDIR,
        "read_only_repo": True,
        "sympy_snf_function": "sympy.polys.matrices.normalforms.invariant_factors",
        "elapsed_seconds": round(time.time() - T_START, 2),
    },
    "hashes_before": hashes,
    "hashes_after": hashes_after,
    "objects": obj,
    "matrices": mat_info,
    "structural_checks": struct,
    "snf": snf,
    "full_smith_decomposition": decomp,
    "target_pure_python_invariant_factors": target_algo,
    "json_comparison": json_cmp,
    "summary": summary,
    "equivariance": equiv,
    "rank_over_Q": rank_over_q,
    "modp_ranks": modp_ranks,
}
with open(os.path.join(OUTDIR, "verify_incidence_snf_results.json"), "w",
          encoding="utf-8", newline="\n") as fh:
    json.dump(results, fh, indent=1, sort_keys=True)
    fh.write("\n")
print("dumped verify_incidence_snf_results.json; checks=%d all_true=%s" % (len(CHECKS), all_ok))
print("verdict:", verdict)
if not all_ok:
    raise SystemExit(1)
