#!/usr/bin/env python3
"""Independent audit of the round31 restricted a=42 witnesses (task-150).

Reads ONLY:
  * scratch/a42-restricted-round31/raw_k6_witness_probe.json (worker raw x,y)
  * tracked wplane.py / quotient.py geometry (via worker common.py for common.verify)
  * tracked round28 certificate.json and spread-pack file (S0 identity)
Writes ONLY files under scratch/audit-a42-round31/.

All field arithmetic, determinant/nonsingularity checks, model checks, graph
point generation and incidence checks below are implemented from scratch here.
No worker validation result is used as input to the reconstruction.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True

import hashlib
import importlib.util
import itertools
import json
import random
from collections import Counter, deque
from pathlib import Path

AUDIT_DIR = Path(__file__).resolve().parent
ROOT = AUDIT_DIR.parents[1]                 # .../scratch/audit-a42-round31 -> repo root
WORKER_DIR = ROOT / "scratch" / "a42-restricted-round31"
RAW_PATH = WORKER_DIR / "raw_k6_witness_probe.json"
ROUND28 = ROOT / "research/experiments/w37-extendable-moments-round28-20261227"
PACK_PATH = ROOT / "research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json"

P = 7
THETA = 3
ZERO = (0, 0)
ONE = (1, 0)
W = (0, 1)

# ---------------------------------------------------------------------------
# Exact F49 = F7[w]/(w^2 - 3).  (3 is a non-square mod 7.)
# ---------------------------------------------------------------------------
def fadd(x, y):
    return ((x[0] + y[0]) % P, (x[1] + y[1]) % P)

def fneg(x):
    return ((-x[0]) % P, (-x[1]) % P)

def fsub(x, y):
    return fadd(x, fneg(y))

def fmul(x, y):
    a, b = x
    c, d = y
    return ((a * c + THETA * b * d) % P, (a * d + b * c) % P)

def fscale(k, x):
    k %= P
    return ((k * x[0]) % P, (k * x[1]) % P)

def fpw(x, e):
    r = ONE
    for _ in range(e):
        r = fmul(r, x)
    return r

def fconj(x):
    return (x[0], (-x[1]) % P)

def ftrace(z):
    return fadd(z, fpw(z, 7))

F = [(a, b) for a in range(P) for b in range(P)]
FN = [x for x in F if x != ZERO]
assert len(F) == 49 and len(FN) == 48
assert THETA not in {(a * a) % P for a in range(1, P)}
assert fmul(W, W) == (3, 0)
assert all(fpw(x, 7) == fconj(x) for x in F)
assert all(fpw(x, 48) == ONE for x in FN)
MU8 = sorted(x for x in FN if fpw(x, 8) == ONE)
assert len(MU8) == 8
assert {fpw(x, 6) for x in FN} == set(MU8)
assert fneg(ONE) in MU8 and all(fneg(u) in MU8 for u in MU8)
assert all(ftrace(mulx)[1] == 0 for mulx in FN)

def scalar(s):
    return (s % P, 0)

def phi(a, s, x):
    """phi_{a,s}(x) = a*x + s*x^7 (s in F7 scalar)."""
    return fadd(fmul(a, x), fscale(s, fpw(x, 7)))

def phi_matrix_det(a, s):
    """F7 determinant of x -> phi_{a,s}(x) in basis (1,w)."""
    im1 = phi(a, s, ONE)
    imw = phi(a, s, W)
    return (im1[0] * imw[1] - im1[1] * imw[0]) % P, im1, imw

def phi_kernel_nonzero(a, s):
    return [x for x in FN if phi(a, s, x) == ZERO]

# Non-singularity cell classification for every (a,s): 343 maps.
CELL_CLASS = {}
for s in range(P):
    for a in F:
        det, _, _ = phi_matrix_det(a, s)
        ker = phi_kernel_nonzero(a, s)
        assert (det == 0) == bool(ker), (s, a, det, len(ker))
        if s != 0:
            # singular iff a in s*mu8 (using -mu8 = mu8)
            assert (det == 0) == (a in {fmul(scalar(s), u) for u in MU8})
        CELL_CLASS[(a, s)] = (det, ker)

ALL_MAPS_TOTAL = sum(1 for _ in CELL_CLASS)
ALL_MAPS_NONSING = sum(1 for det, _ in CELL_CLASS.values() if det != 0)
ALL_MAPS_SING = sum(1 for det, _ in CELL_CLASS.values() if det == 0)
assert (ALL_MAPS_TOTAL, ALL_MAPS_NONSING, ALL_MAPS_SING) == (343, 294, 49)

VALID = {}
FORBIDDEN = {}
for s in range(1, P):
    forb = {fmul(scalar(s), u) for u in MU8}
    FORBIDDEN[s] = forb
    VALID[s] = [a for a in F if a not in forb]
    assert len(forb) == 8 and len(VALID[s]) == 41
    for a in VALID[s]:
        det, ker = CELL_CLASS[(a, s)]
        assert det != 0 and ker == []
    for a in forb:
        det, ker = CELL_CLASS[(a, s)]
        assert det == 0 and len(ker) == 6

VALID_NONSING_CLASS_COUNTS = {
    str(s): sum(1 for a in F if CELL_CLASS[(a, s)][0] != 0) for s in range(P)
}
assert VALID_NONSING_CLASS_COUNTS == {"0": 48, "1": 41, "2": 41, "3": 41, "4": 41, "5": 41, "6": 41}

# ---------------------------------------------------------------------------
# Trace -> wplane coordinate map T.
# beta((x,y),(x',y')) = Tr(x y' - x' y)
#   = 2(x0 y0' - x0' y0) + 6(x1 y1' - x1' y1).
# wplane dot(u,v)=u0 v2-u2 v0+u1 v3-u3 v1.
# With u=T(x,y)=(2 x0, 6 x1, y0, y1), dot(T(x,y),T(x',y')) = beta.
# ---------------------------------------------------------------------------
def Tvec(x, y):
    return ((2 * x[0]) % P, (6 * x[1]) % P, y[0] % P, y[1] % P)

def dotw(u, v):
    return (u[0] * v[2] - u[2] * v[0] + u[1] * v[3] - u[3] * v[1]) % P

def canon4(v):
    v = [int(c) % P for c in v]
    for c in v:
        if c:
            inv = pow(c, -1, P)
            return tuple((a * inv) % P for a in v)
    raise ValueError("zero vector")

def beta_trace(x, y, xp, yp):
    z = fsub(fmul(x, yp), fmul(xp, y))
    t = ftrace(z)
    assert t[1] == 0
    return t[0]

# Basis isometry check plus deterministic random checks.
STD_T = [Tvec(ONE, ZERO), Tvec(W, ZERO), Tvec(ZERO, ONE), Tvec(ZERO, W)]
TRACE_BASIS = [(ONE, ZERO), (W, ZERO), (ZERO, ONE), (ZERO, W)]
for i in range(4):
    for j in range(4):
        xi, yi = TRACE_BASIS[i]
        xj, yj = TRACE_BASIS[j]
        assert dotw(STD_T[i], STD_T[j]) == beta_trace(xi, yi, xj, yj)
_rng = random.Random(20261227)
for _ in range(200):
    x, y, xp, yp = (_rng.choice(F) for _ in range(4))
    assert dotw(Tvec(x, y), Tvec(xp, yp)) == beta_trace(x, y, xp, yp)

T_IS_SYMPLECTIC_ISOMETRY = True

def sha_text(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()

def lines_sha(S):
    """SHA256 of ASCII comma-separated ascending line indices, no spaces."""
    return sha_text(",".join(str(int(x)) for x in sorted(S)))

def mask_int(S):
    m = 0
    for i in sorted(S):
        m |= 1 << int(i)
    return m

def mask_hex(S):
    """bit i = tracked line index i; 400-bit integer, 100 lowercase hex digits."""
    return format(mask_int(S), "0100x")

def fmt_pair(x):
    return f"{x[0]}+{x[1]}w"

def pairs_sorted_str(S):
    return ",".join(fmt_pair(x) for x in sorted(S))

def pairs_sha(S):
    return sha_text(pairs_sorted_str(S))

def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

# ---------------------------------------------------------------------------
# Raw witness parsing
# ---------------------------------------------------------------------------
def parse_witness(raw, engine):
    d = raw[engine]
    X = []
    for s, a in d["x"]:
        assert isinstance(s, int) and 1 <= s <= 6
        assert isinstance(a, list) and len(a) == 2
        aa = (int(a[0]) % P, int(a[1]) % P)
        X.append((s, aa))
    Y = []
    for t in d["y"]:
        assert isinstance(t, list) and len(t) == 2
        Y.append((int(t[0]) % P, int(t[1]) % P))
    meta = {k: v for k, v in d.items() if k not in ("x", "y")}
    return X, Y, meta

# ---------------------------------------------------------------------------
# Independent model audit
# ---------------------------------------------------------------------------
def model_audit(X, Y):
    out = {}
    Xset, Yset = set(X), set(Y)
    out["n_x"] = len(X)
    out["distinct_x_pairs"] = len(Xset) == len(X)
    out["n_y"] = len(Y)
    out["distinct_y_pairs"] = len(Yset) == len(Y)
    assert out["n_x"] == 42 and out["distinct_x_pairs"]
    assert out["n_y"] == 42 and out["distinct_y_pairs"]
    assert all(t != ZERO for t in Yset)
    out["y_is_42_element_nonzero_set"] = True

    # Classes, m_s, factor-7 dimensional consistency.
    cc = Counter(s for s, _ in X)
    out["class_counts"] = {str(s): cc.get(s, 0) for s in range(1, P)}
    assert set(cc) == set(range(1, P))
    assert all(cc[s] % 7 == 0 for s in cc)
    m_s = {s: cc[s] // 7 for s in cc}
    out["m_s"] = {str(s): m_s[s] for s in sorted(m_s)}
    out["histogram_B"] = sorted(cc)
    out["sum_m_s"] = sum(m_s.values())
    out["a_from_class_sums"] = 7 * sum(m_s.values())
    out["total_x"] = sum(cc.values())
    out["total_y"] = len(Yset)
    assert sum(m_s.values()) == 6 and 7 * sum(m_s.values()) == 42
    assert out["total_x"] == 42 == out["total_y"]
    assert cc == {s: 7 for s in range(1, 7)}
    out["class_sums_7m_s_each"] = True
    out["total42_both_sides"] = True

    # Domains, nonsingularity, isotropy of each selected graph.
    selected = {str(s): [[a[0], a[1]] for a in sorted(a for ss, a in X if ss == s)]
                for s in range(1, P)}
    out["selected_a_by_class"] = selected
    out["all_cells_in_VALID"] = True
    out["all_selected_maps_nonsingular_det_and_kernel"] = True
    out["all_selected_graphs_isotropic"] = True
    dets = {}
    for s, a in sorted(X):
        assert a in VALID[s], (s, a)
        det, im1, imw = phi_matrix_det(a, s)
        ker = phi_kernel_nonzero(a, s)
        assert det != 0 and ker == []
        # graph of phi is an isotropic 2-space <=> beta((1,phi(1)),(w,phi(w)))=0
        beta = beta_trace(ONE, im1, W, imw)
        assert beta == 0
        dets[f"s={s},a={fmt_pair(a)}"] = det
    out["selected_determinants_mod7"] = dets
    out["forbidden_cells_singular_checked"] = "6 classes x 8 = 48 forbidden cells, each det=0 and kernel size 6"

    # Full 384 equations (E): sum_s x[s,t-su] = y[t], all t in F49*, u in mu8.
    rows = mismatches = lhs_ones = rhs_ones = rhs_zeros = 0
    for t in FN:
        rhs = 1 if t in Yset else 0
        for u in MU8:
            lhs = sum(1 for s in range(1, P) if (s, fsub(t, fmul(scalar(s), u))) in Xset)
            rows += 1
            lhs_ones += int(lhs == 1)
            rhs_ones += rhs
            rhs_zeros += 1 - rhs
            if lhs != rhs:
                mismatches += 1
    assert rows == 384 and mismatches == 0 and lhs_ones == 336 and rhs_ones == 336 and rhs_zeros == 48
    out["equations_E"] = {
        "rows_t_in_F49star_u_in_mu8": rows,
        "rhs_one_rows": rhs_ones,
        "rhs_zero_rows": rhs_zeros,
        "lhs_one_rows": lhs_ones,
        "mismatches": mismatches,
    }
    # t=0 rows: every candidate a=-s u lies in s*mu8, hence x=0 and y0=0.
    t0_hits = 0
    for u in MU8:
        for s in range(1, P):
            a0 = fneg(fmul(scalar(s), u))
            assert a0 in FORBIDDEN[s]
            t0_hits += int((s, a0) in Xset)
    assert t0_hits == 0
    out["t0_rows"] = {"rows": 48, "x_hits": t0_hits, "y_at_zero": 0}

    # Multiset identity for every one of the eight u in mu8.
    per_u = []
    multiset_by_u = {}
    for u in MU8:
        vals = [fadd(a, fmul(scalar(s), u)) for s, a in X]
        cnt = Counter(vals)
        assert ZERO not in cnt
        assert len(vals) == 42 and len(cnt) == 42
        assert all(n == 1 for n in cnt.values())
        assert set(cnt) == Yset
        key = fmt_pair(u)
        multiset_by_u[key] = [[t[0], t[1]] for t in sorted(cnt)]
        per_u.append({
            "u": [u[0], u[1]],
            "u_expr": key,
            "total_values": len(vals),
            "distinct_values": len(cnt),
            "all_multiplicities_one": all(n == 1 for n in cnt.values()),
            "equals_T_exactly_as_set": True,
            "zero_hits": 0,
            "sorted_multiset_sha256": pairs_sha(cnt),
        })
    assert len(per_u) == 8
    out["per_u_multiset_checks"] = per_u
    out["multiset_by_u"] = multiset_by_u
    out["all_8_u_multisets_equal_T"] = True

    out["ok"] = True
    out["T_sorted_pairs"] = [[t[0], t[1]] for t in sorted(Yset)]
    out["T_expr_sorted"] = [fmt_pair(t) for t in sorted(Yset)]
    out["T_sha256"] = pairs_sha(Yset)
    return out

def main():
    t_start = __import__("time").time()
    raw_bytes = RAW_PATH.read_bytes()
    raw = json.loads(raw_bytes.decode("utf-8"))
    results = {
        "audit_schema": "independent-a42-restricted-trade-audit-v1",
        "auditor": "audit-a42-31",
        "task": "task-150",
        "scope": "Independent reconstruction and validation of both raw feasible witnesses (CP-SAT and HiGHS) reported by worker a42-restricted31; no tracked files modified.",
        "raw_witness": {
            "path": RAW_PATH.relative_to(ROOT).as_posix(),
            "bytes": len(raw_bytes),
            "sha256": hashlib.sha256(raw_bytes).hexdigest(),
            "engines_present": sorted(raw.keys()),
        },
        "hash_conventions": {
            "mask_hex": "bit i (0..399) = tracked isotropic line index i; integer sum(1<<i), zero-padded to 100 lowercase hex digits (same convention as worker witness_hex.json)",
            "lines_sha256": "SHA256 of ASCII comma-separated ascending tracked line indices, no spaces, no newline",
            "pairs_sha256": "SHA256 of ASCII comma-separated sorted field elements written a+bi (b=0 written 0) in lexicographic order, no spaces",
            "point_support_sha256": "SHA256 of ASCII comma-separated ascending point indices, no spaces",
        },
    }

    # ---------------- field / nonsingularity summary ----------------
    results["field"] = {
        "P": P,
        "model": "F49 = F7[w]/(w^2-3)",
        "theta": THETA,
        "theta_is_nonsquare_mod7": True,
        "frobenius_x_to_7_equals_conjugation": True,
        "multiplicative_group_order": 48,
        "mu8_sorted": [[u[0], u[1]] for u in MU8],
        "mu8_expr": [fmt_pair(u) for u in MU8],
        "sixth_powers_image_equals_mu8": True,
        "neg_one_in_mu8": True,
        "mu8_neg_closed": True,
        "all_343_maps_phi_as": {"total": ALL_MAPS_TOTAL, "nonsingular": ALL_MAPS_NONSING, "singular": ALL_MAPS_SING},
        "nonsingular_count_by_s_scalar": VALID_NONSING_CLASS_COUNTS,
        "per_s_1_to_6_allowed_cells": {str(s): len(VALID[s]) for s in range(1, P)},
        "per_s_1_to_6_forbidden_cells": {str(s): len(FORBIDDEN[s]) for s in range(1, P)},
        "nonsingularity_criterion": "for s in F7*: det(phi_{a,s})=0 iff a in s*mu8; allowed cells a not in s*mu8, 41 per class. Also verified directly by det and explicit kernel enumeration for all 343 maps.",
        "trace_to_wplane_T": "T(x0+x1 w, y0+y1 w) = (2 x0, 6 x1, y0, y1)",
        "T_is_symplectic_isometry_beta_trace_to_wplane_dot": T_IS_SYMPLECTIC_ISOMETRY,
        "T_checks": "all 16 standard-basis pairs + 200 deterministic random vector pairs over F49^4",
    }

    # ---------------- tracked geometry & independent brute mapping ----------------
    sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
    import wplane
    geo_w = wplane.build(7)
    pts_w = geo_w["pts"]
    lines_w = [tuple(sorted(L)) for L in geo_w["iso_lines"]]
    assert len(pts_w) == 400 and len(lines_w) == 400 and len(set(lines_w)) == 400
    assert all(len(L) == 8 for L in lines_w)
    pidx_w = {p: i for i, p in enumerate(pts_w)}
    lindex_w = {tuple(sorted(L)): i for i, L in enumerate(lines_w)}
    assert len(lindex_w) == 400
    geom_sha = hashlib.sha256("\n".join(",".join(map(str, L)) for L in lines_w).encode()).hexdigest()
    r28 = json.loads((ROUND28 / "certificate.json").read_text())
    assert geom_sha == r28["geometry_sha256_lines"]

    def graph_brute_points(mode, param):
        """Generate projective graph points directly, then match tracked line."""
        pts = set()
        for x in FN:
            if mode == "phi":
                s, a = param
                y = phi(a, s, x)
            elif mode == "linear":
                t = param
                y = fmul(t, x)
            else:
                raise ValueError(mode)
            pts.add(canon4(Tvec(x, y)))
        assert len(pts) == 8, (mode, param, len(pts))
        idxs = tuple(sorted(pidx_w[p] for p in pts))
        assert idxs in lindex_w, (mode, param, idxs)
        return lindex_w[idxs], pts

    # S0 = 49 finite linear graphs y=t x (t in F49) + L_inf (x=0, y in F49*).
    t_to_line = {}
    for t in F:
        li, _ = graph_brute_points("linear", t)
        t_to_line[t] = li
    assert len(set(t_to_line.values())) == 49
    # L_inf is the graph x=0: brute projective points (0,0,y0,y1).
    linf_pts = {canon4(Tvec(ZERO, y)) for y in FN}
    assert len(linf_pts) == 8
    Linf = lindex_w[tuple(sorted(pidx_w[p] for p in linf_pts))]
    S0 = sorted(set(t_to_line.values()) | {Linf})
    assert len(S0) == 50
    for i, j in itertools.combinations(S0, 2):
        assert not (set(lines_w[i]) & set(lines_w[j]))
    assert len({p for i in S0 for p in lines_w[i]}) == 400
    L0 = t_to_line[ZERO]
    assert L0 == r28["S0"]["L0"] and Linf == r28["S0"]["Linf"]
    assert S0 == r28["S0"]["indices"]
    pack = json.loads(PACK_PATH.read_text())
    spreads_w = [set(s) for s in pack["spreads"]]
    assert len(spreads_w) == 1176 and len({len(s) for s in spreads_w}) == 1 and all(len(s) == 50 for s in spreads_w)
    pack_index = r28["S0"]["pack_index"]
    assert spreads_w[pack_index] == set(S0)
    # no other spread contains S0 (same size => equality)
    assert [i for i, s in enumerate(spreads_w) if s == set(S0)] == [pack_index]

    results["tracked_geometry"] = {
        "wplane_module": "research/experiments/w37-3ovoid-plane-20261205/wplane.py",
        "point_order": "canonical projective points sorted lexicographically",
        "line_order": "400 isotropic lines as sorted 8-tuples of point indices, sorted by that tuple; index = tracked line index",
        "points": len(pts_w),
        "isotropic_lines": len(lines_w),
        "geometry_sha256_lines": geom_sha,
        "geometry_sha256_matches_round28_certificate": True,
        "S0": {
            "size": 50,
            "L0_line_index": L0,
            "Linf_line_index": Linf,
            "is_spread_pairwise_skew_cover400": True,
            "indices_match_round28_certificate": True,
            "pack_index": pack_index,
            "pack_spread_matches": True,
            "tracked_spread_pack_count": len(spreads_w),
        },
    }

    # Load worker's common.py ONLY for its independent verifier common.verify.
    common = load_module("worker_common_for_verify", WORKER_DIR / "common.py")
    pts_c, lines_c, through_c, pop_c = common.get_geom()
    assert lines_c == lines_w
    assert pts_c == pts_w
    geometry_order_consistent = True
    results["tracked_geometry"]["quotient_geometry_matches_wplane_point_and_line_order"] = geometry_order_consistent

    # ---------------- per-engine reconstruction ----------------
    results["witnesses"] = {}
    engine_data = {}
    for engine in ("cpsat", "highs"):
        X, Y, meta = parse_witness(raw, engine)
        ma = model_audit(X, Y)
        Yset = set(Y)
        Xset = set(X)

        # Reconstruct A from all raw x pairs by direct projective graph points.
        A_map = []
        A_ptsets = {}
        for s, a in sorted(X):
            li, pts = graph_brute_points("phi", (s, a))
            A_map.append({"s": s, "a": [a[0], a[1]], "line": li})
            A_ptsets[li] = pts
        A = sorted(m["line"] for m in A_map)
        assert len(set(A)) == 42 and len(A_ptsets) == 42

        # Reconstruct R from raw y/T by direct projective graph points.
        R_map = []
        R_ptsets = {}
        for t in sorted(Y):
            li, pts = graph_brute_points("linear", t)
            assert li == t_to_line[t]
            R_map.append({"t": [t[0], t[1]], "line": li})
            R_ptsets[li] = pts
        R = sorted(m["line"] for m in R_map)
        assert len(set(R)) == 42 and len(R_ptsets) == 42

        # S0 containment checks on reconstructed line indices.
        R_subset_S0 = set(R) <= set(S0)
        A_contains_S0 = sorted(set(A) & set(S0))
        missing_t = sorted(t for t in FN if t not in Yset)
        missing_lines = sorted(t_to_line[t] for t in missing_t)
        assert R_subset_S0 and A_contains_S0 == []
        assert set(R) == {t_to_line[t] for t in Yset}
        assert L0 not in R and Linf not in R
        assert set(R) == set(S0) - {L0, Linf} - set(missing_lines)
        assert all(not (set(lines_w[li]) & set(lines_w[L0])) and
                   not (set(lines_w[li]) & set(lines_w[Linf])) for li in A)

        # Our own explicit incidence audit on tracked geometry.
        incA = [0] * 400
        incR = [0] * 400
        for li in A:
            for p in lines_w[li]:
                incA[p] += 1
        for li in R:
            for p in lines_w[li]:
                incR[p] += 1
        hA = {str(k): v for k, v in sorted(Counter(incA).items())}
        hR = {str(k): v for k, v in sorted(Counter(incR).items())}
        supportA = sorted(p for p in range(400) if incA[p] > 0)
        supportR = sorted(p for p in range(400) if incR[p] > 0)
        assert hA == {"0": 64, "1": 336} == hR
        assert supportA == supportR and len(supportA) == 336
        # pairwise skew within each side and no shared lines across sides.
        pairwise_skew_A = all(not (set(lines_w[i]) & set(lines_w[j]))
                              for i, j in itertools.combinations(A, 2))
        pairwise_skew_R = all(not (set(lines_w[i]) & set(lines_w[j]))
                              for i, j in itertools.combinations(R, 2))
        assert pairwise_skew_A and pairwise_skew_R
        assert not (set(A) & set(R))
        assert incA == incR
        # brute graph point sets equal tracked line supports and union = supportR.
        graph_union_A = {pidx_w[p] for p in set().union(*A_ptsets.values())}
        graph_union_R = {pidx_w[p] for p in set().union(*R_ptsets.values())}
        assert graph_union_A == graph_union_R == set(supportA)
        assert all(A_ptsets[li] == set(pts_w[p] for p in lines_w[li]) for li in A)
        assert all(R_ptsets[li] == set(pts_w[p] for p in lines_w[li]) for li in R)

        # Explicit A-R intersection graph: each support point gives one edge.
        a_at = [-1] * 400
        r_at = [-1] * 400
        for li in A:
            for p in lines_w[li]:
                assert a_at[p] == -1
                a_at[p] = li
        for li in R:
            for p in lines_w[li]:
                assert r_at[p] == -1
                r_at[p] = li
        edges = [(a_at[p], r_at[p]) for p in supportA]
        assert all(a != -1 and r != -1 for a, r in edges)
        assert len(edges) == len(set(edges)) == 336
        degA = Counter(a for a, r in edges)
        degR = Counter(r for a, r in edges)
        assert set(degA) == set(A) and set(degR) == set(R)
        assert set(degA.values()) == {8} and set(degR.values()) == {8}
        # connected components of bipartite intersection graph
        adj = {("A", li): set() for li in A}
        adj.update({("R", li): set() for li in R})
        for a, r in edges:
            adj[("A", a)].add(("R", r))
            adj[("R", r)].add(("A", a))
        seen = set()
        comps = []
        for start in adj:
            if start in seen:
                continue
            q = deque([start])
            seen.add(start)
            ca = cr = 0
            while q:
                node = q.popleft()
                if node[0] == "A":
                    ca += 1
                else:
                    cr += 1
                for nxt in adj[node]:
                    if nxt not in seen:
                        seen.add(nxt)
                        q.append(nxt)
            comps.append([ca, cr])
        comps.sort()
        assert comps == [[42, 42]]

        incident = {
            "a": 42,
            "sizes": [len(A), len(R)],
            "distinct_A_lines": True,
            "distinct_R_lines": True,
            "A_disjoint_R_as_lines": True,
            "A_within_side_pairwise_skew": pairwise_skew_A,
            "R_within_side_pairwise_skew": pairwise_skew_R,
            "incidence_hist_A": hA,
            "incidence_hist_R": hR,
            "equal_point_incidence_vector_all400": True,
            "max_load_A": 1,
            "max_load_R": 1,
            "partial_spread_A": True,
            "partial_spread_R": True,
            "support_size": len(supportA),
            "zero_load_point_count": 400 - len(supportA),
            "support_A_equals_support_R": True,
            "brute_graph_point_union_equals_tracked_line_union": True,
            "brute_graph_points_of_each_line_equal_tracked_line_point_set": True,
            "A_R_bipartite_edges": len(edges),
            "A_R_degrees_each_8": True,
            "bipartite_components": comps,
            "indecomposable": len(comps) == 1,
            "R_subset_S0": R_subset_S0,
            "R_missing_from_S0_for_missing_T": missing_lines,
            "missing_T_values": [fmt_pair(t) for t in missing_t],
            "A_contains_S0_lines": 0,
            "L0_in_R": False,
            "Linf_in_R": False,
            "R_equals_S0_minus_L0_Linf_minus_missing_six_lines": True,
            "A_skew_to_L0_and_Linf": True,
        }

        # common.verify, recomputed by the auditor on the tracked quotient geometry.
        cv = common.verify(A, R, lines_c)
        assert cv["ok"] is True and cv["a"] == 42
        assert cv["sizes"] == [42, 42] and cv["distinct_each"] and cv["disjoint"]
        assert cv["equal_incidence"] is True and cv["incidence_hist"] == {"0": 64, "1": 336}
        assert cv["partial_spread"] is True and cv["n2"] == 0
        assert cv["bipartite_edges"] == 336 and cv["component_sizes"] == [[42, 42]] and cv["indecomposable"] is True
        assert cv["A"] == A and cv["R"] == R
        assert cv["gamma_A_degrees_sorted"] == [0] * 42 and cv["gamma_R_degrees_sorted"] == [0] * 42
        (AUDIT_DIR / f"common_verify_{engine}_rerun.json").write_text(json.dumps(cv, indent=1))
        worker_precomputed_match = None
        wp = WORKER_DIR / f"common_verify_{engine}.json"
        if wp.exists():
            worker_precomputed_match = (json.loads(wp.read_text()) == cv)
            assert worker_precomputed_match, f"common.verify rerun differs from worker file for {engine}"

        # Cross-check (secondary) against worker-published line lists, if present.
        worker_geom_match = {}
        gp = WORKER_DIR / f"geom_validation_{engine}.json"
        if gp.exists():
            wg = json.loads(gp.read_text())
            worker_geom_match["geom_validation_A_equal"] = (wg.get("A_line_indices") == A)
            worker_geom_match["geom_validation_R_equal"] = (wg.get("R_line_indices") == R)
            assert wg.get("A_line_indices") == A and wg.get("R_line_indices") == R
        wl = WORKER_DIR / "witness_lines.json"
        if wl.exists():
            wd = json.loads(wl.read_text())
            worker_geom_match["witness_lines_primary_A_equal_cpsat"] = (wd.get("A") == A) if engine == "cpsat" else None
            worker_geom_match["witness_lines_R_equal"] = (wd.get("R") == R)
            worker_geom_match["witness_lines_highs_A_equal"] = (wd.get("highs_A") == A) if engine == "highs" else None
            worker_geom_match["witness_lines_highs_R_equal_shared"] = (wd.get("highs_R") == R)
            if engine == "cpsat":
                assert wd.get("A") == A and wd.get("R") == R
            else:
                assert wd.get("highs_A") == A and wd.get("highs_R") == R

        Tset = set(Y)
        entry = {
            "engine": engine,
            "raw_solver_metadata": meta,
            "raw_metadata_note": "metadata copied from worker raw JSON; witness validity below is established independently of solver status",
            "model_audit": ma,
            "mapping": {
                "phi_formula": "phi_{a,s}(x)=a*x+s*x^7; graph line span{(x,phi(x))} mapped by T",
                "A_map_pair_to_line": A_map,
                "R_map_t_to_line": R_map,
                "A_distinct_lines": len(set(A)),
                "R_distinct_lines": len(set(R)),
                "all_maps_matched_brute_tracked_line_sets": True,
            },
            "A_sorted": A,
            "R_sorted": R,
            "A_bit_count": len(A),
            "R_bit_count": len(R),
            "A_hex": mask_hex(A),
            "R_hex": mask_hex(R),
            "A_lines_sha256": lines_sha(A),
            "R_lines_sha256": lines_sha(R),
            "T_sha256": ma["T_sha256"],
            "incidence": incident,
            "common_verify": {
                "ok": cv["ok"],
                "rerun_file": f"common_verify_{engine}_rerun.json",
                "matches_worker_precomputed_file": worker_precomputed_match,
            },
            "worker_precomputed_cross_check": worker_geom_match,
        }
        results["witnesses"][engine] = entry
        engine_data[engine] = {"X": Xset, "Y": Yset, "A": set(A), "R": set(R), "cv": cv}

    # ---------------- compare the two engines ----------------
    c, h = engine_data["cpsat"], engine_data["highs"]
    assert c["Y"] == h["Y"] and c["R"] == h["R"]
    assert c["A"] != h["A"]
    assert c["cv"]["R"] == h["cv"]["R"]
    supportA_c = set(results["shared_geometry_support"] if "shared_geometry_support" in results else
                     [p for p in range(400) if any(p in lines_w[li] for li in c["A"])])
    supportA_h = {p for p in range(400) if any(p in lines_w[li] for li in h["A"])}
    assert supportA_c == supportA_h == {p for li in c["R"] for p in lines_w[li]}
    support = sorted(supportA_c)
    results["shared_geometry_support"] = {
        "support_point_indices_ascending": support,
        "support_point_count": len(support),
        "support_points_sha256": sha_text(",".join(map(str, support))),
        "zero_load_point_indices_ascending": sorted(set(range(400)) - set(support)),
        "zero_load_point_count": 400 - len(support),
        "support_is_identical_for_cpsat_A_highs_A_and_shared_R": True,
    }
    results["comparison"] = {
        "same_T": True,
        "T_size": len(c["Y"]),
        "T_pairs_sorted": results["witnesses"]["cpsat"]["model_audit"]["T_sorted_pairs"],
        "T_expr_sorted": results["witnesses"]["cpsat"]["model_audit"]["T_expr_sorted"],
        "T_sha256": pairs_sha(c["Y"]),
        "same_R_line_set": True,
        "R_size": len(c["R"]),
        "R_sorted": sorted(c["R"]),
        "R_lines_sha256": lines_sha(c["R"]),
        "R_hex": mask_hex(c["R"]),
        "A_line_sets_equal": False,
        "A_overlap_size_cpsat_highs": len(c["A"] & h["A"]),
        "A_symmetric_difference_size": len(c["A"] ^ h["A"]),
        "A_union_size": len(c["A"] | h["A"]),
        "raw_x_pair_overlap_size": len(c["X"] & h["X"]),
        "A_contains_S0_lines_both": 0,
        "A_supports_equal_both": True,
        "both_common_verify_ok": True,
    }
    results["verdict"] = {
        "status": "VALID",
        "summary": "Both raw witnesses independently reconstruct to W(3,7) a=42 restricted S0-contained trades. CP-SAT and HiGHS yield different A sets of 42 lines and the same R set of 42 lines. Each side is a 42-line partial spread with support 336 points covered once; supports coincide; equal incidence hist {0:64,1:336}; line sets disjoint; common.verify ok=True for both; all 8-direction multisets equal T with multiplicity one.",
        "valid": True,
    }
    results["audit_wall_seconds"] = round(__import__("time").time() - t_start, 3)

    out_path = AUDIT_DIR / "results.json"
    out_path.write_text(json.dumps(results, indent=1, sort_keys=False))
    print("RAW sha256:", results["raw_witness"]["sha256"])
    print("geometry sha256 lines:", geom_sha, "matches round28:", True)
    print("S0:", results["tracked_geometry"]["S0"])
    for engine in ("cpsat", "highs"):
        w = results["witnesses"][engine]
        print(f"--- {engine} ---")
        print("raw meta:", w["raw_solver_metadata"])
        print("model class counts:", w["model_audit"]["class_counts"], "m_s:", w["model_audit"]["m_s"], "sum m_s:", w["model_audit"]["sum_m_s"])
        print("equations:", w["model_audit"]["equations_E"], "t0:", w["model_audit"]["t0_rows"])
        print("per-u multiset checks:")
        for pu in w["model_audit"]["per_u_multiset_checks"]:
            print("  u=%s distinct=%d mult1=%s equalsT=%s sha=%s" % (pu["u_expr"], pu["distinct_values"], pu["all_multiplicities_one"], pu["equals_T_exactly_as_set"], pu["sorted_multiset_sha256"][:16]))
        print("A sorted:", w["A_sorted"])
        print("R sorted:", w["R_sorted"])
        print("A_hex:", w["A_hex"])
        print("R_hex:", w["R_hex"])
        print("A lines sha256:", w["A_lines_sha256"])
        print("R lines sha256:", w["R_lines_sha256"])
        inc = w["incidence"]
        print("incidence hist A/R:", inc["incidence_hist_A"], inc["incidence_hist_R"], "support:", inc["support_size"], "edges:", inc["A_R_bipartite_edges"], "components:", inc["bipartite_components"])
        print("common.verify recomputed: ok=%s a=%s hist=%s partial=%s edges=%s components=%s match_worker=%s" % (
            w["common_verify"]["ok"], w["common_verify"]["ok"], inc["incidence_hist_A"], inc["partial_spread_A"], inc["A_R_bipartite_edges"], inc["bipartite_components"], w["common_verify"]["matches_worker_precomputed_file"]))
    print("comparison:", {k: v for k, v in results["comparison"].items() if k not in ("T_pairs_sorted", "T_expr_sorted", "R_sorted")})
    print("support sha256:", results["shared_geometry_support"]["support_points_sha256"], "count", results["shared_geometry_support"]["support_point_count"])
    print("AUDIT VERDICT:", results["verdict"]["status"], "-", results["verdict"]["summary"])
    print("wrote", out_path, "wall", results["audit_wall_seconds"], "s")

if __name__ == "__main__":
    main()
