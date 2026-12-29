#!/usr/bin/env python3
"""law_row4.py - Row_4 master classification law (CONJECTURE, k=1..4 complete
+ k>=5 AS regions), derived from the s<=20 full census and stress-tested.

P(tau,sig): tau<0 -> const sig; tau>=0 -> (1-sig) for y<tau, 2 at y=tau,
sig for y>tau.  AS = all-sig.

k=1  X=(n):  n>=5 -> AS
     (1,) -> [1,1,1,0,2,1,1,...]   (2,) -> [0,0,0,2,0,0,...]
     (3,) -> [1,0,2,0,2,1,1,...]   (4,) -> [0,2,0,2,0,0,...]
k=2  X=(a,b), a>=b, t=a-b-1:
     t>=4 -> AS
     t==3 -> [2,0,2,0,0,...]        t==2 -> [0,2,0,2,1,1,...]
     t==1 -> P(4)   t==0 -> P(5) except (2,1)->[0,2,0,2,1,1,...]
     t==-1: (1,1)->[0,0,2,0,0,...]  (2,2)->P(4)  (a,a),a>=3 -> P(6)
k=3  X=(n,a,b) sorted desc, t=2n-(s+2):
     t>=1 -> AS
     t==0: (n,n-3,1),n>=4 -> [0,2,0,0,...]; else AS
     t==-1: (n,n-2,1),n>=3 -> [2,0,2,1,1,...]; else AS
     t==-2: (n,n-1,1),n>=3 -> P(3); else (incl (2,1,1)) -> [0,2,0,0,...]
     t==-3: (1,1,1) -> AS; (n,n,1),n>=3 -> P(4); else (incl (2,2,1)) ->
            [2,0,2,1,1,...]
     t==-4: (2,2,2) -> [0,2,0,0,...]; else P(3)
     t<=-5: P(tau2)   [tau2 = s-3-2n+4 = -1-t]
k=4  t>=0 -> AS
     all parts in {1,2} -> P(#2s - 2)
     X=(b,c,1,1) [exactly two 1s OR (b,1,1,1); c>=1], b>=4, d=b-c<=4
       -> P(4-d)
     t<=-3 otherwise -> P(tau2)   [tau2 = s-4-2n+4 = -3-t]
     t in {-2,-1} otherwise -> AS
k>=5 C-class (t<0, tau2<0) -> AS      [the K3767 upgrade]
k>=5 t>=0 -> AS
(other k>=5 regions: P-band, NOT classified by this law -> returns None)
"""
def B(X): return sum(X) + len(X) - 1

def _P(tau, sig, n):
    if tau < 0: return [sig] * n
    return [(1 - sig) if y < tau else (2 if y == tau else sig) for y in range(n)]

def _pad(prefix, sig, n):
    return (list(prefix) + [sig] * n)[:n]

def law_row4(X, ymax):
    """Return the conjectured window, or None if outside the law's scope."""
    s = sum(X); sig = s % 2; k = len(X); n = max(X)
    t = 2 * n - B(X); tau2 = s - k - 2 * n + 4
    N = ymax + 1
    if k == 1:
        if n >= 5: return [sig] * N
        if n == 1: return _pad([1, 1, 1, 0, 2], 1, N)
        if n == 2: return _pad([0, 0, 0, 2], 0, N)
        if n == 3: return _pad([1, 0, 2, 0, 2], 1, N)
        return _pad([0, 2, 0, 2], 0, N)
    if k == 2:
        a, b = X
        tt = a - b - 1
        if tt >= 4: return [sig] * N
        if tt == 3: return _pad([2, 0, 2, 0], 0, N)
        if tt == 2: return _pad([0, 2, 0, 2], 1, N)
        if tt == 1: return _P(4, sig, N)
        if tt == 0:
            if X == (2, 1): return _pad([0, 2, 0, 2], 1, N)
            return _P(5, sig, N)
        # tt == -1  (a == b)
        if X == (1, 1): return _pad([0, 0, 2, 0], 0, N)
        if X == (2, 2): return _P(4, sig, N)
        return _P(6, sig, N)
    if k == 3:
        a, b = X[1], X[2]
        if t >= 1: return [sig] * N
        if t == 0:
            if b == 1 and a == n - 3 and n >= 4: return _pad([0, 2, 0, 0], 0, N)
            return [sig] * N
        if t == -1:
            if b == 1 and a == n - 2 and n >= 3: return _pad([2, 0, 2], 1, N)
            return [sig] * N
        if t == -2:
            if b == 1 and n >= 3: return _P(3, sig, N)
            return _pad([0, 2, 0, 0], 0, N)
        if t == -3:
            if X == (1, 1, 1): return [sig] * N
            if b == 1 and n >= 3: return _P(4, sig, N)
            return _pad([2, 0, 2], 1, N)
        if t == -4:
            if X == (2, 2, 2): return _pad([0, 2, 0, 0], 0, N)
            return _P(3, sig, N)
        return _P(tau2, sig, N)
    if k == 4:
        if t >= 0: return [sig] * N
        if all(x in (1, 2) for x in X):
            return _P(X.count(2) - 2, sig, N)
        # family (b, c, 1, 1) with c possibly 1 (three 1s)
        if X[2] == 1 and X[3] == 1:
            b, c = X[0], X[1]
            d = b - c
            if b >= 4 and 0 <= d <= 4:
                return _P(4 - d, sig, N)
        if t <= -3: return _P(tau2, sig, N)
        return [sig] * N
    # k >= 5
    if t >= 0: return [sig] * N
    if tau2 < 0: return [sig] * N   # C-class
    return None
