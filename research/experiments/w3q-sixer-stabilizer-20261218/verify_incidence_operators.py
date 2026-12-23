#!/usr/bin/env python
"""Independent verification of K3086: incidence_operators.py / incidence_operators.json.

Repo is treated READ-ONLY: this script only imports e6.py (with bytecode writing
disabled) and reads JSON outputs from the experiment directory.  All writes go to
C:\\Users\\yuubi\\zeta_round12.

What is verified independently
-----------------------------
* Objects: 27 lines, 45 tritangent planes, 72 sixers, 36 double sixes, 135
  intersecting pairs, 135 line-in-plane flags, 432 sixer-line incidences.
  They are rebuilt from explicit line classes + the intersection form, by
  exhaustive combinatorics (not by importing the experiment's sixers()/planes()).
* Matrices M (rows = domain, cols = target) for all 11 maps are built explicitly.
* A = M^T M is computed with exact Python integers; rank(M), rank(A) are computed
  by an exact fraction-free (Bareiss) integer elimination written here.
* Spectrum of A: for every cell of the claimed eigenvalue multiset we compute
  nullity(A - lambda I) = n - rank(A - lambda I) exactly; these nullities sum to
  n, which forces the characteristic polynomial (and with A symmetric, the
  diagonalisable spectrum).  Additionally all traces tr(A^k), k=1..n, are
  computed directly by integer matrix powers and compared with sum m lambda^k,
  and the characteristic polynomial is reconstructed from the traces by Newton
  identities and compared with the claimed product.  Scalar cases are checked
  by exact equality A == c I.
* W(E6)-equivariance of every M is checked on the six generators of e6.generators().
* Character claims: the full group W(E6) is enumerated (51840 elements), class
  sizes are matched against field_spectrum.json, the character table is checked
  for row orthonormality, and permutation characters of all seven natural sets
  are recomputed from fixed-point counts of actual class representatives and
  decomposed from scratch.  Image/kernel/cokernel character interpretations in
  the JSON are then re-derived and compared.
"""

import sys
import os
import json
import time
import math
import hashlib
import itertools
from pathlib import Path
from collections import Counter, defaultdict
from fractions import Fraction

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

HERE = Path(__file__).resolve().parent
ROOT = Path(r"C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches")
EXP = ROOT / "research" / "experiments" / "w3q-sixer-stabilizer-20261218"
E6DIR = EXP.parent / "w3q-e6-trace-set-20261217"
OUTDIR = HERE

sys.path.insert(0, str(E6DIR))
import e6  # noqa: E402  (read-only import; no bytecode written)

T0 = time.time()


def log(*args):
    print("[%6.1fs]" % (time.time() - T0), *args, flush=True)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


# ---------------------------------------------------------------------------
# exact linear algebra helpers (no external CAS / numpy dependence)
# ---------------------------------------------------------------------------

def transpose(M):
    return [list(col) for col in zip(*M)]


def matmul(A, B):
    BT = list(zip(*B))
    return [[sum(x * y for x, y in zip(row, col)) for col in BT] for row in A]


def bareiss_rank(mat):
    """Exact rank over Q by fraction-free Gaussian elimination (Bareiss)."""
    A = [list(map(int, row)) for row in mat]
    n = len(A)
    m = len(A[0]) if n else 0
    r = 0
    prev = 1
    for c in range(m):
        piv = None
        for i in range(r, n):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        if piv != r:
            A[r], A[piv] = A[piv], A[r]
        p = A[r][c]
        rowr = A[r]
        for i in range(r + 1, n):
            rowi = A[i]
            a = rowi[c]
            for j in range(c + 1, m):
                val = p * rowi[j] - a * rowr[j]
                if prev != 1:
                    assert val % prev == 0, ("Bareiss non-exact division", val, prev)
                    val //= prev
                rowi[j] = val
            rowi[c] = 0
        prev = p
        r += 1
        if r == n:
            break
    return r


def frac_rank(mat):
    """Reference exact rank over Q (Fraction Gaussian elimination), used only in self-test."""
    A = [[Fraction(x) for x in row] for row in mat]
    n = len(A)
    m = len(A[0]) if n else 0
    r = 0
    for c in range(m):
        piv = None
        for i in range(r, n):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        p = A[r][c]
        for i in range(r + 1, n):
            a = A[i][c]
            if a != 0:
                f = a / p
                rowi = A[i]
                rowr = A[r]
                for j in range(c, m):
                    rowi[j] -= f * rowr[j]
        r += 1
        if r == n:
            break
    return r


def trace_powers(A, kmax):
    """Return [tr(A), tr(A^2), ..., tr(A^kmax)] with exact integer arithmetic."""
    n = len(A)
    P = [row[:] for row in A]
    out = []
    for k in range(1, kmax + 1):
        out.append(sum(P[i][i] for i in range(n)))
        if k < kmax:
            P = matmul(P, A)
    return out


def poly_mul_linear(desc, lam):
    """Multiply descending-coefficient polynomial by (x - lam)."""
    out = [0] * (len(desc) + 1)
    for i, c in enumerate(desc):
        out[i] += c
        out[i + 1] += -lam * c
    return out


