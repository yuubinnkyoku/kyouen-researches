#!/usr/bin/env python3
"""Consolidated verification for the four new 'other' families of the
501-1000 odd-q census: q in {593, 809, 881, 929}.

Every claim below is a COMPLETE FINITE VERIFICATION (constructive
isomorphism by explicit coordinate relabeling with full word-set
equality), not a heuristic:

  A. q=809 (m=15, dim=6):
     A1. grid recovery: the 5 zero sets of the weight-12 words (size 3)
         and the 3 zero sets of the weight-10 words (size 5) partition
         the 15 atoms with |T_i cap Q_j| = 1  ->  5x3 grid.
     A2. constructive isomorphism K_atom(809) =~ E_5 x E_3 grid code
         (64 words, exact set equality after relabeling).
     A3. explicit isomorphism to the cyclic [15,6,6] code with defining
         cosets {C0,C1,C7} (Melas-even, the K3220 target for q=89),
         via individualization-refinement; the conjugated shift is a
         15-cycle preserving K_atom(809)  ->  cyclic-equivalent.
  B. q=881 (m=21, dim=8):
     B1. grid recovery: 3 zero sets of weight-14 words (size 7) x 7 zero
         sets of weight-18 words (size 3)  ->  3x7 grid.
     B2. constructive isomorphism K_atom(881) =~ E_3 x E_7 (256 words).
     B3. CRT diagonal relabel (r,c) -> t (t=r mod 3, t=c mod 7) makes
         the grid code a cyclic [21,8] code (shift t->t+1 invariant).
  C. q=929 (m=93, dim=12):
     C1. the 3 zero sets of the weight-62 words (size 31) partition the
         93 atoms into 3 rows; C = (D | row0) cap E_31 is a [31,10,10]
         code (1024 words).
     C2. column bijections row0 -> row1/row2 recovered by weight-30
         word signatures; constructive isomorphism
         K_atom(929) =~ grid(E_3, C) (4096 words).
     C3. C =~ cyclic [31,10,10] with generator (x+1)m1m3m7m15
         (cosets {1,3,7,15}; unique W match among all 15 candidates;
         explicit isomorphism via individualization-refinement).
     C4. CRT diagonal relabel (r,c) -> t (t=r mod 3, t=c mod 31) makes
         grid(E_3, C) a cyclic [93,12] code.  This generalizes the
         K3222/K3223 step-2 mechanism: one factor may be ANY cyclic
         code of coprime length, not only E_n.
  D. q=593 (m=33, dim=12):
     D1. x^33+1 = (x+1)(x^2+x+1) f1 f2 f3 with f3 = Phi_11 and
         f1 f2 = the two deg-10 factors of Phi_33.
     D2. among the 6 cyclic [33,12] candidates (x+1) f_i f_j exactly
         two match W(K_atom(593)); they are multiplier-equivalent
         (t -> 5t maps one to the other; t -> 2t fixes each).
     D3. explicit isomorphism K_atom(593) =~ cyclic (x+1) f1 f3
         [33,12,10] (4096 words, individualization-refinement);
         the conjugated shift is a 33-cycle preserving K_atom(593).
         Note: the geometric affine action P -> P+c (mod q+1) has order
         <= 2 on the atoms (no 33-cycle), so the cyclic structure is
         'hidden' in the geometric coordinates, as for QR_17^perp
         (K3216).

Usage: python3 newfam_verify.py [--reextract]
  Loads K_atom data from ../outputs/newfam_*.json (produced by
  newfam_katom.py).  With --reextract, recomputes them from scratch
  via newfam_katom.analyze (needs light_cprime.py, ~seconds per prime).
"""
import json
import os
import sys
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'outputs')


def wgt(x):
    return bin(x).count('1')


