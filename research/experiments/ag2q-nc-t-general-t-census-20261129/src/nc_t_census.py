#!/usr/bin/env python3
# K1434: general-t NC_t^hyp census at q=8 (t=6..9) from the published hyperoval census,
# plus q=4 contrast (regular representation multiplicity 6 for all t).
# Pure Python, independent of K1433 src/. Input: published census bytes only. Fail-close.
import sys, json, itertools
from math import comb

# ---------- field helpers (built per call; tiny) ----------
def build_gf(mod, deg):
    n = 1 << deg
    mul = [[0]*n for _ in range(n)]
    for a in range(n):
        for b in range(n):
            r, aa, bb = 0, a, b
            while bb:
                if bb & 1: r ^= aa
                bb >>= 1; aa <<= 1
                if aa & n: aa ^= mod
            mul[a][b] = r & (n-1)
    inv = [0]*n
    for a in range(1, n):
        for x in range(1, n):
            if mul[a][x] == 1: inv[a] = x; break
    return mul, inv

# ---------- q=8 ----------
MUL8, INV8 = build_gf(0xB, 3)   # GF(8) = GF(2)[x]/(x^3+x+1)
SQ8 = [MUL8[i][i] for i in range(8)]
PTS8 = [(x, y, 1) for y in range(8) for x in range(8)] + [(1, t, 0) for t in range(8)] + [(0, 1, 0)]
assert len(PTS8) == 73

def lines_of(pts, mul, inv, n):
    lines = set()
    for i in range(len(pts)):
        for j in range(i+1, len(pts)):
            p, q = pts[i], pts[j]
            ln = set()
            for a in range(n):
                for b in range(n):
                    if a == 0 and b == 0: continue
                    x = mul[a][p[0]] ^ mul[b][q[0]]
                    y = mul[a][p[1]] ^ mul[b][q[1]]
                    z = mul[a][p[2]] ^ mul[b][q[2]]
                    if z:
                        iz = inv[z]; ln.add(mul[x][iz] + n*mul[y][iz])
                    elif (x, y) != (0, 0):
                        if x: ln.add(n*n + mul[y][inv[x]])
                        else: ln.add(n*n + n)
            lines.add(frozenset(ln))
    return lines

LINES8 = lines_of(PTS8, MUL8, INV8, 8)
assert len(LINES8) == 73

def is_cap8(ids):
    s = set(ids)
    return not any(len(s & ln) >= 3 for ln in LINES8)

def conic_through5(pts5):
    rows = [[SQ8[x], SQ8[y], SQ8[z], MUL8[x][y], MUL8[x][z], MUL8[y][z]] for (x, y, z) in pts5]
    m = [r[:] for r in rows]
    piv_cols = []
    r = 0
    for c in range(6):
        piv = next((rr for rr in range(r, 5) if m[rr][c] != 0), None)
        if piv is None: continue
        m[r], m[piv] = m[piv], m[r]
        iv = INV8[m[r][c]]
        m[r] = [MUL8[v][iv] for v in m[r]]
        for rr in range(5):
            if rr != r and m[rr][c] != 0:
                f = m[rr][c]
                m[rr] = [m[rr][k] ^ MUL8[f][m[r][k]] for k in range(6)]
        piv_cols.append(c); r += 1
    if r < 5: return None
    free = [c for c in range(6) if c not in piv_cols]
    assert len(free) == 1
    fc = free[0]
    ker = [0]*6
    ker[fc] = 1
    for i, c in enumerate(piv_cols):
        ker[c] = MUL8[m[i][fc]][INV8[m[i][c]]]   # pivot rows are normalized, so INV8[1]=1 in practice
    for row in rows:
        v = 0
        for k in range(6): v ^= MUL8[row[k]][ker[k]]
        if v != 0: return None
    return ker

def on_conic8(ker, p):
    a, b, c, d, e, g = ker
    x, y, z = p
    return (MUL8[a][SQ8[x]] ^ MUL8[b][SQ8[y]] ^ MUL8[c][SQ8[z]]
            ^ MUL8[d][MUL8[x][y]] ^ MUL8[e][MUL8[x][z]] ^ MUL8[g][MUL8[y][z]]) == 0

