#!/usr/bin/env python3
"""circle70_closure.py — maxCircle(70) < 70: the m = 70 direction-window
closure (K2541, extends K2539/K2540).

METHOD (all universal lemmas from the published chain, cited per use):
  Counting side (K2486 lemma V + K2533 lemma P): a circle carrying m lattice
  points has m chord vectors with pairwise DISTINCT ORIENTED directions;
  writing v_i = t_i w_i with w_i primitive, the w_i are m distinct oriented
  primitive vectors, so  sum |v_i| >= sum |w_i| >= P(m)   (prefix minimum).
  Budget side (K2539 lemma CORNER + lemma CHOP): m >= 5 implies <= 2 board
  corners on the circle; with k = 4 - #corners in {2,3,4} missed corners and
  s = n-1 >= 3, the chord polygon lies in the k-chopped square, so
  sum |v_i| <= 4(n-1) - k(2-sqrt2) <= 4(n-1) - 239k/408.

  At n = 70, m = 70:  P(70) = 273.532060494346... and the budgets are
  274.828431372549 (k=2) / 274.242647058823 (k=3) / 273.656862745098 (k=4),
  so the window [P(70), budget] has width 1.296 / 0.711 / 0.125. Hence
  (i) all t_i = 1 except possibly ONE t_d = 2 on a unit vector (k=2 only),
  (ii) the direction set W (70 distinct oriented primitives) has floor-1e12
       sum within the window of the prefix minimum.
  We enumerate ALL such W (DFS with suffix-min completion pruning over the
  96 oriented primitives of length^2 <= 50; longer primitives are excluded
  since sum69 + sqrt53 > budget), filter by the closure condition
  sum_{w in W} w = 0 (resp. = -w_d for the t_d = 2 sub-case), and then:
  the chord polygon is convex with edge directions in sorted cyclic order,
  so it equals (up to translation/reflection) the sorted-by-angle
  accumulation of the chord vectors. W is realizable ONLY IF that fixed
  lattice polygon is CYCLIC — checked EXACTLY with integer 4x4
  determinants. If no W passes, no m=70 circle exists on the 70-board.
  m >= 71 is excluded by P(71) = 279.363... > 274.828... = max budget.

RESULT: k=4: 28 enumerated / 4 closed / 0 cyclic;  k=3: 4740 / 28 / 0;
  k=2: 122288 / 184 / 0 (t=2 sub-case: 476 / 0 / 0).  => maxCircle(70) < 70.

CONTROLS: the same machinery at (n=4, m=8, k=4) — where the window is tight
  (width 8.5e-6) AND the 8-point circle EXISTS — must find exactly the
  prefix-8 direction set, closed, CYCLIC, with vertices = the s=3 chopped
  square. det4 / cyclic() unit tests. A perturbed octagon must fail.

Exact integer arithmetic throughout. Deterministic. stdlib only.
"""
import sys, math, json
from functools import cmp_to_key

E12 = 10**12
def flo12(v2): return math.isqrt(v2 * E12 * E12)

PASS = 0; BAD = 0; CHECKS = []
def check(name, fn):
    global PASS, BAD
    try:
        data = fn()
        PASS += 1; CHECKS.append({"name": name, "pass": True, "data": data})
        print(f" PASS {name}")
    except AssertionError as e:
        BAD += 1; CHECKS.append({"name": name, "pass": False, "data": None, "error": str(e)})
        print(f" FAIL {name} — {e}")

# ---------- oriented primitives ----------
prim = []
for a in range(-9, 10):
    for b in range(-9, 10):
        if a == 0 and b == 0: continue
        if math.gcd(abs(a), abs(b)) == 1:
            prim.append((a, b, a*a + b*b))
prim.sort(key=lambda t: (t[2], t[0], t[1]))
Plo = [0]
s_ = 0
for v in prim:
    s_ += flo12(v[2]); Plo.append(s_)

# ---------- exact angle comparator / accumulation / cyclicity ----------
def angle_cmp(p, q):
    def half(v):
        return 0 if (v[1] > 0 or (v[1] == 0 and v[0] > 0)) else 1
    hp, hq = half(p), half(q)
    if hp != hq: return hp - hq
    cr = p[0]*q[1] - p[1]*q[0]
    return -1 if cr > 0 else (1 if cr < 0 else 0)

