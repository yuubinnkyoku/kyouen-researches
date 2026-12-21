"""Spread-indexed CSP reformulation of the m-ovoid problem in W(3,7).

Why this is a different handle
------------------------------
Every previous attack in this repo used the 400 points as the variables and the
400 isotropic lines as the constraints (an exact-cover / ILP / local-search
model over 400 binary variables).  K1704 showed that the *linear* relaxation of
that model has a 175-dimensional kernel, so it cannot see the 0/1 structure.

Fix instead a SPREAD: 50 pairwise disjoint isotropic lines covering all 400
points.  An m-ovoid S meets every isotropic line in exactly m points, hence

    * each spread line contributes exactly m points of S -> a subset of size m
      out of the 8 points of that line, i.e. C(8,m) choices per spread line;
    * every other isotropic line M has 8 points, one on each of exactly 8
      spread lines, so "|S cap M| = m" becomes a constraint over 8 variables:
      exactly m of those 8 selected points lie on M.

So the search space collapses from 2^400 to C(8,m)^50 with 350 exactly-m-of-8
constraints, and every constraint touches only 8 of the 50 variables.  The
formulation is exact: a satisfying assignment IS an m-ovoid, and every m-ovoid
restricts to a satisfying assignment.  Nothing is lost and nothing is relaxed.

Ovoids of W(3,q) are classical (dual to spreads of Q(4,q)), so m = 1 doubles as
a correctness check on the whole pipeline: if this solver cannot find an ovoid,
the model or the geometry is wrong.  m = 3 and m = 5 are the two open values of
Q9.1; they are complementary, because the complement of an m-ovoid in W(3,q) is
a (q+1-m)-ovoid, and 3 + 5 = 8.
"""

import itertools
import json
import os
import random
import sys
import time
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "w37-dualside-census-20261205"))

import geom  # noqa: E402

OUT = os.path.join(HERE, "output")
os.makedirs(OUT, exist_ok=True)
Q = 7


# --------------------------------------------------------------------------- #
# geometry
# --------------------------------------------------------------------------- #
def build(q=Q):
    pts, idx, lines = geom.build(q)
    lines = [tuple(sorted(L)) for L in lines]
    assert len(pts) == (q + 1) * (q * q + 1), len(pts)
    assert len(lines) == (q + 1) * (q * q + 1), len(lines)
    assert len(set(lines)) == len(lines)
    cnt = Counter()
    for L in lines:
        for p in L:
            cnt[p] += 1
    assert set(cnt.values()) == {q + 1}, set(cnt.values())
    return pts, lines


def find_spread(points_n, lines, point_lines):
    """q^2+1 pairwise disjoint isotropic lines covering every point.

    Complete backtracking: take the lowest uncovered point and try each
    isotropic line through it that avoids all covered points.  Spreads of
    W(3,q) exist for every q, so this terminates.
    """
    covered = set()
    chosen = []

    def rec():
        if len(covered) == points_n:
            return True
        p = next(x for x in range(points_n) if x not in covered)
        for li in point_lines[p]:
            L = lines[li]
            if any(x in covered for x in L):
                continue
            chosen.append(li)
            covered.update(L)
            if rec():
                return True
            covered.difference_update(L)
            chosen.pop()
        return False

    assert rec()
    return chosen


# --------------------------------------------------------------------------- #
# CSP model
# --------------------------------------------------------------------------- #
def model(m, pts, lines, point_lines, spread):
    """(var_points, domains, con_pairs, var_links) for the exact-m spread CSP."""
    spread_set = set(spread)
    var_of_point = {}
    var_points = []
    for vi, li in enumerate(spread):
        var_points.append(list(lines[li]))
        for p in lines[li]:
            assert p not in var_of_point
            var_of_point[p] = vi
    assert len(var_of_point) == len(pts)

    con_pairs = []
    for li in range(len(lines)):
        if li in spread_set:
            continue
        # store the point as a 1-bit MASK (not an index): domains are bitmasks
        pairs = [(var_of_point[p], 1 << var_points[var_of_point[p]].index(p))
                 for p in lines[li]]
        assert len(pairs) == Q + 1
        assert len({vi for vi, _m in pairs}) == Q + 1
        con_pairs.append(pairs)

    var_links = [[] for _ in var_points]
    for ci, pairs in enumerate(con_pairs):
        for vi, bit in pairs:
            var_links[vi].append((ci, bit))

    masks = [sum(1 << b for b in t) for t in itertools.combinations(range(Q + 1), m)]
    domains = [set(masks) for _ in var_points]
    return var_points, domains, con_pairs, var_links, masks


