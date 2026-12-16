#!/usr/bin/env python3
"""circle69_closure.py — maxCircle(69) < 69: the m = 69 direction-window
closure (K2542, extends K2541 which closed n = 70).

METHOD (all universal lemmas from the published chain, cited per use):
  Counting side (K2486 lemma V + K2533 lemma P): a circle carrying m lattice
  points has m chord vectors with pairwise DISTINCT ORIENTED directions;
  writing v_i = t_i w_i with w_i primitive, the w_i are m distinct oriented
  primitive vectors, so  sum |v_i| >= sum |w_i| >= P(m)   (prefix minimum).
  Budget side (K2539 lemma CORNER + lemma CHOP): m >= 5 implies <= 2 board
  corners on the circle; with k = 4 - #corners_on_circle in {2,3,4} missed
  corners and s = n-1 >= 3, the chord polygon lies in the k-chopped square:
  sum |v_i| <= 4(n-1) - k(2-sqrt2) <= 4(n-1) - 239k/408.

  At n = 69, m = 69:  P(69) = 267.701108599501... and the budgets are
  270.828431372549 (k=2) / 270.242647058823 (k=3) / 269.656862745098 (k=4),
  so the window [P(69), budget] has width 3.127 / 2.542 / 1.956. The window
  is WIDER than 1 for every k, so t-subcases exist for every k: the possible
  t-structures (multisets of (t_j - 1, w_j) with distinct oriented w_j) are
  forced by  sum (t_j-1)|w_j| <= budget_k - P(69), enumerated EXACTLY as all
  multisets with  sum flo12((t_j-1)^2 * len2(w_j)) <= window12_k  (a sound
  SUPERSET: flo12(c^2 l2) <= c*|w|*1e12 and integer <= real implies
  integer <= floor). k=4: 2 subcases, k=3: 6, k=2: 11 (plus all-t=1 each).
  Longer primitives are excluded since P(68) + 9 > budget_2 (an element of
  length >= 9 forces sum >= P(68) + 9): the domain is EXACTLY the 152
  oriented primitives of length^2 <= 80 — no gap, because the forcing
  boundary is the perfect square 81.

  For each (k, t-subcase, concrete pinned vectors) we enumerate ALL direction
  sets W (69 distinct oriented primitives containing the pinned t>=2
  directions) whose free part satisfies the floor condition
  sum flo12(free) <= bound_k - sum[ flo12(l2_j) + flo12(c_j^2 l2_j) ],
  filter by the closure condition  sum_j (c_j+1) w_j + sum_free w = 0,
  and then: the chord polygon is convex with edge directions in sorted
  cyclic order, so it equals (up to translation) the sorted-by-angle
  accumulation of the chord vectors t_i w_i. W is realizable ONLY IF that
  fixed lattice polygon is CYCLIC — checked EXACTLY with integer 4x4
  determinants. If no W passes in any case, no m=69 circle exists on the
  69-board.  m >= 70 is excluded by P(70) = 273.532... > 270.828... = max
  budget (margin 2.704).

RESULT (all 125 cases: 9 for k=4, 43 for k=3, 73 for k=2):
  k=4: 2,042,456 enumerated / 3,744 closed / 0 cyclic
  k=3: 20,830,280 / 28,088 / 0
  k=2: 150,465,248 / 186,904 / 0
  GRAND TOTAL: 173,337,984 / 218,736 / 0   =>  maxCircle(69) < 69.
Cross-validated: an independent Node implementation (scripts/n69_closure.js)
and a complementary-side enumeration (scripts/n69_complement.js, excluded-
set descending DFS with suffix-MAX pruning via sum(W) <= bound <=> sum(E) >=
TOT - bound) agree case-by-case; all three reproduce the published K2541
n=70 counts (28/4740/122288 enumerated, 4/28/184 closed, 0 cyclic, t2 476/0/0
per unit choice).

CONTROLS: the same machinery at (n=4, m=8, k=4) — where the window is tight
(width 8.5e-6) AND the 8-point circle EXISTS — must find exactly the prefix-8
direction set, closed, CYCLIC, vertices = the s=3 chopped square. A REAL
circle with a t>=2 chord (n=7, center (1/2, 3/2), R^2 = 50/4, m = 5, chord
(4,-4) = 4*(1,-1)) must pass the t-weighted closure+cyclicity pipeline and
match its real vertices up to translation, and a perturbation must fail.
det4 / cyclic() unit tests. Mutations: budget loosened by one paid swap
(flo12(74)-flo12(73)) must enlarge the k=4 enumeration; a broken cyclic()
must be caught by the positive control; a broken closure filter must change
the closed counts.

Exact integer arithmetic throughout. Deterministic. stdlib only.
Runtime ~2 minutes (the k=2 all-t=1 case dominates).
"""
import sys, math, json, time
from functools import cmp_to_key

