#!/usr/bin/env python3
"""n69_closure.py — maxCircle(69) < 69: direction-window closure at n=69 (K2542 candidate).

Extends K2541 (n=70) to n=69 with the SAME published lemmas (V/P from K2486/K2533,
CORNER/CHOP k-dependent from K2539) and the same three-step machinery:

  (1) m >= 70 excluded by the counting side: sum|v| >= P(70) > max budget.
  (2) m = 69: k in {2,3,4}; window_k = BUD_k - P(69) has width 1.956/2.541/3.127,
      so the t-structure is a MULTISET of nontrivial terms (t_i-1)|w_i| with
      total <= window (each term >= 1). All subcases are enumerated
      PROGRAMMATICALLY (complete multiset cover; the cover uses the certified
      window overestimate window_hi = b_k - P_lo(69), a sound superset).
  (3) per subcase: complement-side enumeration of the direction set W
      (69-subsets of the 152 oriented primitives of length^2 <= 80; the
      complement E = domain \\ W has 83 elements and the exact bijection
      sum flo12(W) <= bound  <=>  sum flo12(E) >= TOT - bound), then closure
      sum(E) = sum (t_d - 1) w_d over distinct-direction assignments with the
      required length classes, then the K2541 cyclicity necessity (angle-sorted
      accumulation polygon of the chord multiset must be cyclic), checked with
      an independent integer circumcircle test (no det4, no Fraction).
      Cyclic candidates 0 in every subcase => no m=69 circle on the 69-board.

Domain completeness at n=69 (no gap subtlety): any element of length^2 >= 81
forces sum flo12(W) >= P_lo(68) + flo12(81) > BUD_2 (the largest budget), and
no length^2 lies strictly between 80 and 81; 81 itself has no primitive vector
((0,9) is not primitive). The domain length^2 <= 80 (152 elements) is exactly
forced.

Subcase enumeration bound (sound): a realizable circle with t-extra `extra`
satisfies sum|w| <= BUD_k - extra, hence
sum flo12(W) <= floor((BUD_k - extra) * 1e12). We use the certified lower
bound extra_lo = sum j*isqrt(L2*10^24) <= extra*1e12 and
bound_sub = (num*1e12 - 408*extra_lo)//408 >= true floor: a superset
enumeration. Extra candidates are harmless (still filtered by closure and
cyclicity, both necessary conditions).

Controls: C1 (n=4, m=8, k=4, t={}) the s=3 8-point circle must be detected
(domain forced to the 8 shortest primitives; length^2 in {3,4} has no
primitive vector); C2 (n=6, m=8, k=4, t={u3 x4}) the s=5 8-point circle must be
detected THROUGH the multi-term assignment machinery — its four unit chords
have t=3, extra 8.0 exactly filling the window 8.000008495606; C3 a perturbed
octagon must be rejected.

Exact integer arithmetic wherever a decision depends on it. Deterministic.
stdlib only. Runtimes (CPython 3.12): N69-CLOSURE ~ 195 seconds, dominated by
the k=2 t1 subcase (130,842,848 enumerated sets).

CLI: plain `python3 n69_closure.py [out.json]` runs the full verification.
`--sub K:LABEL [--whole|--budget S] [--append FILE]` runs one subcase, either
whole or in min-index chunks (i0 = 0..NP-83, an exact partition of the
enumeration), appending one JSON line per chunk (resume-safe).
`--aggregate [--append FILE] [--out FILE]` verifies chunk coverage of all 22
subcases and writes the final log.json.
"""
import sys, math, json, time
from fractions import Fraction

E12 = 10**12
E18 = 10**18

# ---------- primitives / domain ----------
def build_primitives(rmax=12):
    prim = []
    for a in range(-rmax, rmax+1):
        for b in range(-rmax, rmax+1):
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