def mask_to_points(assign, var_points):
    out = []
    for vi, a in enumerate(assign):
        for b in range(Q + 1):
            if a >> b & 1:
                out.append(var_points[vi][b])
    return sorted(out)


def verify(S, lines, m):
    Sset = set(S)
    bad = sum(1 for L in lines if sum(1 for p in L if p in Sset) != m)
    return bad == 0, bad


# --------------------------------------------------------------------------- #
# min-conflicts local search
# --------------------------------------------------------------------------- #
def min_conflicts(m, var_points, con_pairs, var_links, masks, rng,
                  deadline, sample_k=6, max_steps=6000, max_restarts=4000):
    ncon = len(con_pairs)
    nvar = len(var_links)
    best = None
    for restart in range(max_restarts):
        assign = [rng.choice(masks) for _ in range(nvar)]
        load = [sum(1 for vi, bit in pairs if assign[vi] & bit) for pairs in con_pairs]
        cost = sum(abs(l - m) for l in load)
        for step in range(max_steps):
            if cost == 0:
                return 0, assign, restart, step, True
            if time.time() > deadline:
                return (best if best else (cost, assign, restart, step))[:4] + (False,)
            viol = [ci for ci in range(ncon) if load[ci] != m]
            ci = viol[rng.randrange(len(viol))]
            pairs = list(con_pairs[ci])
            rng.shuffle(pairs)
            cur_best = None
            cur_delta = 0
            for vi, _bit in pairs:
                cur = assign[vi]
                pool = (masks if len(masks) <= sample_k
                        else rng.sample(masks, sample_k))
                for a in pool:
                    if a == cur:
                        continue
                    delta = 0
                    for cj, bm in var_links[vi]:
                        nl = load[cj] - (1 if cur & bm else 0) + (1 if a & bm else 0)
                        delta += abs(nl - m) - abs(load[cj] - m)
                    if delta < cur_delta:
                        cur_delta = delta
                        cur_best = (vi, a)
            if cur_best is None:
                vi, _bit = pairs[rng.randrange(len(pairs))]
                cur_best = (vi, rng.choice(masks))
                if cur_best[1] == assign[vi]:
                    continue
            vi, a = cur_best
            cur = assign[vi]
            for cj, bm in var_links[vi]:
                if cur & bm:
                    load[cj] -= 1
                if a & bm:
                    load[cj] += 1
            assign[vi] = a
            cost = sum(abs(l - m) for l in load)
        if best is None or cost < best[0]:
            best = (cost, list(assign), restart, max_steps)
        if cost == 0:
            return 0, assign, restart, max_steps, True
    return best[0], best[1], best[2], best[3], False


# --------------------------------------------------------------------------- #
# exact forward-checking search
# --------------------------------------------------------------------------- #
def root_propagate(m, var_points, con_pairs, var_links, masks, truth=None):
    """Propagation to fixpoint from the full domains.  Returns (ok, visits, con).

    Sound rules only: for each constraint (isotropic line M) with sel points
    forced-selected and cand points still possible,
        sel > m            -> fail
        sel + cand < m     -> fail
        sel == m           -> exclude all cand
        sel + cand == m    -> select all cand
    `truth`, when given, is an assignment known to satisfy every constraint; it
    must survive every step.  This invariant is what caught the original
    `mask & index` bug, so it is kept as a permanent guard.
    """
    domains = [set(masks) for _ in range(len(var_points))]
    queue = list(range(len(con_pairs)))
    inq = set(queue)
    visits = 0
    while queue:
        if truth is not None:
            for vi in range(len(var_points)):
                if truth[vi] not in domains[vi]:
                    raise AssertionError(f"ground truth destroyed at var {vi}")
        ci = queue.pop()
        inq.discard(ci)
        visits += 1
        sel = 0
        openish = []
        for vi, bit in con_pairs[ci]:
            dom = domains[vi]
            if all(mm & bit for mm in dom):
                sel += 1
            elif any(mm & bit for mm in dom):
                openish.append((vi, bit))
        if sel > m or sel + len(openish) < m:
            return False, visits, ci, domains
        if sel == m:
            target = "exclude"
        elif sel + len(openish) == m:
            target = "select"
        else:
            continue
        for vi, bit in openish:
            dom = domains[vi]
            new = ({mm for mm in dom if not (mm & bit)} if target == "exclude"
                   else {mm for mm in dom if mm & bit})
            if len(new) == len(dom):
                continue
            if not new:
                return False, visits, ci, domains
            domains[vi] = new
            for cj, _bm in var_links[vi]:
                if cj not in inq:
                    inq.add(cj)
                    queue.append(cj)
    return True, visits, None, domains


