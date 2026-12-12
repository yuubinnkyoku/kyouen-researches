#!/usr/bin/env python3
# battery_indep.py — independent soundness battery for colprof5 (column-profile
# 2D capacity engine) ahead of the cap(7,12)/cap(7,13) gap-closure runs.
# Independent implementation: concyclicity via circumcenter Cramer (exact int),
# not the 4x4 determinant; DFS over points with quad-containment pruning,
# not column profiles. Verdict agreement (SAT/UNSAT) on boundary points of
# small boards is the check.
import subprocess, json, sys, time
from itertools import combinations

def concyclic4(a, b, c, d):
    ux, uy = b[0]-a[0], b[1]-a[1]
    vx, vy = c[0]-a[0], c[1]-a[1]
    det = ux*vy - uy*vx
    if det == 0:
        return (b[0]-a[0])*(d[1]-a[1]) == (b[1]-a[1])*(d[0]-a[0])
    r1 = (b[0]**2+b[1]**2) - (a[0]**2+a[1]**2)
    r2 = (c[0]**2+c[1]**2) - (a[0]**2+a[1]**2)
    P = r1*vy - uy*r2
    R = ux*r2 - r1*vx
    Q = 2*det
    return (P-d[0]*Q)**2 + (R-d[1]*Q)**2 == (P-a[0]*Q)**2 + (R-a[1]*Q)**2

def gen_quads(a, b):
    pts = [(x, y) for x in range(a) for y in range(b)]
    n = len(pts)
    quads = []
    for i, j, k, l in combinations(range(n), 4):
        p, q, r, s = pts[i], pts[j], pts[k], pts[l]
        # collinear or concyclic
        ux, uy = q[0]-p[0], q[1]-p[1]
        if ux*(r[1]-p[1]) - uy*(r[0]-p[0]) == 0 and ux*(s[1]-p[1]) - uy*(s[0]-p[0]) == 0:
            quads.append((1 << i) | (1 << j) | (1 << k) | (1 << l))
            continue
        if concyclic4(p, q, r, s):
            quads.append((1 << i) | (1 << j) | (1 << k) | (1 << l))
    return n, quads

def search_T(n, quads, T, deadline):
    # DFS over points in fixed order; prune when chosen set contains a quad.
    # quad_by[i]: quads whose highest point is i
    by_high = [[] for _ in range(n)]
    for qm in quads:
        by_high[qm.bit_length()-1].append(qm)
    chosen = 0
    witness = None
    nodes = 0
    def dfs(i, cnt):
        nonlocal witness, nodes, chosen
        if witness is not None: return
        if cnt == T:
            witness = chosen
            return
        if n - i < T - cnt: return
        if time.time() > deadline: raise TimeoutError
        nodes += 1
        # option 1: take point i
        if True:
            # check no quad fully inside chosen|{i} with high point i
            ok = True
            for qm in by_high[i]:
                if (qm & (chosen | (1 << i))) == qm: ok = False; break
            if ok:
                chosen |= (1 << i)
                dfs(i+1, cnt+1)
                chosen &= ~(1 << i)
        if witness is not None: return
        # option 2: skip point i
        dfs(i+1, cnt)
    try:
        dfs(0, 0)
        return ('SAT' if witness is not None else 'UNSAT'), witness, nodes
    except TimeoutError:
        return 'TIMEOUT', None, nodes

def run_colprof5(a, b, T, maxsec=60):
    r = subprocess.run(['node', 'colprof5.js', str(a), str(b), str(T), str(maxsec)],
                       capture_output=True, text=True, cwd='/home/user/colfull6')
    line = r.stdout.strip().split('\n')[0]
    # (a,b) colprof5 T=T: STATUS nodes=... ...
    parts = line.split()
    status = parts[3]
    nodes = int(parts[4].split('=')[1])
    return status, nodes, line

def verify_witness_pts(a, b, wit_mask):
    pts = [(x, y) for x in range(a) for y in range(b)]
    sel = [pts[i] for i in range(len(pts)) if wit_mask >> i & 1]
    for quad in combinations(sel, 4):
        p, q, r, s = quad
        ux, uy = q[0]-p[0], q[1]-p[1]
        if ux*(r[1]-p[1]) - uy*(r[0]-p[0]) == 0 and ux*(s[1]-p[1]) - uy*(s[0]-p[0]) == 0:
            return False
        if concyclic4(p, q, r, s):
            return False
    return True

BATTERY = [
    # (a, b, T) boundary-ish points for small boards
    (4, 5, 9), (4, 5, 10), (4, 5, 11),
    (5, 5, 10), (5, 5, 11), (5, 5, 12),
    (4, 6, 11), (4, 6, 12), (4, 6, 13),
    (5, 6, 12), (5, 6, 13),
    (3, 8, 9), (3, 8, 10),
    (6, 6, 13), (6, 6, 14),
]

def main():
    fails = 0
    t0 = time.time()
    cache = {}
    for (a, b, T) in BATTERY:
        if (a, b) not in cache:
            cache[(a, b)] = gen_quads(a, b)
        n, quads = cache[(a, b)]
        mine, wit, nodes = search_T(n, quads, T, time.time() + 90)
        theirs, tnodes, line = run_colprof5(a, b, T, maxsec=90)
        witok = ''
        if mine == 'SAT':
            witok = ' witOK' if verify_witness_pts(a, b, wit) else ' WIT-FAIL'
            if wit is not None and not verify_witness_pts(a, b, wit):
                fails += 1
        agree = (mine == theirs)
        if not agree: fails += 1
        print(f"({a},{b})@{T}: indep={mine}({nodes}n) colprof5={theirs}({tnodes}n) "
              f"{'AGREE' if agree else 'DISAGREE'}{witok} [{time.time()-t0:.0f}s]", flush=True)
    print(f"==== BATTERY: {len(BATTERY)} points, {fails} fails ====")
    return fails

if __name__ == '__main__':
    sys.exit(0 if main() == 0 else 1)