E12 = 10**12
E18 = 10**18

PASS = 0
BAD = 0
CHECKS = []

def check(name, fn):
    global PASS, BAD
    try:
        data = fn()
        PASS += 1
        CHECKS.append({"name": name, "pass": True, "data": data})
        print(f" PASS {name}")
    except AssertionError as e:
        BAD += 1
        CHECKS.append({"name": name, "pass": False, "data": None, "error": str(e)})
        print(f" FAIL {name} — {e}")

# ---------- oriented primitives ----------
prim = []
for a in range(-9, 10):
    for b in range(-9, 10):
        if a == 0 and b == 0:
            continue
        if math.gcd(abs(a), abs(b)) == 1:
            prim.append((a, b, a * a + b * b))
prim.sort(key=lambda t: (t[2], t[0], t[1]))

def flo12(v2):
    return math.isqrt(v2 * E12 * E12)

def flo18(v2):
    return math.isqrt(v2 * E18 * E18)

PLO12 = [0]
_s = 0
for v in prim:
    _s += flo12(v[2])
    PLO12.append(_s)
PLO18 = [0]
_s = 0
for v in prim:
    _s += flo18(v[2])
    PLO18.append(_s)

def bound_int(k, n_board, E):
    num = 4 * (n_board - 1) * 408 - 239 * k
    return (num * E) // 408

# ---------- exact angle comparator / accumulation / cyclicity ----------
def angle_cmp(p, q):
    def half(v):
        return 0 if (v[1] > 0 or (v[1] == 0 and v[0] > 0)) else 1
    hp, hq = half(p), half(q)
    if hp != hq:
        return hp - hq
    cr = p[0] * q[1] - p[1] * q[0]
    return -1 if cr > 0 else (1 if cr < 0 else 0)

def det4(rows):
    m = [list(r) for r in rows]
    det = 1
    for col in range(4):
        piv = next((r for r in range(col, 4) if m[r][col] != 0), None)
        if piv is None:
            return 0
        if piv != col:
            m[col], m[piv] = m[piv], m[col]
            det = -det
        det *= m[col][col]
        inv = m[col][col]
        for r in range(col + 1, 4):
            if m[r][col]:
                f = m[r][col]
                for cc in range(col, 4):
                    m[r][cc] = m[r][cc] * inv - m[col][cc] * f
    return det

def cyclic(vertices):
    n = len(vertices)
    v0 = vertices[0]
    j1 = next((j for j in range(1, n) if vertices[j] != v0), None)
    assert j1 is not None, "degenerate"
    j2 = None
    for j in range(j1 + 1, n):
        cr = (vertices[j1][0] - v0[0]) * (vertices[j][1] - v0[1]) - (vertices[j1][1] - v0[1]) * (vertices[j][0] - v0[0])
        if cr != 0:
            j2 = j
            break
    assert j2 is not None, "all collinear"
    def row(p):
        x, y = p[0] - v0[0], p[1] - v0[1]
        return (x, y, x * x + y * y, 1)
    for j in range(n):
        if j in (0, j1, j2):
            continue
        if det4([row(v0), row(vertices[j1]), row(vertices[j2]), row(vertices[j])]) != 0:
            return False
    return True

def polygon_from(chords):
    sc = sorted(chords, key=cmp_to_key(angle_cmp))
    verts = [(0, 0)]
    x = y = 0
    for (a, b) in sc:
        x += a
        y += b
        verts.append((x, y))
    assert verts[-1] == (0, 0), "polygon does not close"
    return verts[:-1]

# ---------- direction-window enumeration (forward DFS, complete) ----------
def domain_upto(maxlen2):
    cut = next(i for i, v in enumerate(prim) if v[2] > maxlen2)
    return prim[:cut]