def find_nucleus(hyp):
    cands = []
    for p in hyp:
        rest = [q for q in hyp if q != p]
        ker = conic_through5([PTS8[q] for q in rest[:5]])
        if ker is None: continue
        if all(on_conic8(ker, PTS8[q]) for q in rest[5:]):
            cands.append((p, tuple(rest), tuple(ker)))
    if len(cands) != 1:
        print(f"FAIL nucleus candidates={len(cands)} for {sorted(hyp)}"); sys.exit(1)
    return cands[0]

def pack(ids):
    v = 0
    for i in sorted(ids): v = (v << 7) | i
    return v

def run_q8(inpath):
    hyps = []
    with open(inpath) as f:
        for line in f:
            line = line.strip()
            if not line: continue
            ids = sorted(int(v) for v in line.split())
            assert len(ids) == 10
            hyps.append(ids)
    if len(hyps) != 32704:
        print(f"FAIL hyperoval count {len(hyps)}"); sys.exit(1)
    seen = set()
    for h in hyps:
        t = tuple(h)
        if t in seen: print("FAIL duplicate hyperoval"); sys.exit(1)
        seen.add(t)
        if not is_cap8(h): print("FAIL not an arc"); sys.exit(1)
    records = []
    cls = {7: 0, 8: 0, 9: 0}
    nuc_aff = {7: 0, 8: 0, 9: 0}
    for h in hyps:
        nuc, conic, ker = find_nucleus(h)
        A = tuple(sorted(p for p in conic if p < 64))
        k = len(A)
        if k not in (7, 8, 9): print(f"FAIL k={k}"); sys.exit(1)
        cls[k] += 1
        if nuc < 64: nuc_aff[k] += 1
        records.append((nuc, A, ker, k))
    exp_cls = {9: 12544, 8: 4032, 7: 16128}
    exp_nuc_aff = {9: 12544, 8: 0, 7: 16128}
    if cls != exp_cls or nuc_aff != exp_nuc_aff:
        print(f"FAIL class counts {cls} {nuc_aff}"); sys.exit(1)
    exp_nc = {6: 12544*comb(9,5) + 16128*comb(7,5),
              7: 12544*comb(9,6) + 16128*comb(7,6),
              8: 12544*comb(9,7) + 16128*comb(7,7),
              9: 12544*comb(9,8) + 16128*comb(7,8)}
    exp_conic = {6: 12544*comb(9,6) + 4032*comb(8,6) + 16128*comb(7,6),
                 7: 12544*comb(9,7) + 4032*comb(8,7) + 16128*comb(7,7),
                 8: 12544*comb(9,8) + 4032*comb(8,8),
                 9: 12544*comb(9,9)}
    res = {"q": 8, "hyperovals": len(hyps), "class_counts": cls,
           "nucleus_affine_by_class": nuc_aff,
           "expected_class_counts": exp_cls, "nucleus_expected_affine": exp_nuc_aff}
    for t in (6, 7, 8, 9):
        counted = 0
        mult = {}
        for (nuc, A, ker, k) in records:
            if nuc >= 64: continue
            for S in itertools.combinations(A, t-1):
                key = pack((nuc,) + S)
                mult[key] = mult.get(key, 0) + 1
                counted += 1
        max_mult = max(mult.values())
        nuc_sets = set(mult)
        conic_sets = set()
        conic_counted = 0
        for (nuc, A, ker, k) in records:
            for S in itertools.combinations(A, t):
                conic_sets.add(pack(S)); conic_counted += 1
        inter = nuc_sets & conic_sets
        nc = len(nuc_sets)
        entry = {"counted_with_multiplicity": counted, "unique_nucleus_type": nc,
                 "max_multiplicity": max_mult, "conic_type_unique": len(conic_sets),
                 "conic_type_counted": conic_counted, "intersection_with_conic_type": len(inter),
                 "expected_nc": exp_nc[t], "expected_conic": exp_conic[t]}
        entry["PASS"] = (max_mult == 1 and not inter and nc == exp_nc[t]
                         and len(conic_sets) == exp_conic[t] and conic_counted == len(conic_sets))
        res[f"t={t}"] = entry
        if not entry["PASS"]:
            print(f"FAIL t={t}: {entry}"); sys.exit(1)
    return res

