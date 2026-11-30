"""Independent recomputation for the K1472 / K1473 consistency audit.

Everything is built from scratch: finite fields, symplectic polar spaces W(3,q),
exact constant-intersection enumeration (line-driven DFS with propagation),
modular ranks and floating-point spectra.  No code from the audited experiments
is imported.

Checks
  (a) doily GQ(2,2) and W(3,3) constant-intersection spectrum and counts
  (b) rank of the point-line incidence matrix for W(3,4) (expect 51) and
      W(3,7) (expect 225), plus the closed forms 1+q(q+1)^2/2 and q(q^2+1)/2
  (c) stored W(3,5) 2-ovoid (output/w35_ovoid.json): line and plane histograms
  (d) induced collinearity graph invariants of that 52-set
  plus the small boards of the K1472 table and the Witt-design board files.

Writes recompute.json next to this script.
"""
from __future__ import annotations

import itertools
import json
import os
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
OUT = os.path.join(HERE, "recompute.json")

RESULTS: dict = {}


# --------------------------------------------------------------------------
# finite fields
# --------------------------------------------------------------------------
class PrimeField:
    def __init__(self, p: int):
        self.p = p
        self.q = p
        self.elements = list(range(p))

    def add(self, a, b):
        return (a + b) % self.p

    def sub(self, a, b):
        return (a - b) % self.p

    def mul(self, a, b):
        return (a * b) % self.p


class GF4:
    """GF(4) = GF(2)[t]/(t^2+t+1); element a+bt encoded as a|(b<<1)."""

    q = 4
    elements = [0, 1, 2, 3]

    @staticmethod
    def add(a, b):
        return a ^ b

    @staticmethod
    def sub(a, b):
        return a ^ b

    @staticmethod
    def mul(a, b):
        res = 0
        while b:
            if b & 1:
                res ^= a
            b >>= 1
            a <<= 1
            if a & 4:
                a ^= 0b111  # t^2 = t + 1
        return res


_INV4 = {1: 1, 2: 3, 3: 2}


def normalise(vec, F):
    for c in vec:
        if c != 0:
            inv = pow(c, F.q - 2, F.q) if isinstance(F, PrimeField) else _INV4[c]
            return tuple(F.mul(inv, x) for x in vec)
    return None


def projective_points(F, n):
    pts = []
    for vec in itertools.product(F.elements, repeat=n):
        nv = normalise(vec, F)
        if nv is not None:
            pts.append(nv)
    return sorted(set(pts))


def span_points(gens, F):
    s = set()
    k = len(gens)
    for coeffs in itertools.product(F.elements, repeat=k):
        if all(c == 0 for c in coeffs):
            continue
        vec = [0] * len(gens[0])
        for c, g in zip(coeffs, gens):
            for i in range(len(vec)):
                vec[i] = F.add(vec[i], F.mul(c, g[i]))
        nv = normalise(vec, F)
        if nv is not None:
            s.add(nv)
    return s


def symplectic_bilinear(F):
    def B(x, y):
        return F.add(F.sub(F.mul(x[0], y[1]), F.mul(x[1], y[0])),
                     F.sub(F.mul(x[2], y[3]), F.mul(x[3], y[2])))
    return B


def symplectic(F):
    """W(3,q): points = 1-spaces of F_q^4, lines = totally isotropic 2-spaces."""
    pts = projective_points(F, 4)
    index = {p: i for i, p in enumerate(pts)}
    B = symplectic_bilinear(F)
    lines = set()
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            if B(pts[i], pts[j]) != 0:
                continue
            sp = span_points([pts[i], pts[j]], F)
            lines.add(frozenset(index[p] for p in sp))
    lines = sorted(lines, key=lambda s: sorted(s))
    return pts, [sorted(L) for L in lines], B


# --------------------------------------------------------------------------
# ranks and pair statistics
# --------------------------------------------------------------------------
def rank_mod_p(mat, p):
    M = np.array(mat, dtype=np.int64) % p
    rows, cols = M.shape
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        nz = np.nonzero(M[r:, c])[0]
        if nz.size == 0:
            continue
        piv = r + int(nz[0])
        if piv != r:
            M[[r, piv]] = M[[piv, r]]
        inv = pow(int(M[r, c]), p - 2, p)
        M[r] = (M[r] * inv) % p
        factors = M[:, c].copy()
        factors[r] = 0
        mask = factors != 0
        if mask.any():
            M[mask] = (M[mask] - factors[mask, None] * M[r][None, :]) % p
        r += 1
    return r


