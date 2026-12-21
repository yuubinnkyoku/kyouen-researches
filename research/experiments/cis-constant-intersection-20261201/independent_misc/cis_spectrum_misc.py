#!/usr/bin/env python3
"""Independent recomputation of the CONSTANT-INTERSECTION SPECTRUM (CIS) of the
remaining small boards.

Definition used here (point-set side of "constant intersection")
----------------------------------------------------------------
A board is (V, B) with |V| = v and |B| = k for every block B in B.
Let A be the (b x v) incidence matrix,  A[B][p] = 1 iff p in B.

For an integer t >= 0, a vector x in Q^v satisfies

        A x = t * 1_b
    <=>  |S n B| = t  for EVERY block B,   where S = {p : x_p = 1}.

So the 0/1 solutions of A x = t*1 are exactly the point sets meeting every
block in exactly t points.  The CONSTANT-INTERSECTION SPECTRUM is

        spec = { t in 0..k : A x = t*1 has a 0/1 solution },

and counts[t] is the number of such point sets.

Why t runs over 0..k: x is a point set, so |S n B| <= k.  (The dual reading --
x over the blocks, "constant coverage" -- would instead run over 0..r; it is a
different invariant and is NOT what this script computes.)

Method
------
1. Exact rational linear algebra (fractions.Fraction) on the b x (v+1) augmented
   matrix [A | t*1] (full Gauss-Jordan, no floating point).
2. Solution space dimension d = v - rank(A)  (0-dimensional when rank(A) = v).
   * d = 0 -> the unique rational solution is checked for the 0/1 property.
   * d > 0 -> the free coordinates are enumerated over {0,1}^d and the pivot
     coordinates are recovered exactly.  This is complete: every 0/1 solution
     has 0/1 free coordinates, and each 0/1 solution arises from exactly one
     free-coordinate assignment.  Cost is 2^d, not 2^v.
3. Independent cross-check by exhaustive enumeration of all 2^v point sets for
   every board with v <= 16 (bitmask popcount, early break).

Boards are built from scratch (M(3), M(5) as P^1(F_{q^2}) with the circles =
orbit of P^1(F_q) under PGL(2, F_{q^2}), rook 3x3, 2x2x2 cube = coplanar
4-subsets of the cube's vertices), and AG(3,2)/AG(4,2) are read from the repo
board files research/experiments/design-kyouen-witt-20261125/output/
board_ag32.txt / board_ag42.txt (format: first line "v b", then one line per
block "k p1 ... pk"; nothing is modified).

Writes result.json next to this file.
"""

from __future__ import annotations

import itertools
import json
import time
from fractions import Fraction
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
WITT = REPO / "research" / "experiments" / "design-kyouen-witt-20261125" / "output"
FF = REPO / "research" / "experiments" / "finite-field-kyouen-20261120" / "output"


