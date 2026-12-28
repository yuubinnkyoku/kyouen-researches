#!/usr/bin/env python3
"""verify_j7stab.py - fail-closed verifier for K3670 (J=7 slice stock stability + all-AB-2
stable-regime classification).

Checks (all recomputed from engine.py, no cached tables):
  V1  stability: every core C (parts>=2, s(C)<=20, 626 cores): the J=7 lines of (C,1^13)
      and (C,1^14) (z<=30) have identical 2-locus, which is a singleton {z*(C)} or empty
      (sterile), and both full lines match the 3-zone / sterile form with sigma=(s+k)%2.
  V2  fixed-point calculus: for each core, the predicted line P(C,p,sigma) built from the
      children's stable forms (B-child spike = candidate p) has the stable form with spike
      p (or is sterile for p=None) for BOTH parities exactly for the consistent-candidate
      set; the engine z*(C) is always consistent; consistent set is a subset of
      {None, cmin-1, cmin+1} (cmin = min z* over non-sterile A-child cores).
  V3  sterile criterion, both directions: C sterile <=> every A-child core is sterile or
      has z* = 0.
  V4  classification <=> census: family cores (all A-child z* equal c, no sterile child,
      z*(C)=c+1) at z=c are EXACTLY the direct all-AB-2 hits (k=13 AND k=14, z<=8).
  V5  bootstrap: for s(C)<=16, k0(C) exists and k0(C)<=5 (form holds for all k in [k0,14]).
  V6  base: pure stock (1^13),(1^14) lines have 2-locus {4}.
  TAMPER T1..T8: each mutation must be DETECTED (bad>0).

Exit 0 only if all checks pass and all tampers detected.
"""
import sys
import engine
from engine import H

def base(X): return sum(x + 1 for x in X)
ZV = 30

def line_of(C, k, Z=ZV):
    X = tuple(sorted(C + (1,)*k, reverse=True))
    b = base(X)
    return [engine.H(b + z - 7, X, z) if b + z - 7 >= 0 else None for z in range(0, Z + 1)]

def locus(vals):
    return [z for z, v in enumerate(vals) if v == 2]

def form_ok(vals, p, sigma):
    for z, v in enumerate(vals):
        if v is None: continue
        if p is None:
            if v != sigma: return False
        else:
            if z < p and v != (1 ^ sigma): return False
            if z == p and v != 2: return False
            if z > p and v != sigma: return False
    return True

