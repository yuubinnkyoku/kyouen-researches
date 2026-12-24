"""P2' law summary (K3207): f(S) = 0 <=> h/3 is an odd prime.

Extends the published GF(2) functional table (1550z, 8 primes) with
q=47, 53 (0630z extraction data, never run through the GF(2)/TAU
probes before) and q=83, 89 (1730z), completing ALL 12 primes
q <= 89 with 3 | h (q = 5 mod 6).

Findings:
  - q=53: SECOND P2 counterexample (f(S)=1 vs pinned |S_r|-1 = 8 = 0
    mod 2), the first from the dim-0 side. TS1 fails (g(S)=0) and
    TS3 fails (single M-tau row A_j = 2 mod 4 while dim = 0), so
    TS3 is now falsified from BOTH sides (q=53 dim-0 false positive,
    q=89 dim>0 false negative).
  - Empirical law P2' (12/12): f(S) = 0  <=>  h/3 = (q+1)/6 is an
    odd prime.  The old P2 (f(S) = |S_r|-1 mod 2) agrees with P2'
    unless h/3 is odd and non-prime (h/3 in {1, 9, 15, ...}), which
    is exactly the P2 failure set {q=5, 53, 89}.
  - TS1 constant classification: g(S) = 2 iff h/3 is even or an odd
    prime; g(S) = 0 iff h/3 is odd non-prime (unifies the q=5
    "anomaly" with the q=53/89 failures).

Checks:
  L1: per prime, f(S) == [h/3 not an odd prime]  (12/12)
  L2: per prime, old P2 verdict == [h/3 even or odd prime]
  L3: P1 parity factorization (all S-row / M-row counts same parity)
  L4: P3 dim flip f(M)-f(S) = [dim=0]
  L5: G3 identity A_j = |M| - 2 cnt (mod 4) on S and M sample rows
"""
import sys, os, json
sys.path.insert(0, 'scripts')
from cprime_shadow_kernel import build_Efull, gf2_kernel

DATA_DIRS = ['data', 'outputs', '.']


def find(name):
    for dd in DATA_DIRS:
        if os.path.exists(os.path.join(dd, name)):
            return os.path.join(dd, name)
    raise FileNotFoundError(name)


def load_q(q):
    for f in ['cprime_small.json', 'cprime_big.json', 'ext_seq.json',
              'cprime_data_q59.json', 'cprime_data_q71.json',
              'cprime_data_q67.json', 'cprime_data_q83.json',
              'cprime_data_q89.json', 'cprime_data_q47.json',
              'cprime_data_q53.json']:
        d = json.load(open(find(f)))
        if isinstance(d, list):
            for x in d:
                if x['q'] == q:
                    return x
        elif d.get('q') == q:
            return d
    raise KeyError(q)


def is_odd_prime(n):
    if n < 3 or n % 2 == 0:
        return False
    p = 3
    while p * p <= n:
        if n % p == 0:
            return False
        p += 2
    return True


def check(q):
    D = load_q(q)
    h = D['h']; d = D['d']
    E, pairs, u = build_Efull(D)
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                     for i in range(1, h)]
    dim = len(gf2_kernel(B, h))
    typ = lambda P: 'S' if P % 3 == (d - P) % 3 else 'M'
    Mset = [i for i, P in enumerate(pairs) if typ(P) == 'M']
    Sset = [i for i, P in enumerate(pairs) if typ(P) == 'S']
    taus = [r['tau'] for r in D['rows']]
    rows_S = [j for j in range(h) if typ(taus[j]) == 'S']
    rows_M = [j for j in range(h) if typ(taus[j]) == 'M']
    cntS = sorted({sum(1 for i in Mset if E[j][i] == -1) for j in rows_S})
    cntM = sorted({sum(1 for i in Mset if E[j][i] == -1) for j in rows_M})
    fS = cntS[0] % 2
    fM = cntM[0] % 2
    Sr = len(Sset); Msz = len(Mset)
    # L3: parity constant on each class
    l3 = (len({c % 2 for c in cntS}) == 1 and
          len({c % 2 for c in cntM}) == 1)
    # L5: G3 identity on all S and M rows
    l5 = True
    for j in rows_S + rows_M:
        A = sum(E[j][i] for i in Mset)
        cnt = sum(1 for i in Mset if E[j][i] == -1)
        if A % 4 != (Msz - 2 * cnt) % 4:
            l5 = False
    law = is_odd_prime(Sr)
    return {
        'q': q, 'h': h, 'h_over_3': Sr, 'dim_ker_B': dim,
        'h_over_3_odd_prime': law, 'f_S': fS, 'f_M': fM,
        'L1_law': fS == (0 if law else 1),
        'L2_oldP2': fS == (Sr - 1) % 2,
        'L2_oldP2_agrees_P2prime': law or Sr % 2 == 0 or fS == (Sr - 1) % 2,
        'M_size': Msz, 'M_mod4': Msz % 4,
        'g_S': (Msz - 2 * fS) % 4, 'g_M': (Msz - 2 * fM) % 4,
        'TS1_holds': (Msz - 2 * fS) % 4 == 2,
        'TS3_holds': ((Msz - 2 * fM) % 4 == 2) == (dim > 0),
        'cntS_values': cntS, 'cntM_values': cntM,
        'L3_parity_factorization': l3, 'L4_dim_flip': (fM - fS) % 2 == (1 if dim == 0 else 0),
        'L5_G3_identity': l5,
    }


QS = [5, 11, 17, 23, 29, 41, 47, 53, 59, 71, 83, 89]
res = [check(q) for q in QS]
allpass = {
    'L1_all': all(r['L1_law'] for r in res),
    'L2_oldP2_failures': [r['q'] for r in res if not r['L2_oldP2']],
    'L3_all': all(r['L3_parity_factorization'] for r in res),
    'L4_all': all(r['L4_dim_flip'] for r in res),
    'L5_all': all(r['L5_G3_identity'] for r in res),
    'TS1_failures': [r['q'] for r in res if not r['TS1_holds']],
    'TS3_failures': [r['q'] for r in res if not r['TS3_holds']],
    'n_primes': len(QS),
    'note': 'P2\' law: f(S)=0 <=> h/3 odd prime; old P2 fails exactly '
            'when h/3 is odd non-prime (q=5:1, 53:9, 89:15); '
            'predictions: q=101 (h/3=17) f(S)=0, q=107 (h/3=18) f(S)=1, '
            'q=149 (h/3=25) f(S)=1 vs old pinned 0 (next discriminating '
            'test), q=197 (h/3=33) f(S)=1 vs pinned 0',
}
print(json.dumps(allpass, indent=1))
out = 'outputs/p2prime_table.json'
json.dump({'per_prime': res, 'ALL': allpass}, open(out, 'w'), indent=1)
print('->', out)