# --------------------------------------------------------------------------- #
# board builders
# --------------------------------------------------------------------------- #
def build_inversive(q: int) -> tuple[list[tuple[int, ...]], dict]:
    """M(q): points = P^1(F_{q^2}) (q^2+1 points), circles = orbit of P^1(F_q).

    Circles are the images of P^1(F_q) under PGL(2, F_{q^2}); the orbit has
    q^3+q elements, each of size q+1, and it is a 3-(q^2+1, q+1, 1) design.
    """
    # F_{q^2} = F_q[t]/(t^2 + s t + u) with t^2 + s t + u irreducible over F_q
    # (prefer s = 0, i.e. the binomial model, whenever that is irreducible).
    s = u = None
    for ss in range(0, q):
        for uu in range(1, q):
            if all((r * r + ss * r + uu) % q != 0 for r in range(q)):
                s, u = ss, uu
                break
        if s is not None:
            break
    assert s is not None, q
    n = q * q

    def enc(a: int, b: int) -> int:  # a + b*t
        return (a % q) + q * (b % q)

    def dec(e: int) -> tuple[int, int]:
        return e % q, e // q

    # multiplication table and inverses on F_{q^2}
    mul = [[0] * n for _ in range(n)]
    for e1 in range(n):
        a1, b1 = dec(e1)
        for e2 in range(e1, n):
            a2, b2 = dec(e2)
            # (a1+b1 t)(a2+b2 t) = a1a2 + (a1b2+a2b1) t + b1b2 t^2
            #                    = (a1a2 - u b1b2) + (a1b2+a2b1 - s b1b2) t
            e = enc(a1 * a2 - u * b1 * b2, a1 * b2 + a2 * b1 - s * b1 * b2)
            mul[e1][e2] = mul[e2][e1] = e
    one = enc(1, 0)
    inv = [0] * n
    for e in range(n):
        for f in range(n):
            if mul[e][f] == one:
                inv[e] = f
                break
        assert inv[e] != 0 or e == 0

    zero = 0
    # points: index u < q^2 is [1 : u];  index q^2 is [0 : 1]
    INF = n

    def add(p, r):
        a1, b1 = dec(p)
        a2, b2 = dec(r)
        return enc(a1 + a2, b1 + b2)

    def mobius_eval(a, b, cc, d, u):
        """z = x/y  ->  (a z + b)/(c z + d), returned as a point index.

        Point index u < q^2 means z = (u as F_{q^2} element); index INF means
        z = infinity, represented by homogeneous coordinates (x, y) = (1, 0).
        """
        if u != INF:  # z = u, coordinates (u, 1)
            x = add(mul[a][u], b)
            y = add(mul[cc][u], d)
        else:  # z = infinity, coordinates (1, 0)
            x, y = a, cc
        if y == zero:  # z' = infinity
            return INF
        return mul[x][inv[y]]

    def apply(mat, circle):
        a, b, cc, d = mat
        return frozenset(mobius_eval(a, b, cc, d, u) for u in circle)

    # base circle P^1(F_q) = { [1:a] : a in F_q } u { [0:1] }
    base = frozenset([enc(a, 0) for a in range(q)] + [INF])

    # generators of PGL(2, F_{q^2}): z -> z+1, z -> g z (g of order q^2-1), z -> 1/z
    g = None
    for cand in range(2, n):
        prod, order = cand, 1
        while prod != one:
            prod = mul[prod][cand]
            order += 1
            if order > n:
                break
        if order == n - 1:
            g = cand
            break
    assert g is not None
    gens = [(one, one, zero, one), (g, zero, zero, one), (zero, one, one, zero)]

    circles = {base}
    frontier = [base]
    while frontier:
        nxt = []
        for circ in frontier:
            for mat in gens:
                img = apply(mat, circ)
                if img not in circles:
                    circles.add(img)
                    nxt.append(img)
        frontier = nxt
    blocks = sorted(tuple(sorted(c)) for c in circles)

    meta = {
        "model": "P^1(F_{q^2}) with circles = orbit of P^1(F_q) under PGL(2,F_{q^2})",
        "q": q,
        "F_q2": f"F_{q}[t]/(t^2+{s}t+{u})",
        "mul_gen": g,
        "orbit_size": len(blocks),
        "expected_b": q ** 3 + q,
        "expected_k": q + 1,
    }
    return blocks, meta


def build_rook33() -> list[tuple[int, ...]]:
    blocks = []
    for r in range(3):
        blocks.append(tuple(3 * r + c for c in range(3)))
    for c in range(3):
        blocks.append(tuple(3 * r + c for r in range(3)))
    return sorted(set(blocks))


def build_cube_coplanar() -> tuple[list[tuple[int, ...]], int, int]:
    """2x2x2 cube: vertices {0,1}^3, blocks = the coplanar 4-subsets.

    Coplanarity is decided exactly: four points are coplanar iff the integer
    determinant det[p2-p1, p3-p1, p4-p1] vanishes.
    """
    pts = [(a, b, c) for a in range(2) for b in range(2) for c in range(2)]
    idx = {p: i for i, p in enumerate(pts)}

    def det3(u, v, w):
        return (
            u[0] * (v[1] * w[2] - v[2] * w[1])
            - u[1] * (v[0] * w[2] - v[2] * w[0])
            + u[2] * (v[0] * w[1] - v[1] * w[0])
        )

    blocks = []
    for quad in itertools.combinations(range(8), 4):
        p1, p2, p3, p4 = (pts[i] for i in quad)
        u = tuple(p2[d] - p1[d] for d in range(3))
        v = tuple(p3[d] - p1[d] for d in range(3))
        w = tuple(p4[d] - p1[d] for d in range(3))
        if det3(u, v, w) == 0:
            blocks.append(quad)
    return sorted(blocks), len(pts), idx[(0, 0, 0)]


