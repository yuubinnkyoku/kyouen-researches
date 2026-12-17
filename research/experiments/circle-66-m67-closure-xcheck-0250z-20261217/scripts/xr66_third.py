#!/usr/bin/env python3
# xr66_third.py — THIRD-party independent vantage for the m=67-on-board-66
# closure campaign (K2555), written in the 0250z long-lane xcheck session.
#
# Independence axes vs BOTH the Node engine (n66_closure.js) and the kit's
# Python vantage (xr66_vantage.py):
#   - primitives/P(m)/budget re-derived from scratch (own build, isqrt-based flo),
#   - t-structures enumerated PER-CLASS as sub-multisets of multiplicities with
#     a per-class total-item cap (not a linear item recursion),
#   - assignment (casesFor) via per-class injective matching with combination
#     semantics only inside equal-(c,l2) runs,
#   - XR2 census via a fresh suffix-min recursion (math-forced algorithm,
#     independently coded; self-tested against brute force),
#   - closure DFS enumerates the KEPT set F directly (target sum = -(sum of
#     pinned scaled chords)), NOT the excluded complement E'; budget pruning
#     is min-based with an explicit take-branch budget check, so on the
#     unpruned mode leaves == |{F : |F|=need, sumFlo(F) <= effBound}| == XR2
#     by construction. Cases with xr2 <= 400k (69 of 71) run unpruned (exact
#     leaf-enumeration identity); the two all-t=1 whales (k3 t1, k2 t1) run
#     with admissible x/y band pruning toward the closure target, which
#     preserves closed/cyclic exactly (every surviving leaf is closed there)
#     and keeps leaves <= xr2 (admissibility checked),
#   - cyclicity via integer cross-multiplied circumcircle comparison
#     (d*rx-a)^2+(d*ry-b)^2 == a^2+b^2 — no Fraction objects, no det4 minors,
#   - angle sort via Fraction(cot) keys, not a cross-product comparator.
#
# Self-tests embedded (T0-*) so the machinery is validated on known answers
# before touching the campaign. Deterministic canonical output (sorted keys).

import json
import math
import sys
from fractions import Fraction
from math import comb, isqrt

# ---------------- primitives / flo / P ----------------
def build_primitives(rmax):
    out = []
    for b in range(-rmax, rmax + 1):
        for a in range(-rmax, rmax + 1):
            if a == 0 and b == 0:
                continue
            if math.gcd(abs(a), abs(b)) == 1:
                out.append((a, b, a * a + b * b))
    out.sort(key=lambda v: (v[2], v[0], v[1]))
    return out

PRIM = build_primitives(15)

def flo12(v2):
    return isqrt(v2 * 10 ** 24)

PLO = [0]
acc = 0
for v in PRIM:
    acc += flo12(v[2])
    PLO.append(acc)

def bound_k(k, board):
    return (4 * (board - 1) * 408 - 239 * k) * 10 ** 12 // 408

BOARD, M = 66, 67
B66 = {k: bound_k(k, BOARD) for k in (2, 3, 4)}

# ---------------- campaign constants (re-derived; crash on mismatch) ------
assert PLO[65] == 244377301020121, PLO[65]
assert PLO[66] == 250208252914966, PLO[66]
assert PLO[67] == 256039204809811, PLO[67]
assert PLO[68] == 261870156704656, PLO[68]
assert B66[2] == 258828431372549, B66[2]
assert B66[3] == 258242647058823, B66[3]
assert B66[4] == 257656862745098, B66[4]
WIN = {k: B66[k] - PLO[67] for k in (2, 3, 4)}
assert WIN[4] == 1617657935287 and WIN[3] == 2203442249012 and WIN[2] == 2789226562738
assert PLO[68] - B66[2] == 3041725332107  # m >= 68 excluded by budget alone
LMAX = B66[2] - PLO[66]
assert LMAX == 8620178457583
DOM = [v for v in PRIM if flo12(v[2]) <= LMAX]
assert len(DOM) == 152, len(DOM)
assert sum(v[0] for v in DOM) == 0 and sum(v[1] for v in DOM) == 0
cut = DOM[-1][2]
nxt = min(v[2] for v in PRIM if v[2] > cut)
assert cut == 74 and nxt == 82
assert flo12(cut) <= LMAX < flo12(nxt)  # boundary clean

