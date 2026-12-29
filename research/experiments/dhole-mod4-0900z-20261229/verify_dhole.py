#!/usr/bin/env python3
"""verify_dhole.py - the d=3 hole / mod-4 structure verification kit.

Layers (run one per invocation; appends to output/verify_dhole.txt):
  X0   engine pin (sha256 of engine.py must equal the pinned value)
  X1   rowengine (c-invariant recursion) vs raw pinned engine, cells across c=1..6
  X2   rigorous d(X) census, all compositions 1<=s<=16:
       window y<=2s+1 (proved sufficient by K3759's bound Y<=2s+1),
       cmax=12 with a no-capping assertion; distribution + hole checks.
  X3   C-class laws s<=17 (C = {t<0 & tau2<0}, the proved d>=2 class):
       (a) Row_3 = P(t+2) if t in {-1,-2} else all-sigma (t<=-3);
       (b) HOLE: t<=-3 => Row_4 all-sigma;
       (c) r4 = P(tau2+2) occurs only at (t,tau2) in {(-2,-1),(-1,-2)}
           (k=4) and only when X has >=2 ones.
  X4   tower d-map: full grid n,j<=11 plus n=12,13 j=5..13;
       law d(n,j) = min(2*max(0,j-floor(n/2)), 4*floor(n/4)+1).
  X5   TAMPER: three corruptions must be detected.
"""
import sys, os, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rowengine import row
from engine import H, partitions

PIN = "952fcdae9f1969326d0be261e4ceb8dfef21f2ae578ef74257ab838dc89f8248"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "verify_dhole.txt")

def log(msg):
    with open(OUT, "a") as f:
        f.write(msg + "\n")
    print(msg, flush=True)

def B_of(X): return sum(X) + len(X) - 1

def allsig(c, X, ywin):
    sig = sum(X) & 1
    for y in range(ywin + 1):
        if row(c, X, y) != sig: return False
    return True

def classify(c, X, ywin):
    sig = sum(X) & 1
    vals = [row(c, X, y) for y in range(ywin + 1)]
    if all(v == sig for v in vals): return ("S", None)
    if vals.count(2) == 1:
        tau = vals.index(2)
        if all(v == 1-sig for v in vals[:tau]) and all(v == sig for v in vals[tau+1:]):
            return ("P", tau)
    return ("O", None)

def d_of(X, cmax=12):
    s = sum(X); ywin = 2*s + 1; d = 0
    for c in range(1, cmax+1):
        if allsig(c, X, ywin): d += 1
        else: return d, True
    return d, False  # False = capped (all cmax rows all-sigma)

def layer_x0():
    log("== X0: engine pin ==")
    h = hashlib.sha256(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "engine.py"), "rb").read()).hexdigest()
    ok = (h == PIN)
    log(f"engine.py sha256 = {h}")
    log(f"pin match: {'PASS' if ok else 'FAIL'}")
    return ok

def layer_x1():
    log("== X1: rowengine vs raw pinned engine (c=1..6, s<=10, y<=12) ==")
    bad = 0; n = 0
    for s in range(0, 11):
        for X in partitions(s):
            B = B_of(X)
            for c in range(1, 7):
                for y in range(0, 13):
                    n += 1
                    if row(c, X, y) != H(y + B - c, X, y):
                        bad += 1
                        if bad < 10: log(f"  MISMATCH X={X} c={c} y={y}: rowengine={row(c,X,y)} raw={H(y+B-c,X,y)}")
    log(f"cells={n} bad={bad} -> {'PASS' if bad==0 else 'FAIL'}")
    return bad == 0