def load_recs(reextract=False):
    recs = {}
    paths = [os.path.join(OUT, 'newfam_593.json'),
             os.path.join(OUT, 'newfam_809_881.json'),
             os.path.join(OUT, 'newfam_929.json')]
    if reextract or not all(os.path.exists(p) for p in paths):
        sys.path.insert(0, HERE)
        import newfam_katom
        res = [newfam_katom.analyze(q) for q in (593, 809, 881, 929)]
        for r in res:
            recs[r['q']] = r
        return recs
    for p in paths:
        for r in json.load(open(p)):
            recs[r['q']] = r
    # The published JSONs omit words_hex (file size): the codeword set is
    # reconstructed EXACTLY from the pattern table (same definition as in
    # newfam_katom.py: word bit t = <a, patterns[t]>), and cross-checked
    # against the extraction-time weight distribution W.
    for q, r in recs.items():
        if 'words_hex' in r:
            continue
        dim, pats = r['dim'], r['patterns']
        words = []
        for a in range(1 << dim):
            w = 0
            for t, p in enumerate(pats):
                bit = 0
                for i in range(dim):
                    if (a >> i) & 1 and p[i]:
                        bit ^= 1
                if bit:
                    w |= 1 << t
            words.append(w)
        assert len(set(words)) == 1 << dim
        W = {}
        for x in words:
            W[wgt(x)] = W.get(wgt(x), 0) + 1
        assert {str(k): v for k, v in W.items()} == r['W'], \
            f'W cross-check failed for q={q}'
        r['words_hex'] = [format(x, 'x') for x in words]
    return recs


# ---------------- GF(2)[x] utilities (LSB-first coeff lists) ---------------

def poly_mul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] ^= x * y
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r


def polydiv(a, b):
    a = a[:]
    db = len(b) - 1
    qout = [0] * max(1, len(a) - db)
    while True:
        da = len(a) - 1
        while da >= 0 and a[da] == 0:
            da -= 1
        if da < db:
            break
        sh = da - db
        qout[sh] ^= 1
        for j in range(len(b)):
            a[sh + j] ^= b[j]
    rem = a[:db] if db > 0 else []
    return qout, rem


def cyclic_code(n, g):
    """all multiples of g mod x^n+1, as masks (bit i = coeff of x^i)."""
    dim = n - (len(g) - 1)
    words = set()
    for msg in range(1 << dim):
        prod = [0] * n
        for i in range(dim):
            if (msg >> i) & 1:
                for j in range(len(g)):
                    prod[i + j] ^= g[j]
        w = 0
        for i in range(len(prod)):
            if prod[i]:
                w ^= 1 << (i % n)
        words.add(w)
    return words


def wdist(code):
    W = {}
    for x in code:
        W[wgt(x)] = W.get(wgt(x), 0) + 1
    return W


def permute_word(w, perm):
    out = 0
    for i in range(len(perm)):
        if (w >> i) & 1:
            out |= 1 << perm[i]
    return out


def apply_perm(code, perm):
    return set(permute_word(w, perm) for w in code)


def cycle_lengths(perm):
    seen = set()
    out = []
    for i in range(len(perm)):
        if i in seen:
            continue
        c = []
        j = i
        while j not in seen:
            seen.add(j)
            c.append(j)
            j = perm[j]
        out.append(len(c))
    return sorted(out)


def shift_code(code, n):
    out = set()
    for w in code:
        nw = 0
        for t in range(n):
            if (w >> t) & 1:
                nw |= 1 << ((t + 1) % n)
        out.add(nw)
    return out


def relabel_mult(code, n, a):
    """relabel coordinate t -> a*t mod n (multiplier equivalence)."""
    out = set()
    for w in code:
        nw = 0
        for t in range(n):
            if (w >> t) & 1:
                nw |= 1 << ((a * t) % n)
        out.add(nw)
    return out


def even_masks(n):
    return [x for x in range(1 << n) if bin(x).count('1') % 2 == 0]


def grid_words(nR, nC, A, B):
    """grid code {x(r,c) = a_r xor b_c} over coords (r,c) -> bit r*nC+c."""
    out = set()
    for a in A:
        for b in B:
            mask = 0
            for r in range(nR):
                ar = (a >> r) & 1
                for c in range(nC):
                    if ar ^ ((b >> c) & 1):
                        mask |= 1 << (r * nC + c)
            out.add(mask)
    return out