def run_case(n_board, m, k, extras, maxlen2):
    """extras: list of (c, (a,b)) concrete pinned vectors, c = t-1 >= 1.
    Returns dict with per-case counts. Deterministic; no timings in output."""
    dom = domain_upto(maxlen2)
    flo = [flo12(v[2]) for v in dom]
    n_el = len(dom)
    bound = bound_int(k, n_board, E12)
    extra_flo = 0
    ex_x = ex_y = 0
    pinned = set()
    for (c, (a, b)) in extras:
        l2 = a * a + b * b
        assert any(v[0] == a and v[1] == b for v in dom), "pinned vector not in domain"
        extra_flo += flo12(l2) + flo12(c * c * l2)
        ex_x += (c + 1) * a
        ex_y += (c + 1) * b
        pinned.add((a, b))
    eff_bound = bound - extra_flo
    free = [(i, dom[i]) for i in range(n_el) if (dom[i][0], dom[i][1]) not in pinned]
    n_free = len(free)
    need = m - len(extras)
    fflo = [flo12(free[i][1][2]) for i in range(n_free)]
    INF = float("inf")
    sufmin = [[INF] * (need + 1) for _ in range(n_free + 1)]
    for i in range(n_free + 1):
        sufmin[i][0] = 0
    for i in range(n_free - 1, -1, -1):
        for c in range(1, need + 1):
            take = sufmin[i + 1][c - 1] + fflo[i]
            skip = sufmin[i + 1][c]
            sufmin[i][c] = take if take < skip else skip
    enumerated = 0
    closed = 0
    cyc = 0
    chosen = []

    def dfs(i, cnt, s, sx, sy):
        nonlocal enumerated, closed, cyc
        if cnt == need:
            enumerated += 1
            if sx == 0 and sy == 0:
                closed += 1
                chords = [((c + 1) * a, (c + 1) * b) for (c, (a, b)) in extras]
                for fi in chosen:
                    v = free[fi][1]
                    chords.append((v[0], v[1]))
                if cyclic(polygon_from(chords)):
                    cyc += 1
            return
        if i >= n_free:
            return
        rem = need - cnt
        if s + sufmin[i][rem] > eff_bound:
            return
        ns = s + fflo[i]
        if ns + sufmin[i + 1][rem - 1] <= eff_bound:
            v = free[i][1]
            chosen.append(i)
            dfs(i + 1, cnt + 1, ns, sx + v[0], sy + v[1])
            chosen.pop()
        dfs(i + 1, cnt, s, sx, sy)

    dfs(0, 0, 0, ex_x, ex_y)
    return {"k": k, "extras": [[c, a, b] for (c, (a, b)) in extras],
            "effBound": eff_bound, "enumerated": enumerated,
            "closed": closed, "cyclic": cyc}

def vecs_by_len2(dom, l2):
    return [(v[0], v[1]) for v in dom if v[2] == l2]

def t_structures(window_int, dom, E=E12):
    """All multisets of (c, l2) items with sum flo(c^2*l2) <= window_int,
    multiplicity per l2 bounded by the count of domain vectors with that l2.
    Sound superset of the realizable t-structures (see module docstring)."""
    from collections import Counter
    cnt = Counter(v[2] for v in dom)
    l2s = sorted(cnt)
    results = set()

    def floE(v2, E=E):
        return math.isqrt(v2 * E * E)

    def rec(idx, used, remaining, items):
        if items:
            results.add((sum(floE(c * c * l2) for (c, l2) in items), tuple(sorted(items))))
        for i in range(idx, len(l2s)):
            l2 = l2s[i]
            for c in range(1, 33):
                f = floE(c * c * l2)
                if f > remaining:
                    break
                if used.get(l2, 0) + 1 > cnt[l2]:
                    continue
                used[l2] = used.get(l2, 0) + 1
                rec(i, used, remaining - f, items + ((c, l2),))
                used[l2] -= 1
    rec(0, {}, window_int, ())
    return sorted(results)

