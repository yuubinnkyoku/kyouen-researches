"""
Character-form reduction checks for the line-side classification (CL).

Context (K3071 + the line-side dual collapse, notes/line-collapse.md):
the line-side y-system on the non-spread M-pairs (bijected with GF(q) via
t, K3071 Thm 4.1) reduces to

    S(t_P) = rho_P   for the h = (q+1)/2 quadric-pair values t_P,
    S(t) = sum_{t' in GF(q)} y(t') * chi_q(t - t'),   y in {0,1,2}^q,

plus the sum condition sum y + (y_s0 + y_s1)/2 = 2m.  The rho_P are 0
(spread (0,0)/(2,2)) or +-1 (spread (2,0)/(0,2), sign from eps_P and class
parity).  This script verifies the linear-algebra backbone of that
reduction, with the exact same field model as the kit (oddq_norm_model):

  R1  rank C = h for C[P, t'] = chi_q(t_P - t')  (h x q matrix):
      evaluation at the h pair values is injective on
      V = span{ t' -> chi(t - t') }, so S is uniquely determined by rho.
  R2  rank of the q x q matrix F[t, t'] = chi_q(t - t') is exactly
      q - 1: the character translates span the whole sum-zero hyperplane,
      so the transform y -> S has kernel EXACTLY the constant vectors
      (S determines y up to one additive constant; the box constraint
      then pins the constant).
  R3  {y in {0,1,2}^q : C y = 0} = {all-0, all-1, all-2}  (exact MITM).
      This is the rho = 0 case of conjecture CL: only trivial solutions,
      i.e. the kernel of C contains no non-constant box vector.
  R4  sanity: each row of C and of F sums to 0 (constants lie in ker C),
      and the t_P set computed from the closed formula has exactly h
      distinct values in GF(q).

Usage:  python3 scripts/char_rank.py 3 5 7 11 13 17 19 23 [29 31]
MITM (R3) is run for q <= 23 only (3^q enumeration halves).
"""
import sys
import json
import time
from fractions import Fraction

sys.path.insert(0, 'scripts')
from oddq_norm_model import build


