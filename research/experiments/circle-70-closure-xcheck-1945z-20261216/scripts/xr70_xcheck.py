#!/usr/bin/env python3
"""xr70_xcheck.py — K2541 third-party xcheck, independent layers (long lane).

Target kit: research/experiments/circle-70-direction-window-closure-1905z-20261216/
            (K2541: maxCircle(70) < 70, direction-window closure)
Usage: python3 xr70_xcheck.py CHECK [CHECK...]   — each check writes xr-<CHECK>.json

Layers (implemented independently of the published kit and of the 1910z self-check):
  XR1  CONSTS-2PREC   primitives, no-primitive gap {51,52}, P(m) at 1e12 AND 1e18,
                     budgets as exact Fractions, windows, m>=71 margin, sqrt53 forcing.
  XR2  COMPLEMENT    26-element EXCLUDED-set enumeration (descending order, suffix-MAX
                     pruning) over the 96-element domain; exact bijection
                     sum(W) <= bound  <=>  sum(E) >= TOT - bound.
                     Counts must match 28/4740/122288 (+t2 476), closed 4/28/184/0;
                     set-level equality with the published forward-DFS closed sets.
  XR3  (inside XR2)  own cyclicity test: integer cross-multiplied circumcircle
                     (no determinants, no Fraction) — all closed sets non-cyclic.
  XR4a CENSUS-COUNT  per-n circle counts on n=3..12 vs K2533 XR census values.
  XR4b CENSUS-STRUCT exhaustive structural-lemma validation on ALL real circles with
                     m >= 5 lattice points (n = one argument): distinct chord
                     directions, closure, chop budget (equality allowed), floor-sum
                     admissibility Plo[m] <= sum flo12(W) <= bound_k, t-structure
                     window, angle-sorted accumulation cyclic (own test) and
                     vertex-congruent to the real polygon.
  XR5  CONTROL-INDEP (n=4, m=8, k=4) positive control re-derived independently,
                     negative control (perturbed octagon).

Exact integer arithmetic wherever a decision depends on it; floats only for
irrational-sum corroboration (chop budget / t-window), documented per check.
"""
import sys, math, json
from fractions import Fraction
from itertools import combinations

E12 = 10**12
E18 = 10**18

def build_primitives():
    prim = []
    for a in range(-9, 10):
        for b in range(-9, 10):
            if (a, b) == (0, 0): continue
            if math.gcd(abs(a), abs(b)) == 1:
                prim.append((a, b, a*a + b*b))
    prim.sort(key=lambda t: (t[2], t[0], t[1]))
    return prim

PRIM = build_primitives()
def flo(v2, E=E12): return math.isqrt(v2 * E * E)

PLO12 = [0]; _s = 0
for v in PRIM: _s += flo(v[2]); PLO12.append(_s)
PLO18 = [0]; _s = 0
for v in PRIM: _s += flo(v[2], E18); PLO18.append(_s)

DOM = [v for v in PRIM if v[2] <= 50]
assert len(DOM) == 96
FLO = [flo(v[2]) for v in DOM]
TOT = sum(FLO)
ALLDOM = frozenset((v[0], v[1]) for v in DOM)