def read_board(path: Path) -> tuple[int, list[tuple[int, ...]]]:
    """Repo board format: line 1 = 'v b'; then one line per block 'k p1 ... pk'."""
    lines = [ln.split() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    v, b = int(lines[0][0]), int(lines[0][1])
    blocks = []
    for row in lines[1:]:
        k = int(row[0])
        pts = tuple(int(x) for x in row[1:])
        assert len(pts) == k, (path, row)
        blocks.append(tuple(sorted(pts)))
    assert len(blocks) == b, (path, len(blocks), b)
    assert all(len(set(B)) == len(B) for B in blocks)
    return v, blocks


# --------------------------------------------------------------------------- #
# exact rational linear algebra
# --------------------------------------------------------------------------- #
def reduced_system(A: list[list[int]], rhs: list[int], v: int):
    """Full Gauss-Jordan over Q on [A | rhs].

    Returns (rows, piv) with rows[i][piv[i]] = 1 and 0 in all other pivot
    columns, or None if the system is inconsistent.
    """
    m = len(A)
    rows = [[Fraction(x) for x in A[i]] + [Fraction(rhs[i])] for i in range(m)]
    piv: list[int] = []
    r = 0
    for col in range(v):
        p = None
        for i in range(r, m):
            if rows[i][col] != 0:
                p = i
                break
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        pv = rows[r][col]
        if pv != 1:
            inv = Fraction(1) / pv
            rows[r] = [x * inv for x in rows[r]]
        for i in range(m):
            if i != r and rows[i][col] != 0:
                f = rows[i][col]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        piv.append(col)
        r += 1
        if r == m:
            break
    for i in range(m):
        if all(rows[i][c] == 0 for c in range(v)) and rows[i][v] != 0:
            return None
    return rows[:r], piv


def solve_01(A: list[list[int]], v: int, t: int, k: int, collect_cap: int = 64):
    """All 0/1 solutions of A x = t*1, exactly, via free-coordinate enumeration."""
    b = len(A)
    if (t * v) % k != 0:  # |S| * k = t * v must be integral
        # not a proof of non-existence by itself, but checked anyway below
        pass
    red = reduced_system(A, [t] * b, v)
    if red is None:
        return {"consistent": False, "dim": None, "count": 0, "unique": None, "sols": []}
    rows, piv = red
    rank = len(piv)
    pivset = set(piv)
    free = [c for c in range(v) if c not in pivset]
    dim = len(free)
    sols = []
    # coefficient of each free variable in each pivot row
    coeff = [[rows[i][f] for f in free] for i in range(rank)]
    const = [rows[i][v] for i in range(rank)]
    for bits in itertools.product((0, 1), repeat=dim):
        x = [None] * v
        for f, val in zip(free, bits):
            x[f] = Fraction(val)
        ok = True
        for i in range(rank):
            val = const[i]
            ci = coeff[i]
            for j in range(dim):
                if bits[j]:
                    val -= ci[j]
            if val != 0 and val != 1:
                ok = False
                break
            x[piv[i]] = val
        if ok:
            if len(sols) < collect_cap:
                sols.append(tuple(p for p in range(v) if x[p] == 1))
            else:
                sols.append(None)
    count = len(sols)
    uniq = None
    if dim == 0:
        uniq = [bool(all(c in (0, 1) for c in (rows[i][v] for i in range(rank))))]
        uniq = uniq[0]
    return {
        "consistent": True,
        "dim": dim,
        "rank": rank,
        "count": count,
        "unique_is_01": uniq,
        "sols": sols if count <= collect_cap else [],
        "sols_truncated": count > collect_cap,
    }


def brute_force_counts(v: int, blocks: list[tuple[int, ...]], k: int) -> dict[int, int]:
    """Exhaustive 2^v enumeration (only used for v <= 16)."""
    masks = []
    for B in blocks:
        m = 0
        for p in B:
            m |= 1 << p
        masks.append(m)
    m0 = masks[0]
    rest = masks[1:]
    counts = {t: 0 for t in range(k + 1)}
    for S in range(1 << v):
        c = (S & m0).bit_count()
        ok = True
        for m in rest:
            if (S & m).bit_count() != c:
                ok = False
                break
        if ok:
            counts[c] += 1
    return counts


# --------------------------------------------------------------------------- #
# design bookkeeping
# --------------------------------------------------------------------------- #
def design_stats(v: int, blocks: list[tuple[int, ...]]) -> dict:
    b = len(blocks)
    ks = sorted({len(B) for B in blocks})
    k = ks[0]
    deg = [0] * v
    for B in blocks:
        for p in B:
            deg[p] += 1
    regular = len(set(deg)) == 1
    r = deg[0] if regular else None
    lam2 = None
    if regular and all(len(set(B)) == k for B in blocks):
        pair = {}
        for B in blocks:
            for x, y in itertools.combinations(sorted(B), 2):
                pair[(x, y)] = pair.get((x, y), 0) + 1
        vals = set(pair.values())
        if len(vals) == 1 and len(pair) == v * (v - 1) // 2:
            lam2 = vals.pop()
    lam3 = None
    tri = {}
    if k >= 3:
        for B in blocks:
            for T in itertools.combinations(sorted(B), 3):
                tri[T] = tri.get(T, 0) + 1
        vals = set(tri.values())
        if len(vals) == 1 and len(tri) == v * (v - 1) * (v - 2) // 6:
            lam3 = vals.pop()
    return {
        "v": v,
        "b": b,
        "k": k,
        "ks": ks,
        "uniform": len(ks) == 1,
        "regular": regular,
        "r": r,
        "degree_set": sorted(set(deg)),
        "lambda2": lam2,
        "lambda3": lam3,
        "distinct_blocks": len({tuple(sorted(B)) for B in blocks}),
    }


def build_inversive_affine_model(q: int) -> list[tuple[int, ...]]:
    """Second, independent model of M(q) for odd q: AG(2,q) plus one point at
    infinity.  Blocks = {infinity} u (the q(q+1) lines) union the genuine
    circles {(x,y) : (x-a)^2+(y-b)^2 = r}, r != 0 (valid when q = 3 mod 4, so
    that x^2+y^2 is anisotropic and every level set has q+1 points)."""
    pts = [(x, y) for x in range(q) for y in range(q)]
    idx = {p: i for i, p in enumerate(pts)}
    INF = q * q
    blocks = set()
    dirs = [(1, m) for m in range(q)] + [(0, 1)]
    for dx, dy in dirs:
        for bx in range(q):
            for by in range(q):
                line = []
                for s in range(q):
                    line.append(idx[((bx + s * dx) % q, (by + s * dy) % q)])
                blocks.add(tuple(sorted(line + [INF])))
    for a in range(q):
        for b in range(q):
            for r in range(1, q):
                circ = [
                    idx[(x, y)]
                    for (x, y) in pts
                    if ((x - a) ** 2 + (y - b) ** 2 - r) % q == 0
                ]
                if len(circ) != q + 1:
                    return []  # model only valid for q = 3 mod 4
                blocks.add(tuple(sorted(circ)))
    return sorted(blocks)


def find_isomorphism(v1, B1, v2, B2, node_cap: int = 400000):
    """Backtracking design isomorphism (blocks as point sets), or None."""
    C1 = [frozenset(B) for B in B1]
    C2 = [frozenset(B) for B in B2]
    tri2: dict[tuple[int, ...], int] = {}
    for j, C in enumerate(C2):
        for T in itertools.combinations(sorted(C), 3):
            if T in tri2:
                return "not_a_3_design"
            tri2[T] = j
    nodes = 0

    def ok(f) -> bool:
        for C in C1:
            m = [p for p in C if p in f]
            if len(m) < 3:
                continue
            j = tri2.get(tuple(sorted(f[p] for p in m[:3])))
            if j is None:
                return False
            Cj = C2[j]
            if any(f[p] not in Cj for p in m):
                return False
        return True

    f: dict[int, int] = {}
    used: set[int] = set()

    def dfs(p: int):
        nonlocal nodes
        nodes += 1
        if nodes > node_cap:
            raise RuntimeError("isomorphism search node cap hit")
        if p == v1:
            return dict(f)
        for q in range(v2):
            if q in used:
                continue
            f[p] = q
            used.add(q)
            if ok(f):
                r = dfs(p + 1)
                if r is not None:
                    return r
            used.discard(q)
            del f[p]
        return None

    return dfs(0)


def rank_mod_p(A: list[list[int]], v: int, p: int = 1000003) -> int:
    """Rank of A over F_p.  Independent cross-check: rank_Fp <= rank_Q, so
    rank_Fp == v certifies rank_Q == v (full column rank)."""
    rows = [[x % p for x in row] for row in A]
    m = len(rows)
    r = 0
    for col in range(v):
        piv = None
        for i in range(r, m):
            if rows[i][col]:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][col], p - 2, p)
        rows[r] = [(x * inv) % p for x in rows[r]]
        for i in range(m):
            if i != r and rows[i][col]:
                f = rows[i][col]
                rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[r])]
        r += 1
        if r == m:
            break
    return r