def assignment_of(S, var_points):
    return [sum(1 << b for b, p in enumerate(L) if p in S) for L in var_points]


# --------------------------------------------------------------------------- #
def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--ms", default="1,2,3,4,5,6,7")
    ap.add_argument("--sample", type=int, default=6)
    ap.add_argument("--budget", type=float, default=40.0)
    ap.add_argument("--tag", default="")
    args = ap.parse_args()
    ms = [int(x) for x in args.ms.split(",") if x]
    t0 = time.time()
    pts, lines = build()
    point_lines = [[] for _ in pts]
    for li, L in enumerate(lines):
        for p in L:
            point_lines[p].append(li)

    spread = find_spread(len(pts), lines, point_lines)
    assert len(spread) == Q * Q + 1
    cov = set()
    for li in spread:
        assert not (cov & set(lines[li]))
        cov |= set(lines[li])
    assert len(cov) == len(pts)
    print(f"[geom] {len(pts)} points, {len(lines)} isotropic lines, "
          f"spread {len(spread)} lines covers {len(cov)} points", flush=True)

    # committed m-ovoids of W(3,7) (Singer-orbit unions, census_q7.json)
    known = {}
    cpath = os.path.join(HERE, "..", "w37-dualside-census-20261205", "output",
                         "census_q7.json")
    if os.path.exists(cpath):
        cd = json.load(open(cpath))
        for key, rec in cd.get("point_side", {}).items():
            z = rec.get("z")
            if z:
                known[int(key)] = set(j for j, v in enumerate(z) if v)

    res = {"geometry": {"points": len(pts), "isotropic_lines": len(lines),
                        "spread_size": len(spread)},
           "spread_lines": [[int(p) for p in lines[li]] for li in spread],
           "validation": {}, "runs": {}}
    found = {}

    for m in ms:
        var_points, domains, con_pairs, var_links, masks = model(
            m, pts, lines, point_lines, spread)
        assert len(con_pairs) == len(lines) - len(spread)
        truth = assignment_of(known[m], var_points) if m in known else None
        entry = {"domain_size": len(masks), "constraints": len(con_pairs),
                 "vars": len(var_points), "ground_truth": truth is not None}

        # (a) does the known object satisfy the spread constraints?
        if truth is not None:
            bad = 0
            for pairs in con_pairs:
                if sum(1 for vi, bit in pairs if truth[vi] & bit) != m:
                    bad += 1
            assert bad == 0, (m, bad)
            res["validation"][str(m)] = {"known_object_size": len(known[m]),
                                         "violating_constraints": 0}

        # (b) root propagation, guarded by the ground truth
        ok, visits, ci, _dom = root_propagate(
            m, var_points, con_pairs, var_links, masks, truth)
        entry["root_propagation"] = {"survives": ok, "visits": visits,
                                     "refuted_at": ci}
        print(f"[m={m}] domain={len(masks):3d} root-propagation "
              f"{'INFEASIBLE' if not ok else 'survives'} (visits={visits})",
              flush=True)

        # (c) local search
        budget = args.budget
        cost, assign, restart, step, sat = min_conflicts(
            m, var_points, con_pairs, var_links, masks,
            random.Random(20261206 + m), deadline=time.time() + budget,
            sample_k=args.sample)
        entry["min_conflicts"] = {"sat": sat, "best_cost": cost,
                                  "restarts": restart, "steps": step,
                                  "sample_k": args.sample,
                                  "budget_s": budget}
        print(f"[m={m}] min-conflicts sat={sat} best_cost={cost} "
              f"restarts={restart}", flush=True)
        if sat:
            S = mask_to_points(assign, var_points)
            good, bad = verify(S, lines, m)
            entry["witness_size"] = len(S)
            entry["witness_verified"] = good
            assert good and len(S) == m * (Q * Q + 1), (good, len(S), m)
            found[m] = S
            json.dump({"m": m, "points": S},
                      open(os.path.join(OUT, f"witness_m{m}.json"), "w"))
        entry["elapsed_s"] = round(time.time() - t0, 2)
        res["runs"][str(m)] = entry

    res["found"] = sorted(found)
    res["settings"] = {"ms": ms, "sample_k": args.sample,
                       "budget_s": args.budget, "tag": args.tag,
                       "max_steps_per_restart": 6000,
                       "move": "replace one spread line's m-subset",
                       "note": "budgets are wall clock, so outcomes are not "
                               "reproducible run to run"}
    name = f"spread_csp{('_' + args.tag) if args.tag else ''}.json"
    json.dump(res, open(os.path.join(OUT, name), "w"), indent=1)
    print(f"[done] found m = {sorted(found)} in {time.time() - t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()
