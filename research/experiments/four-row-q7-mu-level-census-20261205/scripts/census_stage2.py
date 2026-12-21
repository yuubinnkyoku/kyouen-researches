#!/usr/bin/env python3
# census_stage2.py — INDEPENDENT Python ALL-SOLUTIONS re-census of the q=7
# mu-level maximal safe configurations (m=10 s21, m=11 s22, m=12 s23).
# Derived from the published verify_stage_q7.py (K1677): same from-scratch
# Fraction catalog, same arrangement contract, but the search collects EVERY
# solution of every pair (no first-witness stop, dedup by placed set,
# failed-set reused as fully-explored memo).  No code shared with the Node
# implementation.
#
#   census                       — catalog census m=7..15 (unchanged)
#   fullperm <m> <sigma> <perm> [i_from] [i_to] — scan ALL pairs of the
#       arrangement (optionally an outer-index range), collect all
#       solutions, compare EXACT set equality with the Node census JSONL
#       (output/census_m<m>_s<sigma>.jsonl restricted to this perm).
#   geom <m> <witnesses.jsonl>   — independent geometry verification of every
#       witness: safety (no 7 concyclic / 7 collinear, complete circle+line
#       census from scratch) and maximality (every empty cell row-blocked
#       (row has exactly 6 stones) or circle-blocked (some circle through it
#       has exactly 6 stones)).
#
# Derived from the published verify_stage10.py (K1676) spec with the q=7
# levels: catalog threshold >= 7 board points, circle-block |C n S| = 6,
# row cap 6.
#
#   stage2 <sigma> <perm> [limit]  — re-search every searched pair from
#       output/searched_m10_s<sigma>_p<perm>.csv: each must be eliminated,
#       except pairs where the Node run reported the arrangement's
#       first witness (cross-checked against output/result_q7_m10_s<sigma>.json)
#   stage1 <sigma> <perm> [step]   — recompute the quickfail classification
#       for every step-th pair and compare with the dump
#   controlW <witnesses.jsonl>    — for each published witness: fix its two
#       smallest rows, the search must find a witness
#   census                        — catalog census m=7..15 (expect m-3, all
#       8-point, incidences <= 2)
#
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
        if len(full) >= 7:
            fam.add(full)
    return [frozenset(c) for c in fam]