def layer_x2():
    log("== X2: rigorous d census, all comps 1<=s<=16 (window y<=2s+1, cmax=12) ==")
    from collections import Counter
    dist = Counter(); wit = {}; capped = []
    for s in range(1, 17):
        for X in partitions(s):
            d, exact = d_of(X)
            if not exact: capped.append(X)
            dist[d] += 1
            if d >= 4: wit.setdefault(d, []).append(X)
    log("d distribution (s<=16): " + str(dict(sorted(dist.items()))))
    log("capped (true d>=12, excluded from claims): " + (str(capped) if capped else "none"))
    holes = [d for d in dist if d % 4 == 3]
    log(f"observed d values: {sorted(dist)}")
    log(f"d values with d≡3 (mod 4): {holes} -> {'PASS (none)' if not holes else 'FAIL'}")
    for d in sorted(wit):
        log(f"d={d}: {len(wit[d])} witnesses: {wit[d][:12]}{' ...' if len(wit[d])>12 else ''}")
    ok = (not holes) and (not capped)
    log(f"X2 result: {'PASS' if ok else 'FAIL'}")
    return ok

def layer_x3():
    log("== X3: C-class laws s<=17 (C = {t<0 & tau2<0}) ==")
    n = 0; bad3 = 0; badhole = 0; badr4 = 0
    r4p = []
    for s in range(1, 18):
        for X in partitions(s):
            if X == (): continue
            nn = X[0]; k = len(X)
            t = 2*nn - (s+k-1); tau2 = s - k - 2*nn + 4
            if not (t < 0 and tau2 < 0): continue
            n += 1
            ywin = 2*s + 1
            r3 = classify(3, X, ywin); r4 = classify(4, X, ywin)
            pred3 = ("P", t+2) if t >= -2 else ("S", None)
            if r3 != pred3:
                bad3 += 1
                if bad3 < 10: log(f"  BAD Row_3 law: X={X} t={t} tau2={tau2} r3={r3} pred={pred3}")
            if t <= -3:
                if r4[0] != "S":
                    badhole += 1
                    if badhole < 10: log(f"  BAD HOLE: X={X} t={t} tau2={tau2} r4={r4}")
            else:
                # t in {-1,-2}: r4 = P(tau2+2) iff tau2>=-2 and X has >=2 ones; else S
                exp = ("P", tau2+2) if (tau2 >= -2 and X.count(1) >= 2) else ("S", None)
                if r4 != exp:
                    badr4 += 1
                    if badr4 < 10: log(f"  BAD r4 law: X={X} t={t} tau2={tau2} r4={r4} exp={exp}")
                if r4[0] == "P": r4p.append((X, t, tau2, r4))
    log(f"C-class comps s<=17: {n}")
    log(f"Row_3 law violations: {bad3} -> {'PASS' if bad3==0 else 'FAIL'}")
    log(f"HOLE (t<=-3 => Row_4=S) violations: {badhole} -> {'PASS' if badhole==0 else 'FAIL'}")
    log(f"r4 P-law (t in {{-1,-2}}) violations: {badr4} -> {'PASS' if badr4==0 else 'FAIL'}")
    log(f"r4=P cases: {len(r4p)} (all at (t,tau2) in {{(-2,-1),(-1,-2)}}: {all((t,tau2) in ((-2,-1),(-1,-2)) for _,t,tau2,_ in r4p)})")
    ok = bad3 == 0 and badhole == 0 and badr4 == 0
    log(f"X3 result: {'PASS' if ok else 'FAIL'}")
    return ok

