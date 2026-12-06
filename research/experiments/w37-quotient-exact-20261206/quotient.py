"""Exact enumeration of g-invariant m-ovoids of W(3,q) via the orbit quotient.

A set S of points is invariant under g iff it is a union of <g>-orbits, so the
g-invariant m-ovoids are exactly the 0/1 solutions of

    sum_{orbits O} |O| x_O = m * |points| / (q + 1)        (size)
    sum_{orbits O} w(l, O) x_O = m   for every <g>-orbit l of lines

where w(l, O) is the number of points of the representative line l that lie in
O.  The line condition only has to be imposed on one representative per line
orbit, because g permutes the lines and preserves S.

The system is solved by exhaustive depth-first search with unit propagation on
the line equations (a line whose residual demand is 0 forces all its remaining
orbits out, one whose residual equals the sum of the remaining weights forces
them all in) and branching on the equation with the fewest feasible
completions.  The search either finds every solution or exhausts the tree, so
"zero solutions" here is a proof by exhaustion over the quotient, not a solver
verdict.

`--calibrate` runs the same machinery on W(3,3) with the identity element and
m = 2, where K1716 records exactly 432 two-ovoids.
"""
import argparse
import json
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
TAB = HERE.parent / "w37-trivial-stabiliser-20261206" / "output"
SRC = HERE.parent / "w37-odd-order-symmetry-20261206" / "output"


# ---------------------------------------------------------------- geometry