def det4(rows):
    m = [list(r) for r in rows]; det = 1; n = 4
    for col in range(n):
        piv = next((r for r in range(col, n) if m[r][col] != 0), None)
        if piv is None: return 0
        if piv != col:
            m[col], m[piv] = m[piv], m[col]; det = -det
        det *= m[col][col]; inv = m[col][col]
        for r in range(col+1, n):
            if m[r][col]:
                f = m[r][col]
                for cc in range(col, n):
                    m[r][cc] = m[r][cc]*inv - m[col][cc]*f
    return det

def cyclic(vertices):
    n = len(vertices); v0 = vertices[0]
    j1 = next((j for j in range(1, n) if vertices[j] != v0), None)
    assert j1 is not None, "degenerate"
    j2 = None
    for j in range(j1+1, n):
        cr = (vertices[j1][0]-v0[0])*(vertices[j][1]-v0[1]) - (vertices[j1][1]-v0[1])*(vertices[j][0]-v0[0])
        if cr != 0: j2 = j; break
    assert j2 is not None, "all collinear"
    def row(p):
        x, y = p[0]-v0[0], p[1]-v0[1]
        return (x, y, x*x + y*y, 1)
    for j in range(n):
        if j in (0, j1, j2): continue
        if det4([row(v0), row(vertices[j1]), row(vertices[j2]), row(vertices[j])]) != 0:
            return False
    return True

def polygon_from(chords):
    sc = sorted(chords, key=cmp_to_key(angle_cmp))
    verts = [(0, 0)]; x = y = 0
    for (a, b) in sc:
        x += a; y += b; verts.append((x, y))
    assert verts[-1] == (0, 0), "polygon does not close"
    return verts[:-1]

# ---------- direction-window enumeration ----------
def elements_upto(maxlen2):
    cut = next(i for i, v in enumerate(prim) if v[2] > maxlen2)
    elems = prim[:cut]
    flo = [flo12(v[2]) for v in elems]
    n = len(elems)
    sufmin = [[None]*(101) for _ in range(n+1)]
    for i in range(n, -1, -1):
        sufmin[i][0] = 0
        for c in range(1, min(100, n - i) + 1):
            sufmin[i][c] = sufmin[i+1][c-1] + flo[i]
    return elems, flo, sufmin

def enumerate_sets(elems, flo, sufmin, m, bound):
    out = []; n = len(elems); chosen = []
    def dfs(i, cnt, s):
        if cnt == m:
            out.append(tuple(chosen)); return
        if i >= n: return
        need = m - cnt
        if sufmin[i][need] is None or s + sufmin[i][need] > bound:
            return
        nxt = sufmin[i+1][need-1]
        if nxt is not None and s + flo[i] + nxt <= bound:
            chosen.append(i)
            dfs(i+1, cnt+1, s + flo[i])
            chosen.pop()
        dfs(i+1, cnt, s)
    dfs(0, 0, 0)
    return out

def closed_sets(elems, idx_lists):
    out = []
    for idxs in idx_lists:
        vecs = [(elems[i][0], elems[i][1]) for i in idxs]
        if sum(v[0] for v in vecs) == 0 and sum(v[1] for v in vecs) == 0:
            out.append(vecs)
    return out

def analyze(n_board, m, k_list, maxlen2, t2_unit_subcase=False):
    """returns per-k dict: enumerated / closed / cyclic (+ t2 sub-case)."""
    res = {}
    elems, flo, sufmin = elements_upto(maxlen2)
    for k in k_list:
        # exact: budget = 4(n-1) - 239k/408, floor at 1e-12
        num = (4*(n_board-1)*408 - 239*k)
        bound = (num * E12) // 408
        idx_lists = enumerate_sets(elems, flo, sufmin, m, bound)
        closed = closed_sets(elems, idx_lists)
        cyc = [v for v in closed if cyclic(polygon_from(v))]
        entry = {"bound": bound, "window": bound - Plo[m],
                 "enumerated": len(idx_lists), "closed": len(closed), "cyclic": cyc}
        if t2_unit_subcase:
            bound2 = bound - E12
            idx2 = enumerate_sets(elems, flo, sufmin, m, bound2)
            t2c = []
            units = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            for idxs in idx2:
                vecs = [(elems[i][0], elems[i][1]) for i in idxs]
                sx = sum(v[0] for v in vecs); sy = sum(v[1] for v in vecs)
                for ud in units:
                    if (sx + ud[0], sy + ud[1]) == (0, 0) and ud in vecs:
                        t2c.append((vecs, ud))
            t2cyc = []
            for vecs, ud in t2c:
                chords = list(vecs)
                chords[chords.index(ud)] = (2*ud[0], 2*ud[1])
                if cyclic(polygon_from(chords)):
                    t2cyc.append((vecs, ud))
            entry["t2"] = {"bound": bound2, "enumerated": len(idx2),
                           "closed": len(t2c), "cyclic": t2cyc}
        res[k] = entry
    return res

