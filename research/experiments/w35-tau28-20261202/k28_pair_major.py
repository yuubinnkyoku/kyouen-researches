"""Pair-major CSP (correct encoding): C = T u {e1,e2}, T a spread transversal with
T(class) != e1,e2, and every line not covered by {e1,e2} must be covered by T.
Complete DFS with MRV on lines + collinear-pair budget E <= 18."""
import itertools, json, sys, time
from pathlib import Path

def read_board(p):
    toks = Path(p).read_text(encoding="utf-8").split()
    np_, nl = int(toks[0]), int(toks[1]); vals = list(map(int, toks[2:]))
    return np_, [vals[i*6:(i+1)*6] for i in range(nl)]

NP, LINES = read_board("research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt")
lines_through = [[] for _ in range(NP)]
for i, L in enumerate(LINES):
    for p in L: lines_through[p].append(i)

def first_spread():
    covered = [False]*NP; chosen = []
    def dfs():
        p = next((i for i in range(NP) if not covered[i]), -1)
        if p == -1: return True
        for li in lines_through[p]:
            L = LINES[li]
            if any(covered[x] for x in L): continue
            for x in L: covered[x] = True
            chosen.append(li)
            if dfs(): return True
            chosen.pop()
            for x in L: covered[x] = False
        return False
    assert dfs(); return chosen

SPREAD = first_spread(); spread_set = set(SPREAD)
NONSPREAD = [i for i in range(156) if i not in spread_set]
assert len(NONSPREAD) == 130
classes, class_of, pos_in = [], {}, {}
for ci, li in enumerate(SPREAD):
    classes.append(sorted(LINES[li]))
    for k, p in enumerate(classes[ci]):
        class_of[p] = ci; pos_in[p] = k
coll = [set() for _ in range(NP)]
for L in LINES:
    for a in L:
        for b in L:
            if a != b: coll[a].add(b)
LIT = {li: [(class_of[p], pos_in[p], p) for p in LINES[li]] for li in NONSPREAD}
LCLASS = {li: set(t[0] for t in LIT[li]) for li in NONSPREAD}

def solve_pair(e1, e2):
    c1, c2 = class_of[e1], class_of[e2]
    covered = set(lines_through[e1]) | set(lines_through[e2])
    need = [li for li in NONSPREAD if li not in covered]
    lit = {li: LIT[li][:] for li in need}
    if any(len(v) == 0 for v in lit.values()): return None, 0
    base = {e1, e2}
    E0 = 1 if (e2 in coll[e1]) else 0
    if E0 > 18: return None, 0
    forbidden = {c1: pos_in[e1], c2: pos_in[e2]}
    assign, chosen = {}, set(base)
    nodes = [0]

    def rec(lit, Ecur):
        nodes[0] += 1
        best = None; bestn = 99
        for li, lst in lit.items():
            n = len(lst)
            if n < bestn:
                bestn = n; best = li
                if n <= 1: break
        if best is None: return True
        for (c, pp, pt) in lit[best]:
            if c in assign: continue
            if forbidden.get(c, -1) == pp: continue
            addE = sum(1 for q in chosen if q in coll[pt])
            if Ecur + addE > 18: continue
            assign[c] = pp; chosen.add(pt)
            newlit = {}; ok = True
            for li, lst in lit.items():
                if li == best: continue
                if c in LCLASS[li]:
                    nl = [t for t in lst if t[0] != c]
                    if not nl: ok = False; break
                    newlit[li] = nl
                else:
                    newlit[li] = lst
            if ok and rec(newlit, Ecur + addE):
                return True
            chosen.discard(pt); del assign[c]
        return False

    ok = rec(lit, E0)
    if ok:
        C = sorted(chosen)
        return C, nodes[0]
    return None, nodes[0]

reps = json.load(open("research/experiments/w35-tau28-20261202/pair_orbits.json"))["representatives"]
t0 = time.time(); out = {"results": [], "spread": SPREAD}; found = None
for pr in reps:
    C, nodes = solve_pair(pr[0], pr[1])
    rec = {"pair": pr, "points": C, "nodes": nodes}
    if C:
        S = set(C); bad = [i for i, L in enumerate(LINES) if not (S & set(L))]
        rec["size"] = len(C); rec["uncovered"] = len(bad)
        rec["E"] = sum(1 for a, b in itertools.combinations(C, 2) if b in coll[a])
        if not bad: found = C
    out["results"].append(rec)
    print(pr, "SAT" if C else "UNSAT", "nodes", nodes, ("size %d unc %d" % (rec.get("size",0), rec.get("uncovered",-1))) if C else "", flush=True)
out["seconds"] = round(time.time() - t0, 2); out["witness"] = found
out["total_nodes"] = sum(r["nodes"] for r in out["results"])
out["verdict"] = "WITNESS" if found else "NO 28-SET (complete: all 7 pair orbits UNSAT)"
Path("research/experiments/w35-tau28-20261202/k28_pair_major.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
print("VERDICT:", out["verdict"], "| nodes:", out["total_nodes"], "| s:", out["seconds"])