def chi(q, x):
    x %= q
    if x == 0:
        return 0
    return 1 if pow(x, (q - 1) // 2, q) == 1 else -1


def tP_values(q, M):
    """Closed-form t_P set (K3071 T3): t_P = -(m^2/2)(s_P + mu/s_P), over all
    q+1 classes; the set must have exactly h = (q+1)/2 distinct values."""
    F = M['F']
    g2 = M['g2']
    tau = M['tau']
    fadd, fsub = M['fadd'], M['fsub']
    tau_K = F._pow(g2, (q + 1) // 2)
    kappa = F.mul(tau_K, tau_K)
    beta = F.mul(tau, tau)
    mu = F._pow(beta, q - 1)
    m2 = F.mul(beta, kappa)
    inv2 = (q + 1) // 2
    h = (q + 1) // 2
    vals = []
    for i in range(q + 1):
        uc = (i + h) % (q + 1)
        c = F._pow(g2, uc)
        sP = F._pow(c, q - 1)
        a = F.mul(m2, sP)
        b = F.mul(F.frob(m2), F.inv(sP))
        sm = fadd(a, b)
        assert F.frob(sm) == sm and sm < q, "t_P must lie in GF(q)"
        vals.append(((q - sm) % q * inv2) % q)
    return vals


def exact_rank(mat):
    """Exact rank over Q of a list-of-lists int matrix, Fraction Gaussian."""
    rows = [[Fraction(v) for v in r] for r in mat]
    nr = len(rows)
    nc = len(rows[0]) if nr else 0
    r = 0
    for c in range(nc):
        piv = next((i for i in range(r, nr) if rows[i][c] != 0), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        pv = rows[r][c]
        for i in range(r + 1, nr):
            f = rows[i][c] / pv
            if f:
                for j in range(c, nc):
                    rows[i][j] -= f * rows[r][j]
        r += 1
        if r == nr:
            break
    return r


def mitm_kernel_box(C, q):
    """All y in {0,1,2}^q with C y = 0, by meet-in-the-middle.
    Memory-light: the A half stores only counts per signature vector;
    on a B-side hit the A-side assignments matching that signature are
    re-enumerated (hits are expected to be extremely rare).
    Returns list of solution tuples."""
    h = len(C)
    nA = (q + 1) // 2
    colsA = [[C[p][t] for p in range(h)] for t in range(nA)]
    colsB = [[C[p][t] for p in range(h)] for t in range(nA, q)]
    half = {}

    def recA(idx, vec, store):
        if idx == nA:
            if store is None:
                half[vec] = half.get(vec, 0) + 1
            elif vec == store['key']:
                store['found'].append(tuple(store['assign']))
            return
        col = colsA[idx]
        for v in (0, 1, 2):
            if store is not None:
                store['assign'].append(v)
            recA(idx + 1, tuple(a + v * b for a, b in zip(vec, col)), store)
            if store is not None:
                store['assign'].pop()

    recA(0, tuple([0] * h), None)

    hits = []

    def recB(idx, vec, assign):
        if idx == q - nA:
            key = tuple(-a for a in vec)
            if key in half:
                hits.append((key, tuple(assign)))
            return
        col = colsB[idx]
        for v in (0, 1, 2):
            recB(idx + 1, tuple(a + v * b for a, b in zip(vec, col)),
                 assign + [v])

    recB(0, tuple([0] * h), [])
    sols = []
    for key, yB in hits:
        store = {'key': key, 'assign': [], 'found': []}
        recA(0, tuple([0] * h), store)
        for yA in store['found']:
            sols.append(yA + yB)
    return sols


def run(q, do_mitm):
    t0 = time.time()
    M = build(q, verbose=False)
    F = M['F']
    h = (q + 1) // 2
    vals = tP_values(q, M)
    tset = sorted(set(vals))
    res = {'q': q, 'h': h}
    res['R4_tP_distinct_h'] = (len(tset) == h)
    res['R4_tP_in_GFq'] = all(0 <= v < q for v in tset)
    # C: h x q, rows = pair values, cols = t' in GF(q)
    C = [[chi(q, (tp - tp2) % q) for tp2 in range(q)] for tp in tset]
    res['R4_row_sums_zero'] = all(sum(r) == 0 for r in C)
    res['R1_rank_C_equals_h'] = (exact_rank(C) == h)
    # F: q x q
    Fm = [[chi(q, (a - b) % q) for b in range(q)] for a in range(q)]
    res['R4_F_row_sums_zero'] = all(sum(r) == 0 for r in Fm)
    rF = exact_rank(Fm)
    res['R2_rank_F_equals_q_minus_1'] = (rF == q - 1)
    res['R2_rank_F'] = rF
    if do_mitm:
        sols = mitm_kernel_box(C, q)
        consts = [(0,) * q, (1,) * q, (2,) * q]
        res['R3_kernel_box_solutions'] = sorted(sols) == sorted(consts)
        res['R3_num_solutions'] = len(sols)
    res['elapsed_s'] = round(time.time() - t0, 1)
    ok = all(v for k, v in res.items() if k.startswith(('R1', 'R2', 'R3', 'R4')))
    res['ALL_PASS'] = ok
    return res


def main():
    primes = [int(a) for a in sys.argv[1:]] or [3, 5, 7, 11, 13, 17, 19, 23]
    out = {}
    allpass = True
    for q in primes:
        do_mitm = q <= 23
        r = run(q, do_mitm)
        out[str(q)] = r
        allpass &= r['ALL_PASS']
        mtm = (f", kernel-box sols={r['R3_num_solutions']} "
               f"only-constants={r['R3_kernel_box_solutions']}"
               ) if do_mitm else " (MITM skipped)"
        print(f"q={q}: rank C=h {r['R1_rank_C_equals_h']}, rank F=q-1 "
              f"{r['R2_rank_F_equals_q_minus_1']} ({r['R2_rank_F']}), tP distinct {r['R4_tP_distinct_h']}"
              f"{mtm}  [{r['elapsed_s']}s]", flush=True)
    out['ALL_PASS'] = allpass
    print("ALL_PASS" if allpass else "FAIL", flush=True)
    with open('outputs/char_rank.json', 'w') as f:
        json.dump(out, f, indent=1)


if __name__ == '__main__':
    main()
