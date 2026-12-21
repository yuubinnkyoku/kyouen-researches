"""DECISIVE: complete search for a 28-point blocking set of W(3,5).

Reduction: fix a spread S (26 disjoint lines covering all 156 points).  Any blocking C
with |C|=28 meets every class and sum_i |C cap L_i| = 28, so C = T u {e1,e2} with T a
transversal (exactly one point per class).  Hence C exists  <=>  for some unordered pair
{e1,e2} of points there is a transversal covering every non-spread line not already
covered by {e1,e2}.  The pairs form only 7 orbits under a subgroup of the spread
stabiliser (pair_orbits.py), so 7 SAT instances decide the question.
"""
import itertools, json, os, sys, time
from pathlib import Path
sys.path.insert(0, os.path.join(os.environ["TEMP"], "pysatenv"))
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType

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
classes, class_of = [], {}
for ci, li in enumerate(SPREAD):
    classes.append(sorted(LINES[li]))
    for p in classes[ci]: class_of[p] = ci
def var(p): return class_of[p]*6 + classes[class_of[p]].index(p) + 1
class_vars = [[var(p) for p in classes[ci]] for ci in range(26)]
cov = {li: [var(p) for p in LINES[li]] for li in NONSPREAD}
assert len(NONSPREAD) == 130

def cnf(extras):
    cls = []
    cnt = {}
    for e in extras: cnt[class_of[e]] = cnt.get(class_of[e], 0) + 1
    for ci in range(26):
        cls.append(class_vars[ci][:])                        # at least one per class
        cap = 1 + cnt.get(ci, 0)
        vb = class_vars[ci]
        if cap == 1:
            for a, b in itertools.combinations(vb, 2): cls.append([-a, -b])
        elif cap == 2:
            for t in itertools.combinations(vb, 3): cls.append([-t[0], -t[1], -t[2]])
        else:
            for t in itertools.combinations(vb, 4): cls.append([-t[0], -t[1], -t[2], -t[3]])
    for e in extras: cls.append([var(e)])
    for li in NONSPREAD: cls.append(cov[li][:])
    return cls

def verify(C):
    S = set(C)
    bad = [i for i, L in enumerate(LINES) if not (S & set(L))]
    return len(C), len(bad), bad[:5]

reps = json.load(open("research/experiments/w35-tau28-20261202/pair_orbits.json"))["representatives"]
print("orbit representatives:", reps)
out = {"spread": SPREAD, "orbits": len(reps), "results": []}
t0 = time.time()
found = None
for pr in reps:
    e1, e2 = pr
    with Cadical153(bootstrap_with=cnf([e1, e2])) as s:
        sat = s.solve()
        model = s.get_model() if sat else None
    rec = {"pair": [e1, e2], "sat": bool(sat)}
    if sat:
        C = sorted(p for p in range(NP) if model[var(p)-1] > 0)
        rec["size"], rec["uncovered"], rec["verify"] = verify(C)
        rec["points"] = C
        if rec["uncovered"] == 0: found = C
    out["results"].append(rec)
    print(json.dumps(rec)[:200], flush=True)
out["seconds"] = round(time.time()-t0, 2)
out["witness"] = found
out["verdict"] = ("WITNESS 28-set" if found else "NO 28-set (all 7 orbits UNSAT)")
Path("research/experiments/w35-tau28-20261202/k28_decided.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
print("VERDICT:", out["verdict"], "| seconds:", out["seconds"])