# ---------- q=4 ----------
def run_q4():
    M4, I4 = build_gf(0x3, 2)   # GF(4) = GF(2)[x]/(x^2+x+1)
    SQ4 = [M4[i][i] for i in range(4)]
    pts4 = [(x, y, 1) for y in range(4) for x in range(4)] + [(1, t, 0) for t in range(4)] + [(0, 1, 0)]
    assert len(pts4) == 21
    lines4 = lines_of(pts4, M4, I4, 4)
    assert len(lines4) == 21
    # DFS all 6-arcs
    arcs = []
    def dfs2(cur):
        if len(cur) == 6:
            arcs.append(tuple(cur)); return
        for p in range((cur[-1]+1) if cur else 0, 21):
            cand = cur + [p]
            if any(sum(1 for v in cand if v in ln) >= 3 for ln in lines4): continue
            dfs2(cand)
    dfs2([])
    assert len(arcs) == 168, len(arcs)
    # all conics (quadratic forms up to scalar, 5 zero points, not a double line)
    def coll4(a, b, c):
        pa, pb, pc = pts4[a], pts4[b], pts4[c]
        t = (M4[pa[0]][M4[pb[1]][pc[2]] ^ M4[pb[2]][pc[1]]]
             ^ M4[pa[1]][M4[pb[2]][pc[0]] ^ M4[pb[0]][pc[2]]]
             ^ M4[pa[2]][M4[pb[0]][pc[1]] ^ M4[pb[1]][pc[0]]])
        return t == 0
    conics = set()
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(4):
                    for e in range(4):
                        for g in range(4):
                            v6 = (a, b, c, d, e, g)
                            if v6 == (0,)*6: continue
                            first = next(i for i in range(6) if v6[i] != 0)
                            if v6[first] != 1: continue
                            zs = []
                            for i, (x, y, z) in enumerate(pts4):
                                v = (M4[a][SQ4[x]] ^ M4[b][SQ4[y]] ^ M4[c][SQ4[z]]
                                     ^ M4[d][M4[x][y]] ^ M4[e][M4[x][z]] ^ M4[g][M4[y][z]])
                                if v == 0: zs.append(i)
                            if len(zs) != 5: continue
                            if any(coll4(zs[0], zs[1], zs[i]) for i in range(2, 5)): continue
                            conics.add(tuple(sorted(zs)))
    conics = sorted(conics)
    assert len(conics) == 1008, len(conics)
    hypset = set(arcs)
    multiset = {}
    for C in conics:
        cs = set(C)
        for n in range(21):
            if n in cs: continue
            cand = tuple(sorted(C + (n,)))
            if cand in hypset:
                multiset[cand] = multiset.get(cand, 0) + 1
    ok_all = len(multiset) == 168 and all(v == 6 for v in multiset.values())
    res = {"q": 4, "hyperovals": len(arcs), "conics": len(conics),
           "regular_representation_total": sum(multiset.values()),
           "representation_multiplicity_all6": ok_all}
    if not ok_all:
        print("FAIL q4 representation multiplicity"); sys.exit(1)
    for t in (4, 5, 6):
        counted = 0
        sets_t = set()
        for C in conics:
            cs = set(C)
            A = [p for p in C if p < 16]
            for n in range(16):
                if n in cs: continue
                cand = tuple(sorted(C + (n,)))
                if cand not in hypset: continue
                for S in itertools.combinations(A, t-1):
                    sets_t.add(pack((n,) + S)); counted += 1
        csets = set()
        for C in conics:
            A = [p for p in C if p < 16]
            for S in itertools.combinations(A, t):
                csets.add(pack(S))
        inter = sets_t & csets
        entry = {"counted_with_multiplicity": counted, "unique": len(sets_t),
                 "conic_type_unique": len(csets), "intersection_with_conic_type": len(inter)}
        if t < 6:
            # t-1 < 5: Bezout uniqueness does not apply; overlap with conic-type and
            # representation multiplicity > 1 are EXPECTED here. Only record.
            entry["PASS"] = (counted % 6 == 0)
        else:
            entry["PASS"] = (counted == 6 * len(sets_t) and len(inter) == 0
                             and len(sets_t) == 48)
        res[f"t={t}"] = entry
        if not entry["PASS"]:
            print(f"FAIL q4 t={t}: {entry}"); sys.exit(1)
    return res

if __name__ == "__main__":
    inpath = sys.argv[1] if len(sys.argv) > 1 else "hyperovals.txt"
    outpath = sys.argv[2] if len(sys.argv) > 2 else "out/nc_t_census.json"
    out = {}
    out["q8"] = run_q8(inpath)
    out["q4"] = run_q4()
    out["overall"] = "ALL=PASS"
    with open(outpath, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("NC-T CENSUS ALL=PASS")
