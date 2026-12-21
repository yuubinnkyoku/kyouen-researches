#!/usr/bin/env python3
# indep_hybrid.py — THIRD-system independent verification of K2227
# (moment-constrained exact-accounting residue pigeonhole, budget-1 boards).
#
# Written from scratch for the 0250z long-term-lane xcheck. Structurally
# different from BOTH published implementations:
#   * published JS modpigeon_b1.mjs: ascending DFS over residues with a
#     precomputed reachability DP; triple counts by closed-form case
#     enumeration over residue triples (a<=b<=d with multiplicities).
#   * published Python verify_modpigeon_b1.py: recursion (full or DP-pruned)
#     with triple counts by element expansion + itertools.combinations.
#   * THIS file: meet-in-the-middle dictionary join over residue halves
#     (no reachability DP, no DFS), triple counts by Newton's identity
#       6*tri = f^3 - 3*f*g + h   (cyclic convolution in Z[x]/(x^q-1)),
#     with f = sum_r c_r x^r, g = sum_r c_r x^{2r}, h = sum_r c_r x^{3r},
#     vectorized with numpy over whole candidate batches.
#
# Moment candidates are recomputed from the paper lemma (independently
# re-derived during this xcheck):
#   sum(u) = S*k(k-3)/2 for the unique injection-complement triple u,
#   D/2 * sum(t^2) = n(n+1)(2n+1)/3 + S^2*[k^2(k-3)^2/4 - (k-2)],
#   D = k^2-5k+8, |S| <= 6n/(k(k-3)), parity sum(t^2) = S (mod 2).
#
# Both signs of S are enumerated (the published scanners use the negation
# symmetry WLOG S>=0; we check both and verify the reversal bijection gives
# equal counts — an internal consistency check the published set lacks).
import sys
from itertools import combinations

def n_max(k):
    C3 = k*(k-1)*(k-2)//6
    return (C3 + k - 1)//2

def moment_cands(k, n):
    """(S, sumsq) integer candidates, S>=0. Own re-derivation."""
    D = k*k - 5*k + 8
    A = k*k*(k-3)*(k-3)//4 - (k-2)
    N = n*(n+1)*(2*n+1)//3          # n(n+1)(2n+1)/3  (always integer)
    Smax = (6*n)//((k)*(k-3))
    out = []
    for S in range(0, Smax+1):
        # D/2*sumsq = N + S^2*A  =>  sumsq = 2*(N + S^2*A)/D
        num = 2*(N + S*S*A)
        if num % D == 0:
            sq = num // D
            if sq % 2 == S % 2:     # t^2 = t (mod 2)
                out.append((S, sq))
    return out

def board_counts(n, q):
    B = [0]*q
    for p in range(-n, n+1):
        B[p % q] += 1
    return B

def half_vectors(qlo, qhi, cap_list, k):
    """All (c_qlo..c_qhi-1) with sum<=k, capped. Returns list of tuples."""
    width = qhi - qlo
    res = []
    def rec(i, rem, cur):
        if i == width:
            res.append(tuple(cur))
            return
        for v in range(min(rem, cap_list[i])+1):
            cur.append(v)
            rec(i+1, rem-v, cur)
            cur.pop()
    rec(0, k, [])
    return res

def half_key(vec, qlo, q, sgn=+1):
    """(cnt, sum mod q, sqsum mod q) of a half-vector placed at residues qlo.."""
    cnt = 0; sm = 0; sqm = 0
    for i, v in enumerate(vec):
        r = (sgn*(qlo+i)) % q if sgn < 0 else (qlo+i) % q
        cnt += v; sm = (sm + v*r) % q; sqm = (sqm + v*r*r) % q
    return cnt, sm, sqm

