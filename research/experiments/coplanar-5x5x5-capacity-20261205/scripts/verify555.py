#!/usr/bin/env python3
"""Independent exact-arithmetic verification of (5,5,5) T=13 witnesses and
exhaustive +1 (T=14) / +2 (T=15) extension tests over ALL empty-cell supersets.
Extension tests are exhaustive over supersets of each witness (box symmetries
add nothing for direct extension)."""
import itertools, json, sys

def sub(p, q): return (p[0]-q[0], p[1]-q[1], p[2]-q[2])
def cross(u, v):
    return (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
def dot(u, v): return u[0]*v[0]+u[1]*v[1]+u[2]*v[2]
def collin3(p, q, r):
    return cross(sub(q, p), sub(r, p)) == (0, 0, 0)
def coplanar4(p, q, r, s):
    n = cross(sub(q, p), sub(r, p))
    if n == (0, 0, 0): return True
    return dot(n, sub(s, p)) == 0

def verify(S):
    n = len(S)
    for i, j, k in itertools.combinations(range(n), 3):
        if collin3(S[i], S[j], S[k]): return f"COLLINEAR {i},{j},{k}"
    for i, j, k, l in itertools.combinations(range(n), 4):
        if coplanar4(S[i], S[j], S[k], S[l]): return f"COPLANAR {i},{j},{k},{l}"
    return "OK"

def ok_extension(S, new):
    m = len(new); n = len(S)
    for a in range(m):
        if any(collin3(new[a], S[i], S[j]) for i in range(n) for j in range(i+1, n)):
            return False
        if any(collin3(new[a], new[b], S[i]) for b in range(a+1, m) for i in range(n)):
            return False
    for a in range(m):
        for tri in itertools.combinations(range(n), 3):
            if coplanar4(new[a], S[tri[0]], S[tri[1]], S[tri[2]]): return False
        for b in range(a+1, m):
            for i, j in itertools.combinations(range(n), 2):
                if coplanar4(new[a], new[b], S[i], S[j]): return False
        for c in range(a+1, m):
            for b in range(a+1, c):
                for i in range(n):
                    if coplanar4(new[a], new[b], new[c], S[i]): return False
    return True

def cells(a, b, c):
    return [(x, y, z) for x in range(a) for y in range(b) for z in range(c)]

def extend1(W):
    cs = [p for p in cells(5, 5, 5) if p not in W]
    for p in cs:
        if ok_extension(W, [p]): return [p]
    return None

def extend2(W):
    cs = [p for p in cells(5, 5, 5) if p not in W]
    for i in range(len(cs)):
        if not ok_extension(W, [cs[i]]): continue
        for j in range(i+1, len(cs)):
            if ok_extension(W, [cs[i], cs[j]]): return [cs[i], cs[j]]
    return None

WITNESSES = {
  "capV-seed1-33331": [[0,0,1],[0,2,2],[0,3,3],[1,1,4],[1,3,0],[1,4,0],[2,0,1],[2,1,0],[2,2,4],[3,1,3],[3,4,1],[3,4,4],[4,3,2]],
  "capV-seed3-33331": [[0,0,0],[0,2,1],[0,4,3],[1,0,2],[1,3,4],[1,4,1],[2,1,0],[2,3,0],[2,4,4],[3,0,2],[3,1,4],[3,3,1],[4,1,3]],
  "capV-seed11-33322": [[0,0,1],[0,1,0],[0,2,3],[1,0,3],[1,2,4],[1,4,3],[2,1,1],[2,3,4],[2,4,0],[3,3,0],[3,3,2],[4,0,4],[4,1,1]],
  "capV-seed13-33322": [[0,0,0],[0,2,4],[0,4,3],[1,2,0],[1,3,1],[1,4,1],[2,0,3],[2,1,0],[2,4,4],[3,0,4],[3,1,2],[4,3,1],[4,3,3]],
  "capV-seed15-33322": [[0,0,0],[0,3,4],[0,4,2],[1,0,2],[1,1,3],[1,1,4],[2,0,1],[2,3,0],[2,4,4],[3,2,1],[3,4,0],[4,1,3],[4,3,3]],
  "capW2-seed1-33331": [[0,0,0],[0,1,2],[0,3,4],[1,1,4],[1,2,0],[1,4,3],[2,0,1],[2,0,3],[2,4,4],[3,1,3],[3,2,0],[3,4,1],[4,3,1]],
}

if __name__ == '__main__':
    results = {}
    for name, w in WITNESSES.items():
        W = [tuple(p) for p in w]
        v = verify(W)
        assert v == "OK", (name, v)
        e1 = extend1(W)
        e2 = extend2(W)
        results[name] = {"verify": v, "n": len(W), "profile": sorted((lambda d: d.values())({}), reverse=True) if False else None, "ext1_T14": e1, "ext2_T15": e2}
        print(f"{name}: verify={v} +1(T=14): {'FOUND ' + str(e1) if e1 else 'none'}  +2(T=15): {'FOUND ' + str(e2) if e2 else 'none'}")
    json.dump({"witnesses": {k: {"w": WITNESSES[k], **v} for k, v in results.items()}},
              open(sys.argv[1] if len(sys.argv) > 1 else 'outputs/verify555.out.json', 'w'), indent=1)
    print("saved")