def incidence_matrix(npoints, blocks):
    M = np.zeros((len(blocks), npoints), dtype=np.int64)
    for i, blk in enumerate(blocks):
        for p in blk:
            M[i, p] = 1
    return M


def pair_lambda_distribution(npoints, blocks):
    cnt = {}
    for blk in blocks:
        for a, b in itertools.combinations(sorted(blk), 2):
            cnt[(a, b)] = cnt.get((a, b), 0) + 1
    dist = {}
    for pair in itertools.combinations(range(npoints), 2):
        v = cnt.get(pair, 0)
        dist[str(v)] = dist.get(str(v), 0) + 1
    return dist


# --------------------------------------------------------------------------
# exact constant-intersection enumeration
# --------------------------------------------------------------------------
def const_intersection_sets(npoints, blocks, t, size, budget_s=300.0):
    nb = len(blocks)
    lines_of_point = [[] for _ in range(npoints)]
    for li, blk in enumerate(blocks):
        for p in blk:
            lines_of_point[p].append(li)

    state = [0] * npoints
    count_in = [0] * nb
    free_in = [len(b) for b in blocks]
    sols: list[list[int]] = []
    nodes = 0
    t0 = time.time()
    timed_out = False
    total_in = 0

    def apply_forced(stack):
        nonlocal total_in
        while stack:
            p, val = stack.pop()
            if state[p] != 0:
                if state[p] != val:
                    return False
                continue
            state[p] = val
            for li in lines_of_point[p]:
                free_in[li] -= 1
                if val == 1:
                    count_in[li] += 1
                    total_in += 1
                if count_in[li] > t or count_in[li] + free_in[li] < t:
                    return False
                if count_in[li] == t:
                    for q in blocks[li]:
                        if state[q] == 0:
                            stack.append((q, -1))
                elif count_in[li] + free_in[li] == t:
                    for q in blocks[li]:
                        if state[q] == 0:
                            stack.append((q, 1))
        return True

    def choose_line():
        best, best_free = None, 10 ** 9
        for li in range(nb):
            need = t - count_in[li]
            if need <= 0:
                continue
            if free_in[li] < need:
                return "dead"
            if free_in[li] < best_free:
                best, best_free = li, free_in[li]
                if best_free == need:
                    break
        return best

    def rec():
        nonlocal nodes, timed_out, total_in
        nodes += 1
        if time.time() - t0 > budget_s:
            timed_out = True
            return
        if all(count_in[li] == t for li in range(nb)):
            sols.append([i for i in range(npoints) if state[i] == 1])
            return
        if total_in > size:
            return
        if total_in + sum(1 for s in state if s == 0) < size:
            return
        li = choose_line()
        if li is None or li == "dead":
            return
        need = t - count_in[li]
        free_pts = [p for p in blocks[li] if state[p] == 0]
        if len(free_pts) < need:
            return
        for combo in itertools.combinations(free_pts, need):
            comboset = set(combo)
            saved = (state[:], count_in[:], free_in[:], total_in)
            ok = apply_forced([(p, 1) for p in combo] +
                              [(p, -1) for p in free_pts if p not in comboset])
            if ok:
                rec()
            state[:], count_in[:], free_in[:], total_in = saved
            if timed_out:
                return

    rec()
    return sols, nodes, timed_out


def cis_spectrum(npoints, blocks, k, budget_s=300.0):
    out = {}
    for t in range(0, k + 1):
        size = t * npoints // k
        if (t * npoints) % k != 0:
            out[str(t)] = {"count": 0, "reason": "|S| = t*v/k not integral", "complete": True}
            continue
        sols, nodes, timed = const_intersection_sets(npoints, blocks, t, size, budget_s)
        out[str(t)] = {
            "count": len(sols),
            "nodes": nodes,
            "timed_out": timed,
            "size": size,
            "complete": not timed,
            "sizes_ok": all(len(s) == size for s in sols),
            "example": sols[0] if sols else None,
        }
    return out


# --------------------------------------------------------------------------
# boards for the K1472 table
# --------------------------------------------------------------------------
def pg2(q):
    F = PrimeField(q)
    pts = projective_points(F, 3)
    index = {p: i for i, p in enumerate(pts)}
    lines = set()
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            lines.add(frozenset(index[p] for p in span_points([pts[i], pts[j]], F)))
    return [sorted(L) for L in sorted(lines, key=lambda s: sorted(s))]


def ag2(q):
    F = PrimeField(q)
    pts = [(x, y) for x in range(q) for y in range(q)]
    index = {p: i for i, p in enumerate(pts)}
    blocks = []
    for m in range(q):
        for b in range(q):
            blocks.append([index[(x, F.add(F.mul(m, x), b))] for x in range(q)])
    for c in range(q):
        blocks.append([index[(c, y)] for y in range(q)])
    return blocks