# ================= checks =================
def chk_consts():
    assert Plo[70] == 273532060494346, f"P_lo(70) {Plo[70]}"
    b2 = (56065*E12)//204; b3 = (37297*E12)//136; b4 = (27913*E12)//102
    assert b2 == 274828431372549, b2
    assert b3 == 274242647058823, b3   # 274.2426470588235 floor
    assert b4 == 273656862745098, b4
    # m >= 71 exclusion: P_lo(71) > max budget (k=2)
    assert Plo[71] == 279363012389191 and Plo[71] > b2
    # longer-primitive exclusion: sum69 + sqrt53-class > k=2 budget
    assert Plo[69] + flo12(53) > b2, "sqrt(53) class not excluded"
    # window widths
    w = {2: b2 - Plo[70], 3: b3 - Plo[70], 4: b4 - Plo[70]}
    # all t=1 forced for k=3,4 (window < 1), one unit t=2 possible for k=2
    assert w[3] < E12 and w[4] < E12 and w[2] < 2*E12
    return {"P70": Plo[70]/E12, "budgets": {k: w2["bound"]/E12 for k, w2 in
            {2: {"bound": b2}, 3: {"bound": b3}, 4: {"bound": b4}}.items()},
            "windows": {k: v/E12 for k, v in w.items()},
            "m71_margin": (Plo[71]-b2)/E12}

def chk_enum70():
    r = analyze(70, 70, [4, 3, 2], 50, t2_unit_subcase=True)
    assert len(r[4]["cyclic"]) == 0, f"k=4 cyclic {r[4]['cyclic']}"
    assert len(r[3]["cyclic"]) == 0, f"k=3 cyclic {r[3]['cyclic']}"
    assert len(r[2]["cyclic"]) == 0, f"k=2 cyclic {r[2]['cyclic']}"
    assert len(r[2]["t2"]["cyclic"]) == 0, "t2 cyclic"
    return {f"k{k}": {"enumerated": r[k]["enumerated"], "closed": r[k]["closed"],
                      "cyclic": len(r[k]["cyclic"])} for k in (4, 3, 2)} | \
           {"t2": {"enumerated": r[2]["t2"]["enumerated"],
                   "closed": r[2]["t2"]["closed"], "cyclic": len(r[2]["t2"]["cyclic"])}}

def chk_k4_structure():
    r = analyze(70, 70, [4], 50)[4]
    # 28 = C(8,6): the 64-prefix is forced and the 6 sqrt34's are free
    assert r["enumerated"] == 28, r["enumerated"]
    assert r["closed"] == 4, r["closed"]
    ALL34 = [(3,5),(-3,-5),(5,3),(-5,-3),(-3,5),(3,-5),(-5,3),(5,-3)]
    for vecs in [v for v in closed_sets(*wrap4())]:
        c34 = frozenset(v for v in vecs if v[0]*v[0]+v[1]*v[1] == 34)
        excl = frozenset(ALL34) - c34
        assert len(c34) == 6 and any(excl == frozenset([p, (-p[0], -p[1])]) for p in ALL34)
        small = frozenset(v for v in vecs if v[0]*v[0]+v[1]*v[1] <= 29)
        allsmall = frozenset((v[0], v[1]) for v in prim if v[2] <= 29)
        assert small == allsmall, "64-prefix not forced"
    return {"enumerated": 28, "closed": 4, "structure": "64-prefix + 3 complete sqrt34 pairs"}

def wrap4():
    elems, flo, sufmin = elements_upto(50)
    b4 = (27913*E12)//102
    idx = enumerate_sets(elems, flo, sufmin, 70, b4)
    return elems, idx