DOM = [v for v in PRIM if v[2] <= 80]
FLO = [flo(v[2]) for v in DOM]
NP = len(DOM)
TOT = sum(FLO)
assert NP == 152
assert (sum(v[0] for v in DOM), sum(v[1] for v in DOM)) == (0, 0)

def budget_num(n_board, k): return 4*(n_board-1)*408 - 239*k
def bfloor(n_board, k, E=E12): return (budget_num(n_board, k) * E) // 408

PASS = 0; BAD = 0; CHECKS = []
def check(name, fn):
    global PASS, BAD
    t0 = time.time()
    try:
        data = fn()
        PASS += 1; CHECKS.append({"name": name, "pass": True, "data": data})
        print(f" PASS {name} ({time.time()-t0:.1f}s)", flush=True)
    except AssertionError as e:
        BAD += 1; CHECKS.append({"name": name, "pass": False, "error": str(e)[:400]})
        print(f" FAIL {name} — {e}", flush=True)

# ---------- exact angle order / accumulation / cyclicity ----------
BIG = Fraction(10**18)
def angle_key(v):
    x, y = v
    if y > 0 or (y == 0 and x > 0): half, sub = 0, (0 if x >= 0 else 1)
    else: half, sub = 1, (0 if x <= 0 else 1)
    return (half, sub, Fraction(y, x) if x != 0 else BIG)

def accumulate(vecs):
    x = y = 0; verts = [(0, 0)]
    for (a, b) in sorted(vecs, key=angle_key):
        x += a; y += b; verts.append((x, y))
    assert verts[-1] == (0, 0), "not closed"
    return verts[:-1]

def circum_int(verts):
    """exact integer circumcircle test through verts[0]: P on circle through
    0, A, B  <=>  |P|^2*det + Dn*Px + En*Py == 0 (all integers)."""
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

def cyclic_chords(chords):
    return circum_int(accumulate(chords))

# ---------- subcase decomposition ----------
def length_class_vecs(L2):
    return [(a, b) for (a, b, l2) in DOM if l2 == L2]

def decompose(window_hi):
    """all multisets of nontrivial terms (j, L2) with sum extra_lo <= window_hi.
    term (j, L2) = one chord direction w, |w|^2 = L2, t = j+1. Complete cover."""
    terms = []
    for L2 in sorted(set(v[2] for v in DOM)):
        j = 1
        while j * math.isqrt(L2 * 10**24) <= window_hi:
            terms.append((j, L2)); j += 1
    out = []
    def rec(i, total, cur):
        if i == len(terms):
            if cur: out.append(tuple(cur))
            return
        (j, L2) = terms[i]
        ex = j * math.isqrt(L2 * 10**24)
        maxmult = len(length_class_vecs(L2))
        m = 0
        while m <= maxmult and m * ex <= window_hi - total:
            rec(i+1, total + m*ex, cur + [(j, L2)]*m)
            m += 1
    rec(0, 0, [])
    return [()] + out

def subcase_label(sub):
    if not sub: return "t1"
    c = {1: "u", 2: "d", 5: "q"}
    return "+".join(f"{c.get(L2, f'L{L2}')}{j+1}" for (j, L2) in sub)

# ---------- complement-side enumeration ----------
ORDER = sorted(range(NP), key=lambda i: (-FLO[i], DOM[i][0], DOM[i][1]))
DFLO = [FLO[i] for i in ORDER]
DVEC = [(DOM[i][0], DOM[i][1]) for i in ORDER]
PFD = [0]
for f in DFLO: PFD.append(PFD[-1] + f)