def cases_for(dom, k, structures):
    """Expand t-structures into concrete cases (distinct pinned vectors;
    identical (c, l2) items expand as combinations, not permutations)."""
    out = []
    for st in structures:
        if not st:
            out.append((k, []))
            continue
        pools = [vecs_by_len2(dom, l2) for (c, l2) in st]
        used = set()

        def rec(d, cur, prev_vi):
            if d == len(st):
                out.append((k, [(st[j][0], cur[j]) for j in range(len(st))]))
                return
            same = d > 0 and st[d] == st[d - 1]
            start = prev_vi + 1 if same else 0
            for vi in range(start, len(pools[d])):
                v = pools[d][vi]
                if v in used:
                    continue
                used.add(v)
                rec(d + 1, cur + [v], vi)
                used.remove(v)
        rec(0, [], -1)
    return out

DOM69 = domain_upto(80)
K4_STRUCT = [[], [(1, 1)], [(1, 2)]]
K3_STRUCT = [[], [(1, 1)], [(1, 2)], [(1, 1), (1, 1)], [(2, 1)], [(1, 5)], [(1, 1), (1, 2)]]
K2_STRUCT = [[], [(1, 1)], [(1, 2)], [(1, 1), (1, 1)], [(2, 1)], [(1, 5)], [(1, 1), (1, 2)],
             [(1, 2), (1, 2)], [(2, 2)], [(1, 1), (1, 1), (1, 1)], [(1, 1), (2, 1)], [(3, 1)]]

# ================= checks =================
def chk_consts():
    # P values, two precisions
    assert PLO12[69] == 267701108599501, PLO12[69]
    assert PLO18[69] == 267701108599535744382, PLO18[69]
    assert PLO12[68] == 261870156704656, PLO12[68]
    # published cross: P(70), P(71) match K2533/K2539/K2540 published strings
    assert PLO12[70] == 273532060494346, PLO12[70]
    assert PLO18[70] == 273532060494381044852, PLO18[70]
    assert PLO12[71] == 279363012389191, PLO12[71]
    assert PLO18[71] == 279363012389226345322, PLO18[71]
    b = {k: bound_int(k, 69, E12) for k in (2, 3, 4)}
    b18 = {k: bound_int(k, 69, E18) for k in (2, 3, 4)}
    assert b[2] == 270828431372549 and b[3] == 270242647058823 and b[4] == 269656862745098, b
    w = {k: b[k] - PLO12[69] for k in (2, 3, 4)}
    w18 = {k: b18[k] - PLO18[69] for k in (2, 3, 4)}
    assert w[4] == 1955754145597 and w[3] == 2541538459322 and w[2] == 3127322773048, w
    # m >= 70 exclusion: P(70) > max budget, both precisions
    assert PLO12[70] > b[2] and PLO18[70] > b18[2]
    margin12 = (PLO12[70] - b[2]) / E12
    margin18 = (PLO18[70] - b18[2]) / E18
    assert abs(margin12 - 2.703629) < 1e-6 and abs(margin18 - 2.703629) < 1e-6
    # forcing: an element of length >= 9 forces sum >= P(68) + 9 > budget_2
    f12 = PLO12[68] + flo12(81)
    f18 = PLO18[68] + flo18(81)
    assert f12 > b[2] and f18 > b18[2]
    fm12 = (f12 - b[2]) / E12
    fm18 = (f18 - b18[2]) / E18
    assert abs(fm12 - 0.041725) < 1e-6 and abs(fm18 - 0.041725) < 1e-6
    # domain: exactly the forced set (len^2 <= 80 <=> len < 9); no gap,
    # because the forcing boundary 81 is a perfect square
    assert len(DOM69) == 152, len(DOM69)
    assert all(v[2] <= 80 for v in DOM69)
    assert all(v[2] >= 81 for v in prim[152:])
    # domain closed under negation (used by the complementary identity)
    assert all((-v[0], -v[1], v[2]) in DOM69 for v in DOM69)
    return {"P69_12": PLO12[69] / E12, "P69_18": PLO18[69] / E18,
            "budgets": {k: b[k] / E12 for k in b},
            "windows": {k: w[k] / E12 for k in w},
            "windows18": {k: w18[k] / E18 for k in w18},
            "m70_margin": margin12, "forcing_margin": fm12,
            "domain": 152, "forcing_boundary": "len>=9 <=> len^2>=81 (perfect square, no gap)"}