# ---------------- t-structures: per-class sub-multisets ----------------
def class_mult(dom):
    cm = {}
    for v in dom:
        cm[v[2]] = cm.get(v[2], 0) + 1
    return cm

def t_structures(window, dom):
    cm = class_mult(dom)
    l2s = sorted(cm)
    cand = []
    for l2 in l2s:
        cs = []
        c = 1
        while True:
            f = flo12(c * c * l2)
            if f > window:
                break
            cs.append((c, f))
            c += 1
        cand.append(cs)
    seen = set()
    L = len(l2s)

    def rec(i, remaining, chosen):
        if i == L:
            if chosen:
                seen.add(tuple(sorted(chosen)))
            return
        l2 = l2s[i]
        cap = cm[l2]
        cs = cand[i]

        def sub(j, rem, cur, used):
            if j == len(cs):
                rec(i + 1, rem, chosen + cur)
                return
            c, f = cs[j]
            sub(j + 1, rem, cur, used)          # skip this c entirely
            k = 1
            while used + k <= cap and k * f <= rem:
                sub(j + 1, rem - k * f, cur + [(c, l2)] * k, used + k)
                k += 1

        sub(0, remaining, [], 0)

    rec(0, window, [])
    return sorted(seen)

def vecs_by_l2(dom, l2):
    return [i for i, v in enumerate(dom) if v[2] == l2]

def assignments_for(dom, k, structures):
    out = set()
    for st in structures:
        if not st:
            out.add((k, ()))
            continue
        byc = {}
        for (c, l2) in st:
            byc.setdefault(l2, []).append(c)
        per_class = [(l2, sorted(byc[l2]), vecs_by_l2(dom, l2)) for l2 in sorted(byc)]
        chosen = {}  # vector key -> c

        def rec_class(ci):
            if ci == len(per_class):
                out.add((k, tuple(sorted((c, a, b) for (a, b), c in chosen.items()))))
                return
            l2, cs, pool = per_class[ci]

            def assign(j, prev_idx):
                if j == len(cs):
                    rec_class(ci + 1)
                    return
                c = cs[j]
                start = prev_idx + 1 if (j > 0 and cs[j] == cs[j - 1]) else 0
                for pi in range(start, len(pool)):
                    key = (dom[pool[pi]][0], dom[pool[pi]][1])
                    if key in chosen:
                        continue
                    chosen[key] = c
                    assign(j + 1, pi)
                    del chosen[key]

            assign(0, -1)

        rec_class(0)
    return sorted(out)

CASES = []
for k in (4, 3, 2):
    sts = t_structures(WIN[k], DOM)
    cases = assignments_for(DOM, k, [()] + [tuple(s) for s in sts])
    CASES.extend(cases)

# ---------------- XR2 census (fresh suffix-min recursion) ----------------
def xr2_count(dom, need, eff_bound):
    cm = class_mult(dom)
    l2s = sorted(cm)
    fl = [flo12(l) for l in l2s]
    L = len(l2s)
    INF = float('inf')
    suf = [[INF] * (need + 1) for _ in range(L + 1)]
    for i in range(L + 1):
        suf[i][0] = 0
    for i in range(L - 1, -1, -1):
        mx = cm[l2s[i]]
        for c in range(1, need + 1):
            best = suf[i + 1][c]
            for kk in range(1, min(mx, c) + 1):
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
        mx = min(cm[l2s[i]], rem)
        fi = fl[i]
        for n in range(0, mx + 1):
            if s + n * fi + suf[i + 1][rem - n] > eff_bound:
                continue
            rec(i + 1, rem - n, s + n * fi, prod * comb(cm[l2s[i]], n))

    rec(0, need, 0, 1)
    return total

def case_eff_bound(k, extras):
    e = 0
    for (c, a, b) in extras:
        l2 = a * a + b * b
        e += flo12(l2) + flo12(c * c * l2)
    return B66[k] - e