def agn2_planes(n):
    vecs = list(itertools.product([0, 1], repeat=n))
    zero = tuple([0] * n)
    dirs = set()
    for a, b in itertools.combinations(vecs, 2):
        if a == zero or b == zero:
            continue
        s = frozenset([zero, a, b, tuple(a[i] ^ b[i] for i in range(n))])
        if len(s) == 4:
            dirs.add(s)
    idx = {v: i for i, v in enumerate(vecs)}
    blocks = set()
    for d in dirs:
        for v in vecs:
            blocks.add(frozenset(idx[tuple(v[i] ^ w[i] for i in range(n))] for w in d))
    return [sorted(b) for b in sorted(blocks, key=lambda s: sorted(s))]


def rook3():
    blocks = [[3 * r + c for c in range(3)] for r in range(3)]
    blocks += [[3 * r + c for r in range(3)] for c in range(3)]
    return blocks


def cube12():
    pts = list(range(8))
    blocks = []
    for i in range(3):
        for a in (0, 1):
            blocks.append([p for p in pts if (p >> i) & 1 == a])
    for i, j in [(0, 1), (0, 2), (1, 2)]:
        for a in (0, 1):
            blocks.append([p for p in pts
                           if ((p >> i) & 1) ^ ((p >> j) & 1) == a])
    return blocks


def read_board(path):
    with open(path, "r", encoding="utf-8") as fh:
        toks = fh.read().split()
    v, b = int(toks[0]), int(toks[1])
    pos = 2
    blocks = []
    for _ in range(b):
        k = int(toks[pos])
        pos += 1
        blocks.append([int(x) for x in toks[pos:pos + k]])
        pos += k
    return v, b, blocks


