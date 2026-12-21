"""Stage A: no ovoid (26-point set meeting every line in 1).
Stage B: find 3-ovoids (78 points, 3 per line) and test symmetric differences.
Stage SECOND: search for a second 2-ovoid through 5 fixed points of the stored one.
Usage: python stage_ab.py {a|b|second}
"""
import json
import math
import random
import sys
import time

from struct_core import (BOP, LINES, NLINES, NPTS, is_t_ovoid, line_counts,
                         load_ovoid, solve_cis, survey, write_json)


# ------------------------------------------------------------------ (a) ovoids
def stage_a():
    out = {}
    t0 = time.time()
    res = solve_cis(1, max_solutions=3, time_cap=60.0, node_cap=4_000_000)
    out["t_1_search"] = dict(count=res["count"], complete=res["complete"],
                             nodes=res["nodes"], seconds=res["seconds"],
                             timeout=res["timeout"],
                             samples=[sorted(s) for s in res["solutions"]])
    out["solutions_found"] = res["count"]
    # sanity: 26 points on 156 lines with 6 lines/point -> 26*6 = 156 incidences
    out["counting_check"] = {"26_points_x_6_lines": 26 * 6, "lines": NLINES}
    # also: a 26-point transitive "half" of the 2-ovoid can only meet each line
    # in 0..1; test the best possible halves of the stored 2-ovoid
    O = set(load_ovoid())
    out["stored_survey"] = survey(O)
    out["seconds_total"] = round(time.time() - t0, 2)
    write_json("stage_a.json", out)
    print(json.dumps(out, indent=1))
    return out


# ------------------------------------------------------- local search for t-ovoids
def sa_t_ovoid(t, time_cap=30.0, seed=1, forced=()):
    target = t * NLINES // 6
    rng = random.Random(seed)
    cnt = [0] * NLINES
    S = set()

    def add(p):
        S.add(p)
        for bi in BOP[p]:
            cnt[bi] += 1

    def rem(p):
        S.discard(p)
        for bi in BOP[p]:
            cnt[bi] -= 1

    pts = list(range(NPTS))
    rng.shuffle(pts)
    for p in forced:
        add(p)
    for p in pts:
        if len(S) >= target:
            break
        if p not in S:
            add(p)
    if len(S) != target:
        return None, None
    score = sum((c - t) ** 2 for c in cnt)
    best, bestS = score, set(S)
    t0 = time.time()
    it = 0
    T0, T1 = 3.0, 0.05
    while best > 0 and time.time() - t0 < time_cap:
        it += 1
        frac = (time.time() - t0) / time_cap
        T = T0 * (T1 / T0) ** frac
        p = rng.choice(tuple(S))
        q = rng.randrange(NPTS)
        tries = 0
        while q in S and tries < 50:
            q = rng.randrange(NPTS)
            tries += 1
        if q in S:
            continue
        aff = set(BOP[p]) | set(BOP[q])
        old = 0
        for bi in aff:
            old += (cnt[bi] - t) ** 2
        rem(p)
        add(q)
        new = 0
        for bi in aff:
            new += (cnt[bi] - t) ** 2
        d = new - old
        if d <= 0 or rng.random() < math.exp(-d / max(T, 1e-9)):
            score += d
            if score < best:
                best, bestS = score, set(S)
        else:
            rem(q)
            add(p)
    return (bestS if best == 0 else None), dict(score=best, iters=it,
                                                seconds=round(time.time() - t0, 2))


def find_t_ovoids(t, nwant=2, time_cap=40.0):
    found = []
    info = []
    seed = 100 + t
    t0 = time.time()
    while len(found) < nwant and time.time() - t0 < time_cap:
        S, meta = sa_t_ovoid(t, time_cap=min(12.0, time_cap - (time.time() - t0)),
                             seed=seed)
        seed += 1
        info.append(meta)
        if S is not None and is_t_ovoid(S, t):
            fs = frozenset(S)
            if fs not in found:
                found.append(fs)
    return found, info