def chk_tstruct():
    b = {k: bound_int(k, 69, E12) for k in (2, 3, 4)}
    b18 = {k: bound_int(k, 69, E18) for k in (2, 3, 4)}
    exp = {
        4: [(1000000000000, ((1, 1),)), (1414213562373, ((1, 2),))],
        3: [(1000000000000, ((1, 1),)), (1414213562373, ((1, 2),)),
            (2000000000000, ((1, 1), (1, 1))), (2000000000000, ((2, 1),)),
            (2236067977499, ((1, 5),)), (2414213562373, ((1, 1), (1, 2)))],
        2: [(1000000000000, ((1, 1),)), (1414213562373, ((1, 2),)),
            (2000000000000, ((1, 1), (1, 1))), (2000000000000, ((2, 1),)),
            (2236067977499, ((1, 5),)), (2414213562373, ((1, 1), (1, 2))),
            (2828427124746, ((1, 2), (1, 2))), (2828427124746, ((2, 2),)),
            (3000000000000, ((1, 1), (1, 1), (1, 1))),
            (3000000000000, ((1, 1), (2, 1))), (3000000000000, ((3, 1),))],
    }
    for k in (4, 3, 2):
        got = t_structures(b[k] - PLO12[69], DOM69)
        assert got == exp[k], (k, got)
        # 1e18 consistency: the 1e18-necessary subcase list is a subset of the
        # 1e12 list (window18 <= window12), so the 1e12 case list covers it
        got18 = t_structures(b18[k] - PLO18[69], DOM69, E=E18)
        # compare the item structures (extra values differ by precision)
        assert set(items for (_, items) in got18).issubset(set(items for (_, items) in got)), (k, "L18 not subset of L12")
        # every subcase's concrete vectors lie in the domain
        for (extra, items) in exp[k]:
            for (c, l2) in items:
                assert vecs_by_len2(DOM69, l2), f"no domain vectors with len^2={l2}"
    # case expansion counts
    c4 = cases_for(DOM69, 4, K4_STRUCT)
    c3 = cases_for(DOM69, 3, K3_STRUCT)
    c2 = cases_for(DOM69, 2, K2_STRUCT)
    assert (len(c4), len(c3), len(c2)) == (9, 43, 73), (len(c4), len(c3), len(c2))
    # distinctness of pinned vectors within each case
    for cases in (c4, c3, c2):
        for (k, extras) in cases:
            vs = [v for (c, v) in extras]
            assert len(vs) == len(set(vs)), "pinned vectors not distinct"
    return {"subcases": {4: 2, 3: 6, 2: 11}, "cases": {4: 9, 3: 43, 2: 73},
            "L18_subset_L12": True}

def chk_enum69():
    results = []
    for k, structs in ((4, K4_STRUCT), (3, K3_STRUCT), (2, K2_STRUCT)):
        for (kk, extras) in cases_for(DOM69, k, structs):
            r = run_case(69, 69, kk, extras, 80)
            assert r["cyclic"] == 0, f"cyclic candidate in case {r}"
            results.append(r)
    tot = {}
    for k in (4, 3, 2):
        rs = [r for r in results if r["k"] == k]
        tot[k] = {"cases": len(rs),
                  "enumerated": sum(r["enumerated"] for r in rs),
                  "closed": sum(r["closed"] for r in rs),
                  "cyclic": sum(r["cyclic"] for r in rs)}
    assert tot[4] == {"cases": 9, "enumerated": 2042456, "closed": 3744, "cyclic": 0}, tot[4]
    assert tot[3] == {"cases": 43, "enumerated": 20830280, "closed": 28088, "cyclic": 0}, tot[3]
    assert tot[2] == {"cases": 73, "enumerated": 150465248, "closed": 186904, "cyclic": 0}, tot[2]
    grand = {"cases": len(results),
             "enumerated": sum(tot[k]["enumerated"] for k in tot),
             "closed": sum(tot[k]["closed"] for k in tot),
             "cyclic": 0}
    assert grand == {"cases": 125, "enumerated": 173337984, "closed": 218736, "cyclic": 0}, grand
    return {"per_k": {str(k): tot[k] for k in tot}, "grand": grand,
            "cases": results}