def moment_check(v: int, b: int, k: int, r: int, lam2, lam3, tmax: int) -> dict:
    """Elementary double-counting obstruction, independent of the linear algebra.

    For a point set S with |S n B| = t for every block B, count pairs (T, B)
    with T a j-subset of B n S.  Then lam_j * C(|S|, j) = b * C(t, j) for every
    j for which lam_j is defined (constant), and j = 1 gives |S| = b t / r.
    Every admissible t must satisfy these, so they are necessary conditions.
    """
    need = {}
    for t in range(tmax + 1):
        why = []
        num, den = b * t, r
        if num % den != 0:
            why.append(f"|S| = {num}/{den} is not an integer")
        else:
            s = num // den
            if s > v:
                why.append(f"|S| = {s} > v")
            for j, lam in ((2, lam2), (3, lam3)):
                if lam is None or j > k:
                    continue
                lhs = lam * comb(s, j)
                rhs = b * comb(t, j)
                if lhs != rhs:
                    why.append(
                        f"j={j}: {lam}*C({s},{j})={lhs} != {b}*C({t},{j})={rhs}"
                    )
        need[t] = "satisfied" if not why else "; ".join(why)
    return {
        "admissible": sorted(t for t, msg in need.items() if msg == "satisfied"),
        "detail": {str(t): msg for t, msg in need.items()},
    }


