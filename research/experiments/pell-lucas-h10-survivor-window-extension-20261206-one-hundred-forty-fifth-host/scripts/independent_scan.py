#!/usr/bin/env python3
"""independent_scan.py — independent pure-Python re-implementation of the
windowed survivor-class scan for the {1,2,5} Pell crossing H=10 structure
(145th host). Written from the mathematical description only (periods of
x_n mod M and g_m mod M, membership filters, ancestor-descendant lifting
over the lcm class lattice, window cap), NOT from the JS code.

Usage: python3 independent_scan.py SIDE ORDER KMAX W OUTJSON
  SIDE  = n | m
  ORDER = natural | greedy
"""
import json
import sys
from math import gcd

def period(u0, u1, c, M):
    """period of the state (u_t, u_{t+1}) of u_{k+1} = c*u_k - u_{k-1} mod M"""
    p, q = u0 % M, u1 % M
    p0, q0 = p, q
    t = 0
    while True:
        r = (c * q - p) % M
        p, q = q, r
        t += 1
        if (p, q) == (p0, q0):
            return t

def residues(u0, u1, c, M, T):
    out = []
    p, q = u0 % M, u1 % M
    for _ in range(T):
        out.append(p)
        p, q = q, (c * q - p) % M
    return out

def precompute(K):
    mods = []
    for M in range(2, K + 1):
        A = period(1, 3, 6, M)   # x_n mod M
        B = period(2, 3, 3, M)   # g_m mod M
        X = residues(1, 3, 6, M, A)
        G = residues(2, 3, 3, M, B)
        imG = set(G)
        imX = set(X)
        okX = [1 if X[a] in imG else 0 for a in range(A)]
        okG = [1 if G[b] in imX else 0 for b in range(B)]
        mods.append({'M': M, 'A': A, 'B': B, 'okX': okX, 'okG': okG,
                     'dX': sum(okX) / A, 'dG': sum(okG) / B})
    return mods

def scan(side, order_name, mods, W):
    is_n = side == 'n'
    order = list(mods)
    if order_name == 'greedy':
        remaining = list(mods)
        order = []
        Lam = 1
        while remaining:
            best, best_mult = None, None
            for m in remaining:
                per = m['A'] if is_n else m['B']
                d = m['dX'] if is_n else m['dG']
                f = per // gcd(per, Lam)
                mult = f * d
                if best_mult is None or mult < best_mult:
                    best, best_mult = m, mult
            remaining.remove(best)
            order.append(best)
            per = best['A'] if is_n else best['B']
            Lam = Lam * per // gcd(Lam, per)
    Lam = 1
    cur = [0]
    stage_info = []
    peak = 1
    for m in order:
        per = m['A'] if is_n else m['B']
        ok = m['okX'] if is_n else m['okG']
        new_Lam = Lam * per // gcd(Lam, per)
        if new_Lam == Lam or Lam > W:
            cur = [s for s in cur if ok[s % per]]
        else:
            cap = new_Lam if new_Lam <= W else W + 1
            out = []
            append = out.append
            for s in cur:
                c = s
                while c < cap:
                    if ok[c % per]:
                        append(c)
                    c += Lam
            cur = out
        Lam = new_Lam
        peak = max(peak, len(cur))
        stage_info.append({'M': m['M'], 'Lam': str(Lam), 'count': len(cur)})
    cur.sort()
    min_ge2 = next((c for c in cur if c >= 2), None)
    return {
        'side': side, 'order': order_name, 'kmax': mods[-1]['M'], 'W': str(W),
        'Lam': str(Lam),
        'survivor_count': len(cur),
        'survivors': [str(c) for c in cur],
        'min_surviving_ge2': None if min_ge2 is None else str(min_ge2),
        'poisoned_class_present': '1' in [str(c) for c in cur],
        'peak_class_count': peak,
        'stage_count': len(stage_info),
        'greedy_order': [m['M'] for m in order] if order_name == 'greedy' else None,
        'stage_info': stage_info,
        'generated_by': 'independent_scan.py',
    }

def main():
    side, order_name, kmax, w, outpath = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    mods = precompute(kmax)
    res = scan(side, order_name, mods, w)
    with open(outpath, 'w') as f:
        json.dump(res, f, indent=1)
    print(f"py scan: side={side} order={order_name} K={kmax} W={w} survivors={res['survivor_count']} peak={res['peak_class_count']}", file=sys.stderr)

if __name__ == '__main__':
    main()
