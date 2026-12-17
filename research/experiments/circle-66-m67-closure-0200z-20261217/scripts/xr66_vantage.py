#!/usr/bin/env python3
# xr66_vantage.py — independent Python vantage for the m=67-on-board-66
# closure campaign (0100z long-lane session).
#
# Independent of the Node engine n66_closure.js in:
#   - language/runtime,
#   - enumeration code (complement-side DFS with ONLY the published
#     suffix-max budget pruning; NO sum-completion x/y pruning),
#   - cyclicity test (exact Fraction circumcircle via 2x2 Cramer,
#     xr_k2542_2315z XR4 lineage) instead of the det4-minor cyclicFast,
#   - XR2 census implementation.
#
# Checks (all must PASS):
#   V1  P(m) anchors (published counting side),
#   V2  campaign constants vs the independent 0030z precompute kit,
#   V3  assignment set (k, extras) identical to the Node census (71 cases),
#   V4  XR2 exact enumeration counts 71/71 identical,
#   V5  complement DFS closed counts + cyclic counts for ALL 71 cases
#       identical to the Node production run (closed total 49,656, cyclic 0),
#       with the DFS leaf count == XR2 enumeration count identity (no x/y
#       pruning on the Python side, so leaves are the full enumeration).
#
# Deterministic: no clocks/randomness in canonical output.

import json
import sys
from fractions import Fraction
from math import comb, isqrt

# ---------------- primitives ----------------
def build_primitives(rmax):
    prim = []
    for a in range(-rmax, rmax + 1):
        for b in range(-rmax, rmax + 1):
            if a == 0 and b == 0:
                continue
            x, y = abs(a), abs(b)
            while y:
                x, y = y, x % y
            if x == 1:
                prim.append((a, b, a * a + b * b))
    prim.sort(key=lambda p: (p[2], p[0], p[1]))
    return prim

PRIM = build_primitives(9)  # covers len^2 <= 74 comfortably (max |a| = 8)

def flo12(v2):
    # floor(sqrt(v2) * 10^12), exact
    return isqrt(v2 * 10 ** 24)

PLO = [0]
for v in PRIM:
    PLO.append(PLO[-1] + flo12(v[2]))

def bound_k(k, board):
    return (4 * (board - 1) * 408 - 239 * k) * 10 ** 12 // 408

# ---------------- campaign constants ----------------
BOARD, M = 66, 67
B66 = {k: bound_k(k, 66) for k in (2, 3, 4)}
LMAX = B66[2] - PLO[66]
DOM = [v for v in PRIM if flo12(v[2]) <= LMAX]
assert len(DOM) == 152, len(DOM)
assert sum(v[0] for v in DOM) == 0 and sum(v[1] for v in DOM) == 0
assert PLO[66] == 250208252914966 and PLO[67] == 256039204809811
assert PLO[68] == 261870156704656
assert B66[2] == 258828431372549 and B66[3] == 258242647058823 and B66[4] == 257656862745098
assert B66[4] - PLO[67] == 1617657935287
assert B66[3] - PLO[67] == 2203442249012
assert B66[2] - PLO[67] == 2789226562738
assert PLO[68] - B66[2] == 3041725332107  # m >= 68 excluded by budget
# boundary cleanliness
cut = DOM[-1][2]
nxt = next(v[2] for v in PRIM if v[2] > cut)
assert flo12(cut) <= LMAX < flo12(nxt), (cut, nxt)

# ---------------- t-structures / assignments (independent) ----------------
def t_structures(window, dom):
    cnt = {}
    for v in dom:
        cnt[v[2]] = cnt.get(v[2], 0) + 1
    l2s = sorted(cnt)
    seen = set()
    used = {}
    items = []

    def rec(idx, remaining, has):
        if has:
            key = tuple(sorted(items))
            seen.add(key)
        for i in range(idx, len(l2s)):
            l2 = l2s[i]
            for c in range(1, 33):
                f = flo12(c * c * l2)
                if f > remaining:
                    break
                if used.get(l2, 0) + 1 > cnt[l2]:
                    continue
                used[l2] = used.get(l2, 0) + 1
                items.append((c, l2))
                rec(i, remaining - f, True)
                items.pop()
                used[l2] -= 1

    rec(0, window, False)
    return [list(s) for s in seen]

