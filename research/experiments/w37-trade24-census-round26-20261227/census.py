#!/usr/bin/env python3
"""Independent fixed-union exact-cover census for the explicit W(3,7) a=24 trades.

Scratch-only (task-117, round26).  Reads tracked geometry/inputs read-only.

For each explicit partial-spread a=24 trade (A24,R24):
  * verify both sides from quotient.geometry(7) and independently with common.verify;
  * U24 = union of the 192 points on R24 (equals union on A24);
  * enumerate all isotropic lines fully contained in U24;
  * enumerate ALL exact covers of U24 by 24 contained, pairwise-disjoint lines
    using (i) Knuth DLX / Algorithm X and (ii) an independent bitmask Algorithm X;
  * every unordered pair of distinct partitions gives a reduced incidence trade
    P=B_i\\B_j, N=B_j\\B_i; validate and count distinct partitions/trades;
  * for every r in R24, set U23=U24\\points(r) (184 points), enumerate all
    contained lines and ALL exact covers of U23 by 23 disjoint contained lines;
    compare with the known R24\\{r}; any additional solution gives a partial-spread
    trade of size <=23.

All limits/caps are recorded explicitly.  No capped run is reported as complete.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
from collections import Counter, deque
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import common  # noqa: E402  (byte-identical copy of tracked round21 common.py)

TRADES25 = ROOT / "research/experiments/w37-trades25-20261226/output"
ROUND22 = ROOT / "research/experiments/w37-partial-a20-norm-round22-20261227"

# Primary task-117 targets: the two independent explicit a24 pairs in tracked
# w37-trades25 outputs.  A third tracked pair is an explicitly documented
# symplectic-transvection conjugate of the first; it is run only as a control.
SOURCES = [
    dict(name="first", kind="primary", path=TRADES25 / "a24_normalized_hint.json",
         prior=TRADES25 / "a24_first_decompositions.json",
         provenance="tracked w37-trades25 output a24_normalized_hint.json"),
    dict(name="second", kind="primary", path=TRADES25 / "a24_second_trade.json",
         prior=TRADES25 / "a24_second_decompositions.json",
         provenance="tracked w37-trades25 output a24_second_trade.json (round8)"),
    dict(name="first_conjugated", kind="control", path=ROUND22 / "a24_hint_normalized.json",
         prior=None,
         provenance="tracked round22 a24_hint_normalized.json; documented as transvection word [2] image of first"),
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def mask_of_points(points) -> int:
    m = 0
    for p in points:
        m |= 1 << int(p)
    return m


def mask_to_list(m: int) -> list[int]:
    out = []
    while m:
        lb = m & -m
        out.append(lb.bit_length() - 1)
        m ^= lb
    return out


# --------------------------------------------------------------------------
# Geometry and certificates
# --------------------------------------------------------------------------

def load_geometry():
    pts, lines, through, pop = common.get_geom()
    assert len(pts) == 400 and len(lines) == 400
    assert all(len(L) == 8 and len(set(L)) == 8 for L in lines)
    full = (1 << 400) - 1
    point_masks = [1 << p for p in range(400)]
    line_masks = [mask_of_points(L) for L in lines]
    assert len(set(line_masks)) == 400
    # Geo check: every line is isotropic and every isotropic line is present.
    # common.get_geom already verifies each point is on 8 lines and each pair of
    # points determines at most one listed line; check pairwise intersection <=1.
    inter_gt1 = 0
    for i in range(400):
        mi = line_masks[i]
        for j in range(i + 1, 400):
            if (mi & line_masks[j]).bit_count() > 1:
                inter_gt1 += 1
    assert inter_gt1 == 0
    return dict(pts=pts, lines=lines, through=through, point_of_pair=pop,
                full=full, line_masks=line_masks, inter_gt1=inter_gt1)


def pb(x) -> int:
    return x.bit_count()


def manual_verify(S, T, lines, label="", expect_partial=True):
    """Independent-from-common certificate audit on the incidence data."""
    S, T = sorted(map(int, S)), sorted(map(int, T))
    checks = {}
    checks["A_distinct_in_range"] = len(set(S)) == len(S) and all(0 <= x < 400 for x in S)
    checks["R_distinct_in_range"] = len(set(T)) == len(T) and all(0 <= x < 400 for x in T)
    checks["equal_sizes"] = len(S) == len(T)
    checks["disjoint"] = not (set(S) & set(T))
    incS = [0] * 400
    incT = [0] * 400
    for l in S:
        assert len(lines[l]) == 8 and len(set(lines[l])) == 8
        for p in lines[l]:
            incS[p] += 1
    for l in T:
        assert len(lines[l]) == 8 and len(set(lines[l])) == 8
        for p in lines[l]:
            incT[p] += 1
    checks["equal_point_incidence"] = incS == incT
    checks["S_partial_spread"] = max(incS, default=0) <= 1
    checks["T_partial_spread"] = max(incT, default=0) <= 1
    # Explicit pairwise-skew checks (do not infer only from histograms).
    pair_bad_S = 0
    for i in range(len(S)):
        li = set(lines[S[i]])
        for j in range(i + 1, len(S)):
            if li & set(lines[S[j]]):
                pair_bad_S += 1
    pair_bad_T = 0
    for i in range(len(T)):
        li = set(lines[T[i]])
        for j in range(i + 1, len(T)):
            if li & set(lines[T[j]]):
                pair_bad_T += 1
    checks["S_pairwise_skew"] = pair_bad_S == 0
    checks["T_pairwise_skew"] = pair_bad_T == 0
    checks["S_covers_support_once"] = all(incS[p] == 1 for p in range(400) if incS[p])
    checks["T_covers_support_once"] = all(incT[p] == 1 for p in range(400) if incT[p])
    hist = {str(k): v for k, v in sorted(Counter(incS).items())}
    support = [p for p in range(400) if incS[p]]
    checks["support_equals_8_times_size"] = len(support) == 8 * len(S)
    checks["partial"] = max(incS, default=0) <= 1
    checks["disjoint_sides_cover_disjoint_point_loads"] = not (
        set(p for p in range(400) if incS[p]) & set(p for p in range(400) if incT[p])
    ) if not checks["disjoint"] else True
    out = dict(
        label=label,
        sizes=[len(S), len(T)],
        a=len(S),
        hist=hist,
        support_size=len(support),
        ok=all(checks.values()),
        partial=checks["partial"],
        checks=checks,
        pair_intersection_counts=dict(bad_S=pair_bad_S, bad_T=pair_bad_T),
    )
    return out, incS, incT, support


def bipartite_structure(S, T, lines, incS, incT):
    """Intersection bipartite graph between the two sides and its components."""
    S, T = sorted(S), sorted(T)
    adjS = [set() for _ in S]
    adjT = [set() for _ in T]
    for p in range(400):
        if incS[p] and incT[p]:
            for i, l in enumerate(S):
                if p in lines[l]:
                    for j, m in enumerate(T):
                        if p in lines[m] and m != l:
                            adjS[i].add(j)
                            adjT[j].add(i)
    # If sides share no lines, every common point gives a unique bipartite edge.
    seenS, seenT, comps = set(), set(), []
    for st in range(len(S)):
        if st in seenS:
            continue
        q = deque([("S", st)])
        seenS.add(st)
        cs = ct = 0
        while q:
            side, u = q.popleft()
            if side == "S":
                cs += 1
                for v in adjS[u]:
                    if v not in seenT:
                        seenT.add(v)
                        q.append(("T", v))
            else:
                ct += 1
                for v in adjT[u]:
                    if v not in seenS:
                        seenS.add(v)
                        q.append(("S", v))
        comps.append([cs, ct])
    # Some sides may have isolated vertices (no intersection with other side);
    # include them as components for completeness.
    for i in range(len(S)):
        if i not in seenS:
            seenS.add(i)
            comps.append([1, 0])
    for j in range(len(T)):
        if j not in seenT:
            seenT.add(j)
            comps.append([0, 1])
    return dict(
        degree_S=sorted(len(x) for x in adjS),
        degree_T=sorted(len(x) for x in adjT),
        edges=sum(len(x) for x in adjS),
        components=comps,
        indecomposable=(len(comps) == 1),
    )


# --------------------------------------------------------------------------
# Exact cover (i): Knuth Dancing Links / Algorithm X
# --------------------------------------------------------------------------

class LimitReached(Exception):
    pass


def dlx_exact_cover(U_mask, contained, lines, *, max_seconds=1800.0,
                    max_solutions=200000, max_nodes=100_000_000,
                    checkpoint_path=None, checkpoint_interval=1000000,
                    label="", verbose=True):
    """Enumerate exact covers of U_mask by rows from `contained` with DLX.

    Every candidate line is entirely inside U_mask.  Columns are the points of
    U_mask; rows are candidate lines.  Choosing a set of rows covering each
    point exactly once is exactly a partition of U_mask into pairwise-disjoint
    contained lines.  Returns all such partitions (sorted row-id tuples).
    """
    t0 = time.perf_counter()
    columns = mask_to_list(U_mask)
    col_index = {p: i for i, p in enumerate(columns)}
    rows = []
    row_lineid = []
    for l in contained:
        pts = lines[l]
        if any(not ((U_mask >> p) & 1) for p in pts):
            raise AssertionError("row not contained in U")
        rows.append([col_index[p] for p in sorted(pts)])
        row_lineid.append(int(l))
    ncols = len(columns)
    nrows = len(rows)
    total_nodes = 1 + ncols + sum(len(r) for r in rows)
    U = [0] * total_nodes
    D = [0] * total_nodes
    L = [0] * total_nodes
    R = [0] * total_nodes
    C = [0] * total_nodes
    S = [0] * total_nodes
    rowid = [-1] * total_nodes
    root = 0
    for j in range(1, ncols + 1):
        C[j] = j
        S[j] = 0
        U[j] = D[j] = j
        L[j] = j - 1 if j > 1 else root
        R[j] = j + 1 if j < ncols else root
    R[root] = 1 if ncols else root
    L[root] = ncols if ncols else root
    nxt = ncols + 1
    for ri, rowcols in enumerate(rows):
        nodes = []
        for col0 in rowcols:
            j = col0 + 1
            node = nxt
            nxt += 1
            C[node] = j
            rowid[node] = row_lineid[ri]
            U[node] = U[j]
            D[node] = j
            D[U[j]] = node
            U[j] = node
            S[j] += 1
            nodes.append(node)
        k = len(nodes)
        assert k == 8
        for t, node in enumerate(nodes):
            L[node] = nodes[(t - 1) % k]
            R[node] = nodes[(t + 1) % k]
    assert nxt == total_nodes
    solutions = []
    chosen = []
    stats = dict(nodes=0, rows_tried=0, dead_columns=0, solutions=0,
                 columns=len(columns), rows=len(rows), dlx_nodes_alloc=total_nodes)
    stop_status = [None]
    t_start = time.perf_counter()

    def write_checkpoint(status):
        if checkpoint_path is None:
            return
        cp = dict(label=label, status=status, stats=dict(stats),
                  elapsed_s=round(time.perf_counter() - t_start, 6),
                  solutions_so_far=[list(x) for x in sorted(solutions)],
                  chosen_prefix=list(chosen))
        tmp = Path(str(checkpoint_path) + ".tmp")
        tmp.write_text(json.dumps(cp, indent=1) + "\n", encoding="utf-8")
        os.replace(tmp, checkpoint_path)

    def cover(c):
        # remove column header c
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

    def uncover(c):
        i = U[c]
        while i != c:
            j = L[i]
            while j != i:
                S[C[j]] += 1
                U[D[j]] = j
                D[U[j]] = j
                j = L[j]
            i = U[i]
        # restore column header c
        L[R[c]] = c
        R[L[c]] = c

    def search():
        if stop_status[0] is not None:
            return False
        stats["nodes"] += 1
        if stats["nodes"] > max_nodes:
            stop_status[0] = "CAPPED_NODE_LIMIT"
            return False
        if (stats["nodes"] & 4095) == 0:
            if time.perf_counter() - t_start > max_seconds:
                stop_status[0] = "CAPPED_TIME_LIMIT"
                return False
        if checkpoint_path is not None and stats["nodes"] % checkpoint_interval == 0:
            write_checkpoint("RUNNING")
        rc = R[root]
        if rc == root:
            sol = tuple(sorted(chosen))
            solutions.append(sol)
            stats["solutions"] = len(solutions)
            if verbose and len(solutions) % 1000 == 0:
                print(f"  [{label}] solutions={len(solutions)} nodes={stats['nodes']} t={time.perf_counter()-t0:.2f}s", flush=True)
            if len(solutions) >= max_solutions:
                stop_status[0] = "CAPPED_SOLUTION_LIMIT"
                return False
            return True
        # choose column of minimum size, deterministic smallest header on ties
        c = rc
        j = R[rc]
        while j != root:
            if S[j] < S[c]:
                c = j
            j = R[j]
        if S[c] == 0:
            stats["dead_columns"] += 1
            return True
        cover(c)
        r = D[c]
        while r != c:
            chosen.append(rowid[r])
            stats["rows_tried"] += 1
            j = R[r]
            while j != r:
                cover(C[j])
                j = R[j]
            if not search():
                # undo row's covered columns in reverse order, then propagate stop
                j = L[r]
                while j != r:
                    uncover(C[j])
                    j = L[j]
                chosen.pop()
                uncover(c)
                return False
            j = L[r]
            while j != r:
                uncover(C[j])
                j = L[j]
            chosen.pop()
            r = D[r]
        uncover(c)
        return True

    write_checkpoint("RUNNING")
    search()
    elapsed = time.perf_counter() - t_start
    status = stop_status[0] or "COMPLETE"
    stats["solutions"] = len(solutions)
    stats["elapsed_s"] = round(elapsed, 6)
    stats["node_limit"] = max_nodes
    stats["solution_limit"] = max_solutions
    stats["time_limit_s"] = max_seconds
    result = dict(label=label, status=status, complete=(status == "COMPLETE"),
                  stats=stats, solutions=solutions)
    if checkpoint_path is not None:
        cp = dict(label=label, status=status, final=True, stats=dict(stats),
                  elapsed_s=round(elapsed, 6),
                  solutions=[list(x) for x in sorted(solutions)])
        tmp = Path(str(checkpoint_path) + ".tmp")
        tmp.write_text(json.dumps(cp, indent=1) + "\n", encoding="utf-8")
        os.replace(tmp, checkpoint_path)
    if verbose:
        print(f"  DLX[{label}] status={status} solutions={len(solutions)} nodes={stats['nodes']} "
              f"rows_tried={stats['rows_tried']} dead={stats['dead_columns']} t={elapsed:.6f}s", flush=True)
    return result


# --------------------------------------------------------------------------
# Exact cover (ii): independent bitmask Algorithm X (no shared search code)
# --------------------------------------------------------------------------

def bitmask_exact_cover(U_mask, contained, lines, *, max_seconds=1800.0,
                        max_solutions=200000, max_nodes=100_000_000, label="",
                        verbose=True):
    t0 = time.perf_counter()
    rows = [(int(l), mask_of_points(lines[l])) for l in sorted(contained)]
    assert all((rm & ~U_mask) == 0 for _, rm in rows)
    assert all(pb(rm) == 8 for _, rm in rows)
    solutions = []
    chosen = []
    stats = dict(nodes=0, branches=0, dead_points=0, single_choice_nodes=0)
    t_start = time.perf_counter()

    def rec(remaining):
        if stats["nodes"] >= max_nodes:
            raise LimitReached("CAPPED_NODE_LIMIT")
        if (stats["nodes"] & 2047) == 0 and time.perf_counter() - t_start > max_seconds:
            raise LimitReached("CAPPED_TIME_LIMIT")
        stats["nodes"] += 1
        if remaining == 0:
            sol = tuple(sorted(chosen))
            solutions.append(sol)
            if len(solutions) >= max_solutions:
                raise LimitReached("CAPPED_SOLUTION_LIMIT")
            return
        # Select uncovered point with fewest legal rows.  Legal rows are those
        # entirely inside `remaining`, i.e. avoiding all points already covered.
        best_p = None
        best = None
        rr = remaining
        while rr:
            lb = rr & -rr
            rr ^= lb
            p = lb.bit_length() - 1
            cand = []
            for li, rm in rows:
                if (rm & lb) and (rm & remaining) == rm:
                    cand.append((li, rm))
            if not cand:
                stats["dead_points"] += 1
                return
            if best is None or len(cand) < len(best) or (len(cand) == len(best) and p < best_p):
                best = cand
                best_p = p
                if len(cand) == 1:
                    break
        if len(best) == 1:
            stats["single_choice_nodes"] += 1
        for li, rm in best:
            stats["branches"] += 1
            chosen.append(li)
            rec(remaining ^ rm)
            chosen.pop()

    status = "COMPLETE"
    try:
        rec(U_mask)
    except LimitReached as e:
        status = str(e)
    elapsed = time.perf_counter() - t0
    stats["solutions"] = len(solutions)
    stats["elapsed_s"] = round(elapsed, 6)
    stats["node_limit"] = max_nodes
    stats["solution_limit"] = max_solutions
    stats["time_limit_s"] = max_seconds
    result = dict(label=label, status=status, complete=(status == "COMPLETE"),
                  stats=stats, solutions=sorted(solutions))
    if verbose:
        print(f"  BITMASK[{label}] status={status} solutions={len(solutions)} nodes={stats['nodes']} "
              f"branches={stats['branches']} dead={stats['dead_points']} t={elapsed:.6f}s", flush=True)
    return result


# --------------------------------------------------------------------------
# Trade extraction/classification
# --------------------------------------------------------------------------

def canonical_trade(P, N):
    """Unoriented trade key: sorted pair of sorted line-id tuples."""
    a, b = tuple(sorted(map(int, P))), tuple(sorted(map(int, N)))
    return tuple(sorted((a, b)))


def analyze_partition_pairs(solutions, lines, through, *, max_pairs=100000):
    """Every unordered pair of distinct partitions -> reduced incidence trade."""
    solsets = [frozenset(s) for s in solutions]
    n = len(solsets)
    pairs_total = n * (n - 1) // 2
    trades = {}
    pair_records = []
    by_a = Counter()
    capped = False
    if pairs_total > max_pairs:
        capped = True
    for i in range(n):
        for j in range(i + 1, n):
            if len(pair_records) >= max_pairs:
                capped = True
                break
            Bi, Bj = solsets[i], solsets[j]
            P, N = sorted(Bi - Bj), sorted(Bj - Bi)
            a = len(P)
            assert a == len(N) and a == len(Bi) - len(Bi & Bj) and a > 0
            by_a[str(a)] += 1
            key = canonical_trade(P, N)
            if key not in trades:
                rec = validate_trade(P, N, lines, through, label=f"a={a}")
                trades[key] = dict(side_P=list(P), side_N=list(N), a=a,
                                   pair_indices=[[i, j]], validation=rec,
                                   graph=None)
            else:
                trades[key]["pair_indices"].append([i, j])
            pair_records.append(dict(i=i, j=j, a=a, P=P, N=N))
        if capped:
            break
    return dict(num_partitions=n, unordered_pairs_total=pairs_total,
                unordered_pairs_processed=len(pair_records), pairs_by_a=dict(sorted(by_a.items())),
                pair_enumeration_capped=capped, trades=trades, pair_records=pair_records)


def validate_trade(P, N, lines, through, label="", expect_partial=True):
    P, N = sorted(map(int, P)), sorted(map(int, N))
    man, incP, incN, support = manual_verify(P, N, lines, label=label)
    cv = common.verify(P, N, lines, through)
    graph = bipartite_structure(P, N, lines, incP, incN)
    # common.verify is the requested canonical verifier.  Its `ok` requires
    # nonzero equal sizes, distinct, disjoint and equal incidence.
    return dict(
        label=label,
        a=len(P),
        sizes=[len(P), len(N)],
        side_P=P,
        side_N=N,
        manual=man,
        common=dict(
            ok=cv["ok"], a=cv["a"], sizes=cv["sizes"],
            distinct_each=cv["distinct_each"], disjoint=cv["disjoint"],
            equal_incidence=cv["equal_incidence"], incidence_hist=cv["incidence_hist"],
            partial_spread=cv["partial_spread"], n2=cv["n2"],
            bipartite_edges=cv["bipartite_edges"],
            component_sizes=cv["component_sizes"],
            indecomposable=cv["indecomposable"],
            gamma_A_degrees_sorted=cv["gamma_A_degrees_sorted"],
            gamma_R_degrees_sorted=cv["gamma_R_degrees_sorted"],
            ok_agrees_with_manual=(bool(cv["ok"]) == bool(man["ok"])),
        ),
        support=support,
        graph=graph,
        partial=man["partial"],
        all_ok=bool(man["ok"] and cv["ok"] and cv["partial_spread"] and cv["equal_incidence"]
                    and cv["disjoint"] and cv["sizes"] == [len(P), len(P)]),
    )


def graph_record(rec):
    """Compact graph invariants plus optional exact automorphism order."""
    g = rec.get("graph")
    if g is None:
        return None
    return dict(degree_S=g["degree_S"], degree_T=g["degree_T"], edges=g["edges"],
                components=g["components"], indecomposable=g["indecomposable"])


def compute_bipartite_aut(side_P, side_N, lines):
    """Exact automorphism order of the bipartition-preserving incidence graph.

    Uses networkx GraphMatcher on 2a vertices (a<=24 here).  Separately reports
    the line-intersection graph adjacency hash.  A timeout wrapper is not used:
    only call for small a (=24 known trades) and report elapsed.
    """
    import networkx as nx
    P, N = sorted(side_P), sorted(side_N)
    a = len(P)
    incP = [0] * 400
    incN = [0] * 400
    for l in P:
        for p in lines[l]:
            incP[p] += 1
    for l in N:
        for p in lines[l]:
            incN[p] += 1
    G = nx.Graph()
    for i, l in enumerate(P):
        G.add_node(("P", i), side=0, line_id=l)
    for j, l in enumerate(N):
        G.add_node(("N", j), side=1, line_id=l)
    for i, l in enumerate(P):
        for j, m in enumerate(N):
            if set(lines[l]) & set(lines[m]):
                G.add_edge(("P", i), ("N", j))
    nm = nx.algorithms.isomorphism.categorical_node_match("side", -1)
    gm = nx.algorithms.isomorphism.GraphMatcher(G, G, node_match=nm)
    t0 = time.perf_counter()
    cnt = sum(1 for _ in gm.isomorphisms_iter())
    dt = time.perf_counter() - t0
    return dict(aut_bipartite_order=int(cnt), elapsed_s=round(dt, 6),
                vertices=G.number_of_nodes(), edges=G.number_of_edges(),
                degrees=sorted(d for _, d in G.degree()))


def partition_validation(sol, lines, expected_mask):
    sol = tuple(sorted(map(int, sol)))
    checks = {}
    checks["size_expected"] = len(sol) == expected_mask.bit_count() // 8
    checks["distinct_in_range"] = len(set(sol)) == len(sol) and all(0 <= x < 400 for x in sol)
    m = 0
    inc = [0] * 400
    for l in sol:
        lm = mask_of_points(lines[l])
        assert pb(lm) == 8
        checks_masks = (m & lm) == 0
        if not checks_masks:
            return dict(ok=False, checks={"rows_pairwise_disjoint": False}, solution=list(sol))
        m |= lm
        for p in lines[l]:
            inc[p] += 1
    checks["rows_pairwise_disjoint"] = True
    checks["union_equals_U"] = (m == expected_mask)
    checks["point_loads_at_most_1"] = max(inc) <= 1
    checks["point_loads_exactly_1_on_U"] = all(inc[p] == 1 for p in mask_to_list(expected_mask))
    checks["point_loads_0_outside_U"] = all(inc[p] == 0 for p in range(400) if not ((expected_mask >> p) & 1))
    return dict(ok=all(checks.values()), checks=checks, solution=list(sol),
                union_popcount=pb(m), union_mask_digest=hashlib.sha256(m.to_bytes(50, "little")).hexdigest())


# --------------------------------------------------------------------------
# Per-trade census
# --------------------------------------------------------------------------

def run_census(geom, outdir: Path, *, time_limit=1800.0, aut=False, only=None,
               max_solutions=200000, max_nodes=100_000_000):
    lines, through, line_masks, full = geom["lines"], geom["through"], geom["line_masks"], geom["full"]
    cpdir = outdir / "checkpoints"
    cpdir.mkdir(parents=True, exist_ok=True)
    loaded = []
    for src in SOURCES:
        if only and src["name"] not in only:
            continue
        raw = json.loads(src["path"].read_text(encoding="utf-8"))
        A, R = sorted(map(int, raw["A"])), sorted(map(int, raw["R"]))
        loaded.append(dict(src=src, A=A, R=R))
    # Known explicit tracked pairs, by exact side sets.
    known_explicit = {}
    for item in loaded:
        known_explicit[canonical_trade(item["A"], item["R"])] = item["src"]["name"]

    all_results = []
    any_positive = []
    for item in loaded:
        src, A, R = item["src"], item["A"], item["R"]
        name = src["name"]
        print(f"\n=== {name} ({src['kind']}) from {src['path'].relative_to(ROOT)}", flush=True)
        t_trade = time.perf_counter()
        # ---- Verify the input a24 trade ----
        val = validate_trade(A, R, lines, through, label=f"{name}:A24vsR24")
        print(f"  input a24: manual_ok={val['manual']['ok']} common_ok={val['common']['ok']} "
              f"hist={val['manual']['hist']} support={len(val['support'])} "
              f"partial_manual={val['manual']['partial']} common_partial={val['common']['partial_spread']} "
              f"equal_inc_manual={val['manual']['checks']['equal_point_incidence']} "
              f"equal_inc_common={val['common']['equal_incidence']} "
              f"comps={val['common']['component_sizes']} indecomp={val['common']['indecomposable']}", flush=True)
        if not val["all_ok"] or len(A) != 24 or len(R) != 24:
            raise AssertionError("input a24 certificate failed")
        Uset = set(val["support"])
        UA = set(p for l in A for p in lines[l])
        UR = set(p for l in R for p in lines[l])
        assert UA == UR == Uset and len(Uset) == 192
        U24 = mask_of_points(Uset)
        # ---- U24 contained lines ----
        contained24 = [l for l in range(400) if (line_masks[l] & (full ^ U24)) == 0]
        print(f"  U24 support={len(Uset)} contained_lines={len(contained24)} ids={contained24}", flush=True)
        # ---- exact-cover U24: DLX + independent bitmask ----
        d24 = dlx_exact_cover(
            U24, contained24, lines, max_seconds=time_limit, max_solutions=max_solutions,
            max_nodes=max_nodes, checkpoint_path=cpdir / f"u24_{name}_dlx.json",
            checkpoint_interval=1000000, label=f"{name}:U24:DLX", verbose=True)
        b24 = bitmask_exact_cover(
            U24, contained24, lines, max_seconds=time_limit, max_solutions=max_solutions,
            max_nodes=max_nodes, label=f"{name}:U24:BITMASK", verbose=True)
        sol_dlx = sorted(set(d24["solutions"]))
        sol_bit = sorted(set(b24["solutions"]))
        assert sol_dlx == sol_bit, "DLX vs independent bitmask enumerator mismatch"
        assert d24["complete"] and b24["complete"]
        # Validate each partition independently and membership of known A,R.
        pval24 = [partition_validation(s, lines, U24) for s in sol_dlx]
        assert all(v["ok"] for v in pval24)
        solsets = set(frozenset(s) for s in sol_dlx)
        assert frozenset(R) in solsets and frozenset(A) in solsets
        # Compare with tracked prior decompositions if supplied (for primary).
        prior_cmp = None
        if src.get("prior") and Path(src["prior"]).exists():
            pr = json.loads(Path(src["prior"]).read_text(encoding="utf-8"))
            cand_match = sorted(pr["candidate_lines"]) == sorted(contained24)
            sols_match = {frozenset(s) for s in pr["solutions"]} == solsets
            prior_cmp = dict(prior_path=str(Path(src["prior"]).relative_to(ROOT)),
                             prior_candidate_count=len(pr["candidate_lines"]),
                             prior_num_solutions=pr.get("num_solutions"),
                             candidate_lines_match=cand_match, solutions_match=sols_match)
            print(f"  prior tracked decomposition comparison: {prior_cmp}", flush=True)
        # ---- trades from unordered pairs of distinct U24 partitions ----
        pairinfo = analyze_partition_pairs(sol_dlx, lines, through)
        print(f"  U24 partitions={len(sol_dlx)} pairs_total={pairinfo['unordered_pairs_total']} "
              f"pairs_by_a={pairinfo['pairs_by_a']} distinct_trades={len(pairinfo['trades'])}", flush=True)
        trades_json = []
        for key, tr in sorted(pairinfo["trades"].items(), key=lambda kv: (-kv[1]["a"], kv[0])):
            P, N = tr["side_P"], tr["side_N"]
            known = known_explicit.get(key)
            # also record whether validations pass
            v = tr["validation"]
            trec = dict(
                key=[list(key[0]), list(key[1])], a=tr["a"], side_P=P, side_N=N,
                pair_indices=tr["pair_indices"],
                oriented_pair_count=len(tr["pair_indices"]),
                known_explicit_tracked_name=known,
                new_relative_to_tracked_explicit_pairs=(known is None),
                validation_summary=dict(
                    all_ok=v["all_ok"], manual_ok=v["manual"]["ok"],
                    common_ok=v["common"]["ok"], common_partial_spread=v["common"]["partial_spread"],
                    common_equal_incidence=v["common"]["equal_incidence"],
                    sizes=v["sizes"], hist=v["manual"]["hist"],
                    partial=v["partial"],
                    component_sizes=v["common"]["component_sizes"],
                    indecomposable=v["common"]["indecomposable"],
                    bipartite_edges=v["common"]["bipartite_edges"],
                    gamma_A_degrees_sorted=v["common"]["gamma_A_degrees_sorted"],
                    gamma_R_degrees_sorted=v["common"]["gamma_R_degrees_sorted"],
                ),
                graph=graph_record(v),
            )
            if aut and tr["a"] == 24:
                print(f"  computing bipartite automorphism order for {name} trade P[{P[0]}..]...", flush=True)
                try:
                    trec["graph_aut"] = compute_bipartite_aut(P, N, lines)
                    print(f"    aut_bipartite_order={trec['graph_aut']['aut_bipartite_order']} "
                          f"t={trec['graph_aut']['elapsed_s']}s", flush=True)
                except Exception as e:  # pragma: no cover
                    trec["graph_aut"] = dict(error=repr(e))
            trades_json.append(trec)
            if (tr["a"] < 24 or not v["all_ok"] or not v["common"]["indecomposable"]
                    or known is None):
                any_positive.append(dict(kind="U24_pair_alert", trade=name, a=tr["a"],
                                         P=P, N=N, ok=v["all_ok"],
                                         comps=v["common"]["component_sizes"], known=known))
            print(f"    trade a={tr['a']} pairs={tr['pair_indices']} P={P} N={N} "
                  f"all_ok={v['all_ok']} hist={v['manual']['hist']} "
                  f"comps={v['common']['component_sizes']} indecomp={v['common']['indecomposable']} "
                  f"known={known}", flush=True)
        # Extra a24 partitions produce trades not equal to the given input even
        # if k=2; classify against tracked explicit names.
        input_key = canonical_trade(A, R)
        assert input_key in pairinfo["trades"]
        extra_partitions = [sorted(s) for s in sol_dlx if set(s) not in (set(A), set(R))]
        # ---- U23 subunions: delete points of each r in R ----
        print(f"  U23 subunions: |R|={len(R)}", flush=True)
        u23_rows = []
        extra_solutions_all = []
        agg_nodes_dlx = agg_nodes_bit = agg_rows_tried = 0
        contained_counts = Counter()
        solution_counts = Counter()
        for idx_r, r in enumerate(R):
            rmask = line_masks[r]
            U23 = U24 & (full ^ rmask)
            assert U24 & rmask == rmask and pb(rmask) == 8 and pb(U23) == 184
            cont23 = [l for l in contained24 if (line_masks[l] & rmask) == 0]
            # Direct from full geometry: same set, independent of parent filter.
            cont23_direct = [l for l in range(400) if (line_masks[l] & (full ^ U23)) == 0]
            assert cont23 == cont23_direct
            expected = sorted(set(R) - {r})
            # Known rows must truly be contained and disjoint in U23.
            assert len(expected) == 23 and set(expected) <= set(cont23)
            d = dlx_exact_cover(
                U23, cont23, lines, max_seconds=time_limit, max_solutions=max_solutions,
                max_nodes=max_nodes, checkpoint_path=cpdir / f"u23_{name}_r{r:03d}_dlx.json",
                checkpoint_interval=1000000, label=f"{name}:U23:r{r}:DLX", verbose=False)
            b = bitmask_exact_cover(
                U23, cont23, lines, max_seconds=time_limit, max_solutions=max_solutions,
                max_nodes=max_nodes, label=f"{name}:U23:r{r}:BITMASK", verbose=False)
            assert d["complete"] and b["complete"]
            assert sorted(set(d["solutions"])) == sorted(set(b["solutions"]))
            sols = sorted(set(d["solutions"]))
            solsets_u = set(frozenset(s) for s in sols)
            assert frozenset(expected) in solsets_u
            for s in sols:
                pv = partition_validation(s, lines, U23)
                assert pv["ok"]
            extras = [s for s in sols if set(s) != set(expected)]
            contained_counts[len(cont23)] += 1
            solution_counts[len(sols)] += 1
            row = dict(
                r=r, points_r=list(lines[r]), U23_size=pb(U23),
                contained_count=len(cont23), contained_lines=cont23,
                known_Rminus_r=expected,
                num_solutions=len(sols), solutions=[list(s) for s in sols],
                known_solution_present=True, num_extra_solutions=len(extras),
                extra_solutions=[list(s) for s in extras],
                dlx=dict(status=d["status"], nodes=d["stats"]["nodes"],
                         rows_tried=d["stats"]["rows_tried"], elapsed_s=d["stats"]["elapsed_s"]),
                bitmask=dict(status=b["status"], nodes=b["stats"]["nodes"],
                             branches=b["stats"]["branches"], elapsed_s=b["stats"]["elapsed_s"]),
                status="COMPLETE",
            )
            # Validate any extra solution as an incidence trade vs R\{r}.
            extra_checks = []
            for B in extras:
                P, N = sorted(set(B) - set(expected)), sorted(set(expected) - set(B))
                red = validate_trade(P, N, lines, through, label=f"{name}:r{r}:extra_reduced")
                raw_cv = common.verify(B, expected, lines, through)
                extra_checks.append(dict(
                    B=list(B), reduced_P=P, reduced_N=N, reduced_a=len(P),
                    reduced_partial=red["partial"], reduced_all_ok=red["all_ok"],
                    reduced_common_ok=red["common"]["ok"],
                    common_ok_sizes23_partial=dict(ok=raw_cv["ok"], sizes=raw_cv["sizes"],
                                                   partial=raw_cv["partial_spread"],
                                                   equal_incidence=raw_cv["equal_incidence"],
                                                   disjoint=raw_cv["disjoint"]),
                    reduced_validation=red,
                ))
                any_positive.append(dict(kind="U23_EXTRA_SOLUTION", trade=name, r=r,
                                         B=B, expected=expected, reduced_P=P, reduced_N=N,
                                         reduced_a=len(P), reduced_all_ok=red["all_ok"]))
            row["extra_checks"] = extra_checks
            u23_rows.append(row)
            if extras:
                extra_solutions_all.extend(extra_checks)
                print(f"  !!! POSITIVE EXTRA U23 r={r}: extras={extras}", flush=True)
            agg_nodes_dlx += d["stats"]["nodes"]
            agg_nodes_bit += b["stats"]["nodes"]
            agg_rows_tried += d["stats"]["rows_tried"]
        # ---- aggregate ----
        extra_total = sum(x["num_extra_solutions"] for x in u23_rows)
        agg = dict(
            subunions=len(u23_rows),
            all_status_complete=all(x["status"] == "COMPLETE" for x in u23_rows),
            contained_count_distribution=dict(sorted(contained_counts.items())),
            contained_count_min=min(int(k) for k in contained_counts),
            contained_count_max=max(int(k) for k in contained_counts),
            solution_count_distribution=dict(sorted(solution_counts.items())),
            total_solutions=sum(x["num_solutions"] for x in u23_rows),
            known_solutions=sum(1 for x in u23_rows),
            total_extra_solutions=extra_total,
            dlx_nodes_total=agg_nodes_dlx, dlx_rows_tried_total=agg_rows_tried,
            bitmask_nodes_total=agg_nodes_bit,
            elapsed_dlx_total_s=round(sum(x["dlx"]["elapsed_s"] for x in u23_rows), 6),
            elapsed_bitmask_total_s=round(sum(x["bitmask"]["elapsed_s"] for x in u23_rows), 6),
            extra_solutions=extra_solutions_all,
        )
        print(f"  U23 aggregate: subunions={agg['subunions']} contained_dist={agg['contained_count_distribution']} "
              f"solution_dist={agg['solution_count_distribution']} extras={extra_total} "
              f"dlx_nodes={agg_nodes_dlx} bit_nodes={agg_nodes_bit} "
              f"dlx_t={agg['elapsed_dlx_total_s']}s", flush=True)
        result = dict(
            name=name, kind=src["kind"], source_file=str(src["path"].relative_to(ROOT)),
            source_sha256=sha256_file(src["path"]), provenance=src["provenance"],
            input_trade=dict(A=A, R=R, validation=val,
                             input_key_is_known_tracked_explicit=True),
            U24=dict(support=sorted(Uset), support_size=len(Uset),
                     contained_lines=contained24, contained_count=len(contained24),
                     partition_count=len(sol_dlx), partitions=[list(s) for s in sol_dlx],
                     partition_membership_known_A_R=dict(
                         A_present=frozenset(A) in solsets, R_present=frozenset(R) in solsets),
                     partition_validations=pval24,
                     dlx=dict(status=d24["status"], complete=d24["complete"], stats=d24["stats"]),
                     bitmask=dict(status=b24["status"], complete=b24["complete"], stats=b24["stats"]),
                     enumerators_agree=True,
                     prior_comparison=prior_cmp,
                     pair_analysis=dict(
                         unordered_pairs_total=pairinfo["unordered_pairs_total"],
                         pairs_by_a=pairinfo["pairs_by_a"],
                         pair_enumeration_capped=pairinfo["pair_enumeration_capped"],
                         distinct_trades_count=len(trades_json)),
                     trades=trades_json,
                     extra_partitions_beyond_input_A_R=extra_partitions,
                     extra_partitions_count=len(extra_partitions)),
            U23=dict(rows=u23_rows, aggregate=agg),
            elapsed_s=round(time.perf_counter() - t_trade, 6),
            alerts=[x for x in any_positive if x.get("trade") == name],
        )
        all_results.append(result)
        outfile = outdir / f"census_{name}.json"
        outfile.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
        print(f"  wrote {outfile.relative_to(ROOT)} ({outfile.stat().st_size} bytes) elapsed={result['elapsed_s']}s", flush=True)
    return all_results, any_positive


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", default=str(HERE / "output"))
    ap.add_argument("--time-limit", type=float, default=1800.0, help="per exact-cover run seconds")
    ap.add_argument("--max-solutions", type=int, default=200000)
    ap.add_argument("--max-nodes", type=int, default=100_000_000)
    ap.add_argument("--aut", action="store_true")
    ap.add_argument("--only", default="", help="comma-separated source names")
    args = ap.parse_args()
    outdir = Path(args.outdir).resolve()
    outdir.mkdir(parents=True, exist_ok=True)
    only = [x for x in args.only.split(",") if x] or None
    print(f"trade24-census-round26 start {time.strftime('%Y-%m-%d %H:%M:%S')}", flush=True)
    print(f"common.py SHA256 {sha256_file(HERE / 'common.py')}", flush=True)
    geom = load_geometry()
    print(f"geometry: pts={len(geom['pts'])} lines={len(geom['lines'])} inter_gt1={geom['inter_gt1']}", flush=True)
    results, alerts = run_census(geom, outdir, time_limit=args.time_limit, aut=args.aut, only=only,
                                  max_solutions=args.max_solutions, max_nodes=args.max_nodes)
    summary = dict(
        task="task-117", generated_local=time.strftime("%Y-%m-%d %H:%M:%S"),
        geometry=dict(points=400, lines=400, each_line_points=8, pairwise_line_intersection_max=1,
                      source="tracked w37-quotient-exact-20261206/quotient.py geometry(7) via byte-identical tracked common.py copy"),
        common_py_sha256=sha256_file(HERE / "common.py"),
        sources=[dict(name=r["name"], kind=r["kind"], file=r["source_file"], sha256=r["source_sha256"]) for r in results],
        alerts=alerts,
        any_positive_alert=bool(alerts),
        per_trade=[dict(
            name=r["name"], kind=r["kind"],
            input_a=len(r["input_trade"]["A"]), input_valid=r["input_trade"]["validation"]["all_ok"],
            U24_contained_lines=r["U24"]["contained_count"],
            U24_partitions=r["U24"]["partition_count"],
            U24_pairs=r["U24"]["pair_analysis"]["unordered_pairs_total"],
            U24_distinct_trades=r["U24"]["trades"] and len(r["U24"]["trades"]),
            U24_trade_sizes=[t["a"] for t in r["U24"]["trades"]],
            U24_trade_known=[t["known_explicit_tracked_name"] for t in r["U24"]["trades"]],
            U24_extra_partitions=r["U24"]["extra_partitions_beyond_input_A_R"],
            U23_subunions=r["U23"]["aggregate"]["subunions"],
            U23_contained_dist=r["U23"]["aggregate"]["contained_count_distribution"],
            U23_solution_dist=r["U23"]["aggregate"]["solution_count_distribution"],
            U23_total_solutions=r["U23"]["aggregate"]["total_solutions"],
            U23_known_solutions=r["U23"]["aggregate"]["known_solutions"],
            U23_extra_solutions=r["U23"]["aggregate"]["total_extra_solutions"],
            U23_dlx_nodes=r["U23"]["aggregate"]["dlx_nodes_total"],
            U23_bitmask_nodes=r["U23"]["aggregate"]["bitmask_nodes_total"],
            elapsed_s=r["elapsed_s"], alerts=len(r["alerts"])) for r in results],
    )
    sp = outdir / "summary.json"
    sp.write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    print(f"\nSUMMARY wrote {sp.relative_to(ROOT)}", flush=True)
    print(json.dumps({k: v for k, v in summary.items() if k not in ("geometry", "sources")}, indent=1), flush=True)
    if alerts:
        print(f"POSITIVE ALERTS: {len(alerts)}", flush=True)
        sys.exit(2)


if __name__ == "__main__":
    main()
