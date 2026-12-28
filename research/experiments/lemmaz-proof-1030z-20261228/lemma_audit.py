#!/usr/bin/env python3
"""lemma_audit.py — machine audit of every step in the Lemma Z / TSI proof.
All checks are run against the raw engine (independent of the proof)."""
import sys
from functools import lru_cache
sys.setrecursionlimit(1000000)

@lru_cache(maxsize=None)
def H(R, X, z):
    if R == 0:
        return 0
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen: continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
            opts.add(H(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(H(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ H(R - 1, X, z - 1))
    g = 0
    while g in opts: g += 1
    return g

def f(t, X): return H(t, X, 0)
def hh(t, X): return H(t + 1, X, 1)   # h_t

def children(X):
    """yield (kind, Y) unique children"""
    seen = set(); out = []
    for i, x in enumerate(X):
        if x in seen: continue
        seen.add(x)
        if x >= 2:
            out.append(('A', tuple(sorted(X[:i] + (x-1,) + X[i+1:], reverse=True))))
        else:
            out.append(('B', tuple(sorted(X[:i] + X[i+1:], reverse=True))))
    return out

def Sf(t, X):
    """option multiset of f_t^X: A->f_{t-1}^Y, B->h_{t-2}^Y (t>=1; B-entry needs t>=2)"""
    vals = []
    for k, Y in children(X):
        if k == 'A': vals.append(f(t-1, Y))
        else: vals.append(hh(t-2, Y) if t >= 2 else 0)  # h_{-1}^Y = H(0,Y,1) = 0
    return vals

def Sh(t, X):
    """option multiset of h_t^X (without C): A->h_{t-1}^Y, B->f_{t-2}^Y"""
    vals = []
    for k, Y in children(X):
        if k == 'A': vals.append(hh(t-1, Y))
        else: vals.append(f(t-2, Y) if t >= 2 else (2 if t == 1 else 0))  # f_{-1}^Y:=H(1,Y,2)=2, f_{-2}^Y:=H(0,Y,2)=0
    return vals

def mex(S):
    g = 0
    while g in S: g += 1
    return g

def partitions(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0: out.append(tuple(cur)); return
        for x in range(min(mx, rem), 0, -1):
            cur.append(x); rec(rem - x, x, cur); cur.pop()
    rec(s, s, []); return out

def incr(X, i): return tuple(sorted(X[:i] + (X[i]+1,) + X[i+1:], reverse=True))

def main():
    smax = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    R = {'L1':0,'L1b':0,'L2':0,'L3':0,'L4a':0,'L4b':0,'L5':0,'L6':0,'L7':0,'L8':0,'L9':0,'L10':0,'OMG':0,'L11':0,'L12':0}
    B = {k:0 for k in R}
    B['L1x']=0; B['L1y']=0
    for s in range(1, smax+1):
        for X in partitions(s):
            # L1: recursions hold (t>=1 for f; t>=0 for h with conventions)
            for t in range(1, s+1):
                if mex(Sf(t, X)) != f(t, X): B['L1'] += 1
                R['L1'] += 1
            for t in range(0, s):
                if mex(Sh(t, X) + [1 ^ f(t, X)]) != hh(t, X): B['L1b'] += 1
                R['L1b'] += 1
            # L2: per-child map a->b: 0->{0,2}, 1->1, 2->0, for Z-pairs at line t (t<=s-1)
            for t in range(2, s):
                for k, Y in children(X):
                    if k == 'A': a, b = f(t-1, Y), hh(t-1, Y)
                    else: a, b = hh(t-2, Y), f(t-2, Y)
                    R['L2'] += 1
                    ok = (a==1 and b==1) or (a==2 and b==0) or (a==0 and b in (0,2))
                    if not ok: B['L2'] += 1
            # L3: noflip-0 <=> Sf={1}: (h_t,f_t)=(0,0), t in [2, s-1]
            for t in range(2, s):
                noflip = (hh(t,X)==0 and f(t,X)==0)
                sf1 = (set(Sf(t,X)) == {1})
                R['L3'] += 1
                if noflip != sf1: B['L3'] += 1
            # L4a: NOFLIP-FORCES-1 A-version
            for tl in range(2, s):     # Y noflip-0 at line tl (in-domain tl<=s-1)
                Y = X
                if hh(tl, Y) == 0 and f(tl, Y) == 0:
                    for i in range(len(Y)):
                        Xp = incr(Y, i)
                        R['L4a'] += 1
                        if f(tl+1, Xp) != 1: B['L4a'] += 1
            # L4b: B-version
            for tl in range(2, s):
                if hh(tl, X) == 0 and f(tl, X) == 0:
                    Xp = tuple(sorted(X + (1,), reverse=True))
                    R['L4b'] += 1
                    if f(tl+2, Xp) != 1: B['L4b'] += 1
            # L5: increment lemma f and h versions
            for t in range(0, s+1):
                for i in range(len(X)):
                    Xp = incr(X, i)
                    R['L5'] += 1
                    if f(t+1, Xp) == f(t, X): B['L5'] += 1
            for t in range(0, s):
                for i in range(len(X)):
                    Xp = incr(X, i)
                    if hh(t+1, Xp) == hh(t, X): B['L5'] += 1
            # L6: E0/E1
            for t in range(0, s+1):
                if f(t,X)==2 and t%2==0: B['L6'] += 1
                if t < s and hh(t,X)==2 and t%2==1: B['L6'] += 1
                R['L6'] += 1
            # L7: JD 4 pairs (Lemma Z full), t in [0, s-1]
            for t in range(0, s):
                R['L7'] += 1
                if (hh(t,X), f(t,X)) not in [(0,0),(1,1),(2,0),(0,2)]: B['L7'] += 1
            # L8: TSI + C-parity + boundedness on this X
            for t in range(0, s+1):
                for z in range(0, 2*s + 4):
                    if t <= s and H(t, X, z) > 2: B['L8'] += 1
                    if t >= 2 and t <= s and z >= 2:
                        if H(t, X, z) != H(t-2, X, z-2): B['L8'] += 1
                    if t >= 1 and t <= s and z >= 1:
                        if H(t,X,z) % 2 != H(t-1,X,z-1) % 2: B['L8'] += 1
                    R['L8'] += 1
            # OMG: at g=2 parents, all a=0 children flip (b=2)
            for t in range(2, s):
                if f(t, X) == 2:
                    for k, Y in children(X):
                        if k == 'A': a, b = f(t-1, Y), hh(t-1, Y)
                        else: a, b = hh(t-2, Y), f(t-2, Y)
                        if a == 0:
                            R['OMG'] += 1
                            if b != 2: B['OMG'] += 1
            # L11 (F1 flip rule): at g=0 parents, h=2 iff 2 in Sf
            for t in range(2, s):
                if f(t, X) == 0:
                    if (hh(t, X) == 2) != (2 in Sf(t, X)): B['L11'] += 1
                    R['L11'] += 1
            # L12 (even-t binary f): t even => f in {0,1}, and f=1 iff 0 in Sf
            for t in range(2, s+1):
                if t % 2 == 0:
                    R['L12'] += 1
                    if f(t, X) == 2: B['L12'] += 1
                    if (f(t, X) == 1) != (0 in Sf(t, X)): B['L12'] += 1
    print('audit envelope: s <= %d' % smax)
    for k in ['L1','L1b','L2','L3','L4a','L4b','L5','L6','L7','L8','OMG','L11','L12']:
        print('%-5s checks=%-8d bad=%d' % (k, R[k], B[k]))
    tot_bad = sum(B.values())
    print('TOTAL BAD:', tot_bad)
    return tot_bad

if __name__ == '__main__':
    sys.exit(0 if main() == 0 else 1)