def vecs_by_l2(dom, l2):
    return [i for i, v in enumerate(dom) if v[2] == l2]

def assignments_for(dom, k, structures):
    out = []
    for st in structures:
        if not st:
            out.append((k, ()))
            continue
        pools = [vecs_by_l2(dom, it[1]) for it in st]
        used = set()
        cur = []

        def rec(d, prev):
            if d == len(st):
                out.append((k, tuple(sorted(cur))))
                return
            same = d > 0 and st[d] == st[d - 1]
            start = prev + 1 if same else 0
            for vi in range(start, len(pools[d])):
                idx = pools[d][vi]
                key = (dom[idx][0], dom[idx][1])
                if key in used:
                    continue
                used.add(key)
                cur.append((st[d][0], key[0], key[1]))
                rec(d + 1, vi)
                cur.pop()
                used.remove(key)

        rec(0, -1)
    return out

CASES = []  # list of (k, extras tuple)
for k in (4, 3, 2):
    w = B66[k] - PLO[67]
    sts = t_structures(w, DOM)
    sts.sort()  # deterministic
    cases = assignments_for(DOM, k, [[]] + sts)  # [] = all-t=1 case
    dedup = sorted(set(cases))
    CASES.extend(dedup)

# ---------------- XR2 census (independent implementation) ----------------
def xr2_count(dom, need, eff_bound):
    # class-count vectors over distinct l^2 values
    l2s, mult = [], []
    idx_of = {}
    for v in dom:
        if v[2] not in idx_of:
            idx_of[v[2]] = len(l2s)
            l2s.append(v[2])
            mult.append(0)
        mult[idx_of[v[2]]] += 1
    L = len(l2s)
    fl = [flo12(l) for l in l2s]
    INF = float("inf")
    # suffix min table: suf[i][c] = min sum using c items from classes i..
    suf = [[INF] * (need + 1) for _ in range(L + 1)]
    for i in range(L + 1):
        suf[i][0] = 0
    for i in range(L - 1, -1, -1):
        for c in range(1, need + 1):
            best = suf[i + 1][c]
            for kk in range(1, min(mult[i], c) + 1):
                v = kk * fl[i] + suf[i + 1][c - kk]
                if v < best:
                    best = v
            suf[i][c] = best
    total = 0

    def rec(i, rem, s, prod):
        nonlocal total
        if rem == 0:
            total += prod
            return
        if i >= L:
            return
        if s + suf[i][rem] > eff_bound:
            return
        for n in range(0, min(mult[i], rem) + 1):
            if s + n * fl[i] + suf[i + 1][rem - n] > eff_bound:
                continue
            rec(i + 1, rem - n, s + n * fl[i], prod * comb(mult[i], n))

    rec(0, need, 0, 1)
    return total

def case_eff_bound(k, extras):
    extra_flo = 0
    for (c, a, b) in extras:
        l2 = a * a + b * b
        extra_flo += flo12(l2) + flo12(c * c * l2)
    return B66[k] - extra_flo

# ---------------- complement DFS (budget pruning only) ----------------
def angle_sorted(dom):
    import functools
    def cmp(p, q):
        hp = 0 if (p[1] > 0 or (p[1] == 0 and p[0] > 0)) else 1
        hq = 0 if (q[1] > 0 or (q[1] == 0 and q[0] > 0)) else 1
        if hp != hq:
            return -1 if hp < hq else 1
        cr = p[0] * q[1] - p[1] * q[0]
        return -1 if cr > 0 else (1 if cr < 0 else 0)
    return sorted(dom, key=functools.cmp_to_key(cmp))