# ---------------- angle sort (Fraction cot keys) ----------------
def angle_key(v):
    x, y = v[0], v[1]
    half = 0 if (y > 0 or (y == 0 and x > 0)) else 1
    if y == 0:
        return (half, Fraction(-10 ** 9))
    return (half, -Fraction(x, y))

def angle_sorted(vecs):
    return sorted(vecs, key=angle_key)

# ---------------- cyclicity: integer cross-multiplied circumcircle ------
def cyclic_int(vx, vy, n):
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
    q1 = x1 * x1 + y1 * y1
    q2 = x2 * x2 + y2 * y2
    d = 2 * (x1 * y2 - y1 * x2)
    aC = q1 * y2 - y1 * q2
    bC = x1 * q2 - q1 * x2
    rhs = aC * aC + bC * bC
    for j in range(n):
        if j in (0, j1, j2):
            continue
        rx, ry = vx[j] - x0, vy[j] - y0
        if (d * rx - aC) ** 2 + (d * ry - bC) ** 2 != rhs:
            return False
    return True

# ---------------- direct-F closure DFS ----------------
def run_case(k, extras, prune_xy=False):
    pinned = {(a, b): c for (c, a, b) in extras}
    ex_x = ex_y = 0
    for (c, a, b) in extras:
        ex_x += (c + 1) * a
        ex_y += (c + 1) * b
    eff_bound = case_eff_bound(k, extras)
    fd = [v for v in DOM if (v[0], v[1]) not in pinned]
    nF = len(fd)
    need = M - len(extras)
    assert nF - need >= 0
    ffl = [flo12(v[2]) for v in fd]
    order = sorted(range(nF), key=lambda i: (-ffl[i], fd[i][0], fd[i][1]))
    fflo = [ffl[i] for i in order]
    fvx = [fd[i][0] for i in order]
    fvy = [fd[i][1] for i in order]
    FX, FY = -ex_x, -ex_y
    INF = float('inf')
    sufmin = [[INF] * (need + 1) for _ in range(nF + 1)]
    for i in range(nF + 1):
        sufmin[i][0] = 0
    for i in range(nF - 1, -1, -1):
        for c in range(1, min(need, nF - i) + 1):
            a = sufmin[i + 1][c]
            b = fflo[i] + sufmin[i + 1][c - 1]
            sufmin[i][c] = a if a < b else b
    BIG = 10 ** 9
    if prune_xy:
        mnX = [[BIG] * (need + 1) for _ in range(nF + 1)]
        mxX = [[-BIG] * (need + 1) for _ in range(nF + 1)]
        mnY = [[BIG] * (need + 1) for _ in range(nF + 1)]
        mxY = [[-BIG] * (need + 1) for _ in range(nF + 1)]
        for i in range(nF + 1):
            mnX[i][0] = mxX[i][0] = mnY[i][0] = mxY[i][0] = 0
        for i in range(nF - 1, -1, -1):
            vx, vy = fvx[i], fvy[i]
            for c in range(1, min(need, nF - i) + 1):
                a = min(mnX[i + 1][c], vx + mnX[i + 1][c - 1])
                b = max(mxX[i + 1][c], vx + mxX[i + 1][c - 1])
                cc = min(mnY[i + 1][c], vy + mnY[i + 1][c - 1])
                dd = max(mxY[i + 1][c], vy + mxY[i + 1][c - 1])
                mnX[i][c] = a; mxX[i][c] = b; mnY[i][c] = cc; mxY[i][c] = dd
    ang = angle_sorted(DOM)
    template = []
    for v in ang:
        key = (v[0], v[1])
        if key in pinned:
            template.append(((pinned[key] + 1) * v[0], (pinned[key] + 1) * v[1], True))
        else:
            template.append((v[0], v[1], False))
    in_f = set()
    leaves = 0
    closed = 0
    cyc = 0
    px = [0] * (M + 1)
    py = [0] * (M + 1)

    def dfs(i, cnt, s, sx, sy):
        nonlocal leaves, closed, cyc
        if cnt == need:
            leaves += 1
            if sx == FX and sy == FY:
                closed += 1
                x = y = nv = 0
                nch = 0
                for (cx, cy, isp) in template:
                    if isp or (cx, cy) in in_f:
                        x += cx
                        y += cy
                        px[nv] = x
                        py[nv] = y
                        nv += 1
                        nch += 1
                assert x == 0 and y == 0, 'closed set does not close'
                assert nch == M, 'chord count mismatch'
                if cyclic_int(px, py, nv):
                    cyc += 1
            return
        if i >= nF:
            return
        rem = need - cnt
        if nF - i < rem:
            return
        if s + sufmin[i][rem] > eff_bound:
            return
        if prune_xy:
            base = rem
            if sx + mnX[i][base] > FX or sx + mxX[i][base] < FX:
                return
            if sy + mnY[i][base] > FY or sy + mxY[i][base] < FY:
                return
        if s + fflo[i] <= eff_bound:
            key = (fvx[i], fvy[i])
            in_f.add(key)
            dfs(i + 1, cnt + 1, s + fflo[i], sx + fvx[i], sy + fvy[i])
            in_f.discard(key)
        dfs(i + 1, cnt, s, sx, sy)

    sys.setrecursionlimit(100000)
    dfs(0, 0, 0, 0, 0)
    return {'leaves': leaves, 'closed': closed, 'cyclic': cyc}

