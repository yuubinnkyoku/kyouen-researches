#!/usr/bin/env python3
# verify_stage_q5.py — INDEPENDENT Python re-verification of the q=5
# profile-based two-fixed-row search for mu(4,m) (no code shared with the
# Node implementation; catalog built from scratch by exact Fraction
# circumcenters of all point triples, arrangements = ALL tuples a_i in [0,4]).
#
# Derived from the published verify_stage_q7.py (K1677) spec with the q=5
# levels: catalog threshold >= 5 board points, circle-block |C n S| = 4,
# row cap 4.  NEW for q=5 (vs the q=7 verifier):
#   * NEED = 4 - f can be 0 (all 4 block stones among the two fixed rows):
#     such a circle is a valid block for its empty cells (satisfied at start,
#     stays satisfied since free placements are forbidden on it by the
#     capacity check), and the q=7 `NEED < 1 -> infeasible` return is gone.
#   * quickfail predicate: a demand cell (in a fixed row with < 4 stones)
#     fails iff it has NO catalog circle with NEED == 0 and NO circle with
#     1 <= NEED <= cntFree.  (Order-independent, so it matches the Node
#     fast path exactly.)
#
#   stage2 <m> <sigma> <perm> [limit]  — re-search every searched pair from
#       $SEARCHED_PREFIX_s<sigma>_p<perm>.csv: each must be eliminated,
#       except the pair where the Node run reported the arrangement's first
#       witness (cross-checked against $RESULT_FILE)
#   stage1 <m> <sigma> <perm> [step]   — recompute the quickfail
#       classification for every step-th pair and compare with the dump
#   controlW <witnesses.jsonl>         — for each published witness: fix its
#       two smallest rows, the search must find a witness
#   census                             — catalog census m=4..20 vs K1641
#       published counts (5,10,17,28,39,62,85,112) + incidence structure
#
import sys, json, os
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
        ux = Fraction((ax*ax+ay*ay)*(by-cy) + (bx*bx+by*by)*(cy-ay) + (cx*cx+cy*cy)*(ay-by), d2)
        uy = Fraction((ax*ax+ay*ay)*(cx-bx) + (bx*bx+by*by)*(ax-cx) + (cx*cx+cy*cy)*(bx-ax), d2)
        r2 = (ax-ux)**2 + (ay-uy)**2
        circles.setdefault((ux, uy, r2), set()).update([p, q, r])
    fam = set()
    for (ux, uy, r2), _ in circles.items():
        full = frozenset((x, y) for (x, y) in pts if (x-ux)**2 + (y-uy)**2 == r2)
        if len(full) >= 5:
            fam.add(full)
    return [frozenset(c) for c in fam]

def arrangements(sigma):
    # ALL tuples a_i in [0,4] (row cap q-1 = 4), deterministic lex order —
    # same enumeration order as the Node arrangementsQ5.
    allp = []
    for a0 in range(5):
        for a1 in range(5):
            for a2 in range(5):
                for a3 in range(5):
                    if a0 + a1 + a2 + a3 == sigma:
                        allp.append([a0, a1, a2, a3])
    out = []
    for profile in allp:
        order = sorted(range(4), key=lambda r: (profile[r], r))
        fixRows = sorted([order[0], order[1]])
        freeRows = sorted([order[2], order[3]])
        targets = [profile[freeRows[0]], profile[freeRows[1]]]
        completion = [p for p in (0, 1) if targets[p] < 4]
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
            NEED[id] = 4 - f          # q=5 block level 4; NEED=0 is a valid fixed-only block
        demands = []
        for p, s in ((0, setA), (1, setB)):
            if len(s) < 4:
                for x in range(m):
                    if x not in s:
                        demands.append((p, x))
        # q=5 quick check: demand fails iff no NEED==0 circle and no viable circle
        for (p, x) in demands:
            sat = False; viable = False
            for id in self.inc_fix[p][x]:
                nd = NEED[id]
                if nd == 0:
                    sat = True; break
                if 1 <= nd <= len(self.freecells[id]):
                    viable = True
            if sat:
                continue
            if not viable:
                return {"status": "quickfail"}
        options = []
        for (p, x) in demands:
            opts = []
            for id in self.inc_fix[p][x]:
                nd = NEED[id]
                if 1 <= nd <= len(self.freecells[id]):
                    for T in self.subsets[id][nd]:
                        opts.append((id, T))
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
                if aFree[id] == NEED[id]:   # q=5: NEED=0 (aFree=0) is a valid block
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
                        if aFree[id] == NEED[id]:   # q=5: NEED=0 allowed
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

def load_searched(prefix, sigma, perm):
    fn = f"{prefix}_s{sigma}_p{perm}.csv"
    with open(fn) as f:
        return [tuple(map(int, line.strip().split(","))) for line in f if line.strip()]

def arrangement_of_profile(profile):
    order = sorted(range(4), key=lambda r: (profile[r], r))
    fixRows = sorted([order[0], order[1]])
    freeRows = sorted([order[2], order[3]])
    targets = [profile[freeRows[0]], profile[freeRows[1]]]
    completion = [p for p in (0, 1) if targets[p] < 4]
    return {"profile": list(profile), "fix": fixRows, "free": freeRows,
            "targets": targets, "completion": completion,
            "fixSizes": [profile[fixRows[0]], profile[fixRows[1]]]}

