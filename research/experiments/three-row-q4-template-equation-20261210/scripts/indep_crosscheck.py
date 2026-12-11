#!/usr/bin/env python3
# 独立検証: 12 候補すべてを直接 det4 (置換展開) で判定する全く別経路の列挙と
# 正規形列挙 (verify_k2071_universal.py Part N と同じロジック) の活性集合照合。
# 窓: 列 0..16, 1-等対構成。
from itertools import permutations, combinations

def det4(pts):
    M = [[c*c+h*h, c, h, 1] for (c, h) in pts]
    d = 0
    for perm in permutations(range(4)):
        inv = sum(1 for i in range(4) for j in range(i+1, 4) if perm[i] > perm[j])
        s = -1 if inv % 2 else 1
        d += s * M[0][perm[0]] * M[1][perm[1]] * M[2][perm[2]] * M[3][perm[3]]
    return d

def analyze_det4(rows):
    S = [r[0]+r[1] for r in rows]
    pts = [[(rows[h][0], h), (rows[h][1], h)] for h in range(3)]
    atoms = []
    for i in range(3):
        for j in range(i+1, 3):
            if S[i] == S[j]:
                atoms.append(frozenset(pts[i]+pts[j]))
    for two in range(3):
        others = [h for h in range(3) if h != two]
        for c1 in rows[others[0]]:
            for c2 in rows[others[1]]:
                p4 = pts[two] + [(c1, others[0]), (c2, others[1])]
                if det4(p4) == 0:
                    atoms.append(frozenset(p4))
    perU = [0, 0, 0, 0]
    nC = sum(1 for a in atoms if len(a) == 4 and a in
             [frozenset(pts[i]+pts[j]) for i in range(3) for j in range(i+1,3) if S[i]==S[j]])
    for c1, c2, c3 in combinations(range(len(atoms)), 3):
        if len(atoms[c1] | atoms[c2] | atoms[c3]) == 6:
            # comp_c = トリプル内の 220 原子数
            chords = [frozenset(pts[i]+pts[j]) for i in range(3) for j in range(i+1,3) if S[i]==S[j]]
            nc = sum(1 for k in (c1,c2,c3) if atoms[k] in chords)
            perU[nc] += 1
    return perU

def analyze_nf(rows):
    S = [r[0]+r[1] for r in rows]
    d = [r[1]-r[0] for r in rows]
    pts = [[(rows[h][0], h), (rows[h][1], h)] for h in range(3)]
    atoms = []
    chords = []
    for i in range(3):
        for j in range(i+1, 3):
            if S[i] == S[j]:
                fs = frozenset(pts[i]+pts[j])
                chords.append(fs)
                atoms.append(fs)
    for xc in rows[1]:
        for yc in rows[2]:
            if 2*(2*xc-S[0])**2 - (2*yc-S[0])**2 == d[0]**2 + 8:
                atoms.append(frozenset(pts[0]+[(xc,1),(yc,2)]))
    for xc in rows[0]:
        for yc in rows[2]:
            if (2*xc-S[1])**2 + (2*yc-S[1])**2 == 2*d[1]**2 - 8:
                atoms.append(frozenset(pts[1]+[(xc,0),(yc,2)]))
    for xc in rows[1]:
        for yc in rows[0]:
            if 2*(2*xc-S[2])**2 - (2*yc-S[2])**2 == d[2]**2 + 8:
                atoms.append(frozenset(pts[2]+[(xc,1),(yc,0)]))
    perU = [0,0,0,0]
    for c1,c2,c3 in combinations(range(len(atoms)), 3):
        if len(atoms[c1]|atoms[c2]|atoms[c3]) == 6:
            nc = sum(1 for k in (c1,c2,c3) if atoms[k] in chords)
            perU[nc] += 1
    return perU

W = 16
pairs = [(a,b) for a in range(W+1) for b in range(a+1, W+1)]
sumof = {}
for pr in pairs:
    sumof.setdefault(pr[0]+pr[1], []).append(pr)

n = 0
mismatch = 0
act_det = set()
act_nf = set()
for (i,j,k) in [(0,1,2),(0,2,1),(1,2,0)]:
    for S_ in sumof:
        G = sumof[S_]
        for Pa in G:
            for Pb in G:
                for (c,e) in pairs:
                    if c+e == S_:
                        continue
                    rows = [None,None,None]
                    rows[i] = Pa; rows[j] = Pb; rows[k] = (c,e)
                    n += 1
                    pd = analyze_det4(rows)
                    pn = analyze_nf(rows)
                    if pd != pn:
                        mismatch += 1
                        if mismatch <= 3:
                            print("MISMATCH", rows, pd, pn)
                    if sum(pd) > 0:
                        act_det.add((tuple(rows), tuple(pd)))
                    if sum(pn) > 0:
                        act_nf.add((tuple(rows), tuple(pn)))
print("configs:", n, "mismatch:", mismatch)
print("active(det4):", len(act_det), "active(nf):", len(act_nf))
print("set equal:", act_det == act_nf)
bad = [a for a in act_det if a[1] != (0,1,0,0)]
print("actives with perU != (0,1,0,0):", len(bad))