def analyse_board(name: str, v: int, blocks: list[tuple[int, ...]], notes: str,
                  crosscheck: bool = True) -> dict:
    t0 = time.perf_counter()
    blocks = [tuple(sorted(B)) for B in blocks]
    st = design_stats(v, blocks)
    k = st["k"]
    # b x v incidence matrix
    A = [[0] * v for _ in range(len(blocks))]
    for i, B in enumerate(blocks):
        for p in B:
            A[i][p] = 1

    # rank over Q (via the reduced system with rhs = 0) and mod p cross-check
    red = reduced_system(A, [0] * len(A), v)
    rank = len(red[1])
    dim_sol = v - rank
    rank_p = rank_mod_p(A, v)

    per_t = {}
    spectrum = []
    counts = {}
    structural_ok = True
    for t in range(0, k + 1):
        res = solve_01(A, v, t, k)
        cnt = res["count"]
        # structural theorem check: if rank(A) = v the unique rational solution
        # is x = (t/k)*1_v, because A*1_v = k*1_b.  So the spectrum of a
        # full-column-rank board is exactly {0, k}.
        uniq_struct = None
        if res["dim"] == 0:
            uniq = Fraction(t, k)
            uniq_struct = (cnt == (1 if t in (0, k) else 0))
            structural_ok = structural_ok and uniq_struct
        per_t[str(t)] = {
            "t": t,
            "consistent": res["consistent"],
            "dim_solution_space": res["dim"],
            "count": cnt,
            "method": (
                "unique_rational_solution_(t/k)*1"
                if res["dim"] == 0
                else f"free_coordinates_2^{res['dim']}_exact"
            ),
            "unique_is_01": res.get("unique_is_01"),
            "matches_spectrum_of_full_rank_board": uniq_struct,
            "solutions": [
                [int(p) for p in s] for s in res["sols"] if s is not None
            ][:24],
            "solutions_truncated": res["sols_truncated"] or len(res["sols"]) > 24,
        }
        counts[str(t)] = cnt
        if cnt > 0:
            spectrum.append(t)

    bf_ok = None
    bf_counts = None
    if crosscheck and v <= 16:
        bf_counts = brute_force_counts(v, blocks, k)
        bf_ok = all(bf_counts[t] == counts[str(t)] for t in range(k + 1))

    mom = None
    if st["regular"]:
        mom = moment_check(v, st["b"], k, st["r"], st["lambda2"], st["lambda3"], k)
        mom["spectrum_subset_of_admissible"] = set(spectrum) <= set(mom["admissible"])

    secs = round(time.perf_counter() - t0, 3)
    return {
        "name": name,
        "v": v,
        "b": st["b"],
        "k": k,
        "regular": st["regular"],
        "r": st["r"],
        "lambda2": st["lambda2"],
        "lambda3": st["lambda3"],
        "rank_A": rank,
        "rank_A_mod_1000003": rank_p,
        "rank_deficiency_v_minus_rank": dim_sol,
        "full_column_rank": rank == v,
        "spectrum_equals_0_and_k": spectrum == [0, k],
        "per_t": per_t,
        "spectrum": spectrum,
        "counts": counts,
        "moment_check": mom,
        "brute_force_2^v_agree": bf_ok,
        "brute_force_counts": {str(t): c for t, c in bf_counts.items()} if bf_counts else None,
        "seconds": secs,
        "notes": notes,
    }


