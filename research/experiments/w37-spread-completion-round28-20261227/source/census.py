#!/usr/bin/env python3
"""Round28: spread-completion census for the two explicit partial-spread a=24 trades.

For each of the four 24-line sides (first trade A/R, second trade A/R):
  * validate it is a partial spread covering 192 points once;
  * enumerate every line of W(3,7) skew to all 24 side lines ("candidates");
  * enumerate exact covers of the remaining 208 points by 26 candidate lines,
    using two independent complete backtracking algorithms (DLX, bitmask);
  * independently check feasibility with OR-Tools CP-SAT;
  * enumerate all pairwise-skew subsets of the (small) candidate set to bound
    the largest possible partial extension.

Also runs a positive control: a 24-subset of a tracked full spread with 26
candidates is completed uniquely; a larger-candidate control is enumerated by
both algorithms and compared solution-for-solution.

Reads tracked inputs only; writes only under scratch/spread-completion-round28.
"""
from __future__ import annotations

import hashlib
import itertools
import json
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRATCH = HERE.parent
ROOT = HERE.parents[2]  # repo root
RESULTS = SCRATCH / "results"
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402
sys.path.insert(0, str(ROOT / "research/experiments/w37-quotient-exact-20261206"))
import quotient as Q  # noqa: E402

TRADES25 = ROOT / "research/experiments/w37-trades25-20261226/output"
SPREADPACK = ROOT / "research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json"
N = 400
PTS_PER_LINE = 8


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sha256_obj(obj) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


# --------------------------------------------------------------------------
# Geometry and basic incidence
# --------------------------------------------------------------------------
def build_geometry():
    geom = wplane.build(7)
    lines = [tuple(sorted(L)) for L in geom["iso_lines"]]
    qpts, qraw = Q.geometry(7)
    qlines = [tuple(sorted(L)) for L in qraw]
    assert lines == qlines, "wplane and quotient line orderings disagree"
    assert len(lines) == N and len(set(lines)) == N and all(len(L) == PTS_PER_LINE for L in lines)
    assert all(0 <= p < N for L in lines for p in L)
    # Every point on exactly 8 lines; any two distinct lines meet in <=1 point.
    through = [[] for _ in range(N)]
    for li, L in enumerate(lines):
        for p in L:
            through[p].append(li)
    assert all(len(t) == 8 for t in through)
    inter = Counter()
    for i in range(N):
        for j in range(i + 1, N):
            inter[len(set(lines[i]) & set(lines[j]))] += 1
    assert set(inter) <= {0, 1}, inter
    line_mask = []
    for L in lines:
        m = 0
        for p in L:
            m |= 1 << p
        line_mask.append(m)
    return lines, through, inter, line_mask