def build_assignments(sub):
    """all distinct-direction assignments of the subcase's terms:
    list of (frozen_dirs, jmap, target_vec) with target = sum j*w_d."""
    from itertools import combinations as icomb, product as iproduct
    groups = {}
    for term in sub: groups[term] = groups.get(term, 0) + 1
    pools = []
    for (j, L2), mult in sorted(groups.items()):
        vecs = length_class_vecs(L2)
        pools.append([(j, c) for c in icomb(vecs, mult)])
    out = []
    for combo in iproduct(*pools):
        dirs = set(); jmap = {}; svec = [0, 0]; ok = True
        for (j, ds) in combo:
            for d in ds:
                if d in dirs: ok = False; break
                dirs.add(d); jmap[d] = j
                svec[0] += j*d[0]; svec[1] += j*d[1]
            if not ok: break
        if ok:
            out.append((frozenset(dirs), jmap, (svec[0], svec[1])))
    return out

def enum_subcase(csize, req, assigns, start=None):
    """streaming DFS over csize-subsets E of the descending-ordered domain with
    flo-sum >= req; at each leaf, for every assignment whose target vector
    equals sum(E) and whose directions avoid E: build the chord multiset and
    run the cyclicity test. Returns (enumerated, closed, cyclic_hits).
    start=i0 (0-based index into the descending order) restricts to subsets
    whose MINIMUM index is exactly i0 (i0 pre-chosen, DFS over (i0, N));
    chunks over i0 = 0..NP-csize partition the enumeration exactly."""
    sys.setrecursionlimit(10000)
    single = len(assigns) == 1
    if single:
        (d0, j0, t0) = assigns[0]
        t0x, t0y = t0
        has_dirs = len(d0) > 0
    enumerated = 0; closed = 0; cyclic_hits = []
    chosen = []
    chosen_set = set()
    dvx = [v[0] for v in DVEC]; dvy = [v[1] for v in DVEC]
    DVSET_LIST = DVEC
    N = NP; DF = DFLO; PF = PFD; DV = DVEC

    def leaf_check(sx, sy):
        nonlocal closed
        for (dirs, jmap, tv) in assigns:
            if (sx, sy) != tv: continue
            if any(d in chosen_set for d in dirs): continue
            closed += 1
            W = [v for v in DVSET_LIST if v not in chosen_set]
            chords = [((jmap[w]+1)*w[0], (jmap[w]+1)*w[1]) if w in jmap else w for w in W]
            if cyclic_chords(chords):
                cyclic_hits.append((frozenset(W), dirs))

    def dfs(i, cnt, s, sx, sy):
        nonlocal enumerated, closed
        need = csize - cnt
        if need == 0:
            enumerated += 1
            if single:
                if sx == t0x and sy == t0y:
                    # closure holds; check direction availability, then cyclicity
                    if has_dirs and any(d in chosen_set for d in d0):
                        return
                    (dirs, jmap, tv) = assigns[0]
                    closed += 1
                    W = [v for v in DVSET_LIST if v not in chosen_set]
                    chords = [((jmap[w]+1)*w[0], (jmap[w]+1)*w[1]) if w in jmap else w for w in W]
                    if cyclic_chords(chords):
                        cyclic_hits.append((frozenset(W), dirs))
            else:
                leaf_check(sx, sy)
            return
        if N - i < need: return
        if s + PF[i+need] - PF[i] < req: return
        chosen.append(DV[i]); chosen_set.add(DV[i])
        dfs(i+1, cnt+1, s + DF[i], sx + dvx[i], sy + dvy[i])
        chosen.pop(); chosen_set.discard(DV[i])
        dfs(i+1, cnt, s, sx, sy)

    if start is None:
        dfs(0, 0, 0, 0, 0)
    else:
        chosen.append(DVEC[start]); chosen_set.add(DVEC[start])
        dfs(start+1, 1, DFLO[start], dvx[start], dvy[start])
    return enumerated, closed, cyclic_hits

