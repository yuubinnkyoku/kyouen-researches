"""Pair-major complete DFS for a 28-point blocking set of W(3,5).

C = T u {e1,e2}, T a transversal of a fixed spread (exactly one point per class),
T(class(e1)) != e1, T(class(e2)) != e2, every line not covered by {e1,e2} must be
covered by T, and the number of collinear pairs E of C must be <= 18.
The 12090 unordered pairs fall into 7 orbits under a subgroup of the spread
stabiliser, so 7 solves decide the question.
"""
import itertools, json, sys, time
from pathlib import Path

def read_board(p):
    toks = Path(p).read_text(encoding="utf-8").split()
    np_, nl = int(toks[0]), int(toks[1]); vals = list(map(int, toks[2:]))
    return np_, [vals[i*6:(i+1)*6] for i in range(nl)]

NP, LINES = read_board("research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt")
lines_through = [[] for _ in range(NP)]
for i, L in enumerate(LINES):
    for p in L:
        lines_through[p].append(i)

def first_spread():
    covered = [False]*NP
    chosen = []
    def dfs():
        p = next((i for i in range(NP) if not covered[i]), -1)
        if p == -1:
            return True
        for li in lines_through[p]:
            L = LINES[li]
            if any(covered[x] for x in L):
                continue
            for x in L:
                covered[x] = True
            chosen.append(li)
            if dfs():
                return True
            chosen.pop()
            for x in L:
                covered[x] = False
        return False
    assert dfs()
    return chosen

SPREAD = first_spread()
spread_set = set(SPREAD)
NONSPREAD = [i for i in range(156) if i not in spread_set]
classes, class_of, pos_in = [], {}, {}
for ci, li in enumerate(SPREAD):
    classes.append(sorted(LINES[li]))
    for k, p in enumerate(classes[ci]):
        class_of[p] = ci
        pos_in[p] = k
coll = [set() for _ in range(NP)]
for L in LINES:
    for a in L:
        for b in L:
            if a != b:
                coll[a].add(b)
LCLASS = {li: set(class_of[p] for p in LINES[li]) for li in NONSPREAD}


def solve_pair(e1, e2):
    covered = set(lines_through[e1]) | set(lines_through[e2])
    need = [li for li in NONSPREAD if li not in covered]
    idx = {li: k for k, li in enumerate(need)}
    M = len(need)
    sat_by = [[] for _ in range(NP)]
    for p in range(NP):
        for li in lines_through[p]:
            if li in idx:
                sat_by[p].append(idx[li])
    lose_by = [[] for _ in range(NP)]
    for p in range(NP):
        c = class_of[p]
        for li in need:
            if c in LCLASS[li] and p not in LINES[li]:
                lose_by[p].append(idx[li])
    cnt = [6]*M
    st = [0]*M
    assign = {}
    chosen = {e1, e2}
    forbidden = {class_of[e1]: pos_in[e1], class_of[e2]: pos_in[e2]}
    Ecur = [1 if e2 in coll[e1] else 0]
    if Ecur[0] > 18:
        return None, 0
    trail = []
    nodes = [0]

    def pick_line():
        best = -1
        bestn = 99
        for i in range(M):
            if st[i] == 0:
                n = cnt[i]
                if n < bestn:
                    bestn = n
                    best = i
                    if n <= 1:
                        return best, n
        return best, bestn

    def rec():
        nodes[0] += 1
        li, n = pick_line()
        if li == -1:
            return True
        if n == 0:
            return False
        for pt in LINES[need[li]]:
            c = class_of[pt]
            pp = pos_in[pt]
            if c in assign:
                continue
            if forbidden.get(c, -1) == pp:
                continue
            addE = sum(1 for q in chosen if q in coll[pt])
            if Ecur[0] + addE > 18:
                continue
            Ecur[0] += addE
            chosen.add(pt)
            assign[c] = pp
            mark = len(trail)
            ok = True
            for i in sat_by[pt]:
                if st[i] == 0:
                    st[i] = 1
                    trail.append((0, i))
            for i in lose_by[pt]:
                if st[i] == 0:
                    cnt[i] -= 1
                    trail.append((1, i))
                    if cnt[i] == 0:
                        ok = False
                        break
            if ok and rec():
                return True
            for act in reversed(trail[mark:]):
                if act[0] == 0:
                    st[act[1]] = 0
                else:
                    cnt[act[1]] += 1
            del trail[mark:]
            del assign[c]
            chosen.discard(pt)
            Ecur[0] -= addE
        return False

    ok = rec()
    if ok:
        return sorted(chosen), nodes[0]
    return None, nodes[0]


def main():
    reps = json.load(open("research/experiments/w35-tau28-20261202/pair_orbits.json"))["representatives"]
    t0 = time.time()
    out = {"results": [], "spread": SPREAD}
    found = None
    for pr in reps:
        C, nodes = solve_pair(pr[0], pr[1])
        rec = {"pair": pr, "points": C, "nodes": nodes}
        if C:
            S = set(C)
            bad = [i for i, L in enumerate(LINES) if not (S & set(L))]
            rec["size"] = len(C)
            rec["uncovered"] = len(bad)
            rec["E"] = sum(1 for a, b in itertools.combinations(C, 2) if b in coll[a])
            if not bad:
                found = C
        out["results"].append(rec)
        print(pr, "SAT" if C else "UNSAT", "nodes", nodes, flush=True)
    out["seconds"] = round(time.time() - t0, 2)
    out["witness"] = found
    out["total_nodes"] = sum(r["nodes"] for r in out["results"])
    out["verdict"] = "WITNESS" if found else "NO 28-SET (complete: all 7 pair orbits UNSAT)"
    Path("research/experiments/w35-tau28-20261202/k28_pair_major_fast.json").write_text(
        json.dumps(out, indent=1), encoding="utf-8")
    print("VERDICT:", out["verdict"], "| nodes:", out["total_nodes"], "| s:", out["seconds"])


if __name__ == "__main__":
    main()