def chk_n70_repro():
    # the same machinery must reproduce the published K2541 counts
    r = run_case(70, 70, 4, [], 50)
    assert (r["enumerated"], r["closed"], r["cyclic"]) == (28, 4, 0), r
    r = run_case(70, 70, 3, [], 50)
    assert (r["enumerated"], r["closed"], r["cyclic"]) == (4740, 28, 0), r
    r = run_case(70, 70, 2, [], 50)
    assert (r["enumerated"], r["closed"], r["cyclic"]) == (122288, 184, 0), r
    for u in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        r = run_case(70, 70, 2, [(1, u)], 50)
        assert (r["enumerated"], r["closed"], r["cyclic"]) == (476, 0, 0), (u, r)
    return {"k4": "28/4/0", "k3": "4740/28/0", "k2": "122288/184/0", "t2": "476/0/0 x4 units"}

def chk_control_pos_n4m8():
    # POSITIVE CONTROL: (n=4, m=8, k=4): tight window (8.5e-6) AND the
    # 8-point circle EXISTS — the machinery must find exactly it.
    r = run_case(4, 8, 4, [], 50)
    assert r["enumerated"] == 1, r["enumerated"]
    assert r["closed"] == 1, r["closed"]
    assert r["cyclic"] == 1, "8-point circle NOT detected — false negative!"
    # recover the set: rerun capturing the closed set
    dom = domain_upto(50)
    flo = [flo12(v[2]) for v in dom]
    bound = bound_int(4, 4, E12)
    found = []
    chosen = []

    def dfs(i, cnt, s, sx, sy):
        if cnt == 8:
            if sx == 0 and sy == 0:
                found.append(list(chosen))
            return
        if i >= len(dom):
            return
        rem = 8 - cnt
        # suffix min over remaining
        def sufmin_from(j, c):
            if c == 0:
                return 0
            if len(dom) - j < c:
                return None
            return sum(flo[j:j + c])
        sm = sufmin_from(i, rem)
        if sm is None or s + sm > bound:
            return
        ns = s + flo[i]
        sm2 = sufmin_from(i + 1, rem - 1)
        if sm2 is not None and ns + sm2 <= bound:
            chosen.append(i)
            dfs(i + 1, cnt + 1, ns, sx + dom[i][0], sy + dom[i][1])
            chosen.pop()
        dfs(i + 1, cnt, s, sx, sy)

    dfs(0, 0, 0, 0, 0)
    assert len(found) == 1
    chords = [(dom[i][0], dom[i][1]) for i in found[0]]
    verts = polygon_from(chords)
    s = 3
    oct_pts = [(1, 0), (s - 1, 0), (s, 1), (s, s - 1), (s - 1, s), (1, s), (0, s - 1), (0, 1)]
    tx = min(x for x, y in oct_pts) - min(x for x, y in verts)
    ty = min(y for x, y in oct_pts) - min(y for x, y in verts)
    assert sorted((x + tx, y + ty) for x, y in verts) == sorted(oct_pts), "vertices mismatch"
    return {"window": (bound - PLO12[8]) / E12, "detected": "8-point circle (s=3 chopped square)"}