def layer_x4():
    log("== X4: tower d-map and closed-form law ==")
    bad = 0; n = 0
    rows = {}
    for nn in range(1, 14):
        line = f"n={nn:2d}: "
        for j in range(0, 14):
            if nn <= 11 or j >= 5:
                X = tuple(sorted([nn]+[1]*j, reverse=True))
                d, exact = d_of(X, cmax=16)
                if not exact: log(f"  CAPPED n={nn} j={j}"); bad += 1
                pred = min(2*max(0, j - nn//2), 4*(nn//4)+1)
                n += 1
                if d != pred:
                    bad += 1
                    if bad < 10: log(f"  BAD tower law: n={nn} j={j} d={d} pred={pred}")
                line += f"{d:3d}"
        rows[nn] = line
    for nn in sorted(rows): log(rows[nn])
    log(f"tower cells checked: {n}, law violations: {bad} -> {'PASS' if bad==0 else 'FAIL'}")
    return bad == 0

def layer_x5():
    log("== X5: TAMPER (3 corruptions, each must be DETECTED) ==")
    # T1: corrupt the RAW ENGINE (drop the toggle xor) -> the X1 cross-check must see disagreements
    def H_noxor(R, X, z):
        if R == 0: return 0
        opts = set(); seen = set()
        for i, x in enumerate(X):
            if x in seen: continue
            seen.add(x)
            if x >= 2:
                Y = tuple(sorted(X[:i] + (x-1,) + X[i+1:], reverse=True)); opts.add(H_noxor(R-1, Y, z))
            else:
                Y = tuple(sorted(X[:i] + X[i+1:], reverse=True)); opts.add(H_noxor(R-1, Y, z+1))
        if z >= 1:
            opts.add(H_noxor(R-1, X, z-1))  # tampered: toggle without 1^
        g = 0
        while g in opts: g += 1
        return g
    mism1 = 0
    for X in [(3,1,1),(4,1,1,1),(2,2,1)]:
        B = B_of(X)
        for c in (1,2,3):
            for y in range(0, 8):
                if H_noxor(y+B-c, X, y) != row(c, X, y): mism1 += 1
    log(f"T1 toggle-xor-removed engine disagrees with pinned semantics on {mism1} cells: {'DETECTED' if mism1>0 else 'NOT DETECTED'}")
    tampered = mism1 > 0
    # T2: corrupt rowengine toggle by monkeypatching a broken row -> must disagree with raw engine
    import rowengine
    orig = rowengine.row
    def broken(c, X, y):
        if y + B_of(X) - c == 0: return 0
        opts = set()
        seen = set()
        for i, x in enumerate(X):
            if x in seen: continue
            seen.add(x)
            if x >= 2:
                Y = tuple(sorted(X[:i] + (x-1,) + X[i+1:], reverse=True)); opts.add(broken(c, Y, y))
            else:
                Y = tuple(sorted(X[:i] + X[i+1:], reverse=True)); opts.add(broken(c, Y, y+1))
        if y >= 2:  # tampered: toggle from y>=2 instead of y>=1
            opts.add(1 ^ broken(c, X, y-1))
        g = 0
        while g in opts: g += 1
        return g
    rowengine.row = broken
    import importlib
    mism = 0
    for X in [(3,1,1),(4,1,1,1),(2,2,1)]:
        B = B_of(X)
        for c in (2,3):
            for y in range(0, 8):
                if broken(c, X, y) != H(y+B-c, X, y): mism += 1
    rowengine.row = orig
    log(f"T2 tampered toggle disagrees with raw engine on {mism} cells: {'DETECTED' if mism>0 else 'NOT DETECTED'}")
    # T3: corrupt the tower law at one cell -> fit must fail
    nn, j = 8, 8
    X = tuple(sorted([nn]+[1]*j, reverse=True))
    d, _ = d_of(X)
    wrong = min(2*max(0, j - nn//2) + 1, 4*(nn//4)+1)  # off-by-one corruption
    log(f"T3 off-by-one tower law at (n=8,j=8): d={d}, corrupted pred={wrong}: {'DETECTED' if d != wrong else 'NOT DETECTED'}")
    ok = tampered and mism > 0 and d != wrong
    log(f"X5 result: {'PASS' if ok else 'FAIL'}")
    return ok

if __name__ == "__main__":
    layer = sys.argv[1] if len(sys.argv) > 1 else "all"
    fns = {"X0": layer_x0, "X1": layer_x1, "X2": layer_x2, "X3": layer_x3, "X4": layer_x4, "X5": layer_x5}
    if layer == "all":
        results = {}
        for k in sorted(fns): results[k] = fns[k]()
        log("ALL LAYERS: " + ("ALL PASS" if all(results.values()) else "FAIL " + str({k:v for k,v in results.items() if not v})))
    else:
        fns[layer]()