def cores(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            out.append(tuple(cur)); return
        for x in range(min(mx, rem), 1, -1):
            cur.append(x); rec(rem - x, x, cur); cur.pop()
    rec(s, s, [])
    return out

def a_children(C):
    out = []
    for t in sorted(set(C)):
        if t >= 3:
            L = list(C); L.remove(t); L.append(t - 1)
            out.append(tuple(sorted(L, reverse=True)))
        else:
            L = list(C); L.remove(2)
            out.append(tuple(sorted(L, reverse=True)))
    return out

def predict_line(C, p, sigma, zt, Z=ZV):
    ch = a_children(C)
    line = []
    for z in range(0, Z + 1):
        S = set()
        for D in ch:
            d = zt[D]
            if d is None: S.add(1 ^ sigma)
            elif z < d: S.add(sigma)
            elif z == d: S.add(2)
            else: S.add(1 ^ sigma)
        if p is None: S.add(1 ^ sigma)
        else:
            if z + 1 < p: S.add(sigma)
            elif z + 1 == p: S.add(2)
            else: S.add(1 ^ sigma)
        opts = set(S)
        if z >= 1: opts.add(1 ^ line[z - 1])
        g = 0
        while g in opts: g += 1
        line.append(g)
    return line

def check_form(line, p, sigma, Z=ZV):
    if p is None:
        return all(line[z] == sigma for z in range(0, Z + 1))
    if len(line) <= p: return False
    for z in range(0, Z + 1):
        if z < p and line[z] != (1 ^ sigma): return False
        if z == p and line[z] != 2: return False
        if z > p and line[z] != sigma: return False
    return True

def allab2(C, k, z, useB=True):
    """all A-options (tokens >= 2, child at z) and, if useB, the B-option (remove a 1,
    child at z+1) all have Grundy value exactly 2."""
    X = tuple(sorted(C + (1,)*k, reverse=True))
    R = base(X) + z - 7
    if R < 1: return False
    seen = set()
    for i, x in enumerate(X):
        if x < 2 or x in seen: continue
        seen.add(x)
        Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
        if engine.H(R - 1, Y, z) != 2: return False
    if useB:
        if k < 1: return False
        Y = tuple(sorted(C + (1,)*(k-1), reverse=True))
        if engine.H(R - 1, Y, z + 1) != 2: return False
    return True

def main():
    ALL = []
    for s in range(2, 21):
        ALL += cores(s)
    bad = 0
    rep = []

    # ---------- V1 stability + z* table
    zt = {(): 4}
    v1bad = 0
    for C in ALL:
        l13 = locus(line_of(C, 13)); l14 = locus(line_of(C, 14))
        if l13 != l14 or len(l13) > 1:
            v1bad += 1; continue
        z = l13[0] if l13 else None
        zt[C] = z
        for k in (13, 14):
            if not form_ok(line_of(C, k), z, (sum(C) + k) % 2):
                v1bad += 1
    rep.append(f"V1 stability (626 cores, k=13,14, z<=30): bad={v1bad}")
    bad += v1bad

    # ---------- V2 fixed-point calculus
    v2bad = 0; nuniq = 0; ntwo = 0; twofold = []
    for C in ALL:
        ez = zt[C]
        cons = []
        for p in [None] + list(range(0, 12)):
            if all(check_form(predict_line(C, p, sg, zt), p, sg) for sg in (0, 1)):
                cons.append(p)
        if ez not in cons: v2bad += 1
        cs = [zt[D] for D in a_children(C)]
        cns = [c for c in cs if c is not None]
        allowed = {None}
        if cns: allowed |= {min(cns) - 1, min(cns) + 1}
        if not set(cons) <= allowed: v2bad += 1
        if len(cons) == 1: nuniq += 1
        elif len(cons) == 2: ntwo += 1; twofold.append((C, ez, cons))
        else: v2bad += 1
    rep.append(f"V2 fixed point: bad={v2bad}, unique={nuniq}, twofold={ntwo} (candidates subset of {{None,cmin-1,cmin+1}})")
    bad += v2bad

    # ---------- V3 sterile criterion (both directions)
    v3a = v3b = 0
    for C in ALL:
        cs = [zt[D] for D in a_children(C)]
        all_s0 = all((c is None) or (c == 0) for c in cs)
        if all_s0 and zt[C] is not None: v3a += 1
        if (not all_s0) and zt[C] is None: v3b += 1
    rep.append(f"V3 sterile criterion: dirA_bad={v3a}, dirB_bad={v3b}")
    bad += v3a + v3b

    # ---------- V4 classification <=> census
    fams = set()
    for C in ALL:
        ez = zt[C]
        if ez is None: continue
        cs = [zt[D] for D in a_children(C)]
        if any(c is None for c in cs): continue
        if len(set(cs)) == 1 and ez == cs[0] + 1:
            fams.add((C, cs[0]))
    census = set()
    for C in ALL:
        for z in range(0, 9):
            if allab2(C, 13, z) and allab2(C, 14, z):
                census.add((C, z))
    v4bad = len(fams ^ census)
    rep.append(f"V4 classification<=>census: families={len(fams)}, census={len(census)}, symmetric-diff={v4bad}")
    bad += v4bad

    # ---------- V5 bootstrap k0 <= 5 (s<=16)
    v5bad = 0; k0max = -1
    for C in ALL:
        if sum(C) > 16: continue
        ez = zt[C]
        k0 = None
        for k in range(0, 15):
            if all(form_ok(line_of(C, kk), ez, (sum(C) + kk) % 2) for kk in range(k, 15)):
                k0 = k; break
        if k0 is None or k0 > 5: v5bad += 1
        else: k0max = max(k0max, k0)
    rep.append(f"V5 bootstrap s<=16: bad={v5bad}, max k0={k0max}")
    bad += v5bad

    # ---------- V6 pure stock base
    v6bad = 0
    for k in (13, 14):
        if locus(line_of((), k)) != [4]: v6bad += 1
    rep.append(f"V6 pure stock base z*=4: bad={v6bad}")
    bad += v6bad

    # ---------- TAMPER (each must be detected: bad>0)
    tampers = []

    # T1: engine value flip at one cell ((5,1^13)@z=1, the spike of core (5,))
    orig_H = engine.H
    def flip(R, X, z):
        v = orig_H(R, X, z)
        if R == 27 and X == (5,) + (1,)*13 and z == 2: return 3 if v != 3 else 1
        return v
    engine.H = flip
    t = (locus(line_of((5,), 13)) != [2])
    engine.H = orig_H
    tampers.append(("T1 engine cell flip -> V1", t))

    # T2: z* shifted by +1 in form check
    t = not all(form_ok(line_of(C, 13), (zt[C] + 1) if zt[C] is not None else 0, (sum(C) + 13) % 2)
                for C in ALL if zt[C] is not None)
    tampers.append(("T2 z*+1 -> V1 form", t))

    # T3: candidate law mutated to {cmin, cmin+1}
    t3 = 0
    for C in ALL:
        if zt[C] is None: continue
        cs = [zt[D] for D in a_children(C)]
        cns = [c for c in cs if c is not None]
        if cns and zt[C] not in (min(cns), min(cns) + 1): t3 += 1
    tampers.append(("T3 candidate law {cmin,cmin+1}", t3 > 0))

    # T4: sterile criterion widened (children sterile-or-{0,1})
    t4 = 0
    for C in ALL:
        cs = [zt[D] for D in a_children(C)]
        if all((c is None) or (c in (0, 1)) for c in cs) and zt[C] is not None: t4 += 1
    tampers.append(("T4 sterile-or-{0,1} criterion", t4 > 0))

    # T5: family condition z*(C)=c+2
    f5 = set()
    for C in ALL:
        ez = zt[C]
        if ez is None: continue
        cs = [zt[D] for D in a_children(C)]
        if any(c is None for c in cs): continue
        if len(set(cs)) == 1 and ez == cs[0] + 2:
            f5.add((C, cs[0]))
    tampers.append(("T5 family z*=c+2 -> V4 diff", len(f5 ^ census) > 0))

    # T6: family condition without "all children equal"
    f6 = set()
    for C in ALL:
        ez = zt[C]
        if ez is None: continue
        cs = [zt[D] for D in a_children(C)]
        if any(c is None for c in cs): continue
        if min(cs) + 1 == ez:
            f6.add((C, min(cs)))
    tampers.append(("T6 family drops all-equal -> V4 diff", len(f6 ^ census) > 0))

    # T7: bootstrap bound 3
    t7 = 0
    for C in ALL:
        if sum(C) > 16: continue
        ez = zt[C]
        ok = all(form_ok(line_of(C, kk), ez, (sum(C) + kk) % 2) for kk in range(3, 15))
        if not ok: t7 += 1
    tampers.append(("T7 k0<=3 -> V5 violations", t7 > 0))

    # T8: census without B option
    c8 = set()
    for C in ALL:
        for z in range(0, 9):
            if allab2(C, 13, z, useB=False) and allab2(C, 14, z, useB=False):
                c8.add((C, z))
    tampers.append(("T8 census drops B -> V4 diff", len(fams ^ c8) > 0))

    tbad = 0
    for name, detected in tampers:
        rep.append(f"TAMPER {name}: {'DETECTED' if detected else 'NOT-DETECTED'}")
        if not detected: tbad += 1
    bad += tbad

    print("\n".join(rep))
    print(f"\ncores={len(ALL)} twofold-list-first12={twofold[:12]}")
    if bad == 0:
        print("\nALL CHECKS PASSED, TOTAL BAD = 0")
        return 0
    print(f"\nFAILED: TOTAL BAD = {bad}")
    return 1

if __name__ == "__main__":
    sys.exit(main())
