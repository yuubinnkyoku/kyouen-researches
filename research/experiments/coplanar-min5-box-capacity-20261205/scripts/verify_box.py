#!/usr/bin/env python3
"""Generic independent verifier: reads JSON {a,b,c, witnesses:{name:[[x,y,z],...]}}
and for each witness checks safety (exact integer arithmetic) and exhaustive
+1 extension. Usage: verify_box.py in.json out.json"""
import itertools, json, sys

def sub(p, q): return (p[0]-q[0], p[1]-q[1], p[2]-q[2])
def cross(u, v):
    return (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
def dot(u, v): return u[0]*v[0]+u[1]*v[1]+u[2]*v[2]
def collin3(p, q, r): return cross(sub(q, p), sub(r, p)) == (0, 0, 0)
def coplanar4(p, q, r, s):
    n = cross(sub(q, p), sub(r, p))
    if n == (0, 0, 0): return True
    return dot(n, sub(s, p)) == 0

def safe(S):
    n = len(S)
    for i, j, k in itertools.combinations(range(n), 3):
        if collin3(S[i], S[j], S[k]): return False
    for i, j, k, l in itertools.combinations(range(n), 4):
        if coplanar4(S[i], S[j], S[k], S[l]): return False
    return True

def ext1_ok(W, p, a, b, c):
    S = W + [p]
    n = len(S)
    for i, j, k in itertools.combinations(range(n), 3):
        if collin3(S[i], S[j], S[k]): return False
    for i, j, k, l in itertools.combinations(range(n), 4):
        if coplanar4(S[i], S[j], S[k], S[l]): return False
    return True

def main():
    inp = json.load(open(sys.argv[1]))
    a, b, c = inp['a'], inp['b'], inp['c']
    cells = [(x, y, z) for x in range(a) for y in range(b) for z in range(c)]
    out = {'a': a, 'b': b, 'c': c, 'witnesses': {}}
    allok = True
    for name, w in inp['witnesses'].items():
        W = [tuple(p) for p in w]
        ok = safe(W)
        exts = [p for p in cells if p not in W and ext1_ok(W, p, a, b, c)]
        out['witnesses'][name] = {'w': w, 'verify': 'OK' if ok else 'FAIL', 'n': len(W), 'ext1': exts}
        allok = allok and ok
        print(f"{name}: verify={'OK' if ok else 'FAIL'} n={len(W)} +1-extensions: {len(exts)}" + (f" e.g. {exts[:2]}" if exts else ""))
    out['all_ok'] = allok
    json.dump(out, open(sys.argv[2], 'w'), indent=1)
    print('all_ok:', allok)

main()