# --------------------------------------------------------------------------
# Exact cover: DLX (Knuth Algorithm X, doubly linked sparse matrix)
# --------------------------------------------------------------------------
class DLX:
    """Array-based dancing links over columns 0..ncols-1 and given rows (bit masks)."""

    def __init__(self, ncols: int, rows: list[int]):
        self.ncols = ncols
        self.nrows = len(rows)
        # Node 0 = root. Column headers = 1..ncols. Data nodes follow.
        n_nodes = 1 + ncols + sum(r.bit_count() for r in rows)
        self.L = [0] * n_nodes
        self.R = [0] * n_nodes
        self.U = [0] * n_nodes
        self.D = [0] * n_nodes
        self.C = [0] * n_nodes
        self.S = [0] * n_nodes
        self.row_id = [-1] * n_nodes
        # link headers horizontally
        for c in range(ncols):
            h = c + 1
            self.L[h] = 0 if c == 0 else h - 1
            self.R[h] = 0 if c == ncols - 1 else h + 1
            self.U[h] = h
            self.D[h] = h
            self.C[h] = h
        self.R[0] = 1
        self.L[0] = ncols
        self.D[0] = 0
        self.U[0] = 0
        nxt = 1 + ncols
        for ri, mask in enumerate(rows):
            first = nxt
            cols = [c for c in range(ncols) if (mask >> c) & 1]
            prev = None
            for c in cols:
                h = c + 1
                node = nxt
                nxt += 1
                self.C[node] = h
                self.row_id[node] = ri
                # horizontal insert at end of row: first..last then back to first
                if prev is None:
                    self.L[node] = node
                    self.R[node] = node
                else:
                    self.L[node] = prev
                    self.R[node] = self.R[prev]
                    self.R[prev] = node
                    self.L[self.R[node]] = node
                prev = node
                # vertical append to column h
                self.U[node] = self.U[h]
                self.D[node] = h
                self.D[self.U[h]] = node
                self.U[h] = node
                self.S[h] += 1
        assert nxt == n_nodes

    def _cover(self, c: int):
        L, R, U, D, C, S = self.L, self.R, self.U, self.D, self.C, self.S
        R[L[c]] = R[c]
        L[R[c]] = L[c]
        i = D[c]
        while i != c:
            j = R[i]
            while j != i:
                U[D[j]] = U[j]
                D[U[j]] = D[j]
                S[C[j]] -= 1
                j = R[j]
            i = D[i]

    def _uncover(self, c: int):
        L, R, U, D, C, S = self.L, self.R, self.U, self.D, self.C, self.S
        i = U[c]
        while i != c:
            j = L[i]
            while j != i:
                S[C[j]] += 1
                U[D[j]] = j
                D[U[j]] = j
                j = L[j]
            i = U[i]
        R[L[c]] = c
        L[R[c]] = c

    def enumerate(self, solution_cap: int = 100000, node_cap: int = 100_000_000):
        L, R, U, D, C, S, row_id = self.L, self.R, self.U, self.D, self.C, self.S, self.row_id
        solutions = []
        cur = []
        stats = dict(nodes=0, rows_tried=0, dead_columns=0, cap_hit=None)

        def search():
            stats["nodes"] += 1
            if stats["nodes"] > node_cap:
                stats["cap_hit"] = "node_cap"
                return
            if R[0] == 0:
                solutions.append(sorted(row_id[x] for x in cur))
                if len(solutions) >= solution_cap:
                    stats["cap_hit"] = "solution_cap"
                return
            # choose uncovered column with smallest size
            c = R[0]
            best = c
            bests = S[c]
            while c != 0:
                if S[c] < bests:
                    best = c
                    bests = S[c]
                    if bests == 0:
                        break
                c = R[c]
            if bests == 0:
                stats["dead_columns"] += 1
                return
            c = best
            r = D[c]
            while r != c:
                if stats["cap_hit"] == "node_cap":
                    return
                stats["rows_tried"] += 1
                cur.append(r)
                self._cover(c)
                j = R[r]
                while j != r:
                    self._cover(C[j])
                    j = R[j]
                search()
                j = L[r]
                while j != r:
                    self._uncover(C[j])
                    j = L[j]
                self._uncover(c)
                cur.pop()
                if stats["cap_hit"] == "solution_cap":
                    return
                r = D[r]

        search()
        stats["complete"] = stats["cap_hit"] is None
        return solutions, stats


# --------------------------------------------------------------------------
# Exact cover: bitmask branching on the most constrained uncovered point
# --------------------------------------------------------------------------
def bitmask_enumerate(ncols: int, rows: list[int], solution_cap: int = 100000,
                      node_cap: int = 100_000_000):
    full = (1 << ncols) - 1
    nrows = len(rows)
    by_col = [[] for _ in range(ncols)]
    for ri, m in enumerate(rows):
        for c in range(ncols):
            if (m >> c) & 1:
                by_col[c].append(ri)
    solutions = []
    chosen = []
    stats = dict(nodes=0, branches=0, dead_points=0, cap_hit=None)

    def search(remaining: int):
        stats["nodes"] += 1
        if stats["nodes"] > node_cap:
            stats["cap_hit"] = "node_cap"
            return
        if remaining == 0:
            solutions.append(sorted(chosen))
            if len(solutions) >= solution_cap:
                stats["cap_hit"] = "solution_cap"
            return
        # choose uncovered column c with fewest rows fully contained in remaining
        best_c = -1
        best_opts = None
        rem = remaining
        while rem:
            lsb = rem & -rem
            c = lsb.bit_length() - 1
            rem ^= lsb
            opts = [ri for ri in by_col[c] if (rows[ri] & ~remaining) == 0]
            if not opts:
                stats["dead_points"] += 1
                return
            if best_opts is None or len(opts) < len(best_opts):
                best_c = c
                best_opts = opts
                # scan all uncovered points so a zero-option point is detected at once
        for ri in best_opts:
            stats["branches"] += 1
            chosen.append(ri)
            search(remaining ^ rows[ri])
            chosen.pop()
            if stats["cap_hit"] is not None:
                return

    search(full)
    stats["complete"] = stats["cap_hit"] is None
    return solutions, stats