def main():
    mode = sys.argv[1]
    if mode == "census":
        published = {4: 5, 5: 10, 6: 17, 7: 28, 8: 39, 9: 62, 10: 85, 11: 112}
        ok_all = True
        for m in range(4, 21):
            cat = build_catalog(m)
            inc = {}
            size_hist = {}
            for c in cat:
                size_hist[len(c)] = size_hist.get(len(c), 0) + 1
                for (x, y) in c:
                    inc[(x, y)] = inc.get((x, y), 0) + 1
            ok = True
            if m in published:
                ok = (len(cat) == published[m])
            maxinc = max(inc.values()) if inc else 0
            print(json.dumps({"m": m, "circles": len(cat), "published": published.get(m),
                              "match": ok, "size_hist": size_hist, "max_point_incidence": maxinc}))
            ok_all = ok_all and ok
        print(json.dumps({"census": "PASS" if ok_all else "FAIL"}))
        sys.exit(0 if ok_all else 1)
    if mode == "controlW":
        file = sys.argv[2]
        n = pass_ = fail = 0
        fails = []
        with open(file) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                w = json.loads(line)
                m = w["m"]
                arr = arrangement_of_profile([len(r) for r in w["rows"]])
                eng = Engine(m, arr)
                res = eng.pair_search_sets(w["rows"][arr["fix"][0]], w["rows"][arr["fix"][1]])
                n += 1
                if res["status"] == "witness":
                    pass_ += 1
                else:
                    fail += 1
                    if len(fails) < 10:
                        fails.append({"rows": w["rows"], "status": res["status"]})
        print(json.dumps({"control": "controlW", "file": file, "n": n,
                          "pass": pass_, "fail": fail, "fails": fails}))
        sys.exit(0 if fail == 0 and pass_ > 0 else 1)
    m = int(sys.argv[2]); sigma = int(sys.argv[3]); perm = int(sys.argv[4])
    arr = arrangements(sigma)[perm]
    eng = Engine(m, arr)
    prefix = os.environ.get("SEARCHED_PREFIX", f"output/searched_m{m}")
    if mode == "stage2":
        node = json.load(open(os.environ.get("RESULT_FILE", f"output/result_q5_m{m}_s{sigma}.json")))
        node_arr = node["arrangements"][perm]
        wit_pair = None
        if node_arr.get("witnesses", 0) > 0 and node_arr.get("first_witness"):
            wit_pair = (node_arr["first_witness"]["i"], node_arr["first_witness"]["j"])
        searched = load_searched(prefix, sigma, perm)
        limit = int(sys.argv[5]) if len(sys.argv) > 5 else len(searched)
        tally = {"eliminated": 0, "witness": 0, "unknown": 0, "quickfail": 0, "other": 0}
        bad = []
        wit_rows_seen = None
        for (i, j) in searched[:limit]:
            res = eng.pair_search(i, j)
            s = res["status"]
            if s in tally: tally[s] += 1
            else: tally["other"] += 1
            if wit_pair == (i, j):
                if s == "witness":
                    wit_rows_seen = res.get("rows")
                else:
                    bad.append({"i": i, "j": j, "expected": "witness", "got": s})
            else:
                if s != "eliminated" and len(bad) < 50:
                    bad.append({"i": i, "j": j, "res": {k: res[k] for k in ("status",)}})
        checked = min(limit, len(searched))
        ok = (tally["eliminated"] + tally["witness"] == checked
              and tally["unknown"] == 0 and tally["quickfail"] == 0
              and tally["other"] == 0
              and (wit_pair is None or wit_rows_seen is not None)
              and (wit_pair is None or (wit_pair in set(searched[:limit]))))
        print(json.dumps({"stage2": f"m{m}_s{sigma}_p{perm}", "profile": arr["profile"],
                          "checked": checked, "of": len(searched), "tally": tally,
                          "node_witness_pair": wit_pair, "py_witness_rows": wit_rows_seen,
                          "bad": bad, "verdict": "PASS" if ok else "FAIL"}))
        sys.exit(0 if ok else 1)
    if mode == "stage1":
        step = int(sys.argv[5]) if len(sys.argv) > 5 else 1
        searched = set(load_searched(prefix, sigma, perm))
        node = json.load(open(os.environ.get("RESULT_FILE", f"output/result_q5_m{m}_s{sigma}.json")))
        node_arr = node["arrangements"][perm]
        wit_i = wit_j = None
        if node_arr.get("witnesses", 0) > 0 and node_arr.get("first_witness"):
            wit_i = node_arr["first_witness"]["i"]; wit_j = node_arr["first_witness"]["j"]
        n0, n1 = len(eng.A0), len(eng.A1)
        mism_qf_in_dump = 0
        mism_not_qf_missing = 0
        checked = 0
        for i in range(0, n0):
            if wit_i is not None and i > wit_i:
                break
            for j in range(0, n1, step):
                if wit_i is not None and i == wit_i and j > wit_j:
                    break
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