# --------------------------------------------------------------------------
# graph invariants
# --------------------------------------------------------------------------
def graph_invariants(n, edges):
    adj = [0] * n
    for a, b in edges:
        adj[a] |= 1 << b
        adj[b] |= 1 << a
    deg = [bin(adj[i]).count("1") for i in range(n)]
    triangles = sum(bin(adj[i] & adj[j]).count("1")
                    for i in range(n) for j in range(i + 1, n)
                    if (adj[i] >> j) & 1) // 3
    cn_all, cn_nonedge = {}, {}
    four_cycles = 0
    for i in range(n):
        for j in range(i + 1, n):
            c = bin(adj[i] & adj[j]).count("1")
            cn_all[str(c)] = cn_all.get(str(c), 0) + 1
            four_cycles += c * (c - 1) // 2
            if not (adj[i] >> j) & 1:
                cn_nonedge[str(c)] = cn_nonedge.get(str(c), 0) + 1
    colour = [-1] * n
    colour[0] = 0
    stack = [0]
    seen = {0}
    bipartite = True
    while stack:
        u = stack.pop()
        for w in range(n):
            if (adj[u] >> w) & 1:
                if colour[w] == -1:
                    colour[w] = 1 - colour[u]
                    stack.append(w)
                    seen.add(w)
                elif colour[w] == colour[u]:
                    bipartite = False
    return {
        "vertices": n,
        "edges": len(edges),
        "distinct_edges": len({tuple(sorted(e)) for e in edges}),
        "degree_histogram": {str(d): deg.count(d) for d in sorted(set(deg))},
        "regular": len(set(deg)) == 1,
        "triangles": triangles,
        "girth": 3 if triangles else (4 if four_cycles else None),
        "four_cycles": four_cycles,
        "common_neighbour_all_pairs": dict(sorted(cn_all.items())),
        "common_neighbour_non_edges": dict(sorted(cn_nonedge.items())),
        "connected": len(seen) == n,
        "bipartite": bipartite,
    }


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------
def main():
    t_start = time.time()

    # ---------------- (a) doily and W(3,3) CIS ------------------------------
    a = {}
    for q in (2, 3):
        F = PrimeField(q)
        pts, lines, _ = symplectic(F)
        v, k = len(pts), q + 1
        a[f"W(3,{q})"] = {
            "v": v, "b": len(lines), "k": k,
            "points_per_line": sorted({len(L) for L in lines}),
            "lines_per_point": sorted({sum(1 for L in lines if p in L) for p in range(v)}),
            "pair_lambda_distribution": pair_lambda_distribution(v, lines),
            "rank_mod_p": rank_mod_p(incidence_matrix(v, lines), 1000003),
            "cis": cis_spectrum(v, lines, k, budget_s=240.0),
        }
    # fully independent brute force for the doily
    F = PrimeField(2)
    pts, lines, _ = symplectic(F)
    v = len(pts)
    bf = {}
    for t in range(0, 4):
        c = 0
        for mask in range(1 << v):
            S = {i for i in range(v) if (mask >> i) & 1}
            if all(len(S & set(L)) == t for L in lines):
                c += 1
        bf[str(t)] = c
    a["doily_bruteforce_counts"] = bf
    RESULTS["a_gq_cis"] = a

    # ---------------- closed forms ------------------------------------------
    forms = {}
    for q in (2, 3, 4, 5, 7):
        v_exp = (q + 1) * (q * q + 1)
        rk, cr = 1 + q * (q + 1) ** 2 // 2, q * (q * q + 1) // 2
        forms[str(q)] = {
            "v": v_exp, "rank_closed": rk, "corank_closed": cr,
            "rank_plus_corank_equals_v": rk + cr == v_exp,
            "rank_equals_v_minus_corank": rk == v_exp - cr,
        }
    RESULTS["closed_forms"] = forms

    # ---------------- (b) ranks q=4,5,7 -------------------------------------
    ranks = {}
    for q, F in ((4, GF4()), (5, PrimeField(5)), (7, PrimeField(7))):
        pts, lines, _ = symplectic(F)
        v = len(pts)
        M = incidence_matrix(v, lines)
        r1 = rank_mod_p(M, 1000003)
        r2 = rank_mod_p(M, 998244353)
        A = np.zeros((v, v), dtype=np.float64)
        for L in lines:
            for i, j in itertools.combinations(L, 2):
                A[i, j] = 1.0
                A[j, i] = 1.0
        ev = np.linalg.eigvalsh(A)
        mult_minus = int(np.sum(np.abs(ev + (q + 1)) < 1e-6))
        ranks[str(q)] = {
            "v": v, "b": len(lines),
            "rank_mod_1000003": r1, "rank_mod_998244353": r2,
            "corank": v - r1,
            "eigenvalues_rounded": sorted({round(float(x), 6) for x in ev}),
            "multiplicity_of_minus_q_plus_1": mult_minus,
            "rank_from_spectrum": v - mult_minus,
            "closed_form_rank": 1 + q * (q + 1) ** 2 // 2,
            "closed_form_corank": q * (q * q + 1) // 2,
        }
    RESULTS["b_ranks"] = ranks

    # ---------------- (c)/(d) stored W(3,5) 2-ovoid -------------------------
    F = PrimeField(5)
    pts, lines, B = symplectic(F)
    index = {p: i for i, p in enumerate(pts)}
    assert len(pts) == 156 and len(lines) == 156, (len(pts), len(lines))
    # planes r^perp
    planes = []
    for r in pts:
        planes.append((index[r], frozenset(index[p] for p in pts if B(r, p) == 0)))
    with open(os.path.join(
            ROOT, "research", "experiments", "cis-constant-intersection-20261201",
            "output", "w35_ovoid.json"), "r", encoding="utf-8") as fh:
        stored = json.load(fh)
    S = set(stored["points"])
    line_hist = {}
    for L in lines:
        c = len(S & set(L))
        line_hist[str(c)] = line_hist.get(str(c), 0) + 1
    plane_hist, plane_split = {}, {}
    tot = 0
    for radical, pl in planes:
        c = len(S & pl)
        tot += c
        plane_hist[str(c)] = plane_hist.get(str(c), 0) + 1
        key = "radical_in_S" if radical in S else "radical_not_in_S"
        plane_split.setdefault(key, {})
        plane_split[key][str(c)] = plane_split[key].get(str(c), 0) + 1
    comp = set(range(156)) - S
    comp_hist = {}
    for L in lines:
        c = len(comp & set(L))
        comp_hist[str(c)] = comp_hist.get(str(c), 0) + 1
    edges, line_to_edge = [], {}
    for li, L in enumerate(lines):
        inside = sorted(S & set(L))
        if len(inside) == 2:
            edges.append(tuple(inside))
            line_to_edge[li] = tuple(inside)
    relabel = {p: i for i, p in enumerate(sorted(S))}
    iedges = [(relabel[a], relabel[b]) for a, b in edges]
    inv = graph_invariants(len(S), iedges)
    # non-isotropic 2-spaces
    two_spaces = set()
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            two_spaces.add(frozenset(index[p] for p in span_points([pts[i], pts[j]], F)))
    iso = {frozenset(L) for L in lines}
    noniso = [sp for sp in two_spaces if sp not in iso]
    hist = {}
    for sp in noniso:
        c = len(S & sp)
        hist[str(c)] = hist.get(str(c), 0) + 1
    RESULTS["c_d_w35_2ovoid"] = {
        "stored_keys": sorted(stored.keys()),
        "stored_t": stored.get("t"),
        "stored_size": stored.get("size"),
        "stored_histogram": stored.get("histogram"),
        "size": len(S),
        "line_histogram": dict(sorted(line_hist.items())),
        "complement_size": len(comp),
        "complement_line_histogram": dict(sorted(comp_hist.items())),
        "planes_total": len(planes),
        "plane_size": sorted({len(pl) for _, pl in planes}),
        "plane_histogram": dict(sorted(plane_hist.items())),
        "plane_histogram_by_radical": plane_split,
        "sum_of_plane_intersections": tot,
        "52_times_31": 52 * 31,
        "lines_vs_edges": {
            "lines": len(lines), "edges": len(edges),
            "distinct_edges": len({tuple(sorted(e)) for e in edges}),
            "bijection": len({tuple(sorted(e)) for e in edges}) == 156,
        },
        "induced_graph": inv,
        "two_spaces": {
            "total": len(two_spaces), "isotropic": len(iso),
            "nonisotropic": len(noniso),
            "nonisotropic_intersection_histogram": dict(sorted(hist.items())),
            "points_per_nonisotropic": sorted({len(sp) for sp in noniso}),
        },
    }
    partner_counts = {p: sum(1 for r in S if r != p and B(pts[p], pts[r]) == 0) for p in S}
    partner_hist: dict[str, int] = {}
    for val in partner_counts.values():
        partner_hist[str(val)] = partner_hist.get(str(val), 0) + 1
    RESULTS["c_d_w35_2ovoid"]["collinear_partner_histogram"] = dict(sorted(partner_hist.items()))

    # ---------------- small boards -----------------------------------------
    small = {}

    def add_board(name, v, blocks, k):
        rank = rank_mod_p(incidence_matrix(v, blocks), 1000003)
        spec = cis_spectrum(v, blocks, k, budget_s=180.0)
        small[name] = {
            "v": v, "b": len(blocks), "k": k,
            "block_sizes": sorted({len(x) for x in blocks}),
            "r": len(blocks) * k // v,
            "rank_mod_p": rank,
            "pair_lambda_distribution": pair_lambda_distribution(v, blocks),
            "cis": {t: {"count": x["count"], "complete": x.get("complete")}
                    for t, x in spec.items()},
        }

    add_board("PG(2,2)", 7, pg2(2), 3)
    add_board("PG(2,3)", 13, pg2(3), 4)
    add_board("AG(2,2)", 4, ag2(2), 2)
    add_board("AG(2,3)", 9, ag2(3), 3)
    add_board("AG(3,2) 4-point", 8, agn2_planes(3), 4)
    add_board("AG(4,2) 4-point", 16, agn2_planes(4), 4)
    add_board("3x3 rook", 9, rook3(), 3)
    add_board("2x2x2 cube (12 planes)", 8, cube12(), 4)
    RESULTS["small_boards"] = small

    # ---------------- Witt boards -------------------------------------------
    witt = {}
    ddir = os.path.join(ROOT, "research", "experiments",
                        "design-kyouen-witt-20261125", "output")
    for fn, name in [("board_w11.txt", "W_11"), ("board_w12.txt", "W_12"),
                     ("board_w22.txt", "W_22"), ("board_w23.txt", "W_23"),
                     ("board_w24.txt", "W_24"), ("board_ag32.txt", "AG(3,2)"),
                     ("board_ag42.txt", "AG(4,2)")]:
        path = os.path.join(ddir, fn)
        if not os.path.exists(path):
            witt[name] = {"error": "missing"}
            continue
        v, b, blocks = read_board(path)
        k = len(blocks[0])
        witt[name] = {
            "v": v, "b": b, "k": k, "block_sizes": sorted({len(x) for x in blocks}),
            "r": b * k // v, "rank_mod_p": rank_mod_p(incidence_matrix(v, blocks), 1000003),
            "pair_lambda": pair_lambda_distribution(v, blocks),
            "is_2_design": len(pair_lambda_distribution(v, blocks)) == 1,
        }
    RESULTS["witt_boards"] = witt

    RESULTS["elapsed_seconds"] = round(time.time() - t_start, 2)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(RESULTS, fh, ensure_ascii=False, indent=1)
    print(json.dumps(RESULTS, ensure_ascii=False, indent=1)[:9000])
    print("WROTE", OUT, "elapsed", RESULTS["elapsed_seconds"])


if __name__ == "__main__":
    main()
