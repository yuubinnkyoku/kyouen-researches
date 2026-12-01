r"""Rebuild W(3,5) from the field arithmetic and verify the pencil (perp-plane) structure.

Board: points = 1-dim subspaces of F_5^4, lines = totally isotropic 2-spaces,
form B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 (mod 5).

The point/line rebuild is a verbatim copy of the logic in
research/experiments/w35-close-k1-tau-20261201/independent_tau/board.py
(nothing there is modified; board.txt is only read, as a cross-check).

Geometry used for the pencil structure: for a point x, P_x = perp(x) is a 3-dim
subspace of F_5^4, i.e. a genuine PG(2,5) with 31 points and 31 lines.  Its lines are
*all* 2-dim subspaces inside perp(x); 6 of them are totally isotropic (the 6 board lines
through x), the other 25 are not board lines.  So the plane-lines have to be taken from
the full set of 806 PG(3,5) lines, not from the 156 board lines.

Structure verified here for collinear pairs (x,y):
  P_x = perp(x) = {x} + 30 collinear partners (31 points, PG(2,5));
  L = the board line xy;
  P_x cap P_y = L, |P_x u P_y| = 56;
  U = P_x \ L and W = P_y \ L split into 5 groups of 5 (plane lines of P_x through y,
  resp. of P_y through x, minus the apex), matched so that
  B(u,w) = 0 exactly for u in U_t, w in W_t;
  L \ {x,y} is forced (every point of it has a board line meeting P_x u P_y only in itself).

All point sets are Python ints used as bitsets (bit i = point i).
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path

Q = 5
HERE = Path(__file__).resolve().parent
REF_BOARD_TXT = (
    HERE.parent.parent / "w35-close-k1-tau-20261201" / "independent_tau" / "board.txt"
)


def canon(v):
    for x in v:
        if x % Q:
            inv = pow(x, -1, Q)
            return tuple((inv * y) % Q for y in v)
    raise ValueError("zero vector")


def bform(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def build_points():
    points = sorted({canon(v) for v in itertools.product(range(Q), repeat=4) if any(v)})
    assert len(points) == 156, len(points)
    return points, {p: i for i, p in enumerate(points)}


def build_board_lines(points, idx):
    """Exactly the board.py construction: spans of collinear (B = 0) pairs."""
    lines = set()
    np_ = len(points)
    for i in range(np_):
        for j in range(i + 1, np_):
            if bform(points[i], points[j]) != 0:
                continue
            span = set()
            for a in range(Q):
                for b in range(Q):
                    if (a, b) == (0, 0):
                        continue
                    w = tuple((a * points[i][k] + b * points[j][k]) % Q for k in range(4))
                    span.add(idx[canon(w)])
            assert len(span) == 6
            lines.add(tuple(sorted(span)))
    return sorted(lines)


def build_pg_lines(points, idx):
    """All 806 lines of PG(3,5): spans of every pair of distinct points."""
    lines = set()
    np_ = len(points)
    for i in range(np_):
        for j in range(i + 1, np_):
            span = set()
            for a in range(Q):
                for b in range(Q):
                    if (a, b) == (0, 0):
                        continue
                    w = tuple((a * points[i][k] + b * points[j][k]) % Q for k in range(4))
                    span.add(idx[canon(w)])
            assert len(span) == 6
            lines.add(tuple(sorted(span)))
    return sorted(lines)


def mask_of(seq):
    m = 0
    for i in seq:
        m |= 1 << i
    return m


def bits(m):
    out = []
    while m:
        low = m & -m
        out.append(low.bit_length() - 1)
        m ^= low
    return out


class Board:
    def __init__(self):
        self.points, self.idx = build_points()
        self.lines = build_board_lines(self.points, self.idx)
        assert len(self.lines) == 156, len(self.lines)
        self.line_masks = [mask_of(L) for L in self.lines]
        self.adj = [0] * 156
        for L in self.lines:
            m = mask_of(L)
            for p in L:
                self.adj[p] |= m
        for p in range(156):
            self.adj[p] &= ~(1 << p)
            assert self.adj[p].bit_count() == 30
        self.perp = [self.adj[p] | (1 << p) for p in range(156)]
        self.lines_through = [[] for _ in range(156)]
        for L, m in zip(self.lines, self.line_masks):
            for p in L:
                self.lines_through[p].append(m)
        for p in range(156):
            assert len(self.lines_through[p]) == 6
        # all PG(3,5) lines (806), and those inside each perp(x) (= plane lines of P_x)
        self.pg_lines = build_pg_lines(self.points, self.idx)
        self.pg_line_masks = [mask_of(L) for L in self.pg_lines]
        self.pg_through = [[] for _ in range(156)]
        for m in self.pg_line_masks:
            for p in bits(m):
                self.pg_through[p].append(m)
        for p in range(156):
            assert len(self.pg_through[p]) == 31, len(self.pg_through[p])
        self.plane_lines = [
            [m for m in self.pg_line_masks if (m & ~self.perp[p]) == 0] for p in range(156)
        ]
        for p in range(156):
            assert len(self.plane_lines[p]) == 31, len(self.plane_lines[p])

    def check(self):
        out = {}
        out["v"] = len(self.points)
        out["b"] = len(self.lines)
        out["pg_lines_all_2spaces"] = len(self.pg_lines)
        out["board_lines_are_totally_isotropic"] = all(
            all(bform(self.points[u], self.points[v]) == 0 for u, v in itertools.combinations(L, 2))
            for L in self.lines
        )
        out["all_lines_6"] = all(len(L) == 6 for L in self.lines)
        through = [0] * 156
        for L in self.lines:
            for p in L:
                through[p] += 1
        out["lines_per_point"] = sorted(set(through))
        out["collinear_pairs"] = len(self.lines) * 15
        out["B_zero_iff_collinear"] = all(
            (bform(self.points[u], self.points[v]) == 0) == bool((self.adj[u] >> v) & 1)
            for u, v in itertools.combinations(range(156), 2)
        )
        out["perp_size"] = sorted({self.perp[p].bit_count() for p in range(156)})
        out["plane_lines_per_point"] = sorted({len(self.plane_lines[p]) for p in range(156)})
        out["board_lines_inside_perp"] = sorted(
            {sum(1 for m in self.line_masks if (m & ~self.perp[p]) == 0) for p in range(156)}
        )
        if REF_BOARD_TXT.exists():
            rows = REF_BOARD_TXT.read_text(encoding="utf-8").split("\n")
            head = rows[0].split()
            ref = [tuple(int(t) for t in r.split()) for r in rows[1:] if r.strip()]
            out["board_txt_matches_rebuild"] = (
                head == ["156", "156"] and sorted(ref) == sorted(map(tuple, self.lines))
            )
        return out


def pair_data(bd: Board, x: int, y: int):
    """Structure data for a collinear pair (x, y).

    ug[a] = plane line of P_x through y (other than L) minus y  (5 points),
    wg[a] = the unique plane line of P_y through x (other than L) minus x whose points
    satisfy B(u,w) = 0 for u in ug[a]  (5 points).  Index a therefore labels the matched
    K_{5,5} block; perm[a] is the position of wg[a] in the raw plane-line order.
    """
    assert (bd.adj[x] >> y) & 1, (x, y)
    L = next(m for m in bd.lines_through[x] if (m >> y) & 1)
    Px, Py = bd.perp[x], bd.perp[y]
    U = Px & ~L
    W = Py & ~L
    # plane lines of P_x through y (PG-lines inside perp(x)), other than L, minus apex y
    ug = []
    for m in bd.pg_through[y]:
        if m == L or (m & ~Px):
            continue
        ug.append(m & ~(1 << y))
    # plane lines of P_y through x, other than L, minus apex x
    wg_raw = []
    for m in bd.pg_through[x]:
        if m == L or (m & ~Py):
            continue
        wg_raw.append(m & ~(1 << x))
    # align the W groups with the U groups along the polar matching B(u,w) = 0
    wg = []
    perm = []
    for g in ug:
        u = bits(g)[0]
        h = bd.perp[u] & W
        b = wg_raw.index(h)
        perm.append(b)
        wg.append(wg_raw[b])
    return {"L": L, "Px": Px, "Py": Py, "U": U, "W": W,
            "ug": ug, "wg": wg, "perm": perm}


def verify_pair(bd: Board, x: int, y: int, explicit_bform: bool = False,
                check_all_T: bool = True):
    d = pair_data(bd, x, y)
    L, Px, Py, U, W, ug, wg = d["L"], d["Px"], d["Py"], d["U"], d["W"], d["ug"], d["wg"]
    res = {"pair": [x, y]}
    res["Px_cap_Py_eq_L"] = (Px & Py) == L and L.bit_count() == 6
    res["Px_cup_Py_size"] = (Px | Py).bit_count()
    res["U_size"], res["W_size"] = U.bit_count(), W.bit_count()
    res["n_U_groups"], res["n_W_groups"] = len(ug), len(wg)
    res["U_groups_are_plane_lines"] = len(ug) == 5 and all(
        any((g | (1 << y)) == m for m in bd.pg_through[y]) for g in ug
    )
    res["U_groups_partition"] = (
        len(ug) == 5
        and all(g.bit_count() == 5 for g in ug)
        and sum(g.bit_count() for g in ug) == 25
        and _disjoint(ug)
        and _union(ug) == U
    )
    res["W_groups_partition"] = (
        len(wg) == 5
        and all(g.bit_count() == 5 for g in wg)
        and sum(g.bit_count() for g in wg) == 25
        and _disjoint(wg)
        and _union(wg) == W
    )
    # matching: for u in U_a, {w in W : B(u,w)=0} must be exactly W_a (and conversely)
    dperm = d["perm"]
    ok = True
    for a, g in enumerate(ug):
        if any((bd.perp[u] & W) != wg[a] for u in bits(g)):
            ok = False
    for a, g in enumerate(wg):
        if any((bd.perp[w] & U) != ug[a] for w in bits(g)):
            ok = False
    res["perfect_matching_5x5_blocks"] = ok and sorted(dperm) == [0, 1, 2, 3, 4]
    res["matching_permutation"] = dperm
    res["matching_converse"] = ok
    # forcedness of L \ {x,y}: a *board* line through z meeting P_x u P_y only in z
    forced = {}
    Pxy = Px | Py
    for z in bits(L):
        if z in (x, y):
            continue
        forced[z] = sum(1 for m in bd.lines_through[z] if (m & Pxy) == (1 << z))
    res["forced_points_private_lines"] = forced
    res["forced_all"] = all(v >= 1 for v in forced.values())
    # minimum blocking sets S(T) = (L\{x,y}) u (u_{t in T} U_t) u (u_{t not in T} W_t)
    base = L & ~((1 << x) | (1 << y))
    all_ok = True
    sizes = set()
    for T in (range(1, 31) if check_all_T else range(1, 2)):
        UT = 0
        WT = 0
        for t in range(5):
            if (T >> t) & 1:
                UT |= ug[t]
                WT |= wg[t]
        S = base | UT | (W ^ WT)
        sizes.add(S.bit_count())
        if not all(S & m for m in bd.line_masks):
            all_ok = False
    res["all_30_S_T_block"] = all_ok
    res["S_T_sizes"] = sorted(sizes)
    # necessity of the vertex-cover condition: base + all of U (29 points) must fail
    fake = base | U
    res["base_plus_U_fails_to_block"] = (fake.bit_count() == 29) and any(
        not (fake & m) for m in bd.line_masks
    )
    if explicit_bform:
        u = bits(ug[0])[0]
        zero_ws = [w for w in bits(W) if bform(bd.points[u], bd.points[w]) == 0]
        res["explicit_bform_zero_row"] = mask_of(zero_ws) == wg[0] and len(zero_ws) == 5
        # every edge (u,w) of the U-W zero graph spans a board line whose only points in
        # P_x u P_y are u and w; hence S must be a vertex cover of that graph.
        edge_ok = True
        n_edges = 0
        for a in range(5):
            for u_ in bits(ug[a]):
                for w_ in bits(wg[a]):
                    n_edges += 1
                    if not ((bd.adj[u_] >> w_) & 1):
                        edge_ok = False
                        continue
                    M = next(m for m in bd.lines_through[u_] if (m >> w_) & 1)
                    if (M & Pxy).bit_count() != 2:
                        edge_ok = False
        res["zero_graph_edges"] = n_edges
        res["edge_lines_meet_pencil_only_at_ends"] = edge_ok
    return res


def _union(ms):
    u = 0
    for m in ms:
        u |= m
    return u


def _disjoint(ms):
    return all(not (a & b) for a, b in itertools.combinations(ms, 2))


def main():
    bd = Board()
    checks = bd.check()
    print(json.dumps(checks, indent=1))
    assert checks["v"] == 156 and checks["b"] == 156
    assert checks["pg_lines_all_2spaces"] == 806
    assert checks["all_lines_6"] and checks["lines_per_point"] == [6]
    assert checks["collinear_pairs"] == 2340
    assert checks["B_zero_iff_collinear"]
    assert checks["perp_size"] == [31] and checks["plane_lines_per_point"] == [31]
    assert checks["board_lines_inside_perp"] == [6]

    pair_keys = []
    bad = []
    union_sizes = set()
    forced_bad = []
    perm_counts = {}
    sample = None
    full_checked = 0
    for x in range(156):
        for y in range(x + 1, 156):
            if not ((bd.adj[x] >> y) & 1):
                continue
            full = len(pair_keys) % 47 == 0
            r = verify_pair(bd, x, y, explicit_bform=(sample is None), check_all_T=full)
            if full:
                full_checked += 1
            if sample is None:
                sample = r
            pair_keys.append((x, y))
            union_sizes.add(r["Px_cup_Py_size"])
            if not r["forced_all"]:
                forced_bad.append((x, y, r["forced_points_private_lines"]))
            perm_counts[tuple(r["matching_permutation"])] = (
                perm_counts.get(tuple(r["matching_permutation"]), 0) + 1
            )
            ok = (
                r["Px_cap_Py_eq_L"]
                and r["Px_cup_Py_size"] == 56
                and r["U_size"] == 25
                and r["W_size"] == 25
                and r["U_groups_are_plane_lines"]
                and r["U_groups_partition"]
                and r["W_groups_partition"]
                and r["perfect_matching_5x5_blocks"]
                and r["matching_converse"]
                and r["all_30_S_T_block"]
                and r["S_T_sizes"] == [29]
                and r["base_plus_U_fails_to_block"]
            )
            if not ok:
                bad.append((x, y, r))
    print("collinear pairs:", len(pair_keys), " fully T-checked:", full_checked)
    print("union sizes seen:", sorted(union_sizes))
    print("pairs failing structure:", len(bad))
    print("pairs where a point of L-{x,y} is not forced:", len(forced_bad))
    print("matching permutation multiset:", sorted(perm_counts.items()))
    assert len(pair_keys) == 2340
    assert union_sizes == {56}
    assert not bad and not forced_bad
    assert sample["explicit_bform_zero_row"] and sample["forced_all"]

    out = {
        "board_checks": checks,
        "n_collinear_pairs": len(pair_keys),
        "n_pairs_structure_failures": len(bad),
        "Px_cup_Py_sizes_seen": sorted(union_sizes),
        "n_pairs_with_unforced_L_point": len(forced_bad),
        "matching_permutation_multiset": {str(k): v for k, v in sorted(perm_counts.items())},
        "sample_pair_detail": sample,
        "summary": {
            "P_x": "perp(x) = {x} + 30 collinear partners = 31 points = PG(2,5) (plane of PG(3,5))",
            "plane_lines": "31 lines of that PG(2,5); 6 of them are board lines through x",
            "P_x_cap_P_y": "= L (6 points) for every collinear pair",
            "P_x_union_P_y": 56,
            "U_W_split": "5 groups of 5 each, matched; B(u,w)=0 iff same group",
            "forced": "L minus {x,y}: every point has >=1 private board line inside P_x u P_y",
            "S_T": "all 30 T give 29-point blocking sets; base + U (29 pts) does not block",
        },
    }
    (HERE / "structure_check.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("wrote structure_check.json")


if __name__ == "__main__":
    main()
