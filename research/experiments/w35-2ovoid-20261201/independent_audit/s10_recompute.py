"""Independent recomputation for the K1472 / K1473 consistency audit.

Everything here is built from scratch inside this file (no import of the parent's
scripts): the boards, the exhaustive constant-intersection enumeration, the exact
rational ranks, the W(3,5) geometry and the check of the stored 52-point 2-ovoid.

Outputs: recompute_result.json (machine readable) + a human summary on stdout.
"""

from __future__ import annotations

import itertools
import json
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
OUT = HERE / "recompute_result.json"

RESULT: dict = {}


# --------------------------------------------------------------------------
# exact rank over Q (fraction Gaussian elimination on integer rows)
# --------------------------------------------------------------------------
def rank_q(rows, ncols):
    A = [[Fraction(x) for x in row] for row in rows]
    nrows = len(A)
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, nrows):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = Fraction(1, 1) / A[r][c]
        A[r] = [x * inv for x in A[r]]
        for i in range(nrows):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [a - f * b for a, b in zip(A[i], A[r])]
        r += 1
        if r == nrows:
            break
    return r


def rank_mod(p, rows, ncols):
    A = [[x % p for x in row] for row in rows]
    nrows = len(A)
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, nrows):
            if A[i][c]:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][c], -1, p)
        A[r] = [(x * inv) % p for x in A[r]]
        for i in range(nrows):
            if i != r and A[i][c]:
                f = A[i][c]
                A[i] = [(a - f * b) % p for a, b in zip(A[i], A[r])]
        r += 1
        if r == nrows:
            break
    return r


def rank_gf2(rows, ncols):
    bits = []
    for row in rows:
        x = 0
        for j, v in enumerate(row):
            if v & 1:
                x |= 1 << j
        bits.append(x)
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, len(bits)):
            if (bits[i] >> c) & 1:
                piv = i
                break
        if piv is None:
            continue
        bits[r], bits[piv] = bits[piv], bits[r]
        for i in range(len(bits)):
            if i != r and (bits[i] >> c) & 1:
                bits[i] ^= bits[r]
        r += 1
    return r


def incidence(v, blocks):
    rows = []
    for B in blocks:
        row = [0] * v
        for p in B:
            row[p] = 1
        rows.append(row)
    return rows


# --------------------------------------------------------------------------
# exhaustive constant-intersection enumeration (bitmask)
# --------------------------------------------------------------------------
def cis_exhaustive(v, blocks):
    masks = []
    for B in blocks:
        m = 0
        for p in B:
            m |= 1 << p
        masks.append(m)
    pop = [bin(i).count("1") for i in range(1 << min(v, 16))]
    counts = {}
    for S in range(1 << v):
        t0 = pop[S & masks[0]]
        ok = True
        for m in masks[1:]:
            if pop[S & m] != t0:
                ok = False
                break
        if ok:
            counts[t0] = counts.get(t0, 0) + 1
    return {str(t): c for t, c in sorted(counts.items())}


