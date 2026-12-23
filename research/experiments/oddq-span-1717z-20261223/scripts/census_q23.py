"""
q = 23 point-side census via the class collapse (K3067 Thm A), unconditional.

Method (no appeal to (Span) or C'; both are separately verified):
  1. y-MITM over {0,1,2}^{24} against the full (a)-system
     (2 spread rows + 23 profile rows + the implied total row, packed
     8 bits/row into big ints): exact count of valid y per m.
     Check: counts == #{t in {0,1,2}^{12} : sum t = m} (with Thm B(i)
     -- proved for all odd q -- this equality of sizes forces
     valid-y = t-family exactly; unconditional census).
  2. Sign counting per mixed-pair set M (2^12 - 1 nonempty subsets of
     the 12 quadric pairs): the z-system rows (12 asymmetric reps)
     with forced signs z_i = +-1 on the 2|M| classes of M; meet in the
     middle over sign halves. signcount(M) depends only on M.
     C' verification: signcount(M) = 0 for all M != empty.
  3. census[m] = sum_M C(12-|M|, (m-|M|)/2) * signcount(M)
     (t_P = 1 on M, t in {0,2} elsewhere, sum = m).
     Compare with C(12, m/2) (the K1822 closed form).
  4. z-rank: exact rational rank of the 12 x 24 Delta-matrix (C1).

Outputs: outputs/census_q23.json (+ stdout log).
"""
import sys
import json
import time
from collections import defaultdict
from math import comb

sys.path.insert(0, 'scripts')
from oddq_norm_model import labels_and_nmat, verify_cmat, GF4
from oddq_norm_model_fast import build_geometry_fast as build_geometry
from oddq_census_q19 import apply_patch, structure

q = 23
t0 = time.time()
F0 = GF4(q)
apply_patch(F0)
G = build_geometry(q, verbose=True)
orb_label, nmat, Klog = labels_and_nmat(G)
verify_cmat(G, nmat)
st = structure(q, G, orb_label, nmat, Klog, do_B5=False, verbose=True)
n_po = 2 * (q + 1)
ncls = q + 1
lab2orb = {l: o for o, l in enumerate(orb_label)}
line_img = st['line_img']; spread = st['spread']
mpairs = st['twin_pairs'] + st['asym_pairs']
asym = st['asym_pairs']
h = ncls // 2
assert len(mpairs) == q and len(asym) == h
print(f"geometry+structure {time.time()-t0:.1f}s, d={st['d']}, "
      f"twin={len(st['twin_pairs'])} asym={len(asym)}", flush=True)

def profile(j, i):
    return nmat[lab2orb[i]][j] + nmat[lab2orb[(i + q + 1) % n_po]][j]

# ---- (a)-system rows: 2 spread + q profile + 1 total = 26 rows
NROW = 2 + q + 1
def colvec(i):
    c = [1 if i % 2 == 0 else 0, 1 if i % 2 == 1 else 0]
    c += [profile(j, i) for (a, b) in mpairs for j in (a,)][:q]
    c.append(1)
    return c
cols = [colvec(i) for i in range(ncls)]
assert all(len(c) == NROW for c in cols)
# pack: byte r = row r
def pack(vec):
    v = 0
    for r, x in enumerate(vec):
        v |= x << (8 * r)
    return v
packed_cols = [pack(c) for c in cols]

def target(m):
    v = [m, m] + [2 * m] * (q + 1)
    return pack(v)

half = ncls // 2
def build_half(cols_):
    d = {0: 1}
    for cv in cols_:
        nd = defaultdict(int)
        for vec, cnt in d.items():
            nd[vec] += cnt
            nd[vec + cv] += cnt
            nd[vec + 2 * cv] += cnt
        d = dict(nd)
    return d
tA = time.time()
A = build_half(packed_cols[:half])
B = build_half(packed_cols[half:])
print(f"y-MITM halves {time.time()-tA:.1f}s, |A|={len(A)} |B|={len(B)}",
      flush=True)

tM = time.time()
counts = [0] * (n_po + 1)
targets = [target(m) for m in range(n_po + 1)]
for vecB, cB in B.items():
    vb = vecB.to_bytes(NROW, 'little')
    mx_s = max(vb[0], vb[1])
    mx_p = max(vb[2:])
    for m in range(n_po + 1):
        if m < mx_s or 2 * m < mx_p:
            continue
        cA = A.get(targets[m] - vecB)
        if cA:
            counts[m] += cA * cB
print(f"y-MITM match {time.time()-tM:.1f}s", flush=True)

# expected valid-y counts if valid-y = t-family: #{t in {0,1,2}^h : sum = m}
tfam = [0] * (n_po + 1)
for m0 in range(3):
    pass
dp = [1] + [0] * (2 * h)
for _ in range(h):
    ndp = [0] * (2 * h + 1)
    for s0, c0 in enumerate(dp):
        if c0:
            ndp[s0] += c0
            ndp[s0 + 1] += c0
            ndp[s0 + 2] += c0
    dp = ndp
tfam = dp  # tfam[m] = #{t : sum = m}, m <= 2h = q
y_ok = all(counts[m] == tfam[m] for m in range(2 * h + 1)) and \
    all(counts[m] == 0 for m in range(2 * h + 1, n_po + 1))