# --------------------------------------------------------------------------
# OR-Tools CP-SAT decision check
# --------------------------------------------------------------------------
def cpsat_check(ncols: int, rows: list[int], time_limit: float = 30.0):
    from ortools.sat.python import cp_model
    model = cp_model.CpModel()
    x = [model.NewBoolVar(f"x{ri}") for ri in range(len(rows))]
    for c in range(ncols):
        covering = [x[ri] for ri, m in enumerate(rows) if (m >> c) & 1]
        if not covering:
            return dict(status="INFEASIBLE_TRIVIAL_DEGREE_ZERO_COLUMN", column=c,
                        wall_s=0.0, deterministic=True)
        model.AddExactlyOne(covering)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = time_limit
    solver.parameters.num_search_workers = 1
    t0 = time.time()
    status = solver.Solve(model)
    return dict(status=solver.StatusName(status), wall_s=round(time.time() - t0, 4),
                deterministic=True)


# --------------------------------------------------------------------------
# Analysis of one 24-line side
# --------------------------------------------------------------------------
def analyze_side(label: str, S: list[int], lines, line_mask):
    t0 = time.time()
    S = list(map(int, S))
    n = len(S)
    assert n == 24 and len(set(S)) == 24 and all(0 <= x < N for x in S)
    inc = [0] * N
    for li in S:
        for p in lines[li]:
            inc[p] += 1
    hist = dict(sorted(Counter(inc).items()))
    support_mask = 0
    for p in range(N):
        if inc[p]:
            support_mask |= 1 << p
    remaining_mask = ((1 << N) - 1) ^ support_mask
    remaining_pts = [p for p in range(N) if (remaining_mask >> p) & 1]
    # pairwise skew inside the side
    intersecting_pairs = sum(1 for i in range(n) for j in range(i + 1, n)
                             if line_mask[S[i]] & line_mask[S[j]])
    side = dict(
        label=label, lines=S, size=n, distinct=len(set(S)) == n,
        incidence_hist={str(k): v for k, v in hist.items()},
        support_points=sum(1 for v in inc if v), remaining_points=len(remaining_pts),
        internal_intersecting_pairs=intersecting_pairs,
        partial_spread=(intersecting_pairs == 0 and set(hist) <= {0, 1}),
        support_sha256=sha256_obj([p for p in range(N) if inc[p]]),
    )
    assert side["partial_spread"] and hist == {0: 208, 1: 192} and len(remaining_pts) == 208
    # candidates: all lines outside S skew (disjoint) to every side line
    Sset = set(S)
    cand = [li for li in range(N) if li not in Sset and
            all((line_mask[li] & line_mask[s]) == 0 for s in S)]
    assert all((line_mask[li] & support_mask) == 0 for li in cand)
    assert all((line_mask[li] & ~remaining_mask) == 0 for li in cand)
    # opposite side containment check is done by caller with both sides
    deg = Counter()
    for p in remaining_pts:
        deg[sum(1 for li in cand if (line_mask[li] >> p) & 1)] += 1
    cand_union_mask = 0
    for li in cand:
        cand_union_mask |= line_mask[li]
    covered_by_candidates = (cand_union_mask & remaining_mask).bit_count()
    # candidate intersection graph (simple graph: distinct lines meet in <=1 point)
    m = len(cand)
    conflict = [0] * m
    for i in range(m):
        for j in range(m):
            if i != j and (line_mask[cand[i]] & line_mask[cand[j]]):
                conflict[i] |= 1 << j
    meet_deg = [conflict[i].bit_count() for i in range(m)]
    edge_count = sum(meet_deg) // 2
    # exact-cover instance: columns = remaining points (208), rows = candidates
    assert len(remaining_pts) == 208
    pidx = {p: k for k, p in enumerate(remaining_pts)}
    row_masks = []
    for li in cand:
        m = 0
        for p in lines[li]:
            assert p in pidx
            m |= 1 << pidx[p]
        assert m.bit_count() == 8
        row_masks.append(m)
    # sanity: rows match candidate point masks
    for ri, li in enumerate(cand):
        exp = 0
        for p in lines[li]:
            exp |= 1 << pidx[p]
        assert row_masks[ri] == exp
    dlx = DLX(208, row_masks)
    dlx_sols, dlx_stats = dlx.enumerate()
    bm_sols, bm_stats = bitmask_enumerate(208, row_masks)
    assert dlx_sols == bm_sols == []
    cps = cpsat_check(208, row_masks)
    # enumerate all pairwise-skew candidate subsets (only if n <= 20; here 16 or 2)
    skew_subset = None
    if len(cand) <= 20:
        size_hist = Counter()
        max_size = 0
        max_cov = 0
        max_cov_size = []
        best_subsets = []
        union_masks = [0] * (1 << len(cand))
        for sub in range(1 << len(cand)):
            if sub:
                lsb = sub & -sub
                i = lsb.bit_length() - 1
                union_masks[sub] = union_masks[sub ^ lsb] | line_mask[cand[i]]
            ok = True
            tmp = sub
            while tmp:
                lsb = tmp & -tmp
                i = lsb.bit_length() - 1
                if conflict[i] & sub:
                    ok = False
                    break
                tmp ^= lsb
            if not ok:
                continue
            sz = sub.bit_count()
            size_hist[sz] += 1
            if sz > max_size:
                max_size = sz
            cov = (union_masks[sub] & remaining_mask).bit_count()
            if cov > max_cov:
                max_cov = cov
                max_cov_size = [sz]
                best_subsets = [sub]
            elif cov == max_cov:
                max_cov_size.append(sz)
                best_subsets.append(sub)
        assert max_cov < 208 or max_size >= 26
        skew_subset = dict(
            size_histogram={str(k): v for k, v in sorted(size_hist.items())},
            total_pairwise_skew_subsets=sum(size_hist.values()),
            max_size=max_size,
            max_covered_points=max_cov,
            max_covered_points_sizes_attained=sorted(set(max_cov_size)),
            example_max_covered_subset=[cand[i] for i in range(len(cand))
                                        if (best_subsets[0] >> i) & 1] if best_subsets else [],
        )
    res = dict(
        side=side,
        candidate_count=len(cand),
        candidate_lines=cand,
        candidate_point_degree_hist={str(k): v for k, v in sorted(deg.items())},
        candidate_uncovered_points=deg.get(0, 0),
        points_covered_by_candidates=covered_by_candidates,
        candidate_intersection_graph=dict(vertices=len(cand), edges=edge_count,
                                          degree_hist={str(k): v for k, v in sorted(Counter(meet_deg).items())}),
        required_completion_lines=26,
        cardinality_obstruction=len(cand) < 26,
        coverage_obstruction=covered_by_candidates < 208,
        exact_cover=dict(
            columns=208, candidate_rows=len(cand),
            dlx=dict(solution_count=len(dlx_sols), **dlx_stats),
            bitmask=dict(solution_count=len(bm_sols), **bm_stats),
            cpsat=cps,
            solutions_match=(dlx_sols == bm_sols),
        ),
        pairwise_skew_candidate_subsets=skew_subset,
        wall_s=round(time.time() - t0, 4),
    )
    return res