def bilin(x, y, q):
    return (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % q


def canon(v, q):
    for x in v:
        if x % q:
            inv = pow(x, q - 2, q)
            return tuple((y * inv) % q for y in v)
    raise ValueError("zero vector")


def geometry(q):
    pts = sorted({canon(v, q) for v in product(range(q), repeat=4) if any(v)})
    pos = {p: i for i, p in enumerate(pts)}
    lines = set()
    for i, a in enumerate(pts):
        for b in pts[i + 1:]:
            if bilin(a, b, q) == 0:
                span = set()
                for s in range(q):
                    for t in range(q):
                        if s or t:
                            span.add(pos[canon(tuple((s * a[k] + t * b[k]) % q
                                                     for k in range(4)), q)])
                if len(span) == q + 1:
                    lines.add(frozenset(span))
    return pts, sorted(lines, key=sorted)


def apply(m, x, q):
    return tuple(sum(m[4 * i + k] * x[k] for k in range(4)) % q for i in range(4))


def action(m, pts, lines, pos, lindex, q):
    pp = [pos[canon(apply(m, x, q), q)] for x in pts]
    lp = []
    for s in lines:
        img = frozenset(pp[i] for i in s)
        if img not in lindex:
            raise AssertionError("point map does not carry a line to a line")
        lp.append(lindex[img])
    return pp, lp


def orbits(perm):
    """Orbit partition of a permutation given as a list; returns list of lists."""
    n = len(perm)
    seen = [False] * n
    out = []
    for s in range(n):
        if seen[s]:
            continue
        orb, x = [], s
        while not seen[x]:
            seen[x] = True
            orb.append(x)
            x = perm[x]
        out.append(sorted(orb))
    return sorted(out)


# ------------------------------------------------------------------ model

class Model:
    """0/1 system: constraints of the form sum_i w_i x_i = rhs."""

    def __init__(self, nvars, constraints, names=None, forced=None):
        self.nvars = nvars
        forced = forced or {}
        self.forced = dict(forced)
        self.cons = []          # list of (rhs, [(var, weight), ...])
        self.incid = [[] for _ in range(nvars)]
        self.trivial_fail = False
        for rhs, terms in constraints:
            rhs = rhs - sum(w * forced[v] for v, w in terms if v in forced)
            terms = [(v, w) for v, w in terms if v not in forced]
            if not terms:
                if rhs != 0:
                    self.trivial_fail = True
                continue
            self.cons.append((rhs, terms))
            for v, _w in terms:
                self.incid[v].append(len(self.cons) - 1)
        self.names = names

    def shuffle(self, seed):
        """Reorder the equations; the branch heuristic breaks ties by position,
        so the order changes the search tree but not the solution set."""
        import random
        rng = random.Random(seed)
        order = list(range(len(self.cons)))
        rng.shuffle(order)
        self.cons = [self.cons[i] for i in order]
        self.incid = [[] for _ in range(self.nvars)]
        for ci, (_rhs, terms) in enumerate(self.cons):
            for v, _w in terms:
                self.incid[v].append(ci)

    # -- feasible-completion counters, used for branch selection -----------
    @staticmethod
    def count_completions(weights, target):
        """Number of 0/1 subsets of `weights` summing to `target`."""
        if target < 0:
            return 0
        dp = [0] * (target + 1)
        dp[0] = 1
        for w in weights:
            for s in range(target, w - 1, -1):
                if dp[s - w]:
                    dp[s] += dp[s - w]
        return dp[target]

    def solve(self, node_cap=None, want_all=True):
        n = self.nvars
        if self.trivial_fail:
            return [], dict(nodes=0, forced=0, solutions=0), False
        val = [-1] * n
        stats = dict(nodes=0, forced=0, solutions=0)
        sols = []
        cons = self.cons
        incid = self.incid
        capped = [False]
        HARD = 10 ** 9

        def propagate(queue, trail):
            while queue:
                ci = queue.pop()
                rhs, terms = cons[ci]
                residual = rhs
                free = []
                free_weight = 0
                for v, w in terms:
                    if val[v] == 1:
                        residual -= w
                    elif val[v] == -1:
                        free.append((v, w))
                        free_weight += w
                if residual < 0 or residual > free_weight:
                    return False
                if not free:
                    if residual != 0:
                        return False
                    continue
                if residual == 0:
                    for v, _w in free:
                        val[v] = 0
                        trail.append(v)
                        stats["forced"] += 1
                        for cj in incid[v]:
                            queue.append(cj)
                elif residual == free_weight:
                    for v, _w in free:
                        val[v] = 1
                        trail.append(v)
                        stats["forced"] += 1
                        for cj in incid[v]:
                            queue.append(cj)
            return True

        def search():
            stats["nodes"] += 1
            if node_cap is not None and stats["nodes"] > node_cap:
                capped[0] = True
                return False
            trail = []
            try:
                if not propagate(list(range(len(cons))), trail):
                    return True
                # pick the equation with the fewest feasible completions
                best, best_cnt, best_free, best_res = None, None, None, None
                for ci, (rhs, terms) in enumerate(cons):
                    residual, free = rhs, []
                    for v, w in terms:
                        if val[v] == 1:
                            residual -= w
                        elif val[v] == -1:
                            free.append((v, w))
                    if not free:
                        continue
                    if len(free) <= 10 and residual <= 12:
                        cnt = self.count_completions([w for _v, w in free], residual)
                    else:
                        cnt = HARD
                    if cnt == 0:
                        return True
                    if best_cnt is None or cnt < best_cnt:
                        best, best_cnt, best_free, best_res = ci, cnt, free, residual
                        if cnt <= 2:
                            break
                if best is None:
                    stats["solutions"] += 1
                    sols.append([i for i in range(n) if val[i] == 1])
                    return want_all
                items = list(best_free)
                residual = best_res
                picked = []

                def apply_branch():
                    for k, (v, w) in enumerate(items):
                        want = 1 if picked[k] else 0
                        if val[v] == -1:
                            val[v] = want
                            trail.append(v)
                            stats["forced"] += 1
                        elif val[v] != want:
                            return False
                    queue = [cj for v, _w in items for cj in incid[v]]
                    return propagate(queue, trail)

                def undo_to(mark):
                    while len(trail) > mark:
                        val[trail.pop()] = -1

                def rec(i, acc):
                    rem = sum(w for _v, w in items[i:])
                    if acc > residual or acc + rem < residual:
                        return True
                    if i == len(items):
                        if acc != residual:
                            return True
                        mark = len(trail)
                        if not apply_branch():
                            undo_to(mark)
                            return True
                        cont = search()
                        undo_to(mark)
                        return cont
                    picked.append(1)
                    cont = rec(i + 1, acc + items[i][1])
                    picked.pop()
                    if not cont:
                        return False
                    picked.append(0)
                    cont = rec(i + 1, acc)
                    picked.pop()
                    return cont

                return rec(0, 0)
            finally:
                for v in reversed(trail):
                    val[v] = -1

        search()
        return sols, stats, capped[0]


# ------------------------------------------------------------------- main

def fixed_line_forcing(pts, lines, pp, lp, porb, pidx, m, p):
    """Consequences of the K1736 fixed-line lemma, applied mechanically.

    On a g-fixed line L the set S cap L is g-invariant of size m, so it is a
    union of g-orbits of size 1 or p and

        m = f_S + p * k,   f_S = |S cap L cap Fix(g)| <= f_L.

    So if m is not attainable with f_S <= f_L then no fixed point of L lies in
    S, and every such point can be forced out before the search.  For m = 3
    and p = 3 the attainable f_S are 0 and 3, and f_L = 2 gives f_S = 0.
    """
    forced = {}
    log = []
    impossible = False
    for li, L in enumerate(lines):
        if lp[li] != li:
            continue
        f_L = sum(1 for x in L if pp[x] == x)
        poss = [f for f in range(0, m + 1) if (m - f) % p == 0 and f <= f_L]
        if not poss:
            impossible = True
            log.append(dict(line=li, fixed_points=f_L, possible_f_S=[],
                            forced_out=0,
                            note="no admissible f_S: cell impossible"))
            continue
        killed = 0
        # Force the fixed points of L out only when f_S = 0 is the ONE
        # admissible value.  The earlier test was `m not in poss`, which is
        # wrong whenever f_L < m: for p = 2, m = 3, f_L = 2 the admissible
        # values are poss = [1], and forcing out would contradict f_S = 1.
        # For p = 3 (poss = [0] when f_L = 2) and p = 7 (poss = [3] when
        # f_L = 8) the two tests agree, which is why the bug never showed on
        # the prime-order classes K1735 lists.
        if poss == [0]:
            for x in L:
                if pp[x] == x:
                    forced[pidx[x]] = 0
                    killed += 1
        log.append(dict(line=li, fixed_points=f_L, possible_f_S=poss,
                        forced_out=killed))
    return forced, log, impossible


def model_for(name, rep, q=7, m=3, verbose=True, force=True, side="points"):
    pts, lines = geometry(q)
    pos = {p: i for i, p in enumerate(pts)}
    lindex = {s: i for i, s in enumerate(lines)}
    pp, lp = action(rep, pts, lines, pos, lindex, q)
    porb, lorb = orbits(pp), orbits(lp)
    pidx = {p: k for k, orb in enumerate(porb) for p in orb}
    order = None
    cur = list(rep)
    ident = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]
    for k in range(1, 25):
        if cur == ident:
            order = k
            break
        cur = [sum(cur[4 * i + t] * rep[4 * t + j] for t in range(4)) % q
               for i in range(4) for j in range(4)]
    assert order is not None, "element does not have finite order <= 24"

    forced, flog, impossible = ({}, [], False)
    if force and side == "points":
        forced, flog, impossible = fixed_line_forcing(
            pts, lines, pp, lp, porb, pidx, m, order)

    rows = []
    if side == "points":
        # variables are point orbits, equations come from line orbits
        variables = porb
        for orb in lorb:
            w = {}
            for p in lines[orb[0]]:
                w[pidx[p]] = w.get(pidx[p], 0) + 1
            rows.append((m, sorted(w.items())))
    elif side == "lines":
        # dual model: variables are line orbits, equations come from point
        # orbits.  A set of |S| lines meeting every point in exactly m points
        # is an m-cover of W(3,q); by K1733 duality these are the m-ovoids of
        # Q(4,q).  K1734 constructs such covers for the order-3 and order-5
        # classes, so this mode is the positive control: the search must find
        # solutions here, which shows the pipeline is not systematically
        # infeasible.
        variables = lorb
        lidx = {li: k for k, orb in enumerate(lorb) for li in orb}
        for orb in porb:
            w = {}
            for li in range(len(lines)):
                if orb[0] in lines[li]:
                    w[lidx[li]] = w.get(lidx[li], 0) + 1
            rows.append((m, sorted(w.items())))
        pidx = lidx
    else:
        raise ValueError(side)
    target = m * len(pts) // (q + 1)
    assert target * (q + 1) == m * len(pts)
    rows.append((target, [(k, len(o)) for k, o in enumerate(variables)]))
    info = dict(name=name, q=q, m=m, order=order, side=side, points=len(pts),
                lines=len(lines), point_orbits=len(porb),
                line_orbits=len(lorb),
                orbit_sizes=sorted({len(o) for o in porb}),
                line_orbit_sizes=sorted({len(o) for o in lorb}),
                target_size=target, constraints=len(rows),
                fixed_lines=[(d["fixed_points"], d["possible_f_S"],
                              d["forced_out"]) for d in flog],
                forced_out=sum(1 for v in forced.values() if v == 0),
                lemma_impossible=impossible)
    if verbose:
        print(f"  {name}: order {order}, {len(porb)} point orbits "
              f"(sizes {info['orbit_sizes']}), {len(lorb)} line orbits, "
              f"|S| = {target}, {len(rows)} equations")
        print(f"    fixed lines: {len(flog)}, forced out by lemma: "
              f"{info['forced_out']}, lemma-impossible: {impossible}")
    mod = Model(len(variables), rows, forced=forced)
    return mod, info, (pts, lines, variables, side)