# ================= checks =================
def chk_consts():
    assert PLO12[69] == 267701108599501, PLO12[69]
    assert PLO12[70] == 273532060494346 and PLO18[70] == 273532060494381044852
    assert abs(PLO18[69] - PLO12[69]*10**6) <= 69*10**6, "1e12/1e18 precision inconsistency"
    b = {k: bfloor(69, k) for k in (2, 3, 4)}
    assert b[2] == 270828431372549 and b[3] == 270242647058823 and b[4] == 269656862745098
    assert Fraction(budget_num(69, 2), 408) == Fraction(55249, 204)
    assert Fraction(budget_num(69, 3), 408) == Fraction(36753, 136)
    assert Fraction(budget_num(69, 4), 408) == Fraction(27505, 102)
    # m >= 70 exclusion at both precisions
    assert PLO12[70] > b[2] and PLO18[70] > bfloor(69, 2, E18)
    # domain forcing: P_lo(68) + flo(81) > BUD_2 at both precisions
    assert PLO12[68] + flo(81) > b[2], "sqrt81 class not excluded @1e12"
    assert PLO18[68] + flo(81, E18) > bfloor(69, 2, E18), "sqrt81 class not excluded @1e18"
    # 81 itself has no primitive vector; no integer lies in (80, 81)
    assert not [v for v in PRIM if v[2] == 81]
    w = {k: b[k] - PLO12[69] for k in (2, 3, 4)}
    assert w == {4: 1955754145597, 3: 2541538459322, 2: 3127322773048}, w
    return {"P69_1e12": PLO12[69], "P69_1e18": PLO18[69],
            "P70_1e12": PLO12[70], "P68_1e12": PLO12[68],
            "windows": {str(k): w[k] for k in w},
            "m70_margin_1e12": PLO12[70] - b[2],
            "sqrt81_margin_1e12": PLO12[68] + flo(81) - b[2],
            "domain": NP, "TOT": TOT}

def chk_decompose():
    dec = {}
    for k in (2, 3, 4):
        w_hi = bfloor(69, k) - PLO12[69]
        subs = decompose(w_hi)
        labels = sorted(subcase_label(s) for s in subs)
        dec[k] = {"n_subcases": len(subs), "labels": labels}
    assert dec[4]["n_subcases"] == 3, dec[4]
    assert dec[3]["n_subcases"] == 7, dec[3]
    assert dec[2]["n_subcases"] == 12, dec[2]
    assert dec[4]["labels"] == ["d2", "t1", "u2"], dec[4]["labels"]
    assert dec[3]["labels"] == ["d2", "q2", "t1", "u2", "u2+d2", "u2+u2", "u3"], dec[3]["labels"]
    assert dec[2]["labels"] == ["d2", "d2+d2", "d3", "q2", "t1", "u2", "u2+d2",
                                 "u2+u2", "u2+u2+u2", "u2+u3", "u3", "u4"], dec[2]["labels"]
    return dec

def run_all_subcases():
    results = {}
    for k in (4, 3, 2):
        w_hi = bfloor(69, k) - PLO12[69]
        subs = decompose(w_hi)
        for sub in subs:
            label = subcase_label(sub)
            extra_lo = sum(j * math.isqrt(L2 * 10**24) for (j, L2) in sub)
            bound = (budget_num(69, k) * E12 - 408 * extra_lo) // 408
            assert bound <= bfloor(69, k)
            req = TOT - bound
            assigns = build_assignments(sub)
            assert assigns, "no assignments"
            t0 = time.time()
            enumerated, closed, cyc = enum_subcase(83, req, assigns)
            dt = time.time() - t0
            results[f"k{k}|{label}"] = {
                "extra_lo12": extra_lo, "bound": bound, "enumerated": enumerated,
                "closed": closed, "cyclic": len(cyc), "assigns": len(assigns)}
            print(f"  k={k} {label:12s} enum={enumerated:>13,} closed={closed:>9,} cyclic={len(cyc)} ({dt:.0f}s)", flush=True)
            assert len(cyc) == 0, f"k={k} subcase {label}: cyclic candidates {cyc[:1]}"
    return results

def chk_closure():
    return run_all_subcases()