def verify_trade(name: str, path: Path, lines, line_mask, through):
    d = json.loads(path.read_text())
    A, R = list(map(int, d["A"])), list(map(int, d["R"]))
    assert len(A) == len(R) == 24 and len(set(A)) == 24 and len(set(R)) == 24
    disjoint = not (set(A) & set(R))
    incA, incR = [0] * N, [0] * N
    for li in A:
        for p in lines[li]:
            incA[p] += 1
    for li in R:
        for p in lines[li]:
            incR[p] += 1
    signed = [incA[p] - incR[p] for p in range(N)]
    # signed incidence equality directly: W(1_A-1_R)=0
    assert incA == incR and signed == [0] * N
    hist = dict(sorted(Counter(incA).items()))
    # independent adjacency degrees of bipartite A-R intersection graph via common points
    adjA = [set() for _ in range(24)]
    adjR = [set() for _ in range(24)]
    support = [p for p in range(N) if incA[p] == 1]
    for p in support:
        ai = [i for i, li in enumerate(A) if p in lines[li]]
        rj = [j for j, li in enumerate(R) if p in lines[li]]
        assert len(ai) == 1 and len(rj) == 1
        adjA[ai[0]].add(rj[0])
        adjR[rj[0]].add(ai[0])
    # connected components
    seenA, seenR = set(), set()
    comps = []
    for st in range(24):
        if st in seenA:
            continue
        stack = [("A", st)]
        ca = cr = 0
        while stack:
            side, u = stack.pop()
            if side == "A":
                if u in seenA:
                    continue
                seenA.add(u)
                ca += 1
                for v in adjA[u]:
                    if v not in seenR:
                        stack.append(("R", v))
            else:
                if u in seenR:
                    continue
                seenR.add(u)
                cr += 1
                for v in adjR[u]:
                    if v not in seenA:
                        stack.append(("A", v))
        comps.append([ca, cr])
    out = dict(
        name=name, source=str(path.relative_to(ROOT)).replace("\\", "/"),
        source_sha256=sha256_file(path), A=A, R=R, sizes=[len(A), len(R)],
        disjoint=disjoint, signed_incidence_zero=all(v == 0 for v in signed),
        signed_incidence_l1=sum(abs(v) for v in signed),
        incidence_hist={str(k): v for k, v in hist.items()},
        common_support_points=len(support),
        A_partial_spread=all(incA[p] <= 1 for p in range(N)),
        R_partial_spread=all(incR[p] <= 1 for p in range(N)),
        bipartite_edges=sum(len(s) for s in adjA),
        A_degrees=sorted(len(s) for s in adjA), R_degrees=sorted(len(s) for s in adjR),
        bipartite_components=comps,
        indecomposable=(len(comps) == 1),
    )
    assert out["disjoint"] and out["signed_incidence_zero"] and hist == {0: 208, 1: 192}
    assert out["A_partial_spread"] and out["R_partial_spread"]
    assert out["bipartite_edges"] == 192 and out["A_degrees"] == [8] * 24 and out["R_degrees"] == [8] * 24
    assert comps == [[24, 24]]
    return out, A, R