def stage_b():
    out = {}
    t0 = time.time()
    ov3, info = find_t_ovoids(3, nwant=2, time_cap=40.0)
    out["local_search"] = info
    out["n_3ovoids"] = len(ov3)
    out["three_ovoids"] = [sorted(s) for s in ov3]
    out["three_ovoid_surveys"] = [survey(s) for s in ov3]
    if len(ov3) >= 2:
        A, Bh = ov3[0], ov3[1]
        sym = A ^ Bh
        h = line_counts(sym)
        inter = A & Bh
        out["symdiff_test"] = dict(
            size=len(sym),
            line_hist={str(k): h[k] for k in sorted(h)},
            n_lines_with_2=h.get(2, 0),
            n_lines_needed_for_2ovoid=NLINES,
            is_2ovoid=(len(sym) == 52 and h == {2: NLINES}),
            is_4ovoid=(len(sym) == 104 and h == {4: NLINES}),
            intersection_size=len(inter),
            intersection_line_hist={str(k): v for k, v in
                                    sorted(line_counts(inter).items())},
        )
        # how many elements of "symmetric difference of two 3-ovoids" match the
        # stored 2-ovoid as a set?
        O = frozenset(load_ovoid())
        out["stored_2ovoid_matches_symdiff"] = (sym == O)
        out["stored_2ovoid_equals_intersection"] = (frozenset(inter) == O)
        out["stored_vs_3ovoid"] = [
            dict(size_inter=len(O & s), line_hist_of_intersection=
                 {str(k): v for k, v in sorted(line_counts(O & s).items())})
            for s in ov3]
    # theory note: |A xor B cap L| = 6 - 2|A cap B cap L|, so a symdiff is a
    # 2-ovoid iff A cap B is a 2-ovoid, and then A \ (A cap B) is an ovoid.
    out["theory_note"] = ("|A^B cap L| = 6 - 2*|A cap B cap L| for 3-ovoids A,B, "
                          "so A^B is a 2-ovoid iff A cap B is a 2-ovoid; then "
                          "A minus (A cap B) has 26 points with exactly 1 point "
                          "on every line, i.e. an ovoid, which does not exist. "
                          "Hence no symmetric difference of two 3-ovoids is a "
                          "2-ovoid or a 4-ovoid (a 4-ovoid would need A cap B "
                          "an ovoid).")
    out["seconds_total"] = round(time.time() - t0, 2)
    write_json("stage_b.json", out)
    print(json.dumps({k: v for k, v in out.items() if k != "three_ovoids"}, indent=1))
    return out


# --------------------------------------------------------------- second 2-ovoid
def stage_second():
    O = frozenset(load_ovoid())
    out = {"stored_survey": survey(O)}
    t0 = time.time()
    attempts = []
    forced_all = sorted(O)
    found = []
    for k in (5, 4, 3):
        f = frozenset(forced_all[:k])
        res = solve_cis(2, forced=f, exclude=O, max_solutions=5,
                        time_cap=max(5.0, 45.0 - (time.time() - t0)),
                        node_cap=3_000_000)
        attempts.append(dict(n_forced=k, forced=sorted(f), count=res["count"],
                             complete=res["complete"], nodes=res["nodes"],
                             seconds=res["seconds"], timeout=res["timeout"],
                             hit_node_cap=res["hit_node_cap"],
                             new_solutions=[sorted(s) for s in res["solutions"]]))
        for s in res["solutions"]:
            if s != O and s not in found:
                found.append(s)
        if found or res["complete"]:
            break
    out["forced_point_attempts"] = attempts
    out["found"] = [sorted(s) for s in found]
    out["found_surveys"] = [survey(s) for s in found]
    out["any_new"] = [sorted(s) for s in found if s != O]
    out["stored_2ovoid_is_2ovoid"] = is_t_ovoid(O, 2)
    out["seconds_total"] = round(time.time() - t0, 2)
    write_json("stage_second.json", out)
    print(json.dumps({k: v for k, v in out.items() if k != "found"}, indent=1))
    return out


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "a"
    {"a": stage_a, "b": stage_b, "second": stage_second}[which]()