def cyclic_fraction(vx, vy, n):
    # exact Fraction circumcircle test (2x2 Cramer), xr_k2542_2315z XR4 lineage
    x0, y0 = vx[0], vy[0]
    j1 = -1
    for j in range(1, n):
        if vx[j] != x0 or vy[j] != y0:
            j1 = j
            break
    if j1 == -1:
        return False
    x1, y1 = vx[j1] - x0, vy[j1] - y0
    j2 = -1
    for j in range(j1 + 1, n):
        rx, ry = vx[j] - x0, vy[j] - y0
        if x1 * ry - y1 * rx != 0:
            j2 = j
            break
    if j2 == -1:
        return False
    x2, y2 = vx[j2] - x0, vy[j2] - y0
    # circumcenter of (0,0), (x1,y1), (x2,y2):
    #   d = 2*(x1*y2 - y1*x2); ux = (q1*y2 - y1*q2)/d; uy = (x1*q2 - q1*x2)/d
    q1 = x1 * x1 + y1 * y1
    q2 = x2 * x2 + y2 * y2
    d = 2 * (x1 * y2 - y1 * x2)
    ux = Fraction(q1 * y2 - y1 * q2, d)
    uy = Fraction(x1 * q2 - q1 * x2, d)
    r2 = ux * ux + uy * uy
    for j in range(n):
        if j in (0, j1, j2):
            continue
        rx, ry = vx[j] - x0, vy[j] - y0
        # exact rational comparison: (rx-ux)^2 + (ry-uy)^2 == r2
        if Fraction((rx - ux) ** 2 + (ry - uy) ** 2) != r2:
            return False
    return True

def run_case(k, extras, record_cyclic=False):
    bound = B66[k]
    pinned = {(a, b): c for (c, a, b) in extras}
    extra_flo = 0
    ex_x = ex_y = 0
    for (c, a, b) in extras:
        l2 = a * a + b * b
        extra_flo += flo12(l2) + flo12(c * c * l2)
        ex_x += (c + 1) * a
        ex_y += (c + 1) * b
    eff_bound = bound - extra_flo
    fd = [v for v in DOM if (v[0], v[1]) not in pinned]
    nF = len(fd)
    need = M - len(extras)
    nE = nF - need
    assert nE >= 0
    ffl = [flo12(v[2]) for v in fd]
    order = sorted(range(nF), key=lambda i: (-ffl[i], fd[i][0], fd[i][1]))
    fflo = [ffl[i] for i in order]
    fvx = [fd[i][0] for i in order]
    fvy = [fd[i][1] for i in order]
    tot_flo = sum(fflo)
    tot_vx = sum(fvx)
    tot_vy = sum(fvy)
    TX, TY = tot_vx + ex_x, tot_vy + ex_y
    threshold = tot_flo - eff_bound
    # suffix-max flo table (published pruning)
    NEG = -1
    SM = [[NEG] * (nE + 1) for _ in range(nF + 1)]
    for i in range(nF + 1):
        SM[i][0] = 0
    for i in range(nF - 1, -1, -1):
        for c in range(1, min(nE, nF - i) + 1):
            t = SM[i + 1][c - 1] + fflo[i]
            s = SM[i + 1][c]
            SM[i][c] = t if t > s else s
    # angle order over the whole domain with pinned merged chords
    ang = angle_sorted(DOM)
    chords_tpl = []
    for v in ang:
        key = (v[0], v[1])
        if key in pinned:
            c = pinned[key]
            chords_tpl.append(((c + 1) * v[0], (c + 1) * v[1]))
        else:
            chords_tpl.append((v[0], v[1]))
    in_e = [False] * len(DOM)
    dom_index = {v[:2]: i for i, v in enumerate(DOM)}
    for v in ang:
        pass
    leaves = 0
    closed = 0
    cyc = 0
    cyc_sets = [] if record_cyclic else None
    px = [0] * (M + 1)
    py = [0] * (M + 1)

    def dfs(i, cnt, s, sx, sy):
        nonlocal leaves, closed, cyc
        if cnt == nE:
            leaves += 1
            if sx == TX and sy == TY:
                closed += 1
                x = y = nv = 0
                nch = 0
                for j, (cx0, cy0) in enumerate(chords_tpl):
                    v = ang[j]
                    if (v[0], v[1]) in pinned:
                        cx, cy = cx0, cy0
                    else:
                        if in_e[dom_index[(v[0], v[1])]]:
                            continue
                        cx, cy = cx0, cy0
                    x += cx
                    y += cy
                    px[nv] = x
                    py[nv] = y
                    nv += 1
                    nch += 1
                assert x == 0 and y == 0, "closed set does not close"
                assert nch == M, "chord count mismatch"
                if cyclic_fraction(px, py, nv):
                    cyc += 1
                    if cyc_sets is not None:
                        cyc_sets.append([chords_tpl[j] for j in range(len(ang))
                                         if (ang[j][0], ang[j][1]) in pinned or not in_e[dom_index[(ang[j][0], ang[j][1])]]])
            return
        if i >= nF:
            return
        rem = nE - cnt
        if s + SM[i][rem] < threshold:
            return
        vi = order[i]
        key = (fd[vi][0], fd[vi][1])
        in_e[dom_index[key]] = True
        dfs(i + 1, cnt + 1, s + fflo[i], sx + fvx[i], sy + fvy[i])
        in_e[dom_index[key]] = False
        dfs(i + 1, cnt, s, sx, sy)

    sys.setrecursionlimit(10000)
    dfs(0, 0, 0, 0, 0)
    return {"leaves": leaves, "closed": closed, "cyclic": cyc}