# ---------- controls ----------
def canon(vl):
    mx = min(p[0] for p in vl); my = min(p[1] for p in vl)
    return sorted((p[0]-mx, p[1]-my) for p in vl)

def control_s3():
    dom = [(a, b, l2) for (a, b, l2) in PRIM if l2 <= 2]
    assert len(dom) == 8
    gap = [v for v in PRIM if v[2] in (3, 4)]
    assert not gap, gap  # 3 = 3 (mod 4) no rep; 4 = (0,2),(2,0) even -> non-primitive
    P8 = sum(flo(v[2]) for v in dom)
    assert P8 == PLO12[8] == 9656854249492
    b = bfloor(4, 4)
    assert b == 9656862745098
    w = b - P8
    assert w == 8495606
    W = [(a, b) for (a, b, _) in dom]
    assert sum(v[0] for v in W) == 0 and sum(v[1] for v in W) == 0
    acc = accumulate(W)
    assert circum_int(acc), "s=3 8-point circle NOT detected"
    s = 3
    oct_pts = [(1, 0), (s-1, 0), (s, 1), (s, s-1), (s-1, s), (1, s), (0, s-1), (0, 1)]
    assert canon(acc) == canon(oct_pts), "s=3 vertices mismatch"
    return {"window_1e-6": w/10**6, "detected": True}

def control_s5():
    dom = [(a, b, l2) for (a, b, l2) in PRIM if l2 <= 2]
    P8 = sum(flo(v[2]) for v in dom)
    b = bfloor(6, 4)
    assert b == 17656862745098
    w_hi = b - P8
    assert w_hi == 8000008495606
    sub = ((2, 1), (2, 1), (2, 1), (2, 1))
    extra_lo = sum(j*math.isqrt(L2*10**24) for (j, L2) in sub)
    assert extra_lo == 8*E12 <= w_hi
    bound = (budget_num(6, 4)*E12 - 408*extra_lo)//408
    assert bound == 9656862745098
    assigns = build_assignments(sub)
    tgt0 = [a for a in assigns if a[2] == (0, 0)]
    assert len(tgt0) == 1, len(tgt0)
    dirs, jmap, tv = tgt0[0]
    assert dirs == frozenset([(1, 0), (-1, 0), (0, 1), (0, -1)])
    W = [(a, b) for (a, b, _) in dom]
    # closure: sum(E) (E empty => 0) == target (0,0) OK; directions in W OK
    chords = [((jmap[w]+1)*w[0], (jmap[w]+1)*w[1]) if w in jmap else w for w in W]
    assert sorted(chords) == sorted([(3,0),(1,1),(0,3),(-1,1),(-3,0),(-1,-1),(0,-3),(1,-1)]), chords
    assert cyclic_chords(chords), "s=5 8-point circle NOT detected via multi-term machinery"
    acc = accumulate(chords)
    s = 5
    oct_pts = [(1, 0), (s-1, 0), (s, 1), (s, s-1), (s-1, s), (1, s), (0, s-1), (0, 1)]
    assert canon(acc) == canon(oct_pts), "s=5 vertices mismatch"
    # C3: perturbed octagon rejected
    bad_pts = oct_pts[:]; bad_pts[2] = (s, 2)
    assert not circum_int(bad_pts), "perturbed accepted"
    return {"window": w_hi, "detected": True, "assigns": len(assigns)}

def chk_controls():
    return {"C1_s3_t1": control_s3(), "C2_s5_multiterm_u3x4": control_s5()}

