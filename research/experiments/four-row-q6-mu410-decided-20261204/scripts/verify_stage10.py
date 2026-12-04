#!/usr/bin/env python3
# verify_stage10.py — INDEPENDENT Python re-verification of the profile-based
# two-fixed-row search for mu(4,10) (no code shared with the Node implementation).
# Derived from verify_stage11.py (K1675) with per-row-bounded arrangements
# (outer rows [2,5], inner rows [1,5]), m=11 -> 10, catalog 76 -> 61, and the
# m=10 16-stone witness.
#
#   stage2 <sigma> <perm> [limit]  — re-search every searched pair from
#       output/searched_m10_s<sigma>_p<perm>.csv: each must be eliminated
#       (no witness, no unknown)
#   stage1 <sigma> <perm> [step]   — recompute the quickfail classification
#       for every step-th pair and compare with the dump
#   control10                      — m=10 16-stone witness, fix rows (0,1)
#                                    = (full, 1 stone)
#   control10z                     — same witness, fix rows (2,3) = (full, full),
#                                    targets (5,1), completion on the 1-row
#
# Catalog: built from scratch by exact Fraction circumcenters of all point
# triples (independent of the Node (h,s,c,d) parameter enumeration).
# Arrangements: perms / sigmaMultisets / arrangementOf ported from the Node
# spec (fix the two smallest rows, ties by lower row index).
import sys, json, csv
from fractions import Fraction
from itertools import combinations

def build_catalog(m):
    pts = [(x, y) for y in range(4) for x in range(m)]
    circles = {}
    for p, q, r in combinations(pts, 3):
        d = (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])
        if d == 0:
            continue
        ax, ay = p; bx, by = q; cx, cy = r
        d2 = 2*(ax*(by-cy) + bx*(cy-ay) + cx*(ay-by))
        ux = ((ax*ax+ay*ay)*(by-cy) + (bx*bx+by*by)*(cy-ay) + (cx*cx+cy*cy)*(ay-by)) / d2
        uy = ((ax*ax+ay*ay)*(cx-bx) + (bx*bx+by*by)*(ax-cx) + (cx*cx+cy*cy)*(bx-ax)) / d2
        r2 = (ax-ux)**2 + (ay-uy)**2
        circles.setdefault((ux, uy, r2), set()).update([p, q, r])
    fam = set()
    for (ux, uy, r2), _ in circles.items():
        full = frozenset((x, y) for (x, y) in pts if (x-ux)**2 + (y-uy)**2 == r2)
        if len(full) >= 6:
            fam.add(full)
    return [frozenset(c) for c in fam]

def perms(multiset):
    out, seen = [], set()
    def rec(rem, cur):
        if len(cur) == 4:
            k = tuple(cur)
            if k not in seen:
                seen.add(k); out.append(list(cur))
            return
        for i in range(len(rem)):
            if i > 0 and rem[i] == rem[i-1]:
                continue
            cur.append(rem[i])
            rec(rem[:i] + rem[i+1:], cur)
            cur.pop()
    rec(sorted(multiset), [])
    return out

def sigma_multisets(sigma):
    out = []
    for a in range(2, 6):
        for b in range(a, 6):
            for c in range(b, 6):
                for d in range(c, 6):
                    if a + b + c + d == sigma:
                        out.append([a, b, c, d])
    return out

def arrangements(sigma):
    # per-row-bounded tuples: outer rows (0,3) in [2,5], inner rows (1,2) in [1,5]
    allp = []
    for a0 in range(2, 6):
        for a1 in range(1, 6):
            for a2 in range(1, 6):
                for a3 in range(2, 6):
                    if a0 + a1 + a2 + a3 == sigma:
                        allp.append([a0, a1, a2, a3])
    out = []
    for profile in allp:
        order = sorted(range(4), key=lambda r: (profile[r], r))
        fixRows = sorted([order[0], order[1]])
        freeRows = sorted([order[2], order[3]])
        targets = [profile[freeRows[0]], profile[freeRows[1]]]
        completion = [p for p in (0, 1) if targets[p] < 5]
        out.append({"profile": profile, "fix": fixRows, "free": freeRows,
                    "targets": targets, "completion": completion,
                    "fixSizes": [profile[fixRows[0]], profile[fixRows[1]]]})
    return out