# ---------------- main ----------------
def main():
    # args: optional mode flag, optional census/prod paths (recognized by
    # extension); defaults are the kit-root relative output files
    rest = [a for a in sys.argv[1:]]
    paths = [a for a in rest if a.endswith(".json") or a.endswith(".jsonl")]
    others = [a for a in rest if a not in paths]
    mode = others[0] if others else "all"
    census_path = paths[0] if len(paths) > 0 else "census66.json"
    prod_path = paths[1] if len(paths) > 1 else "run67on66.jsonl"
    results = {"mode": "xr66_vantage", "pass": 0, "fail": 0, "checks": []}

    def chk(name, cond, data):
        results["pass" if cond else "fail"] += 1
        results["checks"].append({"name": name, "pass": bool(cond), "data": data})
        print((" PASS " if cond else " FAIL ") + name + " " + json.dumps(data), file=sys.stderr)

    # V1/V2 already asserted at import (crash on failure).

    # V3+V4: assignment set + XR2 counts vs the Node census
    census = json.load(open(census_path))
    node_rows = census["rows"]
    chk("V3-CASESET", len(CASES) == len(node_rows) == 71, {"python": len(CASES), "node": len(node_rows)})
    def canon(extras):
        return tuple(sorted(tuple(e) for e in extras))
    node_set = {}
    for r in node_rows:
        node_set[(r["k"], canon(r["extras"]))] = int(r["xr2_enumerated"])
    py_set = {}
    for (k, extras) in CASES:
        ex = tuple(sorted(extras))
        domF = [v for v in DOM if (v[0], v[1]) not in {e[1:] for e in ex}]
        need = M - len(ex)
        eff = case_eff_bound(k, ex)
        py_set[(k, ex)] = xr2_count(domF, need, eff)
    same_set = set(node_set) == set(py_set)
    same_counts = same_set and all(node_set[key] == py_set[key] for key in node_set)
    chk("V4-XR2-71", same_set and same_counts,
        {"setEqual": same_set, "countsEqual": same_counts,
         "total": sum(py_set.values())})

    # V5: complement DFS closed/cyclic for all 71 cases vs Node production
    prod = {}
    for line in open(prod_path):
        line = line.strip()
        if line:
            r = json.loads(line)
            prod[(r["k"], canon(r["extras"]))] = (r["closed"], r["cyclic"], r["leaves"])
    ok = 0
    bad = []
    tot_closed = tot_cyc = tot_leaves = 0
    ci = 0
    for (k, extras) in CASES:
        ex = tuple(sorted(extras))
        res = run_case(k, ex)
        ci += 1
        key = (k, ex)
        nc, ncy, nlv = prod[key]
        tot_closed += res["closed"]
        tot_cyc += res["cyclic"]
        tot_leaves += res["leaves"]
        if res["closed"] == nc and res["cyclic"] == ncy:
            ok += 1
        else:
            bad.append({"k": k, "extras": [list(e) for e in ex],
                        "py": [res["closed"], res["cyclic"]], "node": [nc, ncy]})
        print(f"  [vantage case {ci}/71 k={k} extras={list(ex)} leaves={res['leaves']} closed={res['closed']} cyclic={res['cyclic']}]", file=sys.stderr)
    chk("V5-DFS-71", ok == 71 and not bad,
        {"ok": ok, "closedTotal": tot_closed, "cyclicTotal": tot_cyc,
         "leavesTotal": tot_leaves, "bad": bad[:3]})
    # identity: unpruned-xy DFS leaves == XR2 enumeration
    chk("V5-LEAF-ENUM-IDENTITY", tot_leaves == sum(py_set.values()),
        {"leaves": tot_leaves, "enumerated": sum(py_set.values())})

    print(json.dumps(results, indent=1))

if __name__ == "__main__":
    main()