# ---------- CLI: chunked execution / aggregation ----------
def main():
    argv = sys.argv[1:]
    if argv and argv[0] == "--sub":
        return chunk_main(argv)
    if argv and argv[0] == "--aggregate":
        return aggregate_main(argv)
    check("N69-CONSTS", chk_consts)
    check("N69-DECOMPOSE", chk_decompose)
    check("N69-CONTROLS", chk_controls)
    check("N69-CLOSURE", chk_closure)
    allpass = BAD == 0
    log = {"meta": {"kit": "circle-69-direction-window-closure-1955z-20261216",
                    "generated": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat(),
                    "allPass": allpass, "checks": len(CHECKS)},
           "allPass": allpass,
           "conclusion": "maxCircle(69) < 69" if allpass else "INCONCLUSIVE",
           "checks": CHECKS}
    with open((argv[0] if argv else "output/log.json"), "w") as f:
        json.dump(log, f, indent=1); f.write("\n")
    print(f"allPass={allpass} checks={len(CHECKS)}", flush=True)
    print("CONCLUSION: " + ("maxCircle(69) < 69" if allpass else "INCONCLUSIVE"), flush=True)
    sys.exit(0 if allpass else 1)

def subcase_context(k):
    w_hi = bfloor(69, k) - PLO12[69]
    subs = decompose(w_hi)
    ctx = {}
    for sub in subs:
        label = subcase_label(sub)
        extra_lo = sum(j * math.isqrt(L2*10**24) for (j, L2) in sub)
        bound = (budget_num(69, k)*E12 - 408*extra_lo)//408
        assert bound <= bfloor(69, k)
        req = TOT - bound
        assigns = build_assignments(sub)
        assert assigns
        ctx[label] = {"sub": [list(t) for t in sub], "extra_lo": extra_lo,
                      "bound": bound, "req": req, "assigns": assigns,
                      "n_assigns": len(assigns)}
    return ctx

def _parse(argv):
    flags = {"whole"}
    opts = {}
    i = 0
    while i < len(argv):
        a = argv[i]
        if a.startswith("--"):
            key = a[2:]
            if "=" in key:
                key, val = key.split("=", 1); opts[key] = val
            elif key in flags:
                opts[key] = True
            elif i + 1 < len(argv) and not argv[i+1].startswith("--"):
                opts[key] = argv[i+1]; i += 1
            else:
                opts[key] = True
        else:
            opts.setdefault("_pos", []).append(a)
        i += 1
    return opts

def chunk_main(argv):
    """--sub K:LABEL [--budget S] [--append FILE] [--whole]
    Runs one subcase, either whole (--whole) or in min-index chunks
    (i0 = 0..NP-83), appending one JSON line per completed chunk. Skips
    chunks already present in the append file (resume)."""
    opts = _parse(argv)
    spec = opts.get("sub") if isinstance(opts.get("sub"), str) else opts["_pos"][0]
    k, label = spec.split(":", 1); k = int(k)
    budget = float(opts.get("budget", "240"))
    appendf = opts.get("append", "output/results.jsonl")
    whole = "whole" in opts
    ctx = subcase_context(k)[label]
    done = set()
    try:
        with open(appendf) as f:
            for line in f:
                r = json.loads(line)
                if r["k"] == k and r["label"] == label and r.get("i0") is not None:
                    done.add(r["i0"])
    except FileNotFoundError:
        pass
    with open(appendf, "a") as af:
        if whole:
            t0 = time.time()
            en, cl, cy = enum_subcase(83, ctx["req"], ctx["assigns"])
            rec = {"k": k, "label": label, "i0": None, "enumerated": en,
                   "closed": cl, "cyclic": len(cy),
                   "n_assigns": ctx["n_assigns"], "extra_lo": ctx["extra_lo"],
                   "bound": ctx["bound"]}
            af.write(json.dumps(rec) + "\n"); af.flush()
            print("WHOLE " + json.dumps(rec), flush=True)
            return
        t_end = time.time() + budget
        ran_any = False
        for i0 in range(NP - 83 + 1):
            if i0 in done: continue
            if ran_any and time.time() > t_end:
                print(f"TIMEBUDGET reached; done={len(done)} remaining={NP-83+1-len(done)}", flush=True)
                break
            t0 = time.time()
            en, cl, cy = enum_subcase(83, ctx["req"], ctx["assigns"], start=i0)
            rec = {"k": k, "label": label, "i0": i0, "enumerated": en,
                   "closed": cl, "cyclic": len(cy),
                   "n_assigns": ctx["n_assigns"], "extra_lo": ctx["extra_lo"],
                   "bound": ctx["bound"]}
            af.write(json.dumps(rec) + "\n"); af.flush()
            print("CHUNK " + json.dumps(rec), flush=True)
            ran_any = True; done.add(i0)
        else:
            print(f"SUBCASE {k}:{label} COMPLETE ({len(done)} chunks)", flush=True)