def chk_control_t_real():
    # REAL circle with a t>=2 chord: n=7 board, center (1/2, 3/2), R^2 = 50/4.
    # Integer-exact on-circle equation: (2x-1)^2 + (2y-3)^2 = 50.
    pts = [(0, 5), (1, 5), (3, 4), (4, 1), (4, 2)]
    for (x, y) in pts:
        assert (2 * x - 1) ** 2 + (2 * y - 3) ** 2 == 50, (x, y)
    assert all(0 <= x <= 6 and 0 <= y <= 6 for (x, y) in pts), "point off the n=7 board"
    m = len(pts)
    assert m == 5
    # no board corner on the circle -> k = 4 (lemma CORNER domain m>=5)
    corners = [(0, 0), (6, 0), (0, 6), (6, 6)]
    assert not any((2 * x - 1) ** 2 + (2 * y - 3) ** 2 == 50 for (x, y) in corners)
    # chords in angle order around the center (1/2, 3/2)
    order = sorted(pts, key=lambda p: math.atan2(p[1] - 1.5, p[0] - 0.5))
    chords = []
    for i in range(m):
        dx = order[(i + 1) % m][0] - order[i][0]
        dy = order[(i + 1) % m][1] - order[i][1]
        chords.append((dx, dy))
    assert sum(c[0] for c in chords) == 0 and sum(c[1] for c in chords) == 0
    # primitive decomposition: exactly one chord with t >= 2
    tstruct = []
    dirs = []
    for (dx, dy) in chords:
        g = math.gcd(abs(dx), abs(dy))
        tstruct.append((g, (dx // g, dy // g)))
        dirs.append((dx // g, dy // g))
    big = [(t, w) for (t, w) in tstruct if t >= 2]
    assert big == [(4, (1, -1))], big
    assert len(set(dirs)) == m, "chord directions not distinct"
    # budget side: k=4 chop budget at n=7 holds for this circle
    # sum |v| = 2 + 2*sqrt5 + 4*sqrt2 <= 4*6 - 4*(2-sqrt2) (float corroboration)
    sumv = sum(math.hypot(dx, dy) for (dx, dy) in chords)
    assert sumv <= 4 * 6 - 4 * (2 - math.sqrt(2)) + 1e-9
    # counting side: sum |w| >= P(5)
    sumw = sum(math.hypot(w[0], w[1]) for w in dirs)
    assert sumw >= PLO12[5] / E12 - 1e-9
    # t-weighted pipeline: closure with the pinned (c=3, w=(1,-1)) direction
    # free dirs = dirs without (1,-1); closure: 4*(1,-1) + sum(free) = 0
    free = [w for w in dirs if w != (1, -1)]
    assert (4 * 1 + sum(w[0] for w in free), -4 + sum(w[1] for w in free)) == (0, 0)
    # polygon_from + cyclic must accept the REAL chord multiset and match vertices
    verts = polygon_from(chords)
    assert cyclic(verts), "real t>=2 circle rejected — false negative!"
    tx = min(x for x, y in pts) - min(x for x, y in verts)
    ty = min(y for x, y in pts) - min(y for x, y in verts)
    assert sorted((x + tx, y + ty) for x, y in verts) == sorted(pts), "vertex mismatch"
    # perturbation must fail: move one vertex off the circle, re-derive chords
    pbad = pts[:]
    pbad[2] = (3, 5)  # (3,5): (2*3-1)^2+(2*5-3)^2 = 25+49 = 74 != 50 -> off circle
    assert (2 * 3 - 1) ** 2 + (2 * 5 - 3) ** 2 != 50
    order2 = sorted(pbad, key=lambda p: math.atan2(p[1] - 1.5, p[0] - 0.5))
    chords2 = []
    for i in range(m):
        dx = order2[(i + 1) % m][0] - order2[i][0]
        dy = order2[(i + 1) % m][1] - order2[i][1]
        chords2.append((dx, dy))
    if sum(c[0] for c in chords2) == 0 and sum(c[1] for c in chords2) == 0:
        assert not cyclic(polygon_from(chords2)), "perturbed circle accepted"
    return {"circle": "(2x-1)^2+(2y-3)^2=50 on n=7 board", "m": 5, "k": 4,
            "t_chord": "4*(1,-1)", "pipeline": "accepted, vertices match",
            "perturbed": "rejected"}

def chk_control_neg():
    sq = [(0, 0), (1, 0), (1, 1), (0, 1)]
    row4 = lambda p: (p[0], p[1], p[0] ** 2 + p[1] ** 2, 1)
    assert det4([row4(p) for p in sq]) == 0
    assert det4([row4((0, 0)), row4((1, 0)), row4((0, 1)), row4((2, 3))]) != 0
    s = 5
    oct_pts = [(1, 0), (s - 1, 0), (s, 1), (s, s - 1), (s - 1, s), (1, s), (0, s - 1), (0, 1)]
    assert cyclic(oct_pts), "real octagon must be cyclic"
    bad = oct_pts[:]
    bad[2] = (s, 2)
    assert not cyclic(bad), "perturbed must fail"
    chords = [(oct_pts[(i + 1) % 8][0] - oct_pts[i][0], oct_pts[(i + 1) % 8][1] - oct_pts[i][1]) for i in range(8)]
    assert cyclic(polygon_from(chords)), "pipeline must accept real circle"
    return {"det4": "ok", "perturbed_rejected": True, "pipeline_real_circle": True}

def chk_mut():
    # (a) budget sensitivity: one paid swap (flo12(74)-flo12(73)) widens the
    # k=4 all-t=1 enumeration
    base = run_case(69, 69, 4, [], 80)
    assert base["enumerated"] == 1920600
    widen = flo12(74) - flo12(73)
    # rerun with a loosened bound: emulate by calling the DFS directly
    dom = domain_upto(80)
    flo = [flo12(v[2]) for v in dom]
    n_el = len(dom)
    bound = bound_int(4, 69, E12) + widen
    m = 69
    INF = float("inf")
    sufmin = [[INF] * (m + 1) for _ in range(n_el + 1)]
    for i in range(n_el + 1):
        sufmin[i][0] = 0
    for i in range(n_el - 1, -1, -1):
        for c in range(1, m + 1):
            take = sufmin[i + 1][c - 1] + flo[i]
            skip = sufmin[i + 1][c]
            sufmin[i][c] = take if take < skip else skip
    cnt = 0

    def dfs(i, need, s):
        nonlocal cnt
        if need == 0:
            cnt += 1
            return
        if i >= n_el:
            return
        if s + sufmin[i][need] > bound:
            return
        if s + flo[i] + sufmin[i + 1][need - 1] <= bound:
            dfs(i + 1, need - 1, s + flo[i])
        dfs(i + 1, need, s)

    dfs(0, m, 0)
    assert cnt > base["enumerated"], (cnt, base["enumerated"])
    # (b) broken cyclic (always False) must be caught by the positive control
    global cyclic
    orig = cyclic

    def broken(v):
        return False
    cyclic = broken
    try:
        chk_control_pos_n4m8()
        raise AssertionError("broken cyclic not caught")
    except AssertionError as e:
        if "not caught" in str(e):
            raise
    finally:
        cyclic = orig
    assert chk_control_pos_n4m8()["detected"]
    # (c) closure counts pinned at data level: k=4 t2-unit has 60 closed,
    # k=4 t2-diag has 2 closed (a broken closure filter changes these)
    r = run_case(69, 69, 4, [(1, (1, 0))], 80)
    assert r["closed"] == 60, r
    r2 = run_case(69, 69, 4, [(1, (1, 1))], 80)
    assert r2["closed"] == 2, r2
    # (d) dropping a t-subcase changes the pinned case list (data-level)
    c4b = cases_for(DOM69, 4, [[], [(1, 1)]])  # (1,2) dropped
    assert len(c4b) == 5, len(c4b)  # 1 + 4 unit choices; full list is 9
    return {"budget_widen": {"base": 1920600, "widened": cnt},
            "broken_cyclic_detected": True,
            "closure_counts_pinned": {"k4_t2unit_closed": 60, "k4_t2diag_closed": 2},
            "t_subcase_drop_changes_case_list": True}

def main():
    t0 = time.monotonic()
    check("CHK-CONSTS", chk_consts)
    check("CHK-TSTRUCT", chk_tstruct)
    print(f"  [enumeration starts; heaviest case k=2 all-t=1 ~80s]", file=sys.stderr)
    check("CHK-ENUM69-CYCLIC-ALLZERO", chk_enum69)
    check("CHK-N70-REPRO", chk_n70_repro)
    check("CHK-CONTROL-POS-N4M8", chk_control_pos_n4m8)
    check("CHK-CONTROL-T-REAL", chk_control_t_real)
    check("CHK-CONTROL-NEG", chk_control_neg)
    check("CHK-MUT", chk_mut)
    allpass = BAD == 0
    log = {"meta": {"kit": "circle-69-direction-window-closure-2000z-20261216",
                    "generated": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat().replace("+00:00", "") + "Z",
                    "allPass": allpass, "checks": len(CHECKS)},
           "allPass": allpass,
           "conclusion": "maxCircle(69) < 69" if allpass else "INCONCLUSIVE",
           "checks": CHECKS}
    with open(sys.argv[1] if len(sys.argv) > 1 else "output/log.json", "w") as f:
        json.dump(log, f, indent=1)
        f.write("\n")
    print(f"allPass={allpass} checks={len(CHECKS)} ({time.monotonic()-t0:.1f}s)")
    print("CONCLUSION: maxCircle(69) < 69" if allpass else "INCONCLUSIVE")
    sys.exit(0 if allpass else 1)

main()