# ---------------- self-tests ----------------
def self_tests():
    ok = []
    import itertools
    rnd_dom = [(1, 0, 1), (0, 1, 1), (2, 1, 5), (1, 2, 5), (2, 3, 13), (3, 2, 13),
               (1, 1, 2), (1, -1, 2), (3, 0, 9), (0, 3, 9), (2, -1, 5), (1, -2, 5)]
    for need in (3, 4, 5):
        for bound in (3 * 10 ** 12, 5 * 10 ** 12, 9 * 10 ** 12, 20 * 10 ** 12):
            fast = xr2_count(rnd_dom, need, bound)
            brute = 0
            for cmb in itertools.combinations(range(len(rnd_dom)), need):
                if sum(flo12(rnd_dom[i][2]) for i in cmb) <= bound:
                    brute += 1
            ok.append(('T0-BRUTE-need%d-b%d' % (need, bound // 10 ** 12),
                       fast == brute, {'fast': fast, 'brute': brute}))
    ok.append(('T0-CYC-POS-square', cyclic_int([0, 1, 1, 0], [0, 0, 1, 1], 4), {}))
    pts = [(1, 0), (3, 0), (4, 1), (4, 3), (3, 4), (1, 4), (0, 3), (0, 1)]
    ok.append(('T0-CYC-POS-8pt', cyclic_int([p[0] for p in pts], [p[1] for p in pts], 8), {}))
    ok.append(('T0-CYC-NEG-quad', not cyclic_int([0, 2, 2, 1], [0, 0, 1, 1], 4), {}))
    # pipeline positive: 8-point circle -> chords -> angle sort -> closure -> cyclic
    ang = angle_sorted(pts)
    vx = []
    for i in range(len(ang)):
        p = ang[i]
        q = ang[(i + 1) % len(ang)]
        vx.append((q[0] - p[0], q[1] - p[1]))
    assert sum(v[0] for v in vx) == 0 and sum(v[1] for v in vx) == 0
    ax = angle_sorted(vx)
    cx = cy = 0
    pxv, pyv = [], []
    for v in ax:
        cx += v[0]
        cy += v[1]
        pxv.append(cx)
        pyv.append(cy)
    ok.append(('T0-PIPE-POS-8pt-cyclic', cyclic_int(pxv, pyv, len(pxv)), {}))
    ch = [(2, 0), (0, 1), (-1, 0), (-1, -1)]
    ax = angle_sorted(ch)
    cx = cy = 0
    pxv, pyv = [], []
    for v in ax:
        cx += v[0]
        cy += v[1]
        pxv.append(cx)
        pyv.append(cy)
    ok.append(('T0-PIPE-NEG-quad', not cyclic_int(pxv, pyv, len(pxv)), {}))
    return ok

# ---------------- main ----------------
def main():
    census_path = sys.argv[1] if len(sys.argv) > 1 else 'output/census66.json'
    prod_path = sys.argv[2] if len(sys.argv) > 2 else 'output/run67on66.jsonl'
    results = {'mode': 'xr66_third', 'pass': 0, 'fail': 0, 'checks': []}

    def chk(name, cond, data):
        results['pass' if cond else 'fail'] += 1
        results['checks'].append({'name': name, 'pass': bool(cond), 'data': data})
        print((' PASS ' if cond else ' FAIL ') + name + ' ' + json.dumps(data), file=sys.stderr)

    for (name, cond, data) in self_tests():
        chk(name, cond, data)

    census = json.load(open(census_path))
    node_rows = census['rows']

    def canon(extras):
        return tuple(sorted(tuple(e) for e in extras))

    node_set = {}
    for r in node_rows:
        node_set[(r['k'], canon(r['extras']))] = int(r['xr2_enumerated'])
    py_set = {}
    for (k, extras) in CASES:
        domF = [v for v in DOM if (v[0], v[1]) not in {e[1:] for e in extras}]
        need = M - len(extras)
        eff = case_eff_bound(k, extras)
        py_set[(k, extras)] = xr2_count(domF, need, eff)
    same_set = set(node_set) == set(py_set)
    same_counts = same_set and all(node_set[key] == py_set[key] for key in node_set)
    chk('T1-CASESET-71', len(CASES) == len(node_rows) == 71 and same_set,
        {'third': len(CASES), 'node': len(node_rows), 'setEqual': same_set})
    chk('T2-XR2-71', same_counts,
        {'countsEqual': same_counts, 'total': sum(py_set.values()),
         'byK': {str(k): sum(v for (kk, _), v in py_set.items() if kk == k) for k in (2, 3, 4)}})

    prod = {}
    for line in open(prod_path):
        line = line.strip()
        if line:
            r = json.loads(line)
            prod[(r['k'], canon(r['extras']))] = (r['closed'], r['cyclic'])
    ok = 0
    bad = []
    tot_closed = tot_cyc = tot_leaves = 0
    exact_leaves = 0
    exact_enum = 0
    n_exact = 0
    n_pruned = 0
    admis_ok = True
    ci = 0
    EXACT_THRESH = 400000
    for (k, extras) in CASES:
        xr2 = py_set[(k, extras)]
        pruned = xr2 > EXACT_THRESH
        res = run_case(k, extras, prune_xy=pruned)
        ci += 1
        nc, ncy = prod[(k, extras)]
        tot_closed += res['closed']
        tot_cyc += res['cyclic']
        tot_leaves += res['leaves']
        good = res['closed'] == nc and res['cyclic'] == ncy
        if good:
            ok += 1
        if pruned:
            n_pruned += 1
            if res['leaves'] > xr2:
                admis_ok = False
                good = False
        else:
            n_exact += 1
            exact_leaves += res['leaves']
            exact_enum += xr2
            if res['leaves'] != xr2:
                good = False
        if not good:
            bad.append({'k': k, 'extras': [list(e) for e in extras],
                        'third': [res['leaves'], res['closed'], res['cyclic']],
                        'node': [nc, ncy], 'xr2': xr2, 'pruned': pruned})
        print('  [third case %d/71 k=%d extras=%s mode=%s leaves=%d closed=%d cyclic=%d]' %
              (ci, k, list(extras), 'pruned' if pruned else 'exact',
               res['leaves'], res['closed'], res['cyclic']), file=sys.stderr)
    chk('T3-DFS-71', ok == 71 and not bad,
        {'ok': ok, 'closedTotal': tot_closed, 'cyclicTotal': tot_cyc,
         'leavesTotal': tot_leaves, 'bad': bad[:3]})
    chk('T4-LEAF-ENUM-IDENTITY', exact_leaves == exact_enum and admis_ok,
        {'exactCases': n_exact, 'exactLeaves': exact_leaves, 'exactEnum': exact_enum,
         'prunedCases': n_pruned, 'prunedAdmissible': admis_ok})
    chk('T5-CLOSURE', tot_cyc == 0 and tot_closed == 49656,
        {'closed': tot_closed, 'cyclic': tot_cyc})
    print(json.dumps(results, indent=1, sort_keys=True))

if __name__ == '__main__':
    main()