print(f"valid-y per m == t-family counts: {y_ok} "
      f"(total valid y = {sum(counts)})", flush=True)

# ---- z-system: Delta rows for the h asymmetric reps
Delta = []
for (a, b) in asym:
    Delta.append([nmat[lab2orb[i]][a] - nmat[lab2orb[(i + q + 1) % n_po]][a]
                  for i in range(ncls)])
# exact rational rank of the h x ncls Delta matrix (C1: full row rank)
def exact_rank(mat):
    import copy
    A_ = [row[:] for row in mat]
    rows = len(A_); cols_ = len(A_[0])
    r = 0
    for c in range(cols_):
        piv = None
        for rr in range(r, rows):
            if A_[rr][c] != 0:
                piv = rr; break
        if piv is None:
            continue
        A_[r], A_[piv] = A_[piv], A_[r]
        pv = A_[r][c]
        for rr in range(rows):
            if rr != r and A_[rr][c] != 0:
                f = A_[rr][c]
                A_[rr] = [f * x - pv * y for x, y in zip(A_[rr], A_[r])]
        # reduce pivot row content
        g = 0
        from math import gcd
        for x in A_[r]:
            g = gcd(g, abs(x))
        if g:
            A_[r] = [x // g for x in A_[r]]
        r += 1
        if r == rows:
            break
    return r
zrank = exact_rank(Delta)
print(f"z-rank (exact) = {zrank} (full row rank: {zrank == h})", flush=True)

# ---- sign counting per mixed-pair set M
pair_reps = sorted({min(i, (st['d'] - i) % ncls) for i in range(ncls)})
assert len(pair_reps) == h
pair_classes = {rep: [rep, (st['d'] - rep) % ncls] for rep in pair_reps}

def signcount(M):
    """# sign assignments z: classes(M) -> +-1 with sum z_i Delta_j(i) = 0
    for all h asymmetric rows (others z = 0). MITM over class halves."""
    K = [ci for rep in M for ci in pair_classes[rep]]
    k = len(K)
    if k == 0:
        return 1
    K1 = K[:k // 2]; K2 = K[k // 2:]
    d = defaultdict(int)
    for mask in range(1 << len(K1)):
        part = [0] * h
        for b0, ci in enumerate(K1):
            if mask >> b0 & 1:
                for j in range(h):
                    part[j] += Delta[j][ci]
            else:
                for j in range(h):
                    part[j] -= Delta[j][ci]
        d[tuple(part)] += 1
    tot = 0
    for mask in range(1 << len(K2)):
        part = [0] * h
        for b0, ci in enumerate(K2):
            if mask >> b0 & 1:
                for j in range(h):
                    part[j] += Delta[j][ci]
            else:
                for j in range(h):
                    part[j] -= Delta[j][ci]
        tot += d.get(tuple(-x for x in part), 0)
    return tot

tS = time.time()
sign_by_size = defaultdict(lambda: [0, 0])  # |M| -> [sets with 0, nonzero]
signcount_cache = {}
for mask in range(1, 1 << h):
    M = [pair_reps[b0] for b0 in range(h) if mask >> b0 & 1]
    sc = signcount(M)
    signcount_cache[mask] = sc
    sign_by_size[len(M)][0 if sc == 0 else 1] += 1
print(f"sign counting all {2**h - 1} mixed sets {time.time()-tS:.1f}s; "
      f"nonzero signcounts: "
      f"{ {k: v[1] for k, v in sign_by_size.items() if v[1]} }", flush=True)
cprime = all(v[1] == 0 for v in sign_by_size.values())
print(f"C' at q=23 (all mixed sets killed): {cprime}", flush=True)

# ---- census
census = [0] * (n_po + 1)
for mask in range(1 << h):
    k = bin(mask).count('1')
    sc = signcount_cache.get(mask, 1)
    if sc == 0:
        continue
    for m in range(k, 2 * h + 1):
        rem = m - k
        if rem % 2:
            continue
        w = rem // 2
        if 0 <= w <= h - k:
            census[m] += comb(h - k, w) * sc
expected = [comb(h, m // 2) if m % 2 == 0 and m <= 2 * h else 0
            for m in range(n_po + 1)]
match = census == expected
print(f"census q=23 point side: {census[:2*h+1]}", flush=True)
print(f"expected C({h}, m/2):  {expected[:2*h+1]}", flush=True)
print(f"MATCH: {match}", flush=True)

out = {
    'q': 23,
    'method': 'class collapse (K3067 Thm A): y-MITM over {0,1,2}^24 '
              '+ sign counting per mixed-pair set',
    'y_mitm_valid_y_per_m': counts,
    'y_mitm_total': sum(counts),
    't_family_counts_per_m': tfam,
    'valid_y_equals_tfamily_counts': y_ok,
    'z_rank_exact': zrank,
    'z_rank_full': zrank == h,
    'cprime_all_mixed_killed': cprime,
    'nonzero_signcount_sets': {str(k): v[1] for k, v in sign_by_size.items()},
    'census_point': census,
    'expected_C_h_m2': expected,
    'match': match,
    'elapsed_s': round(time.time() - t0, 1),
}
with open('outputs/census_q23.json', 'w') as f:
    json.dump(out, f, indent=1)
print(f"done {time.time()-t0:.1f}s; ALL PASS: "
      f"{y_ok and cprime and match and zrank == h}", flush=True)