def charpoly_from_traces(traces):
    """Newton identities: return descending coefficients [1, c1, ..., cn]."""
    n = len(traces)
    coeff = [1]
    for k in range(1, n + 1):
        s = sum(coeff[i] * traces[k - i - 1] for i in range(1, k))
        ck = -(traces[k - 1] + s)
        assert ck % k == 0, ("Newton non-integral", k, ck)
        coeff.append(ck // k)
    return coeff


def alg_self_test():
    """Validate the hand-written exact linear algebra on small random instances."""
    import random
    rng = random.Random(20261224)
    ok_rank = True
    ok_mtm = True
    for _ in range(30):
        n = rng.randint(2, 8)
        m = rng.randint(2, 8)
        M = [[rng.randint(-5, 5) for _ in range(m)] for _ in range(n)]
        if bareiss_rank(M) != frac_rank(M):
            ok_rank = False
        if bareiss_rank(matmul(transpose(M), M)) != bareiss_rank(M):
            ok_mtm = False
    # trace -> Newton charpoly pipeline on [[2,1],[1,2]] (eigenvalues 3, 1)
    A = [[2, 1], [1, 2]]
    tr = trace_powers(A, 2)
    cp = charpoly_from_traces(tr)
    ok_pipe = (tr == [4, 10] and cp == [1, -4, 3])
    return {"bareiss_vs_fraction_rank_30_random": ok_rank,
            "rank_MTM_equals_rank_M_30_random": ok_mtm,
            "trace_charpoly_pipeline": ok_pipe,
            "all_true": ok_rank and ok_mtm and ok_pipe}


# ---------------------------------------------------------------------------
# 1. rebuild all objects independently
# ---------------------------------------------------------------------------

def build_objects():
    rec = {"checks": {}, "details": {}}

    # --- lines and intersection form, written out from scratch ---
    lines = []
    for i in range(1, 7):
        v = [0] * 7
        v[i] = 1
        lines.append(tuple(v))
    for i in range(1, 7):
        for j in range(i + 1, 7):
            v = [0] * 7
            v[0] = 1
            v[i] = -1
            v[j] = -1
            lines.append(tuple(v))
    for i in range(1, 7):
        v = [0] * 7
        v[0] = 2
        for j in range(1, 7):
            if j != i:
                v[j] = -1
        lines.append(tuple(v))
    assert len(lines) == 27 and len(set(lines)) == 27
    assert lines == e6.lines()
    rec["checks"]["lines_equal_e6_lines"] = True
    rec["checks"]["lines_distinct_27"] = True

    def dot(a, b):
        return a[0] * b[0] - sum(a[i] * b[i] for i in range(1, 7))

    meet = [[dot(a, b) for b in lines] for a in lines]
    assert meet == e6.meet_matrix()
    rec["checks"]["meet_equals_e6_meet_matrix"] = True
    diag_ok = all(meet[i][i] == -1 for i in range(27))
    off_ok = all(meet[i][j] in (0, 1) for i in range(27) for j in range(27) if i != j)
    assert diag_ok and off_ok
    adj = [[1 if (i != j and meet[i][j] == 1) else 0 for j in range(27)] for i in range(27)]
    degrees = {sum(row) for row in adj}
    lam_set = {sum(adj[i][x] * adj[j][x] for x in range(27))
               for i in range(27) for j in range(27) if i != j and adj[i][j]}
    mu_set = {sum(adj[i][x] * adj[j][x] for x in range(27))
              for i in range(27) for j in range(27) if i != j and not adj[i][j]}
    assert degrees == {10} and lam_set == {1} and mu_set == {5}
    intpairs = [(i, j) for i in range(27) for j in range(i + 1, 27) if meet[i][j] == 1]
    skewpairs = [(i, j) for i in range(27) for j in range(i + 1, 27) if meet[i][j] == 0]
    assert len(intpairs) == 135 and len(skewpairs) == 216
    rec["checks"]["srg_27_10_1_5"] = True
    rec["details"]["meet_graph"] = {"n": 27, "degree": 10, "lambda": 1, "mu": 5,
                                    "intersecting_pairs": len(intpairs),
                                    "skew_pairs": len(skewpairs)}

    # --- sixers: exhaustive enumeration of 6-subsets of pairwise skew lines ---
    assert math.comb(27, 6) == 296010
    six = []
    for comb in itertools.combinations(range(27), 6):
        ok = True
        for a in range(6):
            for b in range(a + 1, 6):
                if meet[comb[a]][comb[b]] != 0:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            six.append(frozenset(comb))
    six = sorted(six, key=lambda s: sorted(s))
    assert len(six) == 72 and len(set(six)) == 72
    assert all(len(S) == 6 for S in six)
    assert all(meet[a][b] == 0 for S in six for a, b in itertools.combinations(sorted(S), 2))
    lc = Counter(l for S in six for l in S)
    assert len(lc) == 27 and set(lc.values()) == {16}
    rec["checks"]["sixers_count_72_exhaustive_C27_6"] = True
    rec["checks"]["sixers_pairwise_skew_size6"] = True
    rec["checks"]["each_line_in_16_sixers"] = True
    rec["details"]["sixer_enumeration"] = {"method": "exhaustive C(27,6)=296010 subset scan",
                                            "count": len(six)}

    # --- tritangent planes: exhaustive 3-subsets of pairwise meeting lines ---
    planes = []
    for comb in itertools.combinations(range(27), 3):
        a, b, c = comb
        if meet[a][b] == 1 and meet[a][c] == 1 and meet[b][c] == 1:
            planes.append(frozenset(comb))
    planes = sorted(planes, key=lambda s: sorted(s))
    assert len(planes) == 45 and len(set(planes)) == 45
    pc = Counter(l for P in planes for l in P)
    assert len(pc) == 27 and set(pc.values()) == {5}
    # independent h-class closure check: every intersecting pair determines a unique
    # third line h - l1 - l2, and these are exactly the 45 planes
    h = e6.h_class()
    idx = {v: i for i, v in enumerate(lines)}
    h_planes = set()
    for i, j in intpairs:
        v = tuple(h[k] - lines[i][k] - lines[j][k] for k in range(7))
        k = idx.get(v)
        assert k is not None
        h_planes.add(frozenset((i, j, k)))
    assert h_planes == set(planes)
    pair_plane = Counter()
    for P in planes:
        for a, b in itertools.combinations(sorted(P), 2):
            pair_plane[(a, b)] += 1
    assert set(pair_plane) == set(intpairs) and set(pair_plane.values()) == {1}
    rec["checks"]["planes_count_45_exhaustive_3cliques"] = True
    rec["checks"]["planes_match_h_class_closure"] = True
    rec["checks"]["each_line_in_5_planes"] = True
    rec["checks"]["each_intersecting_pair_in_unique_plane"] = True

    # --- double sixes from the unique partner sixer ---
    partners = {}
    for i, S in enumerate(six):
        cand = []
        for j, T in enumerate(six):
            if i == j:
                continue
            if all(sum(1 for t in T if meet[e][t] == 1) == 5 for e in S):
                cand.append(j)
        assert len(cand) == 1, (i, cand)
        partners[i] = cand[0]
    assert all(partners[partners[i]] == i for i in range(72))
    assert all(len(six[i] & six[partners[i]]) == 0 for i in range(72))
    assert all(sum(1 for t in six[partners[i]] if meet[e][t] == 1) == 5
               for i in range(72) for e in six[i])
    ds_pairs = sorted(set(tuple(sorted((i, partners[i]))) for i in range(72)))
    ds = [frozenset(six[a] | six[b]) for a, b in ds_pairs]
    assert len(ds_pairs) == 36 and len(set(ds)) == 36
    assert all(len(D) == 12 for D in ds)
    dc = Counter(l for D in ds for l in D)
    assert len(dc) == 27 and set(dc.values()) == {16}
    assert Counter(s for pair in ds_pairs for s in pair) == Counter({i: 1 for i in range(72)})
    rec["checks"]["unique_partner_sixer_for_all_72"] = True
    rec["checks"]["partner_involution_and_5crossprofile"] = True
    rec["checks"]["double_sixes_count_36_unique"] = True
    rec["checks"]["each_line_in_16_double_sixes"] = True
    rec["details"]["double_sixe_partner_map"] = {str(i): partners[i] for i in range(72)}
    rec["details"]["ds_pairs"] = [list(p) for p in ds_pairs]

    # --- flags and sixer-line incidences ---
    flags = [(l, k) for k, P in enumerate(planes) for l in sorted(P)]
    sflags = [(s, l) for s, S in enumerate(six) for l in sorted(S)]
    assert len(flags) == 135 and len(sflags) == 432
    assert len(set(flags)) == 135 and len(set(sflags)) == 432
    rec["checks"]["flags_count_135"] = True
    rec["checks"]["sixerline_incidences_count_432"] = True
    rec["details"]["counts"] = {
        "lines": 27, "tritangent_planes": 45, "sixers": 72, "double_sixes": 36,
        "intersecting_pairs": 135, "line_plane_flags": 135,
        "sixer_line_incidences": 432,
    }

    ind = {
        "six_index": {S: i for i, S in enumerate(six)},
        "plane_index": {P: k for k, P in enumerate(planes)},
        "ds_index": {D: d for d, D in enumerate(ds)},
        "int_index": {p: i for i, p in enumerate(intpairs)},
        "flag_index": {(l, k): i for i, (l, k) in enumerate(flags)},
        "sflag_index": {(s, l): i for i, (s, l) in enumerate(sflags)},
    }
    return {"lines": lines, "meet": meet, "six": six, "planes": planes,
            "ds": ds, "ds_pairs": ds_pairs, "intpairs": intpairs,
            "flags": flags, "sflags": sflags, "index": ind, "rec": rec}


# ---------------------------------------------------------------------------
# 2. build the 11 matrices and verify their spectra / ranks / row sums
# ---------------------------------------------------------------------------

PROMPT = {
    "L->P": {"dim": (27, 45), "rank": 21, "spectrum": {15: 1, 6: 20}, "rowsum": 5},
    "L->DS": {"dim": (27, 36), "rank": 21, "spectrum": {192: 1, 12: 20}, "rowsum": 16},
    "S->L": {"dim": (72, 27), "rank": 27, "spectrum": {96: 1, 36: 6, 6: 20}, "rowsum": 6},
    "S->P": {"dim": (72, 45), "rank": 21, "spectrum": {1440: 1, 36: 20}, "rowsum": 30},
    "P->DS": {"dim": (45, 36), "rank": 21, "spectrum": {2880: 1, 72: 20}, "rowsum": 48},
    "I135->P": {"dim": (135, 45), "rank": 45, "spectrum": {3: 45}, "rowsum": 1},
    "F135->P": {"dim": (135, 45), "rank": 21, "spectrum": {75: 1, 30: 20}, "rowsum": 5},
    "F135->L": {"dim": (135, 27), "rank": 27, "spectrum": {5: 27}, "rowsum": 1},
    "SF432->P": {"dim": (432, 45), "rank": 21, "spectrum": {240: 1, 96: 20}, "rowsum": 5},
    "SF432->L": {"dim": (432, 27), "rank": 27, "spectrum": {16: 27}, "rowsum": 1},
    "SF432->S": {"dim": (432, 72), "rank": 72, "spectrum": {6: 72}, "rowsum": 1},
}
MAP_ORDER = list(PROMPT)


def build_matrix(name, o):
    lines, planes, ds, six = o["lines"], o["planes"], o["ds"], o["six"]
    intpairs, flags, sflags = o["intpairs"], o["flags"], o["sflags"]
    if name == "L->P":
        return [[1 if l in planes[P] else 0 for P in range(45)] for l in range(27)]
    if name == "L->DS":
        return [[1 if l in ds[D] else 0 for D in range(36)] for l in range(27)]
    if name == "S->L":
        return [[1 if l in six[s] else 0 for l in range(27)] for s in range(72)]
    if name == "S->P":
        return [[len(six[s] & planes[P]) for P in range(45)] for s in range(72)]
    if name == "P->DS":
        return [[len(planes[P] & ds[D]) for D in range(36)] for P in range(45)]
    if name == "I135->P":
        return [[1 if (a in planes[P] and b in planes[P]) else 0 for P in range(45)]
                for (a, b) in intpairs]
    if name == "F135->P":
        return [[1 if l in planes[Q] else 0 for Q in range(45)] for (l, P) in flags]
    if name == "F135->L":
        return [[1 if L == l else 0 for L in range(27)] for (l, P) in flags]
    if name == "SF432->P":
        return [[1 if l in planes[Q] else 0 for Q in range(45)] for (s, l) in sflags]
    if name == "SF432->L":
        return [[1 if L == l else 0 for L in range(27)] for (s, l) in sflags]
    if name == "SF432->S":
        return [[1 if T == s else 0 for T in range(72)] for (s, l) in sflags]
    raise KeyError(name)


def verify_matrices(o, json_data):
    matrices = {}
    results = {}
    checks = {}
    extra = {}
    rowsum_spec = {}   # per name: (row_sum, col_sum_const, col_sum)
    scalar_info = {}

    for name in MAP_ORDER:
        M = build_matrix(name, o)
        nd, nt = len(M), len(M[0])
        assert all(len(row) == nt for row in M)
        assert all(isinstance(v, int) and v >= 0 for row in M for v in row)
        p = PROMPT[name]
        assert (nd, nt) == p["dim"], (name, nd, nt)
        matrices[name] = M

        row_sums = [sum(row) for row in M]
        rs_const = len(set(row_sums)) == 1
        row_sum = row_sums[0] if rs_const else None
        col_sums = [sum(M[i][j] for i in range(nd)) for j in range(nt)]
        cs_const = len(set(col_sums)) == 1
        rowsum_spec[name] = {"row_sums": row_sums, "row_sum_const": rs_const,
                             "row_sum": row_sum, "col_sums_const": cs_const,
                             "col_sum": col_sums[0] if cs_const else None,
                             "entry_values": dict(sorted(Counter(v for row in M for v in row).items()))}

        A = matmul(transpose(M), M)
        assert len(A) == nt and all(len(r) == nt for r in A)
        assert all(A[i][j] == A[j][i] for i in range(nt) for j in range(nt))
        # A = M^T M is positive semidefinite over R: x^T A x = ||M x||^2 >= 0.
        # It is symmetric, hence diagonalisable over R.

        rank_M = bareiss_rank(M)
        rank_A = bareiss_rank(A)
        assert rank_M == rank_A
        rank = rank_M

        diag = [A[i][i] for i in range(nt)]
        off_nonzero = any(A[i][j] != 0 for i in range(nt) for j in range(nt) if i != j)
        scalar_c = diag[0] if (not off_nonzero and len(set(diag)) == 1) else None

        claimed = dict(p["spectrum"])
        zero_claimed = nt - sum(claimed.values())

        if scalar_c is not None:
            c = scalar_c
            # exact scalar check
            assert all(A[i][j] == (c if i == j else 0) for i in range(nt) for j in range(nt))
            spectrum = {c: nt}
            spectrum_ok = (spectrum == claimed) and (rank == nt)
            # A - c I = 0, so nullity(A - c I) = n; A itself is invertible.
            nullities = {c: nt, 0: nt - rank} if c != 0 else {0: nt}
            traces = [c ** k * nt for k in range(1, nt + 1)]
            expected_traces = [sum(m * lam ** k for lam, m in spectrum.items())
                              for k in range(1, nt + 1)]
            traces_ok = traces == expected_traces
            expected_cp = [1]
            for _ in range(nt):
                expected_cp = poly_mul_linear(expected_cp, c)
            cp_ok = True  # A == c I exactly proves charpoly (x-c)^nt
            cp_from_traces = expected_cp
            method = "A == %d I_%d exactly" % (c, nt)
            scalar_info[name] = {"scalar_c": c}
        else:
            # --- exact nullities of A - lambda I for each claimed eigenvalue ---
            nullities = {}
            for lam in sorted(claimed):
                B = [[A[i][j] - (lam if i == j else 0) for j in range(nt)]
                     for i in range(nt)]
                nullities[lam] = nt - bareiss_rank(B)
            nullities[0] = nt - rank_A
            spectrum = {lam: d for lam, d in nullities.items() if d > 0}
            spectrum_nonzero = {lam: d for lam, d in nullities.items()
                                if d > 0 and lam != 0}
            nullity_sum = sum(nullities.values())
            # geometric multiplicities sum to n -> no other eigenvalues exist,
            # and algebraic multiplicity equals geometric multiplicity for each.
            null_ok = (nullity_sum == nt) and all(nullities[lam] == claimed[lam]
                                                  for lam in claimed) \
                and nullities.get(0, 0) == zero_claimed
            spectrum_ok = null_ok and (spectrum_nonzero == claimed) \
                and (rank == sum(claimed.values()))

            # --- direct exact trace powers, k = 1..n ---
            traces = trace_powers(A, nt)
            expected_traces = [sum(m * lam ** k for lam, m in claimed.items())
                               for k in range(1, nt + 1)]
            traces_ok = traces == expected_traces
            # --- characteristic polynomial from traces (Newton) vs claimed product ---
            cp_from_traces = charpoly_from_traces(traces)
            expected_cp = [1]
            for lam, m in sorted(claimed.items()):
                for _ in range(m):
                    expected_cp = poly_mul_linear(expected_cp, lam)
            for _ in range(zero_claimed):
                expected_cp = poly_mul_linear(expected_cp, 0)
            cp_ok = (cp_from_traces == expected_cp)
            spectrum_ok = spectrum_ok and traces_ok and cp_ok
            method = ("nullity(A-lambda I) exact for every claimed lambda; direct integer "
                      "tr(A^k), k=1..%d; Newton charpoly" % nt)

        if scalar_c is not None:
            spectrum_nonzero = spectrum
        results[name] = {
            "domain": nd,
            "target": nt,
            "spectrum_MtM": [[lam, m] for lam, m in
                             sorted(spectrum_nonzero.items(), reverse=True)],
            "rank": rank,
            "kernel_dim_domain": nd - rank,
            "cokernel_dim_target": nt - rank,
            "row_sums_constant": rs_const,
            "row_sum": row_sum,
            "spectrum_verified": bool(spectrum_ok),
            "verification": method,
        }
        checks[name + "_spectrum"] = bool(spectrum_ok)
        checks[name + "_row_sums_constant"] = bool(rs_const)

        extra[name] = {
            "matrix_shape": [nd, nt],
            "rank_M_by_bareiss": rank_M,
            "rank_A_by_bareiss": rank_A,
            "A_symmetric": True,
            "A_is_scalar": scalar_c is not None,
            "scalar_constant": scalar_c,
            "claimed_nonzero_spectrum": {str(k): v for k, v in sorted(claimed.items())},
            "computed_nonzero_spectrum": {str(k): v for k, v in
                                          sorted(spectrum_nonzero.items())},
            "nullities": {str(k): v for k, v in sorted(nullities.items())},
            "nullity_sum": sum(nullities.values()),
            "nullity_proof_ok": bool(spectrum_ok if scalar_c is not None else null_ok),
            "traces_k1_to_n_match": bool(traces_ok),
            "charpoly_matches_claimed": bool(cp_ok),
            "charpoly_degree": nt,
            "charpoly_coeffs_head": cp_from_traces[:6],
            "charpoly_coeffs_tail": cp_from_traces[-4:],
            "tr_A": traces[0],
            "tr_A_to_n_last": traces[-1],
            "row_sum": row_sum,
            "col_sum": rowsum_spec[name]["col_sum"],
            "col_sums_constant": cs_const,
            "entry_values": rowsum_spec[name]["entry_values"],
            "rowsums_expected_matches_claim": (row_sum == p["rowsum"]),
            "rank_expected_matches_claim": (rank == p["rank"]),
            "prompt_dim_matches": True,
            "prompt_spectrum_matches": (spectrum == p["spectrum"]),
        }

    return matrices, results, checks, extra


# ---------------------------------------------------------------------------
# 3. W(E6)-equivariance of every matrix (on the 6 generators)
# ---------------------------------------------------------------------------

MAP_DOMAIN_KIND = {
    "L->P": "lines", "L->DS": "lines", "S->L": "sixers", "S->P": "sixers",
    "P->DS": "planes", "I135->P": "intpairs", "F135->P": "flags",
    "F135->L": "flags", "SF432->P": "sflags", "SF432->L": "sflags",
    "SF432->S": "sflags",
}
MAP_TARGET_KIND = {
    "L->P": "planes", "L->DS": "ds", "S->L": "lines", "S->P": "planes",
    "P->DS": "ds", "I135->P": "planes", "F135->P": "planes",
    "F135->L": "lines", "SF432->P": "planes", "SF432->L": "lines",
    "SF432->S": "sixers",
}
ACTION_KEY = {
    "lines": "lines_act", "sixers": "six_act", "planes": "plane_act",
    "ds": "ds_act", "intpairs": "int_act", "flags": "flag_act",
    "sflags": "sflag_act",
}
SCHEME_ACTION = {
    "lines27": "lines_act", "sixers72": "six_act", "tri45": "plane_act",
    "ds36": "ds_act", "int135": "int_act", "flags135": "flag_act",
    "sixerline432": "sflag_act",
}


def action_maps(g, o):
    """Induced permutations on all natural objects from a permutation of the 27 lines."""
    g = list(g)
    idx = o["index"]
    six, planes, ds = o["six"], o["planes"], o["ds"]
    intpairs, flags, sflags = o["intpairs"], o["flags"], o["sflags"]
    six_act = [idx["six_index"][frozenset(g[l] for l in S)] for S in six]
    plane_act = [idx["plane_index"][frozenset(g[l] for l in P)] for P in planes]
    ds_act = [idx["ds_index"][frozenset(g[l] for l in D)] for D in ds]
    int_act = [idx["int_index"][tuple(sorted((g[a], g[b])))] for a, b in intpairs]
    flag_act = [idx["flag_index"][(g[l], plane_act[k])] for l, k in flags]
    sflag_act = [idx["sflag_index"][(six_act[s], g[l])] for s, l in sflags]
    acts = {"lines_act": g, "six_act": six_act, "plane_act": plane_act,
            "ds_act": ds_act, "int_act": int_act, "flag_act": flag_act,
            "sflag_act": sflag_act}
    for k, a in acts.items():
        assert sorted(a) == list(range(len(a))), ("action not bijective", k)
    return acts


def verify_equivariance(o, matrices):
    gens = e6.generators()
    assert len(gens) >= 1
    eq = {name: [] for name in MAP_ORDER}
    for g in gens:
        acts = action_maps(g, o)
        for name in MAP_ORDER:
            M = matrices[name]
            da = acts[ACTION_KEY[MAP_DOMAIN_KIND[name]]]
            ta = acts[ACTION_KEY[MAP_TARGET_KIND[name]]]
            nt = len(M[0])
            ok = all(M[da[i]][ta[j]] == M[i][j]
                     for i in range(len(M)) for j in range(nt))
            eq[name].append(bool(ok))
    out = {name: {"generators_tested": len(gens), "all_true": all(v),
                  "per_generator": v} for name, v in eq.items()}
    return out


# ---------------------------------------------------------------------------
# 3b. structural cross-checks, negative controls, algorithm self-test
# ---------------------------------------------------------------------------

def matrix_A(M):
    return matmul(transpose(M), M)


def matrix_equal(X, Y):
    return len(X) == len(Y) and all(len(x) == len(y) for x, y in zip(X, Y)) and X == Y


def structural_cross_checks(o, matrices):
    """Extra relations that the incidence matrices must satisfy by construction."""
    M = matrices
    flags, sflags = o["flags"], o["sflags"]
    six = o["six"]
    res = {}

    # Rows of F135->P are L->P rows of the flag's line (each line occurs in 5 flags).
    res["F135->P_rows_are_L->P_rows_of_flag_line"] = all(
        M["F135->P"][i] == M["L->P"][l] for i, (l, k) in enumerate(flags))
    # Rows of SF432->P are L->P rows of the incidence's line (each line 16 sixers).
    res["SF432->P_rows_are_L->P_rows_of_incidence_line"] = all(
        M["SF432->P"][i] == M["L->P"][l] for i, (s, l) in enumerate(sflags))
    res["F135->L_rows_are_unit_vectors_at_line"] = all(
        M["F135->L"][i] == [1 if x == l else 0 for x in range(27)]
        for i, (l, k) in enumerate(flags))
    res["SF432->L_rows_are_unit_vectors_at_line"] = all(
        M["SF432->L"][i] == [1 if x == l else 0 for x in range(27)]
        for i, (s, l) in enumerate(sflags))
    res["SF432->S_rows_are_unit_vectors_at_sixer"] = all(
        M["SF432->S"][i] == [1 if x == s else 0 for x in range(72)]
        for i, (s, l) in enumerate(sflags))

    A = {name: matrix_A(M[name]) for name in MAP_ORDER}

    def scaled(X, c):
        return [[c * v for v in row] for row in X]

    res["A_F135->P_equals_5_A_L->P"] = matrix_equal(A["F135->P"], scaled(A["L->P"], 5))
    res["A_SF432->P_equals_16_A_L->P"] = matrix_equal(A["SF432->P"], scaled(A["L->P"], 16))
    res["A_F135->L_equals_5_I_27"] = matrix_equal(
        A["F135->L"], [[5 if i == j else 0 for j in range(27)] for i in range(27)])
    res["A_SF432->L_equals_16_I_27"] = matrix_equal(
        A["SF432->L"], [[16 if i == j else 0 for j in range(27)] for i in range(27)])
    res["A_SF432->S_equals_6_I_72"] = matrix_equal(
        A["SF432->S"], [[6 if i == j else 0 for j in range(72)] for i in range(72)])
    res["A_I135->P_equals_3_I_45"] = matrix_equal(
        A["I135->P"], [[3 if i == j else 0 for j in range(45)] for i in range(45)])

    # S->P is 0/1: sixer lines are pairwise skew, a tritangent plane is 3 pairwise
    # meeting lines, hence |S cap P| <= 1.
    res["S->P_entries_are_0_or_1"] = all(v in (0, 1) for row in M["S->P"] for v in row)

    # A_S->L closed form: diagonal 16; for distinct lines count = 5 if skew, 0 if meeting.
    A_sl = A["S->L"]
    ok = True
    for i in range(27):
        for j in range(27):
            want = 16 if i == j else (5 if o["meet"][i][j] == 0 else 0)
            if A_sl[i][j] != want:
                ok = False
    res["A_S->L_equals_16I_plus_5_skew_adjacency"] = ok

    # A_L->P: diagonal 3; distinct planes share either 0 or 1 line.
    A_lp = A["L->P"]
    ok = all(A_lp[i][i] == 3 for i in range(45)) and all(
        A_lp[i][j] in (0, 1) for i in range(45) for j in range(45) if i != j) \
        and all(A_lp[i][j] == A_lp[j][i] for i in range(45) for j in range(45))
    res["A_L->P_diag_3_offdiag_0_or_1"] = ok

    res["all_true"] = all(bool(v) for v in res.values())
    return res


def negative_controls(o, matrices):
    """Confirm the checks reject a deliberately wrong claim / mutated matrix."""
    M = matrices["L->P"]
    nt = len(M[0])
    A = matrix_A(M)
    wrong = {16: 1, 6: 20}  # wrong: largest eigenvalue 15 changed to 16
    nulls = {}
    for lam in wrong:
        B = [[A[i][j] - (lam if i == j else 0) for j in range(nt)] for i in range(nt)]
        nulls[lam] = nt - bareiss_rank(B)
    nulls[0] = nt - bareiss_rank(A)
    traces = trace_powers(A, nt)
    exp_wrong = [sum(m * lam ** k for lam, m in wrong.items())
                 for k in range(1, nt + 1)]
    rejected_wrong = not (sum(nulls.values()) == nt and traces == exp_wrong)
    accepted_correct = True  # already established by the main run; recompute cheaply:
    correct = {15: 1, 6: 20}
    cnull = {lam: nt - bareiss_rank([[A[i][j] - (lam if i == j else 0)
                                      for j in range(nt)] for i in range(nt)])
             for lam in correct}
    cnull[0] = nt - bareiss_rank(A)
    ctr = traces
    cexp = [sum(m * lam ** k for lam, m in correct.items())
            for k in range(1, nt + 1)]
    accepted_correct = (sum(cnull.values()) == nt and ctr == cexp)

    # mutate one matrix entry: row sums cease to be constant
    M2 = [row[:] for row in M]
    M2[0][0] = 1 - M2[0][0]
    rs2 = [sum(row) for row in M2]
    rowsum_break_detected = len(set(rs2)) > 1
    return {
        "wrong_claim_L->P_16_1_6_20": {
            "nullities": {str(k): v for k, v in sorted(nulls.items())},
            "nullity_sum": sum(nulls.values()),
            "traces_match_wrong": traces == exp_wrong,
            "rejected": bool(rejected_wrong),
        },
        "correct_claim_L->P_accepted": bool(accepted_correct),
        "mutated_entry_row_sum_not_constant_detected": bool(rowsum_break_detected),
        "all_controls_ok": bool(rejected_wrong and accepted_correct and rowsum_break_detected),
    }


# ---------------------------------------------------------------------------
# 4. character verification: class census, character table, permutation
#    characters from scratch, image/kernel interpretations
# ---------------------------------------------------------------------------

def cycle_type(perm):
    n = len(perm)
    seen = [False] * n
    cyc = []
    for i in range(n):
        if not seen[i]:
            j = i
            ln = 0
            while not seen[j]:
                seen[j] = True
                j = perm[j]
                ln += 1
            cyc.append(ln)
    return tuple(sorted(cyc, reverse=True))


def submultisets_at_dim(mult, dim):
    rows = sorted(mult)
    out = []

    def rec(k, d, cur):
        if d > dim:
            return
        if k == len(rows):
            if d == dim:
                out.append({r: m for r, m in cur.items() if m})
            return
        r = rows[k]
        for m in range(mult[r] + 1):
            if m:
                cur[r] = m
            else:
                cur.pop(r, None)
            rec(k + 1, d + m * DEG[r], cur)
        cur.pop(r, None)

    rec(0, 0, {})
    return out


DEG = None  # filled once the character table is loaded

CENSUS_SCHEMES = ["lines27", "ds36", "tri45", "sixers72", "int135",
                  "flags135", "sixerline432"]
MAP_SCHEMES = {
    "L->P": ("lines27", "tri45"), "L->DS": ("lines27", "ds36"),
    "S->L": ("sixers72", "lines27"), "S->P": ("sixers72", "tri45"),
    "P->DS": ("tri45", "ds36"), "I135->P": ("int135", "tri45"),
    "F135->P": ("flags135", "tri45"), "F135->L": ("flags135", "lines27"),
    "SF432->P": ("sixerline432", "tri45"),
    "SF432->L": ("sixerline432", "lines27"),
    "SF432->S": ("sixerline432", "sixers72"),
}


def verify_characters(o, results, matrices):
    global DEG
    W = 51840
    chk = {}
    detail = {}

    fs = json.load(open(EXP / "output" / "field_spectrum.json", encoding="utf-8"))
    per = fs["per_class"]
    ctab = json.load(open(EXP / "output" / "w_e6_character_table.json", encoding="utf-8"))
    census = json.load(open(EXP / "output" / "we6_set_census.json", encoding="utf-8"))
    labels = ctab["labels"]
    cv = ctab["character_values"]
    DEG = ctab["degrees"]
    assert labels == [e["short_label"] for e in per]
    assert len(labels) == 25 and len(cv) == 25 and len(DEG) == 25
    chk["labels_match_field_spectrum"] = True

    # --- class data from field_spectrum, keyed by (order, trace, cycle_type) ---
    expected = {}
    for e in per:
        key = (e["order"], e["trace"], tuple(e["cycle_type_27"]))
        assert key not in expected
        expected[key] = e
    assert len(expected) == 25
    assert sum(e["size"] for e in per) == W

    # --- enumerate the whole group and rebuild the class partition ---
    group = e6.enumerate_group(e6.generators())
    assert len(group) == W
    oracle = e6.TraceOracle()
    buckets = Counter()
    reps = {}
    for perm in group:
        ct = cycle_type(perm)
        order = 1
        for c in ct:
            order = math.lcm(order, c)
        t = oracle.trace(perm)
        key = (order, t, ct)
        buckets[key] += 1
        if key not in reps:
            reps[key] = perm
    chk["group_order_51840"] = True
    chk["class_keys_match_field_spectrum"] = (set(buckets) == set(expected))
    chk["class_sizes_match_group_enumeration"] = all(
        buckets[k] == expected[k]["size"] for k in expected)
    assert chk["class_keys_match_field_spectrum"] and chk["class_sizes_match_group_enumeration"]
    chk["class_sizes_sum_51840"] = (sum(buckets.values()) == W)
    detail["class_sizes"] = {expected[k]["short_label"]: buckets[k] for k in expected}

    # --- character table sanity: degrees, trivial row, orthonormality ---
    chk["degrees_square_sum_51840"] = (sum(d * d for d in DEG) == W)
    chk["identity_character_equals_degree"] = all(cv[i][0] == DEG[i] for i in range(25))
    # NOTE: row 0 is the 1-dim sign character (values +-1); the trivial character is
    # row 1, matching the JSON's convention "row1 trivial, row11 chi20".
    trivial_rows = [i for i in range(25) if all(x == 1 for x in cv[i])]
    chk["trivial_character_row_is_1"] = (trivial_rows == [1])
    sizes = [buckets[k] for k in expected]
    orth = True
    for i in range(25):
        for j in range(25):
            s = sum(sizes[k] * cv[i][k] * cv[j][k] for k in range(25))
            if s != (W if i == j else 0):
                orth = False
    chk["character_table_row_orthonormal_with_class_sizes"] = orth
    assert all([chk["degrees_square_sum_51840"], chk["identity_character_equals_degree"],
                chk["trivial_character_row_is_1"], orth])

    # --- fixed point counts for all class reps, recomputed from our objects ---
    label_key = {e["short_label"]: (e["order"], e["trace"], tuple(e["cycle_type_27"]))
                 for e in per}
    rep_by_label = {lab: reps[label_key[lab]] for lab in labels}
    fixed = {s: {} for s in CENSUS_SCHEMES}
    for li, lab in enumerate(labels):
        acts = action_maps(rep_by_label[lab], o)
        for s in CENSUS_SCHEMES:
            a = acts[SCHEME_ACTION[s]]
            fixed[s][lab] = sum(1 for i, x in enumerate(a) if x == i)
    # compare fixed counts with the cycle-type data stored in the census
    fixed_from_census = {s: {lab: census["cycle_types"][s][lab].count(1) for lab in labels}
                         for s in CENSUS_SCHEMES}
    chk["fixed_counts_match_census_cycle_types"] = all(
        fixed[s] == fixed_from_census[s] for s in CENSUS_SCHEMES)
    chk["identity_fixed_counts"] = {
        s: fixed[s]["C1"] for s in CENSUS_SCHEMES}
    assert chk["fixed_counts_match_census_cycle_types"]

    # --- decompose permutation characters from scratch ---
    decomp = {}
    recon_ok = True
    dim_ok = True
    integral_ok = True
    decomp_match = True
    for s in CENSUS_SCHEMES:
        mult = {}
        for i in range(25):
            num = sum(sizes[k] * fixed[s][labels[k]] * cv[i][k] for k in range(25))
            if num % W != 0:
                integral_ok = False
                continue
            m = num // W
            if m < 0:
                integral_ok = False
            if m:
                mult[i] = m
        for k, lab in enumerate(labels):
            if sum(m * cv[i][k] for i, m in mult.items()) != fixed[s][lab]:
                recon_ok = False
        if sum(DEG[i] * m for i, m in mult.items()) != census["sizes"][s]:
            dim_ok = False
        cm = {x["row"]: x["multiplicity"]
              for x in census["character_decompositions"][s]}
        if mult != cm:
            decomp_match = False
        decomp[s] = mult
    chk["decompositions_integral_and_nonnegative"] = integral_ok
    chk["decompositions_reconstruct_fixed_points"] = recon_ok
    chk["decomposition_dimensions_match_set_sizes"] = dim_ok
    chk["decompositions_match_we6_set_census"] = decomp_match
    assert all([integral_ok, recon_ok, dim_ok, decomp_match])
    detail["character_decompositions_recomputed"] = {
        s: [[i, DEG[i], m] for i, m in sorted(decomp[s].items())]
        for s in CENSUS_SCHEMES}

    # --- image / kernel / cokernel character interpretations ---
    interp = {}
    interp_match = True
    interp_dims_ok = True
    interp_details = {}
    rank21_forcing = {}
    json_interp = json.load(open(EXP / "output" / "incidence_operators.json",
                                 encoding="utf-8"))["character_interprets"]
    for name in MAP_ORDER:
        src_scheme, tgt_scheme = MAP_SCHEMES[name]
        src = decomp[src_scheme]
        tgt = decomp[tgt_scheme]
        nd, nt = PROMPT[name]["dim"]
        rank = results[name]["rank"]

        subsets = None
        if rank == nt:
            image = dict(tgt)
        else:
            # proper image: target tri45/ds36, rank 21; enumerate W-submodules of that dim
            assert name in ("L->P", "L->DS", "S->P", "P->DS", "F135->P", "SF432->P")
            subsets = submultisets_at_dim(tgt, rank)
            forcing = {
                "target_scheme": tgt_scheme,
                "target_decomposition": [[i, DEG[i], m] for i, m in sorted(tgt.items())],
                "all_submodules_of_dim_rank": [
                    [[i, DEG[i], m] for i, m in sorted(sub.items())] for sub in subsets],
                "unique_submodule_is_trivial_plus_row11": (
                    len(subsets) == 1 and subsets[0] == {1: 1, 11: 1}),
            }
            rank21_forcing[name] = forcing
            assert forcing["unique_submodule_is_trivial_plus_row11"], (name, subsets)
            image = dict(subsets[0])

        ks = {r: src.get(r, 0) - image.get(r, 0) for r in sorted(set(src) | set(image))}
        kt = {r: tgt.get(r, 0) - image.get(r, 0) for r in sorted(set(tgt) | set(image))}
        assert all(v >= 0 for v in ks.values()) and all(v >= 0 for v in kt.values())
        ks = {r: v for r, v in ks.items() if v}
        kt = {r: v for r, v in kt.items() if v}
        img_dim = sum(DEG[r] * m for r, m in image.items())
        ks_dim = sum(DEG[r] * m for r, m in ks.items())
        kt_dim = sum(DEG[r] * m for r, m in kt.items())
        dims_ok = (img_dim == rank and ks_dim == nd - rank and kt_dim == nt - rank)
        if not dims_ok:
            interp_dims_ok = False

        def vec(mult):
            return [[r, DEG[r], m] for r, m in sorted(mult.items()) if m]

        ours = {"image": vec(image), "kernel_source": vec(ks),
                "kernel_target": vec(kt), "dims_ok": dims_ok}
        interp[name] = ours
        if ours != json_interp[name]:
            interp_match = False
            interp_details[name] = {"ours": ours, "json": json_interp[name]}
        # trivial summand present because row sums are constant (M 1 = r 1):
        rowsum_ok = results[name]["row_sums_constant"] and results[name]["row_sum"] > 0
        if name in rank21_forcing:
            rank21_forcing[name]["constant_domain_vector_in_image_from_row_sums"] = bool(rowsum_ok)
            rank21_forcing[name]["image_rows"] = ours["image"]

    chk["image_kernel_dims_all_ok"] = interp_dims_ok
    chk["character_interprets_match_json"] = interp_match
    detail["character_interprets_recomputed"] = interp
    detail["rank21_image_forcing"] = rank21_forcing

    # --- add the third check per map, mirroring the JSON's checks dict ---
    for name in MAP_ORDER:
        chk[name + "_image_kernel_dims"] = bool(interp[name]["dims_ok"])

    return chk, detail, interp


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def main():
    hashes = {}
    for rel in [
        "incidence_operators.py",
        "output/incidence_operators.json",
        "output/incidence_operators.log",
        "output/we6_set_census.json",
        "output/w_e6_character_table.json",
        "output/field_spectrum.json",
        "sixer_fixed_counts.py",
        "tritangent_fixed_counts.py",
    ]:
        hashes[rel] = sha256(EXP / rel)
    hashes["e6.py"] = sha256(E6DIR / "e6.py")
    log("hashes computed")

    json_data = json.load(open(EXP / "output" / "incidence_operators.json", encoding="utf-8"))

    alg_selftest = alg_self_test()
    log("algorithm self-test:", alg_selftest)

    o = build_objects()
    log("objects built; checks:", sum(1 for v in o["rec"]["checks"].values() if v), "/",
        len(o["rec"]["checks"]))

    matrices, results, checks, extra = verify_matrices(o, json_data)
    for name in MAP_ORDER:
        e = extra[name]
        log("%-9s rank %s spec %s rowsum %s nullities %s null_ok=%s tr_ok=%s cp_ok=%s" % (
            name, e["rank_M_by_bareiss"], e["computed_nonzero_spectrum"], e["row_sum"],
            e["nullities"], e["nullity_proof_ok"], e["traces_k1_to_n_match"],
            e["charpoly_matches_claimed"]))
    log("matrix verification done")

    structural = structural_cross_checks(o, matrices)
    log("structural cross-checks all true:", structural["all_true"])
    neg = negative_controls(o, matrices)
    log("negative controls all ok:", neg["all_controls_ok"])

    eq = verify_equivariance(o, matrices)
    log("equivariance:", {k: v["all_true"] for k, v in eq.items()})

    chk_chars, detail_chars, interp = verify_characters(o, results, matrices)
    log("character verification done; checks:", {
        k: v for k, v in chk_chars.items() if isinstance(v, bool)})

    # merge all boolean checks (same keys as JSON where applicable)
    all_checks = {}
    all_checks.update(checks)
    for k, v in chk_chars.items():
        if isinstance(v, bool):
            all_checks[k] = v

    # ------------------------------------------------------------------
    # compare against the JSON output and the task-statement table
    # ------------------------------------------------------------------
    discrepancies = []

    # JSON checks
    json_checks = json_data["checks"]
    expected_json_check_keys = set()
    for name in MAP_ORDER:
        expected_json_check_keys |= {name + "_spectrum", name + "_row_sums_constant",
                                     name + "_image_kernel_dims"}
    our_json_checks = {k: all_checks.get(k) for k in expected_json_check_keys}
    checks_match = (set(json_checks) == expected_json_check_keys and
                    all(our_json_checks[k] == json_checks[k] for k in json_checks))
    if not checks_match:
        for k in sorted(set(expected_json_check_keys) | set(json_checks)):
            if our_json_checks.get(k) != json_checks.get(k):
                discrepancies.append({"where": "checks/" + k,
                                      "ours": our_json_checks.get(k),
                                      "json": json_checks.get(k)})
    if not all(v is True for v in json_checks.values()):
        discrepancies.append({"where": "checks", "note": "some JSON checks are not True"})

    # JSON results and prompt table
    result_field_matches = {}
    prompt_matches = {}
    verification_string_ok = {}
    for name in MAP_ORDER:
        jr = json_data["results"][name]
        orr = results[name]
        fields = ["domain", "target", "rank", "kernel_dim_domain",
                  "cokernel_dim_target", "row_sums_constant", "row_sum",
                  "spectrum_verified"]
        ok_all = True
        for f in fields:
            if jr.get(f) != orr.get(f):
                ok_all = False
                discrepancies.append({"where": "results/%s/%s" % (name, f),
                                      "ours": orr.get(f), "json": jr.get(f)})
        jspec = {int(e): int(m) for e, m in jr["spectrum_MtM"]}
        if jspec != {lam: m for lam, m in orr["spectrum_MtM"]}:
            ok_all = False
            discrepancies.append({"where": "results/%s/spectrum_MtM" % name,
                                  "ours": orr["spectrum_MtM"],
                                  "json": jr["spectrum_MtM"]})
        result_field_matches[name] = ok_all

        # prompt table (dims / rank / spectrum / rowsum)
        p = PROMPT[name]
        prompt_matches[name] = {
            "dim": (orr["domain"], orr["target"]) == p["dim"],
            "rank": orr["rank"] == p["rank"],
            "spectrum": jspec == p["spectrum"] and
                        {lam: m for lam, m in orr["spectrum_MtM"]} == p["spectrum"],
            "rowsum": orr["row_sum"] == p["rowsum"],
        }
        if not all(prompt_matches[name].values()):
            discrepancies.append({"where": "prompt_table/" + name,
                                  "ours": prompt_matches[name]})
        # JSON verification description string
        e = extra[name]
        if e["A_is_scalar"]:
            exp_ver = "M^T M = %d I_%d" % (e["scalar_constant"], orr["target"])
        else:
            exp_ver = "tr((M^T M)^k) k=1..%d match spectrum" % orr["target"]
        verification_string_ok[name] = (jr["verification"] == exp_ver)
        if not verification_string_ok[name]:
            discrepancies.append({"where": "results/%s/verification" % name,
                                  "expected": exp_ver, "json": jr["verification"]})

    # JSON character_interprets
    interp_match = (interp == json_data["character_interprets"])
    if not interp_match:
        for name in MAP_ORDER:
            if interp[name] != json_data["character_interprets"].get(name):
                discrepancies.append({"where": "character_interprets/" + name,
                                      "ours": interp[name],
                                      "json": json_data["character_interprets"].get(name)})

    # equivariance summary
    equivariance_all = all(v["all_true"] for v in eq.values())

    # ------------------------------------------------------------------
    # assemble output
    # ------------------------------------------------------------------
    out = {
        "title": "Independent verification of K3086 incidence_operators.py / incidence_operators.json",
        "verifier": "incidence-verifier (independent teammate)",
        "repo_root": str(ROOT),
        "experiment_dir": str(EXP),
        "read_only_repo": True,
        "input_sha256": hashes,
        "verdict": "PASS (no discrepancies)" if not discrepancies else "DISCREPANCIES FOUND",
        "summary": {
            "n_maps": len(MAP_ORDER),
            "n_discrepancies": len(discrepancies),
            "all_object_checks_true": all(o["rec"]["checks"].values()),
            "all_matrix_spectrum_checks_true": all(
                extra[n]["nullity_proof_ok"] and extra[n]["traces_k1_to_n_match"]
                and extra[n]["charpoly_matches_claimed"] for n in MAP_ORDER),
            "all_row_sum_checks_true": all(checks[n + "_row_sums_constant"] for n in MAP_ORDER),
            "equivariance_all_true": equivariance_all,
            "json_checks_match": checks_match,
            "json_results_fields_match": all(result_field_matches.values()),
            "json_verification_strings_ok": all(verification_string_ok.values()),
            "json_character_interprets_match": interp_match,
            "prompt_table_all_match": all(all(v.values()) for v in prompt_matches.values()),
            "all_json_checks_true": all(v is True for v in json_checks.values()),
            "algorithm_selftest_all_true": alg_selftest["all_true"],
            "structural_cross_checks_all_true": structural["all_true"],
            "negative_controls_all_ok": neg["all_controls_ok"],
        },
        "object_checks": o["rec"]["checks"],
        "object_details": o["rec"]["details"],
        "algorithm_selftest": alg_selftest,
        "structural_cross_checks": structural,
        "negative_controls": neg,
        "map_results": results,
        "map_extra": extra,
        "equivariance": eq,
        "character_checks": {k: v for k, v in chk_chars.items() if isinstance(v, bool)},
        "character_details": detail_chars_reduced(detail_chars),
        "json_checks_match": checks_match,
        "json_results_field_matches": result_field_matches,
        "json_verification_strings_ok": verification_string_ok,
        "prompt_table_matches": prompt_matches,
        "json_character_interprets_match": interp_match,
        "discrepancies": discrepancies,
    }

    outpath = OUTDIR / "incidence_verify_results.json"
    with open(outpath, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    log("wrote", outpath)
    log("verdict:", out["verdict"], "discrepancies:", len(discrepancies))
    if discrepancies:
        for d in discrepancies:
            print("DISCREPANCY:", d)
    return out


def detail_chars_reduced(detail):
    """Keep output JSON manageable but complete enough for the report."""
    return {
        "class_sizes": detail["class_sizes"],
        "character_decompositions_recomputed": detail["character_decompositions_recomputed"],
        "character_interprets_recomputed": detail["character_interprets_recomputed"],
        "rank21_image_forcing": detail["rank21_image_forcing"],
    }


if __name__ == "__main__":
    out = main()