def arrangements(sigma):
    # ALL tuples a_i in [0,6] (row cap q-1 = 6), deterministic lex order —
    # same enumeration order as the Node arrangementsQ7.
    allp = []
    for a0 in range(7):
        for a1 in range(7):
            for a2 in range(7):
                for a3 in range(7):
                    if a0 + a1 + a2 + a3 == sigma:
                        allp.append([a0, a1, a2, a3])
    out = []
    for profile in allp:
        order = sorted(range(4), key=lambda r: (profile[r], r))
        fixRows = sorted([order[0], order[1]])
        freeRows = sorted([order[2], order[3]])
        targets = [profile[freeRows[0]], profile[freeRows[1]]]
        completion = [p for p in (0, 1) if targets[p] < 6]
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

    def pair_search(self, i, j, cap_nodes=10**10, cap_fill=10**9):
        return self.pair_search_sets(self.A0[i], self.A1[j], cap_nodes, cap_fill)

    def pair_search_sets(self, setA, setB, cap_nodes=10**10, cap_fill=10**9):
        setA = frozenset(setA); setB = frozenset(setB)
        m = self.m
        NEED = [0]*self.NC
        for id in range(self.NC):
            f = len(setA & self.fixsets[id][0]) + len(setB & self.fixsets[id][1])
            NEED[id] = 6 - f
            if NEED[id] < 1:
                return {"status": "infeasible"}
        demands = []
        for p, s in ((0, setA), (1, setB)):
            if len(s) < 6:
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

        solutions = set()

        def fill_all():
            if rowCnt[0] == self.targets[0] and rowCnt[1] == self.targets[1]:
                st["fillLeafs"] += 1
                if st["fillLeafs"] > st["fillCap"]:
                    st["fillAborted"] = True
                    return False
                if not self.completion or completion_ok():
                    solutions.add(frozenset(placed))
                return False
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
                fill_all()
                if not st["fillAborted"]:
                    failed.add(key)
                return False
            if bestlen == 0:
                failed.add(key)
                return False
            for (id, T) in options[best]:
                add = place(T)
                if add is not None:
                    visit()
                    unplace(add)
                    if st["aborted"] or st["fillAborted"]:
                        return False
            failed.add(key)
            return False

        visit()
        all_rows = []
        for pm in solutions:
            rows = [[], [], [], []]
            for x in sorted(setA): rows[self.fix[0]].append(x)
            for x in sorted(setB): rows[self.fix[1]].append(x)
            for t in sorted(pm): rows[self.free[t // m]].append(t % m)
            all_rows.append(rows)
        all_rows.sort()
        if st["fillAborted"]:
            return {"status": "unknown", "reason": "fillcap", "nodes": st["nodes"],
                    "fillLeafs": st["fillLeafs"], "sols": all_rows}
        if st["aborted"]:
            return {"status": "unknown", "reason": "nodecap", "nodes": st["nodes"],
                    "fillLeafs": st["fillLeafs"], "sols": all_rows}
        return {"status": "witness" if all_rows else "eliminated",
                "nodes": st["nodes"], "fillLeafs": st["fillLeafs"], "sols": all_rows}

def load_searched(m, sigma, perm):
    fn = f"output/searched_m{m}_s{sigma}_p{perm}.csv"
    with open(fn) as f:
        return [tuple(map(int, line.strip().split(","))) for line in f if line.strip()]

def arrangement_of_profile(profile):
    order = sorted(range(4), key=lambda r: (profile[r], r))
    fixRows = sorted([order[0], order[1]])
    freeRows = sorted([order[2], order[3]])
    targets = [profile[freeRows[0]], profile[freeRows[1]]]
    completion = [p for p in (0, 1) if targets[p] < 6]
    return {"profile": list(profile), "fix": fixRows, "free": freeRows,
            "targets": targets, "completion": completion,
            "fixSizes": [profile[fixRows[0]], profile[fixRows[1]]]}

def main():
    mode = sys.argv[1]
    if mode == "census":
        ok_all = True
        for m in range(7, 16):
            cat = build_catalog(m)
            inc = {}
            for c in cat:
                assert len(c) == 8, f"m={m}: non-8-point circle"
                for (x, y) in c:
                    inc[(x, y)] = inc.get((x, y), 0) + 1
            ok = len(cat) == m - 3 and all(v <= 2 for v in inc.values())
            print(json.dumps({"m": m, "circles": len(cat), "expect": m - 3,
                              "incidences_le_2": all(v <= 2 for v in inc.values()), "ok": ok}))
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
    if mode == "geom":
        m = int(sys.argv[2]); fn = sys.argv[3]
        pts = [(x, y) for y in range(4) for x in range(m)]
        # complete circle census from scratch (Fraction circumcenters)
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
        fam = []
        for (ux, uy, r2), _ in circles.items():
            full = frozenset((x, y) for (x, y) in pts if (x-ux)**2 + (y-uy)**2 == r2)
            if len(full) >= 3:
                fam.append(full)
        # complete line census from scratch
        lines = {}
        for p, q in combinations(pts, 2):
            dx, dy = q[0]-p[0], q[1]-p[1]
            g = 0
            def gg(a, b):
                a, b = abs(a), abs(b)
                while b: a, b = b, a % b
                return a
            g = gg(dx, dy)
            if g: dx //= g; dy //= g
            if dy < 0 or (dy == 0 and dx < 0): dx, dy = -dx, -dy
            c = dx*p[1] - dy*p[0]
            lines.setdefault((dx, dy, c), set()).update([p, q])
        linelist = [frozenset(v) for v in lines.values()]
        n = checked = 0
        fails = []
        with open(fn) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                w = json.loads(line)
                assert w["m"] == m
                S = frozenset((x, y) for y, row in enumerate(w["rows"]) for x in row)
                # profile / size checks
                prof = [len(r) for r in w["rows"]]
                assert sum(prof) == w["size"], f"size mismatch {w}"
                assert max(prof) <= 6, f"row cap violated {w}"
                # safety: no circle with >=7 stones, no line with >=7 stones
                safe = all(len(c & S) <= 6 for c in fam) and all(len(L & S) <= 6 for L in linelist)
                # maximality: every empty cell row-blocked or circle-blocked
                maximal = True
                for e in pts:
                    if e in S:
                        continue
                    ex, ey = e
                    row_blocked = sum(1 for (x, y) in S if y == ey) == 6
                    circ_blocked = any(len(c & S) == 6 for c in fam if e in c)
                    if not (row_blocked or circ_blocked):
                        maximal = False
                        break
                n += 1
                if safe and maximal:
                    checked += 1
                else:
                    fails.append({"rows": w["rows"], "safe": safe, "maximal": maximal})
        print(json.dumps({"geom": f"m{m}", "file": fn, "checked": checked, "of": n,
                          "fails": fails[:10], "verdict": "PASS" if checked == n and n > 0 else "FAIL"}))
        sys.exit(0 if checked == n and n > 0 else 1)

    m = int(sys.argv[2]); sigma = int(sys.argv[3]); perm = int(sys.argv[4])
    arr = arrangements(sigma)[perm]
    eng = Engine(m, arr)
    assert eng.NC == m - 3, f"catalog mismatch: {eng.NC} != {m-3}"
    if mode == "stage2":
        # expected witness pair from the Node result (first_witness i,j), if any
        node = json.load(open(f"output/result_q7_m{m}_s{sigma}.json"))
        node_arr = node["arrangements"][perm]
        wit_pair = None
        if node_arr.get("witnesses", 0) > 0 and node_arr.get("first_witness"):
            wit_pair = (node_arr["first_witness"]["i"], node_arr["first_witness"]["j"])
        searched = load_searched(m, sigma, perm)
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
        searched = set(load_searched(m, sigma, perm))
        # Node breaks each arrangement at its first witness: pairs after the
        # witness pair were never explored.  Restrict the comparison range to
        # the pairs Node actually visited (<= witness pair in iteration order).
        node = json.load(open(f"output/result_q7_m{m}_s{sigma}.json"))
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
    if mode == "fullperm":
        m = int(sys.argv[2]); sigma = int(sys.argv[3]); perm = int(sys.argv[4])
        i_from = int(sys.argv[5]) if len(sys.argv) > 5 else 0
        i_to = int(sys.argv[6]) if len(sys.argv) > 6 else None
        arr = arrangements(sigma)[perm]
        eng = Engine(m, arr)
        assert eng.NC == m - 3, f"catalog mismatch: {eng.NC} != {m-3}"
        n0 = len(eng.A0)
        i_to = n0 if i_to is None else min(i_to, n0)
        py_sols = []   # list of row-tuples
        tally = {"quickfail": 0, "searched": 0, "unknown": 0}
        for i in range(i_from, i_to):
            for j in range(len(eng.A1)):
                res = eng.pair_search(i, j)
                s = res["status"]
                if s in ("quickfail", "infeasible"):
                    tally["quickfail"] += 1
                elif s == "unknown":
                    tally["unknown"] += 1
                    tally["searched"] += 1
                else:
                    tally["searched"] += 1
                    py_sols.extend(res["sols"])
        # Node census solutions for this perm
        node_fn = f"output/census_m{m}_s{sigma}.jsonl"
        node_sols = []
        with open(node_fn) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                w = json.loads(line)
                if w["perm"] == perm and i_from <= w["i"] < i_to:
                    node_sols.append(w["rows"])
        py_set = set(tuple(tuple(r) for r in rows) for rows in py_sols)
        node_set = set(tuple(tuple(r) for r in rows) for rows in node_sols)
        ok = (py_set == node_set and tally["unknown"] == 0)
        print(json.dumps({"fullperm": f"m{m}_s{sigma}_p{perm}", "profile": arr["profile"],
                          "i_range": [i_from, i_to], "pairs": tally["quickfail"] + tally["searched"],
                          "tally": tally, "py_solutions": len(py_set),
                          "node_solutions": len(node_set),
                          "set_equal": py_set == node_set,
                          "only_py": len(py_set - node_set), "only_node": len(node_set - py_set),
                          "verdict": "PASS" if ok else "FAIL"}))
        sys.exit(0 if ok else 1)
    raise SystemExit("unknown mode")

main()