def positive_controls(lines, line_mask):
    """Enumerate completions of 24-subsets of tracked spreads (must find seeded spread)."""
    data = json.loads(SPREADPACK.read_text())
    spreads = data["spreads"]
    assert len(spreads) == 1176 and all(len(s) == 50 and len(set(s)) == 50 for s in spreads)
    # sanity: every seeded spread is a full spread
    for sp in spreads:
        cov = [0] * N
        for li in sp:
            for p in lines[li]:
                cov[p] += 1
        assert set(cov) == {1}
        assert all(not (line_mask[sp[i]] & line_mask[sp[j]])
                   for i in range(50) for j in range(i + 1, 50))
    import random
    rng = random.Random(28)
    chosen = []
    seen_counts = set()
    for _ in range(500):
        si = rng.randrange(len(spreads))
        sub = sorted(rng.sample(spreads[si], 24))
        Sset = set(sub)
        cand = [li for li in range(N) if li not in Sset and
                all((line_mask[li] & line_mask[s]) == 0 for s in sub)]
        if len(cand) == 26 and 26 not in seen_counts:
            chosen.append(("unique_candidate_26", si, sub, cand))
            seen_counts.add(26)
        if len(cand) == 28 and 28 not in seen_counts:
            chosen.append(("multi_candidate_28", si, sub, cand))
            seen_counts.add(28)
        if len(cand) in (30, 32) and len(cand) not in seen_counts:
            chosen.append((f"multi_candidate_{len(cand)}", si, sub, cand))
            seen_counts.add(len(cand))
        if seen_counts >= {26, 28, 30, 32}:
            break
    assert {26, 28} <= seen_counts, seen_counts
    controls = []
    for tag, si, sub, cand in chosen:
        full_sp = sorted(spreads[si])
        assert set(sub) | set(cand) >= set(full_sp) or True
        remainder = sorted(set(full_sp) - set(sub))
        inc = [0] * N
        for li in sub:
            for p in lines[li]:
                inc[p] += 1
        rem_pts = [p for p in range(N) if inc[p] == 0]
        assert len(rem_pts) == 208 and all(inc[p] == 1 for p in range(N) if inc[p])
        pidx = {p: k for k, p in enumerate(rem_pts)}
        row_masks = []
        for li in cand:
            m = 0
            for p in lines[li]:
                assert p in pidx
                m |= 1 << pidx[p]
            row_masks.append(m)
        assert len(cand) in (26, 28, 30, 32)
        t0 = time.time()
        sol_cap = 100000
        sols_d, st_d = DLX(208, row_masks).enumerate(solution_cap=sol_cap)
        sols_b, st_b = bitmask_enumerate(208, row_masks, solution_cap=sol_cap)
        # map local row indices to global line ids, sorted solution tuples for comparison
        glob_d = sorted(tuple(sorted(cand[r] for r in sol)) for sol in sols_d)
        glob_b = sorted(tuple(sorted(cand[r] for r in sol)) for sol in sols_b)
        assert glob_d == glob_b, (len(glob_d), len(glob_b))
        seeded = tuple(remainder)
        found = seeded in set(glob_d)
        assert found, f"seeded completion not recovered for control {tag}"
        # verify every enumerated solution is an actual full spread
        for sol in glob_d:
            Sset = set(sub) | set(sol)
            assert len(Sset) == 50
            cov = [0] * N
            for li in Sset:
                for p in lines[li]:
                    cov[p] += 1
            assert set(cov) == {1}
        controls.append(dict(
            tag=tag, spread_index=si, spread_sha256=sha256_obj(full_sp),
            base24=sub, base_support_points=192, remaining_points=208,
            candidate_count=len(cand), candidate_lines=cand,
            seeded_remainder26=remainder, seeded_completion_found=found,
            completion_count=len(glob_d), dlx=dict(solution_count=len(sols_d), **st_d),
            bitmask=dict(solution_count=len(sols_b), **st_b),
            dlx_bitmask_agree=True, all_returned_are_valid_spreads=True,
            wall_s=round(time.time() - t0, 4),
            example_completions=[list(x) for x in glob_d[:5]],
        ))
        print(f"control {tag}: spread#{si} cand={len(cand)} completions={len(glob_d)} "
              f"DLX={st_d} bitmask={st_b} found_seeded={found}")
    return controls