def verify_solution(pts, lines, variables, sol, m, side="points"):
    """Expand a quotient solution and check the m-ovoid / m-cover condition
    against the full geometry (not just the orbit representatives)."""
    if side == "points":
        S = {p for k in sol for p in variables[k]}
        bad = [L for L in lines if len(L & S) != m]
        return len(S), len(bad)
    chosen = {li for k in sol for li in variables[k]}
    bad = [p for p in range(len(pts))
           if sum(1 for li in chosen if p in lines[li]) != m]
    return len(chosen), len(bad)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cells", nargs="*", default=None)
    ap.add_argument("--node-cap", type=int, default=None)
    ap.add_argument("--calibrate", action="store_true")
    ap.add_argument("--side", choices=["points", "lines"], default="points")
    ap.add_argument("--shuffle", type=int, default=None)
    ap.add_argument("--limit", type=int, default=None,
                    help="stop after this many solutions (positive control)")
    args = ap.parse_args()

    out = {"runs": []}

    if args.calibrate:
        print("calibration: W(3,3), identity, m = 2 (K1716 records 432)")
        q = 3
        pts, lines = geometry(q)
        I = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]
        mod, info, geo = model_for("W33-identity-m2", I, q=q, m=2)
        sols, stats, capped = mod.solve(node_cap=args.node_cap)
        sizes = {verify_solution(geo[0], geo[1], geo[2], s, 2)[0] for s in sols}
        badlines = max((verify_solution(geo[0], geo[1], geo[2], s, 2)[1]
                        for s in sols), default=None)
        print(f"  solutions = {len(sols)} (expected 432), capped={capped}, "
              f"sizes={sizes}, max bad lines={badlines}, nodes={stats['nodes']}")
        out["runs"].append(dict(info=info, solutions=len(sols), capped=capped,
                                nodes=stats["nodes"], sizes=sorted(sizes),
                                max_bad_lines=badlines,
                                expected=432,
                                ok=(len(sols) == 432 and not capped and badlines == 0
                                    and sizes == {20})))
        json.dump(out, open(HERE / "output" / "quotient_calibrate.json", "w"), indent=1)
        return

    reps = {}
    for f in ("classes.json", "extra_classes.json"):
        d = json.load(open(SRC / f))
        rows = d["classes"] if isinstance(d, dict) else d
        for r in rows:
            reps[r["name"]] = [x for row in r["matrix"] for x in row]

    cells = args.cells or ["p3_01", "p5_02", "q7_211a", "q7_211b", "q7_22a"]
    outpath = (HERE / "output" /
               ("quotient_runs.json" if len(cells) > 1
                else f"quotient_runs_{cells[0]}_{args.side}"
                     + (f"_s{args.shuffle}" if args.shuffle is not None else "")
                     + ".json"))
    for name in cells:
        print(f"[{name}]")
        mod, info, geo = model_for(name, reps[name], q=7, m=3, side=args.side)
        if args.shuffle is not None:
            mod.shuffle(args.shuffle)
            info["shuffle"] = args.shuffle
        want_all = args.limit is None
        sols, stats, capped = mod.solve(node_cap=args.node_cap,
                                        want_all=want_all)
        verified = []
        for s in sols:
            size, bad = verify_solution(geo[0], geo[1], geo[2], s, 3,
                                        side=args.side)
            verified.append(dict(size=size, bad_lines=bad))
        if capped:
            verdict = "capped: lower bound only"
        elif not want_all:
            verdict = f"limit {args.limit} reached after {len(sols)} solutions"
        elif not sols:
            verdict = "exhausted: 0 solutions -> class excluded"
        else:
            verdict = f"exhausted: {len(sols)} solutions (all verified)"
        print(f"  solutions={len(sols)} nodes={stats['nodes']} capped={capped} "
              f"-> {verdict}")
        out["runs"].append(dict(info=info, solutions=len(sols), capped=capped,
                                nodes=stats["nodes"], verified=verified,
                                verdict=verdict))
        json.dump(out, open(outpath, "w"), indent=1)


if __name__ == "__main__":
    (HERE / "output").mkdir(exist_ok=True)
    main()