def aggregate_main(argv):
    """--aggregate [--append FILE] [--out FILE]
    Verifies chunk coverage for every one of the 22 subcases, sums the
    counts, asserts cyclic == 0 everywhere, runs CONSTS/DECOMPOSE/CONTROLS,
    and writes the final log.json."""
    opts = _parse(argv)
    appendf = opts.get("append", "output/results.jsonl")
    outf = opts.get("out", "output/log.json")
    recs = []
    with open(appendf) as f:
        for line in f:
            recs.append(json.loads(line))
    per = {}
    for r in recs:
        per.setdefault((r["k"], r["label"]), []).append(r)
    agg = {}
    coverage_ok = True
    for k in (2, 3, 4):
        for label in sorted(subcase_context(k)):
            rs = per.get((k, label), [])
            wholes = [r for r in rs if r.get("i0") is None]
            chunks = {r["i0"]: r for r in rs if r.get("i0") is not None}
            if wholes:
                en, cl, cy = wholes[-1]["enumerated"], wholes[-1]["closed"], wholes[-1]["cyclic"]
                mode = "whole"
            else:
                missing = [i for i in range(NP-83+1) if i not in chunks]
                if missing:
                    coverage_ok = False
                    print(f"COVERAGE FAIL k={k} {label}: missing chunks {missing[:5]}...", flush=True)
                    continue
                en = sum(r["enumerated"] for r in chunks.values())
                cl = sum(r["closed"] for r in chunks.values())
                cy = sum(r["cyclic"] for r in chunks.values())
                mode = f"chunks:{len(chunks)}"
            agg[f"k{k}|{label}"] = {"enumerated": en, "closed": cl, "cyclic": cy, "mode": mode}
    check("N69-CONSTS", chk_consts)
    check("N69-DECOMPOSE", chk_decompose)
    check("N69-CONTROLS", chk_controls)
    global BAD
    if not coverage_ok:
        BAD += 1
    cyclic_ok = all(v["cyclic"] == 0 for v in agg.values()) and len(agg) == 22
    if not cyclic_ok:
        BAD += 1
    CHECKS.append({"name": "N69-CLOSURE-AGG", "pass": coverage_ok and cyclic_ok and len(agg) == 22,
                   "data": {"subcases": len(agg), "cyclic_total": sum(v["cyclic"] for v in agg.values())}})
    print((" PASS" if CHECKS[-1]["pass"] else " FAIL") + " N69-CLOSURE-AGG", flush=True)
    allpass = BAD == 0
    log = {"meta": {"kit": "circle-69-direction-window-closure-1955z-20261216",
                    "generated": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat(),
                    "allPass": allpass, "checks": len(CHECKS),
                    "mode": "aggregate", "append": appendf},
           "allPass": allpass,
           "conclusion": "maxCircle(69) < 69" if allpass else "INCONCLUSIVE",
           "subcases": agg,
           "checks": CHECKS}
    with open(outf, "w") as f:
        json.dump(log, f, indent=1); f.write("\n")
    print(f"allPass={allpass} checks={len(CHECKS)}", flush=True)
    print("CONCLUSION: " + ("maxCircle(69) < 69" if allpass else "INCONCLUSIVE"), flush=True)
    sys.exit(0 if allpass else 1)

if __name__ == "__main__":
    main()
