#!/usr/bin/env python3
r"""audit1.py - structural claims around BE3:
 T-REC: L_P = 1 + min eff over children (proven; sanity)
 T-BE3: no child with eff == ell_P (>=1)  [expect 0]
 T-ANCH: for anchor-u P with ell>=2: every child anchor (on its slot diagonal) is u(child)=p(P);
         for ell==1: children anchors in {p(P),2}; never p(child)=u(P) (no child-S at anchor)
 T-IDOM: type D delta<=-1 anchor-u: values at heights h in [delta..L-1] all == u(X) (in-domain u-run)
 T-D2A: double-decrement: ell_{X[x->x-2]}(delta) - ell_X(delta) is EVEN (when both defined, anchor-u)
 T-D2T: twin: X has token x twice: ell_{X[x-1,x-1...]}(delta) - ell_X(delta) EVEN
 T-D2B: removal x=2,1 notin X: eff of Y=X[2->1]'s B-child (=X\{2}) on delta-1 vs ell_X(delta): EVEN offset?
"""
from engine import H, partitions
from ell import children, cell, anchor_val, ell, childS_at, dec

S_MAX = 9
DMAX = 5
bad = {k: 0 for k in ['REC','BE3','ANCH','IDOM','D2A','D2T','D2B']}
cnt = {k: 0 for k in ['REC','BE3','ANCH','IDOM','D2A','D2T','D2B']}
examples = {k: [] for k in bad}

def eff_of(P, delta, V, kind):
    if kind == 'A':
        e, k = ell(V, delta)
    else:
        e, k = ell(V, delta - 1)
        if delta >= 1: e -= 1
    return e

for s in range(1, S_MAX + 1):
    for X in partitions(s):
        p = s % 2; u = 1 - p
        for delta in range(-DMAX, DMAX + 1):
            L, kind = ell(X, delta)
            if kind != 'u' or L is None: continue
            ch = list(children(X))
            # T-REC + T-BE3
            effs = []
            for V, kd, tok in ch:
                sV = s - 1
                if sV == 0:
                    e = -1 if 0 != u else -1  # empty child: value 0; child-S iff 0==u(X)
                    # child value is H(...)=0; child-S iff 0 == u. eff: first h with 0==p(V)... p(empty)=0? define: value 0 stable? treat: child-S at all h iff u==0 -> eff=-1 else None(inf)
                    e = -1 if u == 0 else 10**9
                else:
                    e = eff_of(X, delta, V, kd)
                effs.append((V, kd, tok, e))
            if L is not None and L <= 30:
                mn = min(e for _,_,_,e in effs)
                if 1 + mn != L:
                    bad['REC'] += 1; examples['REC'].append((X, delta, L, mn))
                cnt['REC'] += 1
                for V, kd, tok, e in effs:
                    if e == L:
                        bad['BE3'] += 1; examples['BE3'].append((X, delta, L, V, kd))
                    cnt['BE3'] += 1
            # T-ANCH: children anchors on slot diagonals
            for V, kd, tok in ch:
                if s - 1 == 0: continue
                dV = delta if kd == 'A' else delta - 1
                aV = anchor_val(V, dV)
                uV = 1 - (s - 1) % 2  # u(child)
                if L >= 2 and aV != uV:
                    bad['ANCH'] += 1; examples['ANCH'].append((X, delta, L, V, kd, aV))
                if aV == (s-1)%2 and (s-1)%2 == u:
                    # child-S at anchor: aV == p(V) == u(X)
                    bad['ANCH'] += 1; examples['ANCH'].append((X, delta, L, V, kd, 'childS@anchor'))
                cnt['ANCH'] += 1
            # T-IDOM
            if delta <= -1:
                ok = True
                for h in range(delta, 0):
                    v = cell(X, delta, h)
                    if v != u: ok = False; break
                if not ok:
                    bad['IDOM'] += 1; examples['IDOM'].append((X, delta, L))
                cnt['IDOM'] += 1
            # T-D2A: double decrement
            for V, kd, tok in ch:
                if kd != 'A' or tok < 3: continue
                Z = tuple(sorted(V[:_] + (_ - 1,) + V[_+1:], reverse=True)) if False else None
            for x in set(X):
                if x < 3: continue
                Y = dec(X, x); Z = dec(Y, x - 1)
                LZ, kZ = ell(Z, delta)
                if kZ == 'u' and LZ is not None and LZ <= 30:
                    if (LZ - L) % 2 != 0:
                        bad['D2A'] += 1; examples['D2A'].append((X, delta, L, x, LZ))
                    cnt['D2A'] += 1
            # T-D2T: twin (x appears >= 2)
            from collections import Counter
            cX = Counter(X)
            for x, c in cX.items():
                if c < 2 or x < 2: continue
                Z = dec(dec(X, x), x)
                LZ, kZ = ell(Z, delta)
                if kZ == 'u' and LZ is not None and LZ <= 30:
                    if (LZ - L) % 2 != 0:
                        bad['D2T'] += 1; examples['D2T'].append((X, delta, L, x, LZ))
                    cnt['D2T'] += 1
            # T-D2B: x=2, 1 not in X: Z = X\{2} on diagonal delta-1 (Y=X[2->1] B-child)
            if 2 in cX and 1 not in cX:
                Z = tuple(t for t in X if t != 2)
                if sum(Z) > 0:
                    eZ, kZ = ell(Z, delta - 1)
                    if delta >= 1: eZ -= 1
                    if kZ == 'u' and eZ <= 30 and eZ >= -1:
                        if (eZ - L) % 2 != 0:
                            bad['D2B'] += 1; examples['D2B'].append((X, delta, L, eZ))
                        cnt['D2B'] += 1
print(f"audit1 S<={S_MAX} D in [-{DMAX},{DMAX}]")
for k in bad:
    print(f"  {k}: checked {cnt[k]}, BAD {bad[k]} {examples[k][:3]}")