def chk_control_n4m8():
    """POSITIVE CONTROL: at (n=4, m=8, k=4) the window is tight (8.5e-6) and
    the 8-point circle EXISTS — the machinery must find it (1 closed set,
    CYCLIC, vertices = the s=3 chopped square up to translation)."""
    r = analyze(4, 8, [4], 50)[4]
    assert r["enumerated"] == 1, r["enumerated"]   # prefix-8 forced
    assert r["closed"] == 1, r["closed"]
    assert len(r["cyclic"]) == 1, "8-point circle NOT detected — false negative!"
    verts = polygon_from(r["cyclic"][0])
    s = 3
    oct_pts = [(1,0),(s-1,0),(s,1),(s,s-1),(s-1,s),(1,s),(0,s-1),(0,1)]
    tx = min(x for x,y in oct_pts) - min(x for x,y in verts)
    ty = min(y for x,y in oct_pts) - min(y for x,y in verts)
    assert sorted((x+tx, y+ty) for x,y in verts) == sorted(oct_pts), "vertices mismatch"
    return {"window": r["window"]/E12, "detected": "8-point circle (s=3 chopped square)",
            "cyclic": True}

def chk_control_neg():
    """NEGATIVE CONTROL: perturbed octagon non-cyclic; det4 sanity."""
    sq = [(0,0),(1,0),(1,1),(0,1)]
    row4 = lambda p: (p[0], p[1], p[0]**2 + p[1]**2, 1)
    assert det4([row4(p) for p in sq]) == 0
    assert det4([row4((0,0)), row4((1,0)), row4((0,1)), row4((2,3))]) != 0
    s = 5
    oct_pts = [(1,0),(s-1,0),(s,1),(s,s-1),(s-1,s),(1,s),(0,s-1),(0,1)]
    assert cyclic(oct_pts), "real octagon must be cyclic"
    bad = oct_pts[:]; bad[2] = (s, 2)
    assert not cyclic(bad), "perturbed must fail"
    # pipeline on the real s=5 8-point circle chords
    chords = [(oct_pts[(i+1)%8][0]-oct_pts[i][0], oct_pts[(i+1)%8][1]-oct_pts[i][1]) for i in range(8)]
    assert cyclic(polygon_from(chords)), "pipeline must accept real circle"
    return {"det4": "ok", "perturbed_rejected": True, "pipeline_real_circle": True}

def chk_mut():
    """sensitivity: loosening the k=4 bound by one swap step must enlarge
    the enumeration (the window is genuinely tight); a broken cyclic()
    must be caught by the positive control."""
    elems, flo, sufmin = elements_upto(50)
    b4 = (27913*E12)//102
    base = len(enumerate_sets(elems, flo, sufmin, 70, b4))
    # + flo12(37)-flo12(34) = one paid swap -> strictly more sets
    widen = flo12(37) - flo12(34)
    more = len(enumerate_sets(elems, flo, sufmin, 70, b4 + widen))
    assert base == 28 and more > base, (base, more)
    # broken cyclic (always False) fails the positive control
    global cyclic
    orig = cyclic
    def broken(v): return False
    cyclic = broken
    try:
        chk_control_n4m8()
        raise AssertionError("broken cyclic not caught")
    except AssertionError as e:
        if "not caught" in str(e): raise
    finally:
        cyclic = orig
    assert chk_control_n4m8()["cyclic"] is True
    return {"tight_window": True, "broken_cyclic_detected": True}

def main():
    check("CHK-CONSTS", chk_consts)
    check("CHK-ENUM70-CYCLIC-ALLZERO", chk_enum70)
    check("CHK-K4-STRUCTURE", chk_k4_structure)
    check("CHK-CONTROL-POS-N4M8", chk_control_n4m8)
    check("CHK-CONTROL-NEG", chk_control_neg)
    check("CHK-MUT", chk_mut)
    allpass = BAD == 0
    log = {"meta": {"kit": "circle-70-direction-window-closure-1905z-20261216",
                    "generated": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat().replace("+00:00","")+"Z",
                    "allPass": allpass, "checks": len(CHECKS)},
           "allPass": allpass,
           "conclusion": "maxCircle(70) < 70" if allpass else "INCONCLUSIVE",
           "checks": CHECKS}
    with open(sys.argv[1] if len(sys.argv) > 1 else "output/log.json", "w") as f:
        json.dump(log, f, indent=1)
        f.write("\n")
    print(f"allPass={allpass} checks={len(CHECKS)}")
    print("CONCLUSION: maxCircle(70) < 70" if allpass else "INCONCLUSIVE")
    sys.exit(0 if allpass else 1)

main()