def tri_newton(c, q):
    """3-subset sum-residue counts via Newton's identity with Kronecker
    substitution: 6*tri = f^3 - 3*f*g + h in Z[x]/(x^q-1), where
    f = sum c_r x^r, g = sum c_r x^{2r}, h = sum c_r x^{3r}.
    Polynomials are packed into big integers (base 2^40) and multiplied
    with Python's native bigint arithmetic (exact)."""
    SH = 40
    # accumulate folded coefficient arrays first (OR-packing would silently
    # drop mass when two residues fold onto the same exponent)
    fa = [0]*q; ga = [0]*q; ha = [0]*q
    for r in range(q):
        v = c[r]
        if v:
            fa[r] += v
            ga[(2*r) % q] += v
            ha[(3*r) % q] += v
    f = 0; g = 0; h = 0
    for r in range(q):
        if fa[r]: f |= fa[r] << (SH*r)
        if ga[r]: g |= ga[r] << (SH*r)
        if ha[r]: h |= ha[r] << (SH*r)
    # NOTE: g,h above are already REDUCED mod x^q-1 (exponents folded).
    # For the cyclic product we need: fold(lin(f*g)) etc. Since g,h are
    # folded, linear convolution of f (deg<q) with folded g (deg<q) gives
    # deg<2q; folding once yields the cyclic product. f^3: square then fold
    # is NOT the same as cube-then-fold, so compute f^2, fold to cyclic
    # f2c, then multiply by f and fold once more.
    def pack_fold(mult, q):
        # unpack linear convolution result (base SH, up to 2q coefficients)
        out = [0]*q
        for s in range(2*q-1):
            coef = (mult >> (SH*s)) & ((1 << SH) - 1)
            if coef:
                out[s % q] += coef
        return out
    f2lin = f*f
    f2c = pack_fold(f2lin, q)          # cyclic f^2
    f2p = 0
    for r in range(q):
        if f2c[r]: f2p |= f2c[r] << (SH*r)
    f3 = pack_fold(f2p*f, q)           # cyclic f^3
    fg = pack_fold(f*g, q)             # cyclic f*g  (g already folded)
    tri6 = [f3[s] - 3*fg[s] for s in range(q)]
    for r in range(q):
        if c[r]:
            tri6[(3*r) % q] += 2*c[r]   # + 2*p_3  (Newton: 6e3 = p1^3 - 3p1p2 + 2p3)
    for s in range(q):
        assert tri6[s] % 6 == 0, "Newton identity non-integer"
        assert tri6[s] >= 0, "negative triple count"
    return [t//6 for t in tri6]

def count_feasible_mitm(k, n, q, S, sq, want_witness=False):
    """MITM enumeration of distributions passing moments for candidate (S,sq),
    then exact-accounting check via tri_newton. Returns (count, witness_list)."""
    B = board_counts(n, q)
    assert sum(B) - k == k*(k-1)*(k-2)//6 - 1, "not budget-1"
    half = q//2
    Avecs = half_vectors(0, half, B[:half], k)
    Bvecs = half_vectors(half, q, B[half:], k)
    # index A-half by (cnt, sum mod q, sqsum mod q)
    idxA = {}
    for v in Avecs:
        idxA.setdefault(half_key(v, 0, q), []).append(v)
    su = (S * k * (k-3) // 2) % q
    Smod = S % q; sqmod = sq % q
    cnt = 0; wits = []
    for vb in Bvecs:
        cb, smb, sqb = half_key(vb, half, q)
        key = (k-cb, (Smod-smb) % q, (sqmod-sqb) % q)
        for va in idxA.get(key, ()):
            c = va + vb
            tri = tri_newton(c, q)
            ok = True
            for s in range(q):
                rs = (q-s) % q
                want = B[rs] - c[rs] + (1 if s == su else 0)
                if tri[s] != want:
                    ok = False; break
            if ok:
                cnt += 1
                if want_witness: wits.append(list(c))
    return cnt, wits

def sweep(k, n, qmax, published_counts=None):
    cands = moment_cands(k, n)
    print(f"# indep: k={k} n={n} q=2..{qmax}  S-cands(S>=0)={cands}")
    if not cands:
        print(f"RESULT: k={k} n={n}: KILLED by moment integrality")
        return
    for q in range(2, qmax+1):
        tot = 0; wits = []; asym = []
        for (S, sq) in cands:
            cp, wp = count_feasible_mitm(k, n, q, S, sq, want_witness=True)
            tot += cp
            wits.extend((S, x) for x in wp)
            if S != 0:
                cm, _ = count_feasible_mitm(k, n, q, -S, sq)
                tot += cm
                if cp != cm: asym.append((S, cp, cm))
        line = f"q={q}: indep feasible (+/-S summed) = {tot}"
        if asym: line += f"  *** +/-S ASYMMETRY {asym} ***"
        print(line)
        if published_counts is not None and q in published_counts:
            exp = published_counts[q]
            print(f"    published(JS) = {exp}  -> {'MATCH' if exp==tot else '*** MISMATCH ***'}")
        if tot == 0:
            print(f"RESULT: k={k} n={n}: indep KILL at q={q}")
            return
    print(f"RESULT: k={k} n={n}: indep survives q=2..{qmax}")

# ---------- 1. real saturated 4-sets on board(3): integer-level ----------
print("=== sanity: real saturated 4-sets on board(3) ===")
board3 = list(range(-3, 4))
real_T = [(-3,-2,-1,3), (-3,-2,1,2), (-3,-1,1,2)]
from itertools import combinations
for T in real_T:
    k = 4; n = 3
    S = sum(T); sq = sum(t*t for t in T)
    ext = [p for p in board3 if p not in T]
    triples = list(combinations(T, 3))
    # unused triple over ALL injections
    blocks = {p: [t for t in triples if sum(t) == -p] for p in ext}
    unused_sums = set()
    def inject(items, used=()):
        if not items:
            yield used; return
        p, rest = items[0], items[1:]
        for t in blocks[p]:
            if t not in used:
                yield from inject(rest, used + (t,))
    ninj = 0
    for inj in inject(sorted(ext)):
        ninj += 1
        unused = [t for t in triples if t not in inj]
        assert len(unused) == 1
        unused_sums.add(sum(unused[0]))
    exp = S*k*(k-3)//2
    ok1 = unused_sums == {exp}
    # distribution-level membership in my feasible sets, all q
    bad = []
    for q in range(2, 13):
        B = board_counts(n, q)
        c = [0]*q
        for t in T: c[t % q] += 1
        # integer-level exact accounting
        tri = [0]*q
        for a,b,d in combinations(T,3):
            tri[sum((a,b,d))%q] += 1
        su = exp % q
        oka = all(tri[s] == B[(q-s)%q]-c[(q-s)%q] + (1 if s==su else 0) for s in range(q))
        # membership: my MITM must find this distribution among feasible
        cnt, wit = count_feasible_mitm(k, n, q, S, sq, want_witness=True)
        memb = list(c) in [list(x) for x in wit]
        if not (oka and memb): bad.append((q, oka, memb))
    print(f"T={T}: injections={ninj} unused-sums={sorted(unused_sums)}=={exp}:{ok1}, "
          f"integer-accounting+membership all q=2..12: {'PASS' if not bad else 'FAIL '+str(bad)}")

# ---------- 2. six claimed kills + positive control, full q-sweep ----------
print("=== six kill boards + positive control (published JS counts in parens) ===")
pub = {
  8:  {2:6,3:2,4:9,5:2,6:2,7:2,8:0},
  11: {2:1,3:1,4:0},
  12: {2:1,3:0},
  16: {2:1,3:1,4:5,5:1,6:1,7:1,8:5,9:1,10:1,11:0},
  19: {2:1,3:1,4:0},
  28: {2:0},
  4:  {2:7,3:5,4:5,5:4,6:7,7:4,8:3},
}
sweep(8,  n_max(8),  8, pub[8])
sweep(11, n_max(11), 4, pub[11])
sweep(12, n_max(12), 3, pub[12])
sweep(16, n_max(16), 11, pub[16])
sweep(19, n_max(19), 4, pub[19])
sweep(28, n_max(28), 2, pub[28])
sweep(4,  3,         8, pub[4])   # positive control: n_max(4)=3

# ---------- 3. (16,287) q=10 witness distribution cross-identity ----------
print("=== (16,287) q=10 witness distribution ===")
c, w = count_feasible_mitm(16, n_max(16), 10, 0, 172200, want_witness=True)
print(f"indep count={c} witness={list(w[0]) if w else None} (published JS: [2,1,1,2,2,2,2,2,1,1])")

# ---------- 4. +/-S reversal-bijection internal consistency ----------
print("=== +/-S count equality (reversal bijection) ===")
for (k, S, sq, q) in [(11, 3, 12539, 2), (11, 3, 12539, 3), (19, 3, 586373, 2), (19, 3, 586373, 3), (28, 1, 9211801, 2)]:
    cp, _ = count_feasible_mitm(k, n_max(k), q, S, sq)
    cm, _ = count_feasible_mitm(k, n_max(k), q, -S, sq)
    print(f"k={k} q={q} S=+{S}:{cp}  S=-{S}:{cm}  equal:{cp==cm}")
print("# indep_hybrid done")