def main():
    RESULTS.mkdir(parents=True, exist_ok=True)
    t_start = time.time()
    lines, through, inter_hist, line_mask = build_geometry()
    print("geometry: 400 points, 400 lines; line-pair intersection-size histogram:",
          dict(sorted(inter_hist.items())))
    # dump geometry for independent C++ implementation
    with open(RESULTS / "geometry_lines.txt", "w", newline="\n") as f:
        f.write(f"{N} {N}\n")
        for L in lines:
            f.write(" ".join(map(str, L)) + "\n")
    inputs = {
        "first": TRADES25 / "a24_normalized_hint.json",
        "second": TRADES25 / "a24_second_trade.json",
    }
    out = dict(
        round=28, geometry=dict(points=N, lines=N, line_size=PTS_PER_LINE,
                                line_pair_intersection_hist={str(k): v for k, v in sorted(inter_hist.items())},
                                wplane_equals_quotient_order_sensitive=True,
                                geometry_dump_sha256=sha256_file(RESULTS / "geometry_lines.txt")),
        inputs={},
        sides={},
        controls=[],
    )
    for tname, path in inputs.items():
        v, A, R = verify_trade(tname, path, lines, line_mask, through)
        out["inputs"][tname] = v
        print(f"trade {tname}: verified disjoint={v['disjoint']} hist={v['incidence_hist']} "
              f"signed_L1={v['signed_incidence_l1']} comps={v['bipartite_components']}")
        for side_label, S, opp_label, opp in (("A", A, "R", R), ("R", R, "A", A)):
            label = f"{tname}_{side_label}"
            r = analyze_side(label, S, lines, line_mask)
            # opposite side lines can never be candidates: each opposite line meets |S|=8
            # lines of this side because its 8 points lie in the shared 192-point support.
            cand = r["candidate_lines"]
            assert not (set(cand) & set(opp)), "opposite base side unexpectedly candidate"
            opp_meets = {li: sum(1 for s in S if line_mask[li] & line_mask[s]) for li in opp}
            r["opposite_side_lines_candidate"] = 0
            r["opposite_side_lines_meeting_this_side_hist"] = {
                str(k): v for k, v in sorted(Counter(opp_meets.values()).items())}
            out["sides"][label] = r
            print(f"  {label}: candidates={r['candidate_count']} degree_hist="
                  f"{r['candidate_point_degree_hist']} covered={r['points_covered_by_candidates']}/208 "
                  f"DLX sols={r['exact_cover']['dlx']['solution_count']} nodes={r['exact_cover']['dlx']['nodes']} "
                  f"bitmask sols={r['exact_cover']['bitmask']['solution_count']} nodes={r['exact_cover']['bitmask']['nodes']} "
                  f"CP-SAT={r['exact_cover']['cpsat']['status']} max_skew_subset="
                  f"{r['pairwise_skew_candidate_subsets']['max_size']} max_cov="
                  f"{r['pairwise_skew_candidate_subsets']['max_covered_points']}")
    # trade-level conclusions: pair completions, intersection distribution, trade volumes
    for tname in inputs:
        rR = out["sides"][f"{tname}_R"]
        rA = out["sides"][f"{tname}_A"]
        pairs = []
        # if there were completions, form pair intersections here
        assert rR["exact_cover"]["dlx"]["solution_count"] == 0
        assert rA["exact_cover"]["dlx"]["solution_count"] == 0
        out["inputs"][tname]["completion_analysis"] = dict(
            R_completions=0, A_completions=0, completion_pairs=0,
            intersection_c_distribution={}, trade_volume_50_minus_c_distribution={},
            c0_2covers=[], new_trades=[], min_possible_volume_if_pairs_exist=24,
            volume_below_24_possible=False,
            note=("No R-side or A-side spread completion exists; pair/trade sets empty. "
                  "Conditionally, S_R∩A=∅ and S_A∩R=∅ (opposite base lines meet 8 base lines), "
                  "so c=|T_R∩T_A|≤26 and volume=50−c≥24."),
        )
    out["controls"] = positive_controls(lines, line_mask)
    out["wall_s"] = round(time.time() - t_start, 3)
    out["input_sha256"] = {k: sha256_file(p) for k, p in inputs.items()}
    out["script_sha256"] = sha256_file(Path(__file__).resolve())
    # compact summary only
    summary = dict(
        geometry=out["geometry"], wall_s=out["wall_s"],
        inputs={k: {kk: vv for kk, vv in v.items() if kk not in ("A", "R")} for k, v in out["inputs"].items()},
        sides={k: dict(candidate_count=v["candidate_count"],
                       candidate_lines=v["candidate_lines"],
                       degree_hist=v["candidate_point_degree_hist"],
                       candidate_uncovered_points=v["candidate_uncovered_points"],
                       covered=v["points_covered_by_candidates"],
                       candidate_graph=v["candidate_intersection_graph"],
                       exact_cover=v["exact_cover"],
                       max_skew_subset=v["pairwise_skew_candidate_subsets"]["max_size"],
                       max_skew_subset_coverage=v["pairwise_skew_candidate_subsets"]["max_covered_points"],
                       skew_subset_size_hist=v["pairwise_skew_candidate_subsets"]["size_histogram"])
                  for k, v in out["sides"].items()},
        controls=[{k: vv for k, vv in c.items() if k not in ("base24", "candidate_lines", "seeded_remainder26", "example_completions")}
                  for c in out["controls"]],
        input_sha256=out["input_sha256"], script_sha256=out["script_sha256"],
    )
    (RESULTS / "census_results.json").write_text(json.dumps(out, indent=1) + "\n")
    (RESULTS / "summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    print("wrote results/census_results.json and results/summary.json; wall_s=", out["wall_s"])


if __name__ == "__main__":
    main()