def crt_relabel(nR, nC):
    """(r,c) -> t in Z_{nR*nC} with t=r mod nR, t=c mod nC (gcd=1)."""
    crt = {}
    for r in range(nR):
        for c in range(nC):
            for t in range(nR * nC):
                if t % nR == r and t % nC == c:
                    crt[(r, c)] = t
                    break
    assert len(set(crt.values())) == nR * nC
    return crt


def crt_relabel_grid(nR, nC, A, B):
    """grid code on nR x nC, relabeled to length nR*nC by CRT."""
    crt = crt_relabel(nR, nC)
    out = set()
    for a in A:
        for b in B:
            w = 0
            for r in range(nR):
                ar = (a >> r) & 1
                for c in range(nC):
                    if ar ^ ((b >> c) & 1):
                        w |= 1 << crt[(r, c)]
            out.add(w)
    return out


# ---------------- finite fields --------------------------------------------

def build_gf2m(deg, red):
    """GF(2^deg) = GF(2)[a]/(red); red given as int mask (a^deg on top)."""
    def mul(a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if a >> deg & 1:
                a ^= red
        return r
    log = [0] * (1 << deg)
    alog = [0] * (1 << deg)
    x = 1
    for i in range((1 << deg) - 1):
        alog[i] = x
        log[x] = i
        x = mul(x, 2)
    assert x == 1
    def mul2(a, b):
        if a == 0 or b == 0:
            return 0
        return alog[(log[a] + log[b]) % ((1 << deg) - 1)]
    return mul2, alog


def minpoly(e, mul2, alog, order):
    """minimal polynomial of alpha^e, alpha of multiplicative order `order`."""
    orb = set()
    j = e
    while j not in orb:
        orb.add(j)
        j = (j * 2) % order
    poly = [1]
    for t in sorted(orb):
        new = [0] * (len(poly) + 1)
        for i, c in enumerate(poly):
            new[i + 1] ^= c
            if c:
                new[i] ^= mul2(c, alog[t])
        poly = new
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    assert all(c in (0, 1) for c in poly)
    return poly


# ---------------- individualization-refinement iso search ------------------

class CodeInv:
    def __init__(self, code, n):
        self.n = n
        self.code = code
        ws = sorted({wgt(w) for w in code if wgt(w) > 0})
        self.weights = ws
        widx = {w: i for i, w in enumerate(ws)}
        nw = len(ws)
        cnt = [[[0] * nw for _ in range(n)] for _ in range(n)]
        for w in code:
            ww = wgt(w)
            if ww == 0:
                continue
            k = widx[ww]
            pts = [i for i in range(n) if (w >> i) & 1]
            for a, b in combinations(pts, 2):
                cnt[a][b][k] += 1
                cnt[b][a][k] += 1
        self.cnt = cnt

    def refine(self, cells):
        n = self.n
        cells = [sorted(c) for c in cells]
        while True:
            new_cells = []
            for cell in cells:
                sigs = {}
                for x in cell:
                    sig = [tuple(sorted(tuple(self.cnt[x][y]) for y in c2))
                           for c2 in cells]
                    sig = tuple(sig)
                    sigs.setdefault(sig, []).append(x)
                for sig in sorted(sigs):
                    new_cells.append(sorted(sigs[sig]))
            if len(new_cells) == len(cells):
                same = all(len(a) == len(b) and a == b
                           for a, b in zip(new_cells, cells))
                if same:
                    return cells
            cells = new_cells


def iso_search(src, tgt, n, max_nodes=200000):
    """individualization-refinement isomorphism search.
    Returns perm (source point -> target point) or None."""
    invS = CodeInv(src, n)
    invT = CodeInv(tgt, n)
    cellsS = invS.refine([list(range(n))])
    cellsT = invT.refine([list(range(n))])
    if [len(c) for c in cellsS] != [len(c) for c in cellsT]:
        return None
    nodes = [0]

    def rec(cellsS, cellsT):
        nodes[0] += 1
        if nodes[0] > max_nodes:
            raise RuntimeError('node budget exceeded')
        idx = None
        for i, c in enumerate(cellsS):
            if len(c) > 1:
                idx = i
                break
        if idx is None:
            perm = [None] * n
            for cs, ct in zip(cellsS, cellsT):
                assert len(cs) == 1 and len(ct) == 1
                perm[cs[0]] = ct[0]
            return perm
        t0 = cellsT[idx][0]
        newT = cellsT[:idx] + [[t0], [x for x in cellsT[idx] if x != t0]] \
            + cellsT[idx + 1:]
        newT = invT.refine(newT)
        for s in cellsS[idx]:
            newS = cellsS[:idx] + [[s], [x for x in cellsS[idx] if x != s]] \
                + cellsS[idx + 1:]
            newS = invS.refine(newS)
            if [len(c) for c in newS] != [len(c) for c in newT]:
                continue
            r = rec(newS, newT)
            if r is not None:
                return r
        return None

    try:
        perm = rec(cellsS, cellsT)
    except RuntimeError:
        return None
    if perm is None:
        return None
    if apply_perm(src, perm) == tgt:
        return perm
    return None


def conjugated_shift(perm, n):
    """pi = perm^-1 o shift o perm, shift: t -> t+1 mod n."""
    inv = [0] * n
    for s, t in enumerate(perm):
        inv[t] = s
    return [inv[(perm[i] + 1) % n] for i in range(n)]


# ---------------- grid recovery (zero-set partition method) ----------------

def recover_grid(rec, w_row, w_col):
    m = rec['m']
    ws = [int(w, 16) for w in rec['words_hex']]
    roww = [w for w in ws if wgt(w) == w_row]
    colw = [w for w in ws if wgt(w) == w_col]
    assert len(roww) == m // (m - w_row), (len(roww),)
    assert len(colw) == m // (m - w_col), (len(colw),)
    rows = [tuple(sorted(i for i in range(m) if not (w >> i) & 1)) for w in roww]
    cols = [tuple(sorted(i for i in range(m) if not (w >> i) & 1)) for w in colw]
    assert sorted(x for r in rows for x in r) == list(range(m)), 'rows!'
    assert sorted(x for c in cols for x in c) == list(range(m)), 'cols!'
    pos = {}
    for ri, r in enumerate(rows):
        for ci, c in enumerate(cols):
            inter = set(r) & set(c)
            assert len(inter) == 1, (ri, ci)
            pos[(ri, ci)] = inter.pop()
    assert len(set(pos.values())) == m
    return rows, cols, pos


def check_product(rec, nR, nC, pos, A, B, label):
    m = rec['m']
    ws = [int(w, 16) for w in rec['words_hex']]
    perm = [None] * m
    for (r, c), atom in pos.items():
        perm[atom] = r * nC + c
    assert all(p is not None for p in perm)
    src = set(permute_word(w, perm) for w in ws)
    tgt = grid_words(nR, nC, A, B)
    ok = src == tgt
    print(f"  {label}: grid product isomorphism {'PASS' if ok else 'FAIL'}"
          f" (|src|={len(src)} |tgt|={len(tgt)})")
    return ok, perm


# ---------------- main verification ----------------------------------------

def main():
    reextract = '--reextract' in sys.argv
    recs = load_recs(reextract)
    results = {}

    # ===== A. q=809 =====
    print("=== A. q=809: E_5 x E_3 grid + cyclic [15,6,6] {C0,C1,C7} ===")
    rec = recs[809]
    rows, cols, pos = recover_grid(rec, 12, 10)
    print("  A1 zero-set partition (5x3, |T_i cap Q_j|=1): PASS")
    E5, E3 = even_masks(5), even_masks(3)
    okA2, perm_grid = check_product(rec, 5, 3, pos, E5, E3, "A2 K_atom =~ E_5 x E_3")
    results['A2_grid_E5xE3'] = okA2
    # cyclic target: g = (x+1) m1 m7 over GF(16), alpha of order 15
    mul16, alog16 = build_gf2m(4, 0b10011)
    m1 = minpoly(1, mul16, alog16, 15)
    m7 = minpoly(7, mul16, alog16, 15)
    g89 = poly_mul(poly_mul([1, 1], m1), m7)
    tgt89 = cyclic_code(15, g89)
    assert len(tgt89) == 64
    W89 = wdist(tgt89)
    src809 = set(int(w, 16) for w in rec['words_hex'])
    print(f"  A3 cyclic target W = {sorted(W89.items())}"
          f" (K3220 Melas-even class)")
    perm809 = iso_search(src809, tgt89, 15)
    okA3 = perm809 is not None
    print(f"  A3 explicit iso K_atom(809) -> cyclic{{C0,C1,C7}}:"
          f" {'PASS' if okA3 else 'FAIL'} (64 words)")
    results['A3_cyclic15_6'] = okA3
    if okA3:
        pi15 = conjugated_shift(perm809, 15)
        okc = apply_perm(src809, pi15) == src809
        cl = cycle_lengths(pi15)
        print(f"  A3 conjugated shift preserves K_atom: {okc},"
              f" cycle structure {cl}")
        results['A3_15cycle'] = bool(okc and cl == [15])

    # ===== B. q=881 =====
    print("=== B. q=881: E_3 x E_7 grid + CRT cyclic [21,8] ===")
    rec = recs[881]
    rows, cols, pos = recover_grid(rec, 14, 18)
    print("  B1 zero-set partition (3x7): PASS")
    E7 = even_masks(7)
    okB2, _ = check_product(rec, 3, 7, pos, E3, E7, "B2 K_atom =~ E_3 x E_7")
    results['B2_grid_E3xE7'] = okB2
    prod21 = crt_relabel_grid(3, 7, E3, E7)
    okB3 = shift_code(prod21, 21) == prod21
    W21 = wdist(prod21)
    W881 = wdist(set(int(w, 16) for w in rec['words_hex']))
    print(f"  B3 CRT relabel -> cyclic [21,8] shift-invariant: {okB3},"
          f" W matches K_atom(881): {W21 == W881} ({len(prod21)} words)")
    results['B3_cyclic21_8'] = bool(okB3 and W21 == W881)

    # ===== C. q=929 =====
    print("=== C. q=929: E_3 x C grid, C cyclic [31,10,10], CRT [93,12] ===")
    rec = recs[929]
    m = rec['m']
    ws = [int(w, 16) for w in rec['words_hex']]
    w62 = [w for w in ws if wgt(w) == 62]
    assert len(w62) == 3
    rows929 = [sorted(i for i in range(m) if not (w >> i) & 1) for w in w62]
    assert sorted(x for r in rows929 for x in r) == list(range(m))
    print("  C1 weight-62 zero sets partition 93 atoms into 3x31: PASS")
    R0 = rows929[0]
    rexp = {}
    for w in ws:
        r = 0
        for p, c in enumerate(R0):
            if (w >> c) & 1:
                r |= 1 << p
        rexp[r] = rexp.get(r, 0) + 1
    C = sorted(x for x in rexp if wgt(x) % 2 == 0)
    WC = wdist(set(C))
    print(f"  C1 |D|R0| = {len(rexp)} (=2^11), |C| = {len(C)} (=2^10),"
          f" dmin(C) = {min(w for w in WC if w > 0)}")
    results['C1_C_31_10'] = bool(len(rexp) == 2048 and len(C) == 1024)
    # column bijections via weight-30 signatures
    w30 = [w for w in ws if wgt(w) == 30]
    R0s, R1s, R2s = rows929
    sig = [{}, {}, {}]
    for idx, w in enumerate(w30):
        for k, R in enumerate((R0s, R1s, R2s)):
            for u in R:
                if (w >> u) & 1:
                    sig[k].setdefault(u, set()).add(idx)

    def match(sa, sb):
        mapping = {}
        for u, s in sa.items():
            found = [v for v, t in sb.items() if t == s]
            assert len(found) == 1
            mapping[u] = found[0]
        assert len(set(mapping.values())) == len(mapping)
        return mapping
    phi01 = match(sig[0], sig[1])
    phi02 = match(sig[0], sig[2])
    print(f"  C2 column bijections via {len(w30)} wt-30 signatures: PASS")
    perm929 = [None] * m
    for c, u in enumerate(R0s):
        perm929[u] = c
        perm929[phi01[u]] = 31 + c
        perm929[phi02[u]] = 62 + c
    assert all(p is not None for p in perm929)
    src929 = set(ws)
    srcr = set(permute_word(w, perm929) for w in ws)
    tgt929 = grid_words(3, 31, E3, set(C))
    okC2 = srcr == tgt929
    print(f"  C2 K_atom =~ grid(E_3, C): {'PASS' if okC2 else 'FAIL'}"
          f" ({len(srcr)} words)")
    results['C2_grid_E3xC'] = okC2
    # cyclic [31,10] identification of C
    mul32, alog32 = build_gf2m(5, 0b100101)
    cosets = {}
    for e in range(1, 31):
        j = e
        orb = []
        while j not in orb:
            orb.append(j)
            j = (j * 2) % 31
        orb = tuple(sorted(orb))
        cosets[orb[0]] = minpoly(orb[0], mul32, alog32, 31)
    reps = sorted(cosets)
    assert len(reps) == 6
    matches = []
    for combo in combinations(reps, 4):
        g = [1]
        for r in combo:
            g = poly_mul(g, cosets[r])
        g1 = poly_mul(g, [1, 1])
        assert len(g1) - 1 == 21
        if wdist(cyclic_code(31, g1)) == WC:
            matches.append(combo)
    print(f"  C3 cyclic [31,10] candidates matching W(C): {matches}")
    # multiplier equivalence: all matches must be relabels t->a*t of the
    # representative {1,3,7,15}
    gref = [1]
    for r in (1, 3, 7, 15):
        gref = poly_mul(gref, cosets[r])
    gref = poly_mul(gref, [1, 1])
    cref = cyclic_code(31, gref)
    mult_ok = []
    for combo in matches:
        g = [1]
        for r in combo:
            g = poly_mul(g, cosets[r])
        g = poly_mul(g, [1, 1])
        c = cyclic_code(31, g)
        okc = any(relabel_mult(cref, 31, a) == c
                  for a in range(1, 31))
        mult_ok.append(okc)
    print(f"  C3 all matches multiplier-equivalent to {{1,3,7,15}}:"
          f" {all(mult_ok)}")
    results['C3_one_multiplier_class'] = bool(matches and all(mult_ok))
    assert (1, 3, 7, 15) in matches
    gC = gref
    tgtC = cyclic_code(31, gC)
    permC = iso_search(set(C), tgtC, 31)
    okC3 = permC is not None
    print(f"  C3 explicit iso C -> cyclic{{1,3,7,15}}: "
          f"{'PASS' if okC3 else 'FAIL'} (1024 words)")
    results['C3_iso_C_cyclic'] = okC3
    # CRT relabel of the grid, using the cyclic representative tgtC
    # (the extracted C is isomorphic to tgtC via permC but not equal as a
    # set; the composed isomorphism K_atom -> grid(E_3, tgtC) is verified
    # explicitly by applying permC column-wise)
    colmap = [r * 31 + permC[c] for r in range(3) for c in range(31)]
    # colmap index = r*31+c (grid coord) -> r*31 + permC[c]
    src_composed = set(permute_word(w, colmap) for w in srcr)
    tgt93 = grid_words(3, 31, E3, tgtC)
    ok_comp = src_composed == tgt93
    print(f"  C4 composed iso K_atom -> grid(E_3, cyclic C): "
          f"{'PASS' if ok_comp else 'FAIL'} ({len(tgt93)} words)")
    prod93 = crt_relabel_grid(3, 31, E3, tgtC)
    okC4 = shift_code(prod93, 93) == prod93
    W93 = wdist(prod93)
    W929 = wdist(src929)
    print(f"  C4 CRT relabel -> cyclic [93,12] shift-invariant: {okC4},"
          f" W matches K_atom(929): {W93 == W929} ({len(prod93)} words)")
    results['C4_composed_grid_iso'] = ok_comp
    results['C4_cyclic93_12'] = bool(okC4 and W93 == W929)

    # ===== D. q=593 =====
    print("=== D. q=593: cyclic [33,12,10] (hidden 33-cycle) ===")
    rec = recs[593]
    src593 = set(int(w, 16) for w in rec['words_hex'])
    W593 = {int(k): v for k, v in rec['W'].items()}
    x33 = [0] * 34
    x33[0] = 1
    x33[33] = 1
    rest, r = polydiv(x33, [1, 1])
    assert all(x == 0 for x in r)
    rest, r = polydiv(rest, [1, 1, 1])
    assert all(x == 0 for x in r)
    facs = []
    rem = rest[:]
    for t in range(1 << 10, 1 << 11):
        p = [(t >> i) & 1 for i in range(11)]
        if p[0] == 0:
            continue
        if len(facs) == 3:
            break
        qq, rr = polydiv(rem, p)
        if all(x == 0 for x in rr):
            facs.append(p)
            rem, _ = polydiv(rem, p)
    assert len(facs) == 3 and rem == [1]  # quotient exhausted
    x11 = [0] * 12
    x11[0] = 1
    x11[11] = 1
    phi11_idx = [i for i, f in enumerate(facs)
                 if all(x == 0 for x in polydiv(x11, f)[1])]
    assert len(phi11_idx) == 1
    f3 = facs[phi11_idx[0]]
    f1, f2 = [facs[i] for i in range(3) if i != phi11_idx[0]]
    print(f"  D1 x^33+1 = (x+1)(x^2+x+1) f1 f2 f3, f3 = Phi_11:"
          f" PASS (f1,f2 = deg-10 factors of Phi_33)")
    results['D1_factorization'] = True
    cands = {}
    for i, j in combinations(range(3), 2):
        cands[(i, j)] = poly_mul(poly_mul([1, 1], facs[i]), facs[j])
    matchesD = []
    for combo, g in sorted(cands.items()):
        Wg = wdist(cyclic_code(33, g))
        if Wg == W593:
            matchesD.append(combo)
    print(f"  D2 cyclic [33,12] candidates matching W(K_atom(593)): "
          f"{matchesD}")
    results['D2_two_matches'] = bool(len(matchesD) == 2)
    assert len(matchesD) == 2
    gA = cands[matchesD[0]]
    gB = cands[matchesD[1]]
    cA, cB = cyclic_code(33, gA), cyclic_code(33, gB)
    ok5 = relabel_mult(cA, 33, 5) == cB
    ok2 = relabel_mult(cA, 33, 2) == cA
    print(f"  D2 multiplier t->5t maps candidate1 -> candidate2: {ok5};"
          f" t->2t fixes candidate1: {ok2}")
    results['D2_multiplier_equivalent'] = bool(ok5 and ok2)
    perm593 = iso_search(src593, cA, 33)
    okD3 = perm593 is not None
    print(f"  D3 explicit iso K_atom(593) -> cyclic candidate1:"
          f" {'PASS' if okD3 else 'FAIL'} (4096 words)")
    results['D3_iso_cyclic33'] = okD3
    if okD3:
        pi33 = conjugated_shift(perm593, 33)
        okc = apply_perm(src593, pi33) == src593
        cl = cycle_lengths(pi33)
        print(f"  D3 conjugated shift preserves K_atom: {okc},"
              f" cycle structure {cl}")
        results['D3_33cycle'] = bool(okc and cl == [33])

    # ===== summary =====
    print("=== SUMMARY ===")
    allpass = all(results.values())
    for k, v in sorted(results.items()):
        print(f"  {k}: {'PASS' if v else 'FAIL'}")
    print(f"ALL: {'PASS' if allpass else 'FAIL'}")
    out = {'results': results, 'all_pass': allpass,
           'perm_809_cyclic': perm809 if okA3 else None,
           'perm_929_C_cyclic': permC if okC3 else None,
           'perm_593_cyclic': perm593 if okD3 else None}
    with open(os.path.join(OUT, 'newfam_verify.json'), 'w') as f:
        json.dump(out, f, indent=1)
    print('-> ../outputs/newfam_verify.json')
    return 0 if allpass else 1


if __name__ == '__main__':
    sys.exit(main())