class Engine:
    def __init__(self, m, arr):
        self.m = m
        self.fix = arr["fix"]; self.free = arr["free"]
        self.targets = arr["targets"]; self.completion = arr["completion"]
        cat = build_catalog(m)
        self.NC = len(cat)
        self.fixsets = []   # per circle: [frozenset cols in fix row0, frozenset cols in fix row1]
        self.freecells = [] # per circle: tuple of free-cell indices t = pos*m + x
        for c in cat:
            fs = [frozenset(x for (x, y) in c if y == self.fix[0]),
                  frozenset(x for (x, y) in c if y == self.fix[1])]
            fc = tuple(self.free.index(y)*m + x for (x, y) in c if y not in self.fix)
            self.fixsets.append(fs)
            self.freecells.append(fc)
        self.inc_fix = [[[] for _ in range(m)] for _ in range(2)]
        self.inc_free = [[] for _ in range(2*m)]
        for id, c in enumerate(cat):
            for (x, y) in c:
                if y == self.fix[0]: self.inc_fix[0][x].append(id)
                elif y == self.fix[1]: self.inc_fix[1][x].append(id)
                else: self.inc_free[self.free.index(y)*m + x].append(id)
        self.subsets = []
        for fc in self.freecells:
            by = {k: list(combinations(fc, k)) for k in range(len(fc)+1)}
            self.subsets.append(by)
        self.A0 = list(combinations(range(m), arr["fixSizes"][0]))
        self.A1 = list(combinations(range(m), arr["fixSizes"][1]))

    def pair_search(self, i, j, cap_nodes=10**7, cap_fill=2*10**6):
        return self.pair_search_sets(self.A0[i], self.A1[j], cap_nodes, cap_fill)

    def pair_search_sets(self, setA, setB, cap_nodes=10**7, cap_fill=2*10**6):
        setA = frozenset(setA); setB = frozenset(setB)
        m = self.m
        NEED = [0]*self.NC
        for id in range(self.NC):
            f = len(setA & self.fixsets[id][0]) + len(setB & self.fixsets[id][1])
            if f > 4:
                return {"status": "infeasible"}
            NEED[id] = 5 - f
        demands = []
        for p, s in ((0, setA), (1, setB)):
            if len(s) < 5:
                for x in range(m):
                    if x not in s:
                        demands.append((p, x))
        options = []
        for (p, x) in demands:
            opts = []
            for id in self.inc_fix[p][x]:
                nd = NEED[id]
                if 1 <= nd <= len(self.freecells[id]):
                    for T in self.subsets[id][nd]:
                        opts.append((id, T))
            if not opts:
                return {"status": "quickfail"}
            options.append(opts)
        st = {"nodes": 0, "cap": cap_nodes, "aborted": False,
              "fillLeafs": 0, "fillCap": cap_fill, "fillAborted": False}
        aFree = [0]*self.NC
        rowCnt = [0, 0]
        placed = set()
        failed = set()
        inc_free = self.inc_free; freecells = self.freecells

        def place(T):
            add = []
            d0 = d1 = 0
            for t in T:
                if t not in placed:
                    add.append(t)
                    if t < m: d0 += 1
                    else: d1 += 1
            if rowCnt[0]+d0 > self.targets[0] or rowCnt[1]+d1 > self.targets[1]:
                return None
            addset = set(add)
            for t in add:
                for id in inc_free[t]:
                    extra = len(addset & set(freecells[id]))
                    if aFree[id] + extra > NEED[id]:
                        return None
            for t in add:
                placed.add(t)
                rowCnt[t // m] += 1
                for id in inc_free[t]:
                    aFree[id] += 1
            return add

        def unplace(add):
            for t in add:
                placed.discard(t)
                rowCnt[t // m] -= 1
                for id in inc_free[t]:
                    aFree[id] -= 1

        def satisfied(d):
            p, x = d
            for id in self.inc_fix[p][x]:
                if NEED[id] >= 1 and aFree[id] == NEED[id]:
                    return True
            return False

        def completion_ok():
            for p in self.completion:
                for x in range(m):
                    t = p*m + x
                    if t in placed:
                        continue
                    ok = False
                    for id in self.inc_free[t]:
                        if NEED[id] >= 1 and aFree[id] == NEED[id]:
                            ok = True; break
                    if not ok:
                        return False
            return True

        def fill_all():
            if rowCnt[0] == self.targets[0] and rowCnt[1] == self.targets[1]:
                st["fillLeafs"] += 1
                if st["fillLeafs"] > st["fillCap"]:
                    st["fillAborted"] = True
                    return False
                if not self.completion:
                    return True
                return completion_ok()
            if rowCnt[0] < self.targets[0] and rowCnt[1] < self.targets[1]:
                r = 0 if (self.targets[0]-rowCnt[0] <= self.targets[1]-rowCnt[1]) else 1
            elif rowCnt[0] < self.targets[0]:
                r = 0
            else:
                r = 1
            for x in range(m):
                t = r*m + x
                if t in placed:
                    continue
                add = place((t,))
                if add is not None:
                    if fill_all():
                        return True
                    unplace(add)
                    if st["fillAborted"]:
                        return False
            return False

        def visit():
            key = frozenset(placed)
            if key in failed:
                return False
            st["nodes"] += 1
            if st["nodes"] > st["cap"]:
                st["aborted"] = True
                return False
            best = -1; bestlen = None; any_unsat = False
            for di, d in enumerate(demands):
                if satisfied(d):
                    continue
                any_unsat = True
                L = len(options[di])
                if bestlen is None or L < bestlen:
                    bestlen = L; best = di
                if bestlen == 0:
                    break
            if not any_unsat:
                if fill_all():
                    return True
                failed.add(key)
                return False
            if bestlen == 0:
                failed.add(key)
                return False
            for (id, T) in options[best]:
                add = place(T)
                if add is not None:
                    if visit():
                        return True
                    unplace(add)
                    if st["aborted"] or st["fillAborted"]:
                        return False
            failed.add(key)
            return False

        if visit():
            rows = [[], [], [], []]
            for x in sorted(setA): rows[self.fix[0]].append(x)
            for x in sorted(setB): rows[self.fix[1]].append(x)
            for t in sorted(placed): rows[self.free[t // m]].append(t % m)
            return {"status": "witness", "rows": rows, "nodes": st["nodes"],
                    "fillLeafs": st["fillLeafs"]}
        if st["fillAborted"]:
            return {"status": "unknown", "reason": "fillcap", "nodes": st["nodes"]}
        if st["aborted"]:
            return {"status": "unknown", "reason": "nodecap", "nodes": st["nodes"]}
        return {"status": "eliminated", "nodes": st["nodes"], "fillLeafs": st["fillLeafs"]}

def load_searched(m, sigma, perm):
    fn = f"output/searched_m{m}_s{sigma}_p{perm}.csv"
    with open(fn) as f:
        return [tuple(map(int, line.strip().split(","))) for line in f if line.strip()]

def main():
    mode = sys.argv[1]
    if mode == "control10":
        arr = {"fix":[0,1], "free":[2,3], "targets":[5,5], "completion":[], "fixSizes":[5,1]}
        eng = Engine(10, arr)
        assert eng.NC == 61, f"catalog mismatch: {eng.NC} != 61"
        W = [[2,3,4,5,6],[0],[1,3,4,5,8],[3,4,5,6,7]]
        res = eng.pair_search_sets(W[0], W[1])
        print(json.dumps({"control": "m10-fix01-(full,1)-free23-(5,5)", "circles": eng.NC,
                          "status": res["status"], "nodes": res.get("nodes"),
                          "rows": res.get("rows")}, indent=1))
        sys.exit(0 if res["status"] == "witness" else 1)
    if mode == "control10z":
        arr = {"fix":[2,3], "free":[0,1], "targets":[5,1], "completion":[1], "fixSizes":[5,5]}
        eng = Engine(10, arr)
        assert eng.NC == 61, f"catalog mismatch: {eng.NC} != 61"
        W = [[2,3,4,5,6],[0],[1,3,4,5,8],[3,4,5,6,7]]
        res = eng.pair_search_sets(W[2], W[3])
        print(json.dumps({"control": "m10-fix23-(full,full)-targets(5,1)-completion1row",
                          "circles": eng.NC, "status": res["status"],
                          "nodes": res.get("nodes"), "fillLeafs": res.get("fillLeafs"),
                          "rows": res.get("rows")}, indent=1))
        sys.exit(0 if res["status"] == "witness" else 1)
    if mode == "control10z":
        arr = {"fix":[1,2], "free":[0,3], "targets":[4,4], "completion":[0,1], "fixSizes":[5,5]}
        eng = Engine(10, arr)
        assert eng.NC == 61, f"catalog mismatch: {eng.NC} != 61"
        W = [[0,1,2,3],[3,5,6,7,8],[0,3,5,6,8],[3,5,6,9]]
        res = eng.pair_search_sets(W[1], W[2])
        print(json.dumps({"control": "m10-fix12-(full,full)-zero-demands-fill(4,4)",
                          "circles": eng.NC, "status": res["status"],
                          "nodes": res.get("nodes"), "fillLeafs": res.get("fillLeafs"),
                          "rows": res.get("rows")}, indent=1))
        sys.exit(0 if res["status"] == "witness" else 1)
    m = 10
    sigma = int(sys.argv[2]); perm = int(sys.argv[3])
    arr = arrangements(sigma)[perm]
    eng = Engine(m, arr)
    assert eng.NC == 61, f"catalog mismatch: {eng.NC} != 61"
    if mode == "stage2":
        searched = load_searched(m, sigma, perm)
        limit = int(sys.argv[4]) if len(sys.argv) > 4 else len(searched)
        tally = {"eliminated": 0, "witness": 0, "unknown": 0, "quickfail": 0, "other": 0}
        bad = []
        for (i, j) in searched[:limit]:
            res = eng.pair_search(i, j)
            s = res["status"]
            if s in tally: tally[s] += 1
            else: tally["other"] += 1
            if s != "eliminated" and len(bad) < 50:
                bad.append({"i": i, "j": j, "res": res})
        checked = min(limit, len(searched))
        print(json.dumps({"stage2": f"m{m}_s{sigma}_p{perm}", "profile": arr["profile"],
                          "checked": checked, "of": len(searched), "tally": tally, "bad": bad,
                          "verdict": "PASS" if (tally["eliminated"] == checked) else "FAIL"}))
        sys.exit(0 if tally["eliminated"] == checked else 1)
    if mode == "stage1":
        step = int(sys.argv[4]) if len(sys.argv) > 4 else 1
        searched = set(load_searched(m, sigma, perm))
        n0, n1 = len(eng.A0), len(eng.A1)
        mism_qf_in_dump = 0
        mism_not_qf_missing = 0
        checked = 0
        for i in range(0, n0):
            for j in range(0, n1, step):
                checked += 1
                res = eng.pair_search(i, j)
                py_searchable = (res["status"] != "quickfail")
                node_searched = (i, j) in searched
                if py_searchable and not node_searched:
                    mism_not_qf_missing += 1
                elif not py_searchable and node_searched:
                    mism_qf_in_dump += 1
        print(json.dumps({"stage1": f"m{m}_s{sigma}_p{perm}", "profile": arr["profile"],
                          "step": step, "checked": checked,
                          "mismatches": {"py_searchable_node_quickfailed": mism_not_qf_missing,
                                         "py_quickfail_node_searched": mism_qf_in_dump},
                          "verdict": "PASS" if (mism_not_qf_missing == 0 and mism_qf_in_dump == 0) else "FAIL"}))
        sys.exit(0 if (mism_not_qf_missing == 0 and mism_qf_in_dump == 0) else 1)
    raise SystemExit("unknown mode")

main()