def budgets(n_board):
    out = {}
    for k in (2, 3, 4):
        num = 4*(n_board-1)*408 - 239*k
        out[k] = (Fraction(num, 408), (num * E12) // 408, (num * E18) // 408)
    return out

# ---------- own exact angle order (half, sub, slope) ----------
BIG = Fraction(10**18)
def angle_key(v):
    x, y = v
    if y > 0 or (y == 0 and x > 0):
        half, sub = 0, (0 if x >= 0 else 1)
    else:
        half, sub = 1, (0 if x <= 0 else 1)
    slope = Fraction(y, x) if x != 0 else BIG
    return (half, sub, slope)

def angle_key_frac(dx, dy):
    if dy > 0 or (dy == 0 and dx > 0):
        half, sub = 0, (0 if dx >= 0 else 1)
    else:
        half, sub = 1, (0 if dx <= 0 else 1)
    slope = dy/dx if dx != 0 else BIG
    return (half, sub, slope)

def accumulate(vecs):
    x = y = 0; verts = [(0, 0)]
    for (a, b) in sorted(vecs, key=angle_key):
        x += a; y += b; verts.append((x, y))
    assert verts[-1] == (0, 0), "not closed"
    return verts[:-1]

def circum_int(verts):
    """exact integer circumcircle test through verts[0]; no determinants, no Fraction.
    P on circle through 0, A, B  <=>  |P|^2*det + Dn*Px + En*Py == 0."""
    v0 = verts[0]
    t = [(p[0]-v0[0], p[1]-v0[1]) for p in verts]
    A = None
    for p in t[1:]:
        if p != (0, 0): A = p; break
    assert A is not None, "degenerate"
    B = None; det = 0
    for p in t[1:]:
        if p == (0, 0) or p == A: continue
        d = A[0]*p[1] - A[1]*p[0]
        if d != 0: B = p; det = d; break
    assert B is not None, "collinear"
    a2 = A[0]*A[0] + A[1]*A[1]; b2 = B[0]*B[0] + B[1]*B[1]
    Dn = A[1]*b2 - B[1]*a2
    En = B[0]*a2 - A[0]*b2
    for p in t:
        if p == (0, 0) or p is A or p is B: continue
        if (p[0]*p[0] + p[1]*p[1]) * det + Dn*p[0] + En*p[1] != 0:
            return False
    return True

def cyclic_int(vecs):
    return circum_int(accumulate(vecs))

# ================= XR1 =================
def xr1_consts():
    gap = [v for v in PRIM if v[2] in (51, 52)]
    assert not gap, f"primitives in gap: {gap}"
    reps52 = [(a, b) for a in range(8) for b in range(8) if a*a + b*b == 52]
    assert all(a % 2 == 0 and b % 2 == 0 for a, b in reps52), reps52
    reps51 = [(a, b) for a in range(8) for b in range(8) if a*a + b*b == 51]
    assert not reps51, reps51
    # two-precision P values vs published pins
    assert PLO12[70] == 273532060494346, PLO12[70]
    assert PLO18[70] == 273532060494381044852, PLO18[70]
    assert abs(PLO18[70] - PLO12[70]*10**6) <= 70*10**6, "precision inconsistency"
    assert PLO12[71] == 279363012389191, PLO12[71]
    bud = budgets(70)
    assert bud[2][0] == Fraction(56065, 204) and bud[2][1] == 274828431372549
    assert bud[3][0] == Fraction(37297, 136) and bud[3][1] == 274242647058823
    assert bud[4][0] == Fraction(27913, 102) and bud[4][1] == 273656862745098
    assert PLO12[71] > bud[2][1] and PLO18[71] > bud[2][2]
    assert PLO12[69] + flo(53) > bud[2][1], "sqrt53 not excluded @1e12"
    assert PLO18[69] + flo(53, E18) > bud[2][2], "sqrt53 not excluded @1e18"
    w = {k: bud[k][1] - PLO12[70] for k in (2, 3, 4)}
    assert w[4] == 124802250752 and w[3] == 710586564477 and w[2] == 1296370878203, w
    assert w[3] < E12 and w[4] < E12 and E12 <= w[2] < 2*E12
    assert flo(2) > w[2], "t=2 on sqrt2 should be excluded"
    assert flo(1) <= w[2], "t=2 on unit should be admissible"
    return {"n_prim_le50": 96, "gap_51_52": "none (51 no rep; 52 reps all even)",
            "P70_1e12": PLO12[70], "P70_1e18": PLO18[70],
            "windows_floor12": {str(k): w[k] for k in w},
            "m71_margin_1e12": PLO12[71] - bud[2][1],
            "sqrt53_excess_1e12": PLO12[69] + flo(53) - bud[2][1]}

# ================= XR2 (+XR3 inside) =================
order = sorted(range(len(DOM)), key=lambda i: (-FLO[i], DOM[i][0], DOM[i][1]))
DFLO = [FLO[i] for i in order]
DVEC = [(DOM[i][0], DOM[i][1]) for i in order]
NP = len(DOM)
PFD = [0]
for f in DFLO: PFD.append(PFD[-1] + f)

def complement_enum(csize, required):
    out = []
    chosen = []
    def dfs(i, cnt, s):
        need = csize - cnt
        if need == 0:
            out.append(frozenset(chosen)); return
        if NP - i < need: return
        if s + PFD[i+need] - PFD[i] < required: return
        v = DVEC[i]
        chosen.append(v)
        dfs(i+1, cnt+1, s + DFLO[i])
        chosen.pop()
        dfs(i+1, cnt, s)
    dfs(0, 0, 0)
    return out

KIT_SCRIPT_CANDIDATES = [
    "../kit/scripts/circle70_closure.py",  # xcheck working layout
    "../circle-70-direction-window-closure-1905z-20261216/scripts/circle70_closure.py",  # repo layout
    "circle70_closure.py",
]
def _kit_source():
    import os
    for p in KIT_SCRIPT_CANDIDATES:
        here = os.path.dirname(os.path.abspath(__file__))
        for cand in (p, os.path.join(here, p)):
            if os.path.exists(cand):
                return open(cand).read()
    raise FileNotFoundError("published kit script circle70_closure.py not found")

def kit_forward_closed():
    src = _kit_source()
    assert src.rstrip().endswith("main()")
    src = src.rstrip()[: -len("main()")]
    ns = {}
    exec(compile(src, "kit_circle70_closure.py", "exec"), ns)
    elems, kflo, sufmin = ns["elements_upto"](50)
    out = {}
    for k in (4, 3, 2):
        bound = budgets(70)[k][1]
        idx = ns["enumerate_sets"](elems, kflo, sufmin, 70, bound)
        closed = ns["closed_sets"](elems, idx)
        out[k] = [frozenset((v[0], v[1]) for v in vecs) for vecs in closed]
    return out

def xr2_complement():
    res = {}
    kitsets = kit_forward_closed()
    for k in (4, 3, 2):
        bound = budgets(70)[k][1]
        req = TOT - bound
        E = complement_enum(26, req)
        exp_enum = {4: 28, 3: 4740, 2: 122288}[k]
        assert len(E) == exp_enum, f"k={k} complement enumerated {len(E)} != {exp_enum}"
        closedW = []
        for e in E:
            sx = sum(v[0] for v in e); sy = sum(v[1] for v in e)
            if (sx, sy) == (0, 0):
                closedW.append(ALLDOM - e)
        exp_closed = {4: 4, 3: 28, 2: 184}[k]
        assert len(closedW) == exp_closed, f"k={k} complement closed {len(closedW)} != {exp_closed}"
        assert frozenset(closedW) == frozenset(kitsets[k]), f"k={k} closed-set mismatch vs kit"
        ncyc = sum(1 for W in closedW if cyclic_int(sorted(W)))
        assert ncyc == 0, f"k={k} cyclic candidates {ncyc}"
        res[f"k{k}"] = {"enumerated": len(E), "closed": len(closedW),
                        "cyclic_int": ncyc, "setmatch_kit": True}
    bound2 = budgets(70)[2][1] - E12
    E2 = complement_enum(26, TOT - bound2)
    assert len(E2) == 476, f"t2 complement enumerated {len(E2)} != 476"
    t2closed = 0; t2cyc = 0
    units = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    for e in E2:
        sx = sum(v[0] for v in e); sy = sum(v[1] for v in e)
        for ud in units:
            if ud not in e and (sx, sy) == ud:
                t2closed += 1
                W = ALLDOM - e
                chords = sorted(W); chords[chords.index(ud)] = (2*ud[0], 2*ud[1])
                if cyclic_int(chords): t2cyc += 1
    assert t2closed == 0 and t2cyc == 0, (t2closed, t2cyc)
    res["t2"] = {"enumerated": len(E2), "closed": t2closed, "cyclic_int": t2cyc}
    return res

# ================= XR4 =================
def board_circles(n):
    pts = [(x, y) for x in range(n) for y in range(n)]
    N = len(pts)
    pre = [x*x + y*y for (x, y) in pts]
    keys = set()
    for i in range(N):
        x0, y0 = pts[i]
        for j in range(i+1, N):
            x1, y1 = pts[j]
            d1x, d1y = x1 - x0, y1 - y0
            s1 = pre[j] - pre[i]
            for l in range(j+1, N):
                x2, y2 = pts[l]
                d2x, d2y = x2 - x0, y2 - y0
                det = d1x*d2y - d1y*d2x
                if det == 0: continue
                s2 = pre[l] - pre[i]
                Dn = d1y*s2 - d2y*s1
                En = d2x*s1 - d1x*s2
                Fn = -(det*pre[i] + Dn*x0 + En*y0)
                g = math.gcd(math.gcd(abs(det), abs(Dn)), math.gcd(abs(En), abs(Fn)))
                if g > 1: det //= g; Dn //= g; En //= g; Fn //= g
                if det < 0: det, Dn, En, Fn = -det, -Dn, -En, -Fn
                keys.add((det, Dn, En, Fn))
    px = [p[0] for p in pts]; py = [p[1] for p in pts]
    circles = {}
    for key in keys:
        det, Dn, En, Fn = key
        members = [i for i in range(N) if det*pre[i] + Dn*px[i] + En*py[i] + Fn == 0]
        circles[key] = members
    return pts, circles

def xr4_count():
    expected = {3: 34, 4: 223, 5: 997, 6: 3402, 7: 9141, 8: 21665,
                9: 46390, 10: 90874, 11: 167539, 12: 293443}
    out = {}
    for n in range(3, 13):
        pts, circles = board_circles(n)
        m5 = sum(1 for v in circles.values() if len(v) >= 5)
        assert len(circles) == expected[n], (n, len(circles), expected[n])
        out[n] = {"circles_total": len(circles), "circles_m5": m5}
        print(f"  n={n}: total={len(circles)} m>=5: {m5}")
    total = sum(out[n]["circles_total"] for n in out)
    assert total == 633708, total
    return out

def xr4_struct(n):
    pts, circles = board_circles(n)
    s = n - 1
    corners = {(0, 0), (s, 0), (0, s), (s, s)}
    sqrt2 = math.sqrt(2)
    bud = budgets(n)
    ncirc5 = 0; maxm = 0; eq_budget = 0; nt1 = 0
    for key, members in circles.items():
        m = len(members)
        if m < 5: continue
        ncirc5 += 1
        maxm = max(maxm, m)
        nc = len(corners.intersection(pts[i] for i in members))
        assert nc <= 2, f"n={n} circle with {nc} corners, m={m}"
        k = 4 - nc
        det, Dn, En, Fn = key
        Cx = Fraction(-Dn, 2*det); Cy = Fraction(-En, 2*det)
        def akey(i):
            p = pts[i]
            return angle_key_frac(Fraction(p[0]) - Cx, Fraction(p[1]) - Cy)
        ms = sorted(members, key=akey)
        mpts = [pts[i] for i in ms]
        chords = [(mpts[(i+1) % m][0] - mpts[i][0], mpts[(i+1) % m][1] - mpts[i][1]) for i in range(m)]
        assert sum(c[0] for c in chords) == 0 and sum(c[1] for c in chords) == 0
        ws = []
        for (a, b) in chords:
            g = math.gcd(abs(a), abs(b))
            assert g >= 1 and (a, b) != (0, 0)
            ws.append((a//g, b//g))
        assert len(set(ws)) == m, f"n={n} repeated chord direction"
        # chop budget (float corroboration, equality allowed)
        perim = sum(math.hypot(a, b) for (a, b) in chords)
        budget = 4*s - k*(2 - sqrt2)
        assert perim <= budget + 1e-9, (n, perim, budget)
        if abs(perim - budget) < 1e-9: eq_budget += 1
        # floor-sum admissibility (exact int): Plo[m] <= sum flo12(W) <= bound_k
        fsum = sum(flo(a*a + b*b) for (a, b) in ws)
        assert PLO12[m] <= fsum, (n, "below P(m)", fsum, PLO12[m])
        assert fsum <= bud[k][1], (n, k, "floor-sum over budget", fsum, bud[k][1])
        # t-structure window (float corroboration): sum (t-1)|w| <= budget - P(m)
        textra = 0.0
        for (a, b), (wa, wb) in zip(chords, ws):
            textra += math.hypot(a, b) - math.hypot(wa, wb)
        assert textra <= budget - PLO12[m]/E12 + 1e-9, (n, "t-extra over window")
        if textra == 0.0: nt1 += 1
        # angle-sorted accumulation: cyclic (own test) + vertex-congruent
        acc = accumulate(chords)
        assert circum_int(acc), f"n={n} real circle flagged non-cyclic"
        def canon(vl):
            mx = min(p[0] for p in vl); my = min(p[1] for p in vl)
            return sorted((p[0]-mx, p[1]-my) for p in vl)
        assert canon(acc) == canon(mpts), f"n={n} accumulation polygon mismatch"
    return {"n": n, "circles_m5": ncirc5, "maxm": maxm,
            "budget_equal": eq_budget, "all_t1": nt1}

# ================= XR5 =================
def xr5_control():
    bound = budgets(4)[4][1]
    assert bound == 9656862745098, bound
    found = []
    for comb in combinations(range(16), 8):
        fs = sum(FLO[i] for i in comb)
        if fs <= bound:
            found.append(frozenset((DOM[i][0], DOM[i][1]) for i in comb))
    assert len(found) == 1, found
    W = sorted(found[0])
    assert sum(v[0] for v in W) == 0 and sum(v[1] for v in W) == 0
    assert cyclic_int(W), "8-point circle NOT detected — false negative"
    acc = accumulate(W)
    s = 3
    oct_pts = [(1, 0), (s-1, 0), (s, 1), (s, s-1), (s-1, s), (1, s), (0, s-1), (0, 1)]
    def canon(vl):
        mx = min(p[0] for p in vl); my = min(p[1] for p in vl)
        return sorted((p[0]-mx, p[1]-my) for p in vl)
    assert canon(acc) == canon(oct_pts), "control vertices mismatch"
    bad = oct_pts[:]; bad[2] = (s, s)
    # (3,3) is NOT on the s=3 circle (dist^2 = 4.5 != r^2 = 2.5): a true off-circle point
    assert (s - 1.5)**2 + (s - 1.5)**2 != 2.5
    assert not circum_int(bad), "perturbed accepted"
    return {"window_1e-6": (bound - PLO12[8]) / 10**6, "detected": True,
            "perturbed_rejected": True, "method": "combinations over 16 cheapest + integer circumcircle"}

CHECKS = {"XR1-CONSTS-2PREC": xr1_consts, "XR2-COMPLEMENT-ENUM": xr2_complement,
           "XR4a-CENSUS-COUNT": xr4_count, "XR5-CONTROL-INDEP": xr5_control}

def main():
    args = sys.argv[1:]
    if len(args) >= 1 and args[0].startswith("XR4b:"):
        n = int(args[0].split(":")[1])
        name = f"XR4b-CENSUS-STRUCT-n{n}"
        fn = lambda: xr4_struct(n)
    else:
        name = args[0]; fn = CHECKS[name]
    try:
        data = fn()
        rec = {"name": name, "pass": True, "data": data}
        print(f" PASS {name}")
    except AssertionError as e:
        rec = {"name": name, "pass": False, "error": str(e)[:500]}
        print(f" FAIL {name} — {e}")
    with open(f"xr-{name}.json", "w") as f:
        json.dump(rec, f, indent=1); f.write("\n")

main()
