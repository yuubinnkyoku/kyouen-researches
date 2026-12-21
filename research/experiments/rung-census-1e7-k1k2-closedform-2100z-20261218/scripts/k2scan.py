#!/usr/bin/env python3
"""k=2 (|B|=10, m=p^2*u) family scan over (A,B) with p=A^2+B^2 prime.
Uses the PROVED W formula (S10b: min of 8 candidates) and the D upper bounds
delta1, delta2 (witness configs; D <= min(delta1,delta2) always).
u-independence: W,D,heights all scale by u; w2 <=> W1 = 2 mod 4 (u odd);
star violation (W/2 in rung heights) is u-independent.
Outputs: star violations (rigorous), gap<=2 threats (rigorous if hit),
failure families (gap1==0), stats."""
import sys
from math import gcd, isqrt

def is_prime(n):
    if n < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % p == 0: return n == p
    d = n - 1; r = 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(r-1):
            x = x*x % n
            if x == n-1: break
        else:
            return False
    return True

Pmax = int(sys.argv[1]) if len(sys.argv) > 1 else 10**7
stats = {'pairs':0,'primes':0,'w2':0,'starV':[],'threat':[],'fail':[],
         'winner':{}, 'minGapW2':None, 'minGap1':None}
A = 1
while 2*A*A - 1 < Pmax + 2*A:  # rough bound; B<A so p<2A^2
    if A*A + 1 > 2*Pmax: break
    for B in range(1 + (A % 2 == 1), A, 2):  # opposite parity
        if A*A + B*B > Pmax: break
        if gcd(A, B) != 1: continue
        stats['pairs'] += 1
        p = A*A + B*B
        if not is_prime(p): continue
        stats['primes'] += 1
        M = p*p
        x1 = 2*A*B*p; h1 = (A*A-B*B)*p
        x2 = 4*A*B*(A*A-B*B); h2 = abs(A**4-6*A*A*B*B+B**4)
        mx = max(x1,x2); mh = max(h1,h2); nh = min(h1,h2)
        C1 = max(mx, M+mh); C2 = max(mx+x2, M+h1); C3 = max(x1+mx, M+h2)
        C4 = max(2*mx, M-nh); C5a = max(x1+mx, h1+mh); C5c = max(x2+mx, h2+mh)
        C8 = max(2*x1, M+h1); C9 = max(2*x2, M+h2)
        cands = [('C1',C1),('C2',C2),('C3',C3),('C4',C4),('C5a',C5a),('C5c',C5c),('C8',C8),('C9',C9)]
        W1 = min(c for _,c in cands)
        win = '+'.join(n for n,c in cands if c == W1)
        stats['winner'][win] = stats['winner'].get(win,0)+1
        d1 = max(x1-h1, x2-h2) + max(M, x1+h1, x2+h2)
        d2 = 2*max(M, x2+h2)
        D1 = min(d1, d2)
        gap1 = D1 - W1
        if stats['minGap1'] is None or gap1 < stats['minGap1']: stats['minGap1'] = gap1
        w2 = (W1 % 4 == 2)
        if w2:
            stats['w2'] += 1
            if stats['minGapW2'] is None or gap1 < stats['minGapW2']: stats['minGapW2'] = gap1
            half = W1 // 2
            if half in (M, h1, h2):
                stats['starV'].append((A,B,p,W1,half))
            if gap1 <= 2:
                stats['threat'].append((A,B,p,W1,D1,gap1))
        if gap1 == 0:
            stats['fail'].append((A,B,p,W1))
    A += 1
print('pairs tested:', stats['pairs'], 'primes:', stats['primes'])
print('w2 (u=1 units):', stats['w2'])
print('star violations:', stats['starV'])
print('gap<=2 threats:', stats['threat'])
print('failure (gap1==0) families:', stats['fail'][:20], '... total', len(stats['fail']))
print('min gap1 (all):', stats['minGap1'], ' min gap1 (w2):', stats['minGapW2'])
top = sorted(stats['winner'].items(), key=lambda kv: -kv[1])[:12]
print('winner types:', top)
