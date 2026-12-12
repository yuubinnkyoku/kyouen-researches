"""Two-color Sim on hexagonal Eisenstein patches (R=1 exact; R=2 state census).

Generic retrograde over disjoint safe colour sets, reusing the sibling
hexpatch geometry (../eisenstein-hexpatch-20261212/geom_hex.py).
R=1 (7 points): full solve.  R=2 (19 points): BFS census shows the state
space explodes past 13M states by depth 9 (frontier still growing), so an
exact solve is not attempted here; only the lower-bound census is recorded.
Writes output/hex.json.
"""

import importlib.util
import json
import os
import sys
import time
from collections import deque

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
SIBLING = os.path.join(HERE, "..", "eisenstein-hexpatch-20261212", "geom_hex.py")


def _load():
    spec = importlib.util.spec_from_file_location("geom_hex_sim", SIBLING)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["geom_hex_sim"] = mod
    spec.loader.exec_module(mod)
    return mod


GH = _load()


def popcnt(x):
    return bin(x).count("1")


def solve_sim(m, quads):
    triples_at = [[] for _ in range(m)]
    for q in quads:
        full = 0
        for p in q:
            full |= 1 << p
        for p in q:
            triples_at[p].append(full & ~(1 << p))

    def completes(mask, p):
        return any(mask & t == t for t in triples_at[p])

    def p1_turn(a, b):
        return popcnt(a) == popcnt(b)

    index = {(0, 0): 0}
    states = [(0, 0)]
    preds = [[]]
    edges = 0
    head = 0
    while head < len(states):
        a, b = states[head]
        head += 1
        occ = a | b
        for p in range(m):
            if (occ >> p) & 1:
                continue
            edges += 1
            if p1_turn(a, b):
                if completes(a, p):
                    continue
                ns = (a | (1 << p), b)
            else:
                if completes(b, p):
                    continue
                ns = (a, b | (1 << p))
            if ns not in index:
                index[ns] = len(states)
                states.append(ns)
                preds.append([])
            preds[index[ns]].append(index[(a, b)])

    S = len(states)
    rem = [0] * S
    outcome = [0] * S
    q = deque()
    for i, (a, b) in enumerate(states):
        occ = a | b
        moves = [p for p in range(m) if not (occ >> p) & 1]
        rem[i] = len(moves)
        own = a if p1_turn(a, b) else b
        rem[i] -= sum(1 for p in moves if completes(own, p))
        if moves and rem[i] == 0:
            outcome[i] = 2 if p1_turn(a, b) else 1
            q.append(i)
    while q:
        i = q.popleft()
        oc = outcome[i]
        for pi in preds[i]:
            if outcome[pi] != 0:
                continue
            a, b = states[pi]
            mywin = 1 if p1_turn(a, b) else 2
            if oc == mywin:
                outcome[pi] = oc
                q.append(pi)
            else:
                rem[pi] -= 1
                if rem[pi] == 0:
                    outcome[pi] = 3 - mywin
                    q.append(pi)
    res0 = outcome[0]
    name = "draw" if res0 == 0 else ("first" if res0 == 1 else "second")
    return {
        "outcome": name,
        "states": S,
        "edges": edges,
        "p1_win_states": outcome.count(1),
        "p2_win_states": outcome.count(2),
        "draw_states": outcome.count(0),
    }


def census_r2(m, quads, timebox=120.0):
    triples_at = [[] for _ in range(m)]
    for q in quads:
        full = 0
        for p in q:
            full |= 1 << p
        for p in q:
            triples_at[p].append(full & ~(1 << p))

    def completes(mask, p):
        return any(mask & t == t for t in triples_at[p])

    t0 = time.time()
    seen = {(0, 0)}
    frontier = [(0, 0)]
    edges = 0
    depth = 0
    while frontier and time.time() - t0 < timebox:
        nxt = []
        for a, b in frontier:
            occ = a | b
            turn1 = popcnt(a) == popcnt(b)
            for p in range(m):
                if (occ >> p) & 1:
                    continue
                edges += 1
                if turn1:
                    if completes(a, p):
                        continue
                    ns = (a | (1 << p), b)
                else:
                    if completes(b, p):
                        continue
                    ns = (a, b | (1 << p))
                if ns not in seen:
                    seen.add(ns)
                    nxt.append(ns)
        frontier = nxt
        depth += 1
    completed = not frontier
    return {
        "states_lower_bound": len(seen),
        "edges_lower_bound": edges,
        "depth_reached": depth,
        "census_completed": completed,
    }


def main():
    results = {"boards": {}}
    for R in (1,):
        pts = GH.hex_points(R)
        m = len(pts)
        quads = GH.forbidden_quads(pts, GH.primary_forbidden)
        assert quads == GH.forbidden_quads(pts, GH.independent_forbidden)
        r = solve_sim(m, quads)
        r.update({"R": R, "points": m, "forbidden": len(quads)})
        results["boards"][f"hexR{R}"] = r
        print(f"hex R={R}: {r}", flush=True)
    # R=2 census under a short timebox (state-explosion evidence)
    pts = GH.hex_points(2)
    quads = GH.forbidden_quads(pts, GH.primary_forbidden)
    c = census_r2(len(pts), quads, timebox=120.0)
    c.update({"R": 2, "points": len(pts), "forbidden": len(quads)})
    results["boards"]["hexR2_census"] = c
    print(f"hex R=2 census: {c}", flush=True)
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "hex.json")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(results, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("wrote", path)


if __name__ == "__main__":
    main()