# --------------------------------------------------------------------------- #
def main() -> None:
    t_all = time.perf_counter()
    results = []

    # ---- 1. M(3) inversive plane -----------------------------------------
    blocks3, meta3 = build_inversive(3)
    v3 = 3 * 3 + 1
    # second, independent model: AG(2,3) + infinity point
    alt3 = build_inversive_affine_model(3)
    iso3 = find_isomorphism(v3, blocks3, v3, alt3) if alt3 else None
    iso3_ok = bool(
        isinstance(iso3, dict)
        and {tuple(sorted(iso3[p] for p in B)) for B in blocks3}
        == {tuple(sorted(B)) for B in alt3}
    )
    res3 = analyse_board(
        "M(3) inversive plane",
        v3,
        blocks3,
        f"{meta3['model']}; {meta3['F_q2']}; b={len(blocks3)} (q^3+q={meta3['expected_b']}); "
        f"independent AG(2,3)+infinity model built: b={len(alt3)}, explicit "
        f"isomorphism to it found and verified: {iso3_ok}",
    )
    res3["isomorphic_to_AG(2,3)_plus_infinity_model"] = iso3_ok
    res3["identical_block_list_to_AG(2,3)_plus_infinity_model"] = (
        sorted(blocks3) == sorted(alt3)
    )
    res3["isomorphism"] = [iso3[p] for p in range(v3)] if iso3_ok else None
    results.append(res3)

    # ---- 2. M(5) inversive plane -----------------------------------------
    blocks5, meta5 = build_inversive(5)
    v5 = 5 * 5 + 1
    # cross-check against the repo export of the q=5 inversive plane, if present
    ff_note = ""
    iso5_ok = None
    iso5 = None
    p5 = FF / "circles_q5.txt"
    if p5.exists():
        v_file, blocks_file = read_board(p5)
        st_file = design_stats(v_file, blocks_file)
        ff_note = (
            f"; repo export circles_q5.txt read: v={v_file} b={len(blocks_file)} "
            f"k={st_file['k']} regular={st_file['regular']} r={st_file['r']} "
            f"lambda2={st_file['lambda2']} lambda3={st_file['lambda3']}"
        )
        iso5 = find_isomorphism(v5, blocks5, v_file, blocks_file)
        iso5_ok = bool(
            isinstance(iso5, dict)
            and {tuple(sorted(iso5[p] for p in B)) for B in blocks5}
            == {tuple(sorted(B)) for B in blocks_file}
        )
        ff_note += (
            f"; explicit isomorphism to that export found and verified: {iso5_ok} "
            f"(same labels: {sorted(blocks_file) == sorted(blocks5)})"
        )
    res5 = analyse_board(
        "M(5) inversive plane",
        v5,
        blocks5,
        f"{meta5['model']}; {meta5['F_q2']}; b={len(blocks5)} (q^3+q={meta5['expected_b']})"
        + ff_note,
        crosscheck=False,
    )
    res5["isomorphic_to_repo_circles_q5_export"] = iso5_ok
    results.append(res5)

    # ---- 3. 3x3 rook board ----------------------------------------------
    rook = build_rook33()
    results.append(analyse_board(
        "3x3 rook (3 rows + 3 columns)", 9, rook,
        "blocks = the 3 rows and the 3 columns of a 3x3 grid",
    ))

    # ---- 4. 2x2x2 cube, coplanar 4-point blocks ---------------------------
    cube, vcube, _ = build_cube_coplanar()
    v32, b32 = read_board(WITT / "board_ag32.txt")
    cube_set, ag32_set = set(cube), set(b32)
    only_cube = sorted(cube_set - ag32_set)
    only_ag32 = sorted(ag32_set - cube_set)
    faces = [B for B in cube if any(len({p // (2 ** (2 - i)) % 2 for p in B}) == 1 for i in range(3))]
    diag = [B for B in cube if B not in faces]
    cube_info = (
        f"vertices {{0,1}}^3 labelled p = 4a+2b+c; blocks = the {len(cube)} 4-subsets "
        f"with zero integer determinant (coplanar). Composition: {len(faces)} faces "
        f"+ {len(diag)} diagonal planes. NOT the same board as board_ag32.txt: the "
        f"repo file has {len(b32)} blocks (= the AG(3,2) affine planes), which is the "
        f"cube's {len(cube)} coplanar blocks plus {len(only_ag32)} non-coplanar "
        f"F_2-affine planes (x+y+z=1 and x+y+z=2, which meet the real cube in only 3 "
        f"vertices each). cube-only blocks: {only_cube}; AG(3,2)-only blocks: {only_ag32}"
    )
    cube_res = analyse_board("2x2x2 cube (coplanar 4-subsets)", vcube, cube, cube_info)
    # identify the t=2 solutions: the two parity classes = inscribed tetrahedra
    even = [p for p in range(8) if bin(p & 7).count("1") % 2 == 0]
    odd = [p for p in range(8) if bin(p & 7).count("1") % 2 == 1]
    sols2 = [tuple(s) for s in cube_res["per_t"]["2"]["solutions"]]
    cube_res["t2_solutions_are_the_two_inscribed_tetrahedra"] = (
        sorted(map(tuple, sols2)) == sorted([tuple(sorted(even)), tuple(sorted(odd))])
    )
    cube_res["t2_tetrahedra"] = [sorted(even), sorted(odd)]
    results.append(cube_res)

    # ---- 5. AG(3,2) from repo board file ---------------------------------
    results.append(analyse_board(
        "AG(3,2) 4-point blocks (board_ag32.txt)", v32, b32,
        f"read from design-kyouen-witt-20261125/output/board_ag32.txt "
        f"(format 'v b' then 'k p1..pk'); 14 affine planes of AG(3,2) = 3-(8,4,1) "
        f"design. Identical to the 2x2x2 coplanar board: "
        f"{sorted(b32) == sorted(cube)} (it is a strict superset: 12 coplanar + 2 "
        f"non-coplanar planes)",
    ))

    # ---- 6. AG(4,2) from repo board file ---------------------------------
    v42, b42 = read_board(WITT / "board_ag42.txt")
    results.append(analyse_board(
        "AG(4,2) 4-point blocks (board_ag42.txt)", v42, b42,
        "read from design-kyouen-witt-20261125/output/board_ag42.txt "
        "(format 'v b' then 'k p1..pk')",
    ))

    total = round(time.perf_counter() - t_all, 3)

    # comparison with the parent's earlier run output/cis_small_boards.json (read only)
    cmp_prev = {}
    prev = HERE.parent / "output" / "cis_small_boards.json"
    if prev.exists():
        old = json.loads(prev.read_text(encoding="utf-8"))
        for key, mine in (("3x3 rook", "3x3 rook (3 rows + 3 columns)"),
                          ("AG(3,2) 4-point blocks",
                           "AG(3,2) 4-point blocks (board_ag32.txt)")):
            if key in old:
                o = old[key]
                r = next(x for x in results if x["name"] == mine)
                pos = {t: c for t, c in o["counts"].items() if c > 0}
                mine_pos = {t: c for t, c in r["counts"].items() if c > 0}
                cmp_prev[key] = {
                    "parent_spectrum": o["spectrum"],
                    "parent_counts_positive": pos,
                    "independent_spectrum": r["spectrum"],
                    "independent_counts_positive": {str(k2): v2 for k2, v2 in mine_pos.items()},
                    "agree": [int(x) for x in o["spectrum"]] == r["spectrum"]
                    and {str(k2): v2 for k2, v2 in pos.items()}
                    == {str(k2): v2 for k2, v2 in mine_pos.items()},
                }

    payload = {
        "experiment": "cis-constant-intersection-20261201",
        "subdir": "independent_misc",
        "generated": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "definition": (
            "A = b x v incidence matrix (rows = blocks). For t = 0..k, count the "
            "0/1 vectors x in Q^v with A x = t*1_b, i.e. the point sets S with "
            "|S n B| = t for every block B. spectrum = {t : count[t] > 0}. "
            "Exact rational arithmetic (fractions.Fraction); 0/1 enumeration is "
            "complete via 2^(v-rank) free-coordinate assignments."
        ),
        "structural_theorem": (
            "Each block has k points, so A * 1_v = k * 1_b. Hence x = (t/k)*1_v is "
            "always a rational solution of A x = t*1. If rank_Q(A) = v, that "
            "solution is unique and is 0/1 only for t = 0 (x = 0) and t = k (x = 1), "
            "so spectrum = {0, k} with counts 1, 1. Nontrivial spectra therefore "
            "require rank_Q(A) < v. Verified per board by field "
            "matches_spectrum_of_full_rank_board in per_t."
        ),
        "total_seconds": total,
        "comparison_with_parent_output_cis_small_boards_json": cmp_prev,
        "boards": results,
    }
    (HERE / "result.json").write_text(
        json.dumps(payload, indent=1) + "\n", encoding="utf-8"
    )

    # console report
    print(f"{'board':44s} {'v':>3s} {'b':>4s} {'k':>2s} {'reg':>4s} {'rank':>4s} "
          f"{'spec':>14s} counts")
    for R in results:
        print(f"{R['name']:44s} {R['v']:3d} {R['b']:4d} {R['k']:2d} "
              f"{str(R['regular']):>4s} {R['rank_A']:4d} "
              f"{str(R['spectrum']):>14s} {R['counts']}  "
              f"[{R['seconds']}s] bf_ok={R['brute_force_2^v_agree']}")
    print("total seconds:", total)
    print("wrote", HERE / "result.json")


if __name__ == "__main__":
    main()