def pair_lambdas(v, blocks):
    """min/max number of blocks through a point pair (2-design test).

    All C(v,2) pairs are pre-set to 0, so a non-2-design is detected by min = 0.
    """
    lam = {(a, b): 0 for a, b in itertools.combinations(range(v), 2)}
    for B in blocks:
        for a, b in itertools.combinations(sorted(B), 2):
            lam[(a, b)] += 1
    vals = list(lam.values())
    return {"pairs": len(vals), "min": min(vals), "max": max(vals), "constant": min(vals) == max(vals),
            "lambda": vals[0] if vals and min(vals) == max(vals) else None,
            "pairs_total": v * (v - 1) // 2}


def board_summary(name, v, blocks, do_exhaustive=True, do_rank=True):
    out = {"v": v, "b": len(blocks), "k": sorted({len(B) for B in blocks})}
    ks = out["k"]
    out["k"] = ks[0] if len(ks) == 1 else ks
    r_per_point = [0] * v
    for B in blocks:
        for p in B:
            r_per_point[p] += 1
    out["r_min"] = min(r_per_point)
    out["r_max"] = max(r_per_point)
    out["r"] = r_per_point[0] if min(r_per_point) == max(r_per_point) else None
    out["pairs"] = pair_lambdas(v, blocks)
    if do_rank:
        A = incidence(v, blocks)
        out["rank_q"] = rank_q(A, v)
        out["corank"] = v - out["rank_q"]
        out["rank_mod_1000003"] = rank_mod(1000003, A, v)
        out["rank_gf2"] = rank_gf2(A, v)
    if do_exhaustive:
        out["cis_counts"] = cis_exhaustive(v, blocks)
        out["cis"] = [int(t) for t in out["cis_counts"]]
        # double count: every admissible t must give an integral |S| = t*b/r
        out["size_check"] = {
            str(t): {"t_times_b": t * out["b"], "r": out["r"],
                     "integral": (out["r"] or 0) != 0 and (t * out["b"]) % out["r"] == 0,
                     "size": (t * out["b"] // out["r"]) if out["r"] and (t * out["b"]) % out["r"] == 0 else None}
            for t in out["cis"]
        }
    return out


# --------------------------------------------------------------------------
# board constructions (from scratch)
# --------------------------------------------------------------------------
def gf_canon(vec, q):
    for x in vec:
        if x % q:
            inv = pow(x % q, -1, q)
            return tuple((y * inv) % q for y in vec)
    raise ValueError("zero vector")


def board_pg2(q):
    vecs = [v for v in itertools.product(range(q), repeat=3) if any(v)]
    pts = sorted({gf_canon(v, q) for v in vecs})
    idx = {p: i for i, p in enumerate(pts)}
    lines = set()
    for a, b in itertools.combinations(range(len(pts)), 2):
        L = set()
        for s in range(q):
            for t in range(q):
                if (s, t) == (0, 0):
                    continue
                v = tuple((s * pts[a][k] + t * pts[b][k]) % q for k in range(3))
                L.add(idx[gf_canon(v, q)])
        lines.add(frozenset(L))
    return pts, [sorted(L) for L in sorted(lines, key=lambda S: sorted(S))]


def board_ag2(q):
    pts = [(a, b) for a in range(q) for b in range(q)]
    idx = {p: i for i, p in enumerate(pts)}
    lines = set()
    for a, b in itertools.combinations(range(len(pts)), 2):
        p, r = pts[a], pts[b]
        d = ((r[0] - p[0]) % q, (r[1] - p[1]) % q)
        L = frozenset(idx[((p[0] + t * d[0]) % q, (p[1] + t * d[1]) % q)] for t in range(q))
        lines.add(L)
    return pts, [sorted(L) for L in sorted(lines, key=lambda S: sorted(S))]


def board_rook33():
    blocks = [tuple(3 * r + c for c in range(3)) for r in range(3)]
    blocks += [tuple(3 * r + c for r in range(3)) for c in range(3)]
    return list(range(9)), blocks


def int_rank(rows):
    A = [[Fraction(x) for x in row] for row in rows]
    r = 0
    for c in range(len(A[0])):
        piv = None
        for i in range(r, len(A)):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = Fraction(1, 1) / A[r][c]
        A[r] = [x * inv for x in A[r]]
        for i in range(r + 1, len(A)):
            if A[i][c] != 0:
                f = A[i][c]
                A[i] = [a - f * b for a, b in zip(A[i], A[r])]
        r += 1
    return r


def board_cube():
    pts = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
    idx = {p: i for i, p in enumerate(pts)}
    blocks = []
    for quad in itertools.combinations(pts, 4):
        p0 = quad[0]
        diffs = [tuple(q[k] - p0[k] for k in range(3)) for q in quad[1:]]
        if int_rank(diffs) <= 2:
            blocks.append(tuple(idx[q] for q in quad))
    return list(range(8)), blocks


def board_ag32_planes():
    pts = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
    idx = {p: i for i, p in enumerate(pts)}
    blocks = set()
    directions = [d for d in itertools.product(range(2), repeat=3) if any(d)]
    for direction1, direction2 in itertools.combinations(directions, 2):
        span = {(0, 0, 0), direction1, direction2,
                tuple((direction1[k] + direction2[k]) % 2 for k in range(3))}
        if len(span) != 4:
            continue
        for off in pts:
            L = frozenset(idx[tuple((off[k] + s[k]) % 2 for k in range(3))] for s in span)
            blocks.add(L)
    return list(range(8)), [sorted(B) for B in sorted(blocks, key=sorted)]


def board_doily():
    pts = list(itertools.combinations(range(6), 2))
    idx = {p: i for i, p in enumerate(pts)}
    blocks = []

    def rec(rest, acc):
        if not rest:
            blocks.append(tuple(idx[m] for m in acc))
            return
        a = rest[0]
        for k in range(1, len(rest)):
            b = rest[k]
            rec(rest[1:k] + rest[k + 1:], acc + [(a, b)])

    rec(list(range(6)), [])
    return list(range(15)), blocks


def board_sp4(p):
    """W(3,p): points = 1D subspaces of F_p^4, lines = totally isotropic 2-spaces."""
    B = lambda x, y: (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % p
    vecs = [v for v in itertools.product(range(p), repeat=4) if any(v)]
    pts = sorted({gf_canon(v, p) for v in vecs})
    idx = {q: i for i, q in enumerate(pts)}
    lines = set()
    for i, j in itertools.combinations(range(len(pts)), 2):
        if B(pts[i], pts[j]) != 0:
            continue
        span = set()
        for a in range(p):
            for b in range(p):
                if (a, b) == (0, 0):
                    continue
                span.add(idx[gf_canon(tuple((a * x + b * y) % p for x, y in zip(pts[i], pts[j])), p)])
        lines.add(frozenset(span))
    return pts, [sorted(L) for L in sorted(lines, key=lambda S: sorted(S))]


# --------------------------------------------------------------------------
# W(3,5): geometry checks, stored 2-ovoid, no-ovoid search, rank certificate
# --------------------------------------------------------------------------
def w35_analysis():
    p = 5
    pts, lines = board_sp4(p)
    v, b = len(pts), len(lines)
    out = {"q": p, "v": v, "b": b,
           "points_expected": (p + 1) * (p * p + 1),
           "lines_expected": (p + 1) * (p * p + 1),
           "line_sizes": sorted({len(L) for L in lines}),
           "point_degrees": sorted({sum(1 for L in lines if i in L) for i in range(v)})}

    line_masks = []
    for L in lines:
        m = 0
        for i in L:
            m |= 1 << i
        line_masks.append(m)
    line_sets = [set(L) for L in lines]
    lines_of_point = [[] for _ in range(v)]
    for li, L in enumerate(lines):
        for i in L:
            lines_of_point[i].append(li)

    # exactly one line per collinear pair
    pair_lines = {}
    for li, L in enumerate(line_sets):
        for a, c in itertools.combinations(sorted(L), 2):
            pair_lines[(a, c)] = pair_lines.get((a, c), 0) + 1
    out["collinear_pairs"] = len(pair_lines)
    out["max_lines_per_point_pair"] = max(pair_lines.values())
    out["point_pairs_total"] = v * (v - 1) // 2
    # GQ axiom (iii): for P not on L exactly one line through P meets L
    axiom_ok = True
    for L in line_sets:
        for P in range(v):
            if P in L:
                continue
            hit = sum(1 for li in lines_of_point[P] if line_sets[li] & L)
            if hit != 1:
                axiom_ok = False
                break
        if not axiom_ok:
            break
    out["gq_axiom_iii_ok"] = axiom_ok
    out["collinear_points_per_point"] = sorted({len(lines_of_point[i]) * (p + 1 - 1) for i in range(v)})

    # collinearity graph srg(v, q(q+1), q-1, q+1)
    adj = [0] * v
    for L in line_sets:
        for a, c in itertools.combinations(sorted(L), 2):
            adj[a] |= 1 << c
            adj[c] |= 1 << a
    degs = {bin(adj[i]).count("1") for i in range(v)}
    lam_set, mu_set = set(), set()
    for i in range(v):
        for j in range(i + 1, v):
            common = bin(adj[i] & adj[j]).count("1")
            if (adj[i] >> j) & 1:
                lam_set.add(common)
            else:
                mu_set.add(common)
    out["collinearity_graph"] = {"degrees": sorted(degs), "lambda_set": sorted(lam_set), "mu_set": sorted(mu_set),
                                 "is_srg": degs == {p * (p + 1)} and lam_set == {p - 1} and mu_set == {p + 1}}
    # srg eigenvalues of the collinearity graph
    kk, lam, mu = p * (p + 1), p - 1, p + 1
    disc = (lam - mu) ** 2 + 4 * (kk - mu)
    root = int(round(disc ** 0.5))
    r_ev, s_ev = ((lam - mu) + root) // 2, ((lam - mu) - root) // 2
    mult_r = Fraction((v - 1) * (mu - lam) - 2 * kk, r_ev - s_ev) + Fraction(v - 1, 1)
    mult_r = mult_r / 2
    mult_s = Fraction(v - 1, 1) / 2 - Fraction((v - 1) * (mu - lam) - 2 * kk, 2 * (r_ev - s_ev))
    out["srg_spectrum"] = {"eigenvalues": [kk, r_ev, s_ev],
                           "multiplicities": [1, str(mult_r), str(mult_s)],
                           "trace": int(1 * kk + mult_r * r_ev + mult_s * s_ev),
                           "sum_squares_check": int(1 * kk * kk + mult_r * r_ev ** 2 + mult_s * s_ev ** 2),
                           "v_times_k": v * kk}
    corank_structural = int(mult_s)
    out["corank_from_srg"] = corank_structural
    out["rank_from_srg"] = v - corank_structural
    out["closed_form_rank"] = 1 + p * (p + 1) ** 2 // 2
    out["closed_form_corank"] = p * (p * p + 1) // 2
    # A A^T = collinearity + (q+1) I : verify directly
    identity_ok = True
    for i in range(v):
        for j in range(v):
            cnt = sum(1 for li in lines_of_point[i] if j in line_sets[li])
            expect = (p + 1 if i == j else (1 if (adj[i] >> j) & 1 else 0))
            if cnt != expect:
                identity_ok = False
                break
        if not identity_ok:
            break
    out["AAT_equals_collinearity_plus_q1I"] = identity_ok

    # rank mod large prime (lower bound for rank_Q) and mod 2 (entertainment)
    A = incidence(v, lines)
    out["rank_mod_1000003"] = rank_mod(1000003, A, v)
    out["rank_gf2"] = rank_gf2(A, v)

    # ---- stored 2-ovoid ----
    stored = json.load(open(REPO / "research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json",
                            encoding="utf8"))
    S = stored["points"]
    Sm = 0
    for i in S:
        Sm |= 1 << i
    hist = {}
    for m in line_masks:
        c = bin(Sm & m).count("1")
        hist[c] = hist.get(c, 0) + 1
    out["stored_ovoid"] = {
        "file": "research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json",
        "declared_size": stored["size"],
        "actual_len": len(S),
        "distinct": len(set(S)),
        "in_range": all(0 <= i < v for i in S),
        "sorted": S == sorted(S),
        "intersection_histogram": {str(k2): hist[k2] for k2 in sorted(hist)},
        "declared_histogram": {str(k2): c2 for k2, c2 in stored["histogram"].items()},
        "two_ovoid": hist == {2: b},
        "size_formula_2q2plus2": 2 * (p * p + 1),
        "declared_t": stored["t"],
    }
    comp = [i for i in range(v) if i not in set(S)]
    chist = {}
    for m in line_masks:
        c = bin((((1 << v) - 1) ^ Sm) & m).count("1")
        chist[c] = chist.get(c, 0) + 1
    out["stored_ovoid_complement"] = {"size": len(comp), "histogram": {str(k2): chist[k2] for k2 in sorted(chist)},
                                      "four_ovoid": chist == {4: b}}
    # cross-check: S as bitmask meets every line in exactly 2 -> also equal to 2(q^2+1)
    out["stored_ovoid"]["size_ok"] = len(S) == 2 * (p * p + 1) == 52

    # ---- independent search for a 1-ovoid (t=1) ----
    sols, nodes = search_m_ovoid(v, line_sets, lines_of_point, 1)
    out["t1_search"] = {"solutions": len(sols), "nodes": nodes, "found": bool(sols)}
    # ---- verify independent_q5 78-point 3-ovoid against my board ----
    q5 = json.load(open(REPO / "research/experiments/w33-hemisystem-20261201/independent_q5/result.json",
                        encoding="utf8"))
    H = q5["hemisystem"]
    Hm = 0
    for i in H:
        Hm |= 1 << i
    hh = {}
    for m in line_masks:
        c = bin(Hm & m).count("1")
        hh[c] = hh.get(c, 0) + 1
    out["q5_3ovoid"] = {"declared_size": q5["size"], "actual_len": len(H), "distinct": len(set(H)),
                        "in_range": all(0 <= i < v for i in H),
                        "histogram": {str(k2): hh[k2] for k2 in sorted(hh)},
                        "three_ovoid": hh == {3: b},
                        "declared_histogram": {str(k2): c2 for k2, c2 in q5["line_intersection_check"].items()}}
    # ---- complement bijection t=2 <-> t=4, and t=1 <-> t=5 ----
    out["complement_bijection"] = {
        "claim": "complement of an m-ovoid of W(3,q) is a (q+1-m)-ovoid",
        "verified_on_stored_2ovoid": chist == {4: b},
        "so_t5_empty_iff_t1_empty": True,
    }
    return out


def search_m_ovoid(v, line_sets, lines_of_point, m, cap_nodes=2_000_000):
    """Own DFS for an m-ovoid: every line meets S in exactly m points.

    Propagation: a line whose remaining free points cannot reach m is pruned;
    when a line is satisfied every free point on it is excluded.
    """
    nl = len(line_sets)
    sols = []
    nodes = 0

    def rec(chosen, cnt, forbidden):
        nonlocal nodes
        nodes += 1
        if nodes > cap_nodes:
            return
        if len(sols) >= 4:
            return
        # propagate
        changed = True
        while changed:
            changed = False
            for li in range(nl):
                if cnt[li] > m:
                    return
                free = [p for p in line_sets[li] if not (forbidden >> p) & 1 and p not in chosen]
                if cnt[li] + len(free) < m:
                    return
                if cnt[li] == m and free:
                    for p in free:
                        forbidden |= 1 << p
                    changed = True
        # pick an unsatisfied line with the fewest free points
        best, best_free = None, None
        for li in range(nl):
            if cnt[li] == m:
                continue
            free = [p for p in line_sets[li] if not (forbidden >> p) & 1 and p not in chosen]
            if not free:
                return
            if best_free is None or len(free) < len(best_free):
                best, best_free = li, free
        if best is None:
            sols.append(tuple(sorted(chosen)))
            return
        need = m - cnt[best]
        for combo in itertools.combinations(best_free, need):
            ok = True
            for p in combo:
                if (forbidden >> p) & 1 or p in chosen:
                    ok = False
                    break
            if not ok:
                continue
            nchosen = chosen | set(combo)
            ncnt = list(cnt)
            nforb = forbidden
            bad = False
            for p in combo:
                for li in lines_of_point[p]:
                    ncnt[li] += 1
                    if ncnt[li] > m:
                        bad = True
                        break
                if bad:
                    break
            if bad:
                continue
            rec(nchosen, ncnt, nforb)
            if nodes > cap_nodes:
                return

    rec(frozenset(), [0] * nl, 0)
    return sols, nodes


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------
def main():
    print("== small boards: independent construction + exhaustive CIS")
    small = {}
    for name, (pts, blocks) in {
        "PG(2,2)": board_pg2(2),
        "PG(2,3)": board_pg2(3),
        "AG(2,2)": board_ag2(2),
        "AG(2,3)": board_ag2(3),
        "3x3 rook": board_rook33(),
        "2x2x2 cube": board_cube(),
        "AG(3,2) 14 planes": board_ag32_planes(),
        "doily": board_doily(),
    }.items():
        s = board_summary(name, len(pts), blocks)
        small[name] = s
        print(f"  {name:20s} v={s['v']:2d} b={s['b']:3d} k={s['k']} r={s['r']} "
              f"rank={s['rank_q']:2d} corank={s['corank']:2d} CIS={s['cis']} counts={s['cis_counts']} "
              f"lambda_2={s['pairs']}")
    RESULT["small_boards"] = small

    # sanity: the cube board and the AG(3,2) board
    cube_blocks = set(map(tuple, board_cube()[1]))
    ag32_blocks = set(map(tuple, board_ag32_planes()[1]))
    RESULT["cube_vs_ag32"] = {
        "cube_blocks": len(cube_blocks),
        "ag32_blocks": len(ag32_blocks),
        "cube_subset_of_ag32": cube_blocks <= ag32_blocks,
        "extra_blocks": sorted(sorted(b) for b in (ag32_blocks - cube_blocks)),
        "cube_only": sorted(sorted(b) for b in (cube_blocks - ag32_blocks)),
    }
    print("  cube subset of AG(3,2):", cube_blocks <= ag32_blocks,
          "extra:", RESULT["cube_vs_ag32"]["extra_blocks"])

    print("\n== W(3,2)=doily and W(3,3) as GQ: rank/corank cross-check")
    gq = {}
    for p in (2, 3):
        pts, lines = board_sp4(p)
        v = len(pts)
        A = incidence(v, lines)
        rk = rank_q(A, v) if v <= 40 else None
        gq[f"W(3,{p})"] = {
            "v": v, "b": len(lines),
            "line_sizes": sorted({len(L) for L in lines}),
            "degrees": sorted({sum(1 for L in lines if i in L) for i in range(v)}),
            "rank_q": rk, "corank": (v - rk) if rk is not None else None,
            "closed_form_rank": 1 + p * (p + 1) ** 2 // 2,
            "closed_form_corank": p * (p * p + 1) // 2,
            "pairs": pair_lambdas(v, lines),
        }
        print(f"  W(3,{p}): v={v} b={len(lines)} rank={rk} corank={v - rk} "
              f"closed_form=({1 + p * (p + 1) ** 2 // 2}, {p * (p * p + 1) // 2})")
    RESULT["gq_small"] = gq

    print("\n== W(3,5)")
    w = w35_analysis()
    RESULT["w35"] = w
    print("  v,b:", w["v"], w["b"], "line sizes:", w["line_sizes"], "degrees:", w["point_degrees"])
    print("  gq axioms:", w["gq_axiom_iii_ok"], "max lines/pair:", w["max_lines_per_point_pair"])
    print("  collinearity graph:", w["collinearity_graph"])
    print("  srg spectrum:", w["srg_spectrum"])
    print("  rank mod 1e6+3:", w["rank_mod_1000003"], " rank gf2:", w["rank_gf2"])
    print("  rank from srg:", w["rank_from_srg"], "closed form:", w["closed_form_rank"],
          w["closed_form_corank"])
    print("  AAT identity:", w["AAT_equals_collinearity_plus_q1I"])
    print("  stored ovoid:", w["stored_ovoid"])
    print("  complement:", w["stored_ovoid_complement"])
    print("  t=1 search:", w["t1_search"])
    print("  q5 3-ovoid:", w["q5_3ovoid"])

    OUT.write_text(json.dumps(RESULT, indent=1, ensure_ascii=False) + "\n", encoding="utf8")
    print("\nwrote", OUT)


if __name__ == "__main__":
    main()
