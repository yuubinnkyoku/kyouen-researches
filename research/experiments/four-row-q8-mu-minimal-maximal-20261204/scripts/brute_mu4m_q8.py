#!/usr/bin/env python3
"""Independent Python re-implementation (cross-check of enum_mu4m_q8.js).
(1) m=1..3: full-board brute force with direct geometry -> mu = 4m.
(2) m=4..7: brute force over E subsets of the circle-union with
    coverage (every catalog circle >=1 E-cell) + serving (every E-cell on
    some unit circle). Full size histogram.
(3) m=8..10: framework search (row vectors, X/Y decomposition, serving
    assignments) at the claimed mu levels -> witness counts.
(4) spot-checks: m=12 level 21, m=13 level 25 (claimed 0 valid).
Catalog circles: C_k (k=1..m-3): row0 {k,k+1}, row1 {k-1,k+2},
row2 {k-1,k+2}, row3 {k,k+1}  [verified by catalog.py brute force].
"""
import sys
from itertools import combinations

def catalog(m):
    return [[(0,k),(0,k+1),(1,k-1),(1,k+2),(2,k-1),(2,k+2),(3,k),(3,k+1)]
            for k in range(1, m-2)]

def cell_id(m, y, x): return y*m + x

def brute_union(m):
    cs = catalog(m)
    union = sorted({cell_id(m,y,x) for c in cs for (y,x) in c})
    N = len(union)
    pos = {c: i for i, c in enumerate(union)}
    cmasks = []
    for c in cs:
        mask = 0
        for (y,x) in c: mask |= 1 << pos[cell_id(m,y,x)]
        cmasks.append(mask)
    cell_circles = {}
    for ci, c in enumerate(cs):
        for (y,x) in c: cell_circles.setdefault(cell_id(m,y,x), []).append(ci)
    hist = {}
    for bits in range(1 << N):
        # coverage
        units = []
        ok = True
        for cm in cmasks:
            cnt = (bits & cm).bit_count()
            if cnt == 0: ok = False; break
            if cnt == 1: units.append(cm)
        if not ok: continue
        # serving: every E-cell on some unit circle
        unitmask = 0
        for cm in units: unitmask |= cm
        if bits & ~unitmask: continue
        hist[bits.bit_count()] = hist.get(bits.bit_count(), 0) + 1
    return hist

def framework(m, vectors):
    cs = catalog(m)
    NC = len(cs)
    circ_cells = [[cell_id(m,y,x) for (y,x) in c] for c in cs]
    cell_circles = {}
    for ci, cl in enumerate(circ_cells):
        for id_ in cl: cell_circles.setdefault(id_, []).append(ci)
    row_covered = [set() for _ in range(4)]
    for c in cs:
        for (y,x) in c: row_covered[y].add(x)
    results = set()
    for vec in vectors:
        minr = max(0, m-7)
        xrows = [r for r in range(4) if vec[r] > minr]
        yrows = [r for r in range(4) if vec[r] <= minr]
        yneed = max(0, m-7)
        xcombos = [list(combinations(sorted(row_covered[r]), vec[r])) for r in xrows]
        def gen_x(i, chosen):
            if i == len(xrows):
                Xcells = [cell_id(m, r, c) for r, cs_ in zip(xrows, chosen) for c in cs_]
                # serving assignments
                def serve(j, assign, used):
                    if j == len(Xcells):
                        yield (assign[:], used.copy())
                        return
                    x = Xcells[j]
                    for ci in cell_circles.get(x, []):
                        if ci in used: continue
                        if any(id_ != x and id_ in Xset for id_ in circ_cells[ci]): continue
                        used.add(ci); assign.append(ci)
                        yield from serve(j+1, assign, used)
                        assign.pop(); used.discard(ci)
                Xset = set(Xcells)
                for assign, used in serve(0, [], set()):
                    F = set()
                    for ci in used:
                        for id_ in circ_cells[ci]: F.add(id_)
                    for id_ in Xcells: F.discard(id_)
                    if any(id_ in F for id_ in Xcells): continue
                    ycombos = []
                    ok = True
                    for r in yrows:
                        allowed = [c for c in range(m) if cell_id(m,r,c) not in F]
                        if len(allowed) < yneed: ok = False; break
                        ycombos.append(list(combinations(allowed, yneed)))
                    if not ok: continue
                    def gen_y(i2, chosen2):
                        if i2 == len(yrows):
                            E = tuple(sorted(Xcells + [cell_id(m,r,c) for r, cs2 in zip(yrows, chosen2) for c in cs2]))
                            eset = set(E)
                            for ci in range(NC):
                                if ci in used: continue
                                if not any(id_ in eset for id_ in circ_cells[ci]): return
                            results.add(E)
                            return
                        for combo in ycombos[i2]:
                            chosen2.append(combo)
                            gen_y(i2+1, chosen2)
                            chosen2.pop()
                    gen_y(0, [])
                return
            for combo in xcombos[i]:
                chosen.append(combo)
                gen_x(i+1, chosen)
                chosen.pop()
        gen_x(0, [])
    return results

def deficient_vectors(m, target):
    out = []
    minr = m-7
    def rec(r, rem, vec, xsum):
        if r == 4:
            if rem == 0 and xsum <= m-3: out.append(tuple(vec))
            return
        for e in range(minr, rem - (3-r)*minr + 1):
            vec.append(e)
            rec(r+1, rem-e, vec, xsum + (e if e > minr else 0))
            vec.pop()
    rec(0, target, [], 0)
    return out

if __name__ == '__main__':
    # (2) brute m=4..7
    for m in [4,5,6,7]:
        h = brute_union(m)
        print(f"PY-BRUTE m={m}: hist={dict(sorted(h.items()))} maxE={max(h)} mu={4*m-max(h)}")
    # (3) framework m=8..10 at mu levels
    for m, t in [(8,7),(9,10),(10,13)]:
        vecs = deficient_vectors(m, t)
        res = framework(m, vecs)
        print(f"PY-FW m={m} |E|={t}: nValid={len(res)} (expect mu={4*m-t})")
    # (4) spot: m=12 level 21, m=13 level 25 -> 0
    for m, t in [(12,21),(13,25)]:
        vecs = deficient_vectors(m, t)
        res = framework(m, vecs)
        print(f"PY-FW m={m} |E|={t}: nValid={len(res)} (expect 0)")
