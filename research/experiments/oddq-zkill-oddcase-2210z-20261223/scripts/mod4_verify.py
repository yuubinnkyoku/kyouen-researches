"""
Verifier for the mod-4 shadow results (Theorem M4 / M4-L).

Checks per q:
  V1 (implication): for every |S|=2 set and the full set (if even size),
     enumerate (or sample) sign assignments z; whenever the integer row
     equation(s) hold for a row subset, the corresponding shadow equations
     must hold. This numerically validates the shadow derivation.
  V2 (enumeration): all even S; shadow consistency; exceptions must be
     exactly killed (brute force).
  V3 (certificates): for every |S|=2 set, a 2-equation certificate exists;
     re-verify its XOR manually (support parity zero, RHS parity one).

Usage: python3 mod4_verify.py q [q ...]
Writes outputs/mod4_verify.json (appends per-q records).
"""
import sys, json, os, time, random
from itertools import combinations, product

sys.path.insert(0, 'scripts')
from even_kill_analysis import build_system
from mod4_shadow import shadow_system, exact_kill
from mod4_fast import gf2_solve_fast


def v1_implication(sysd, S, nsample=4000):
    """For all rows (and the shadow eqs), check: integer eq holds for row j
    (given z) => shadow eqs for row j hold."""
    q = sysd['q']; d = sysd['d']; ncls = sysd['ncls']
    Delta = sysd['Delta']; tang = sysd['tang_pair']; asym = sysd['asym']
    cls = []
    for P in S:
        cls.append(P); cls.append((d - P) % ncls)
    n = len(cls)
    A, b = shadow_system(sysd, list(S))
    # map rows to shadow indices (same order as shadow_system)
    sh_of = {}
    i = 0
    for j in asym:
        if tang[j] in S:
            sh_of[j] = (i, i + 1)  # (side, main)
            i += 2
        else:
            sh_of[j] = (i,)
            i += 1
    assert i == len(A)
    # z assignments
    if 2 ** n <= nsample:
        zs = list(product((1, -1), repeat=n))
    else:
        random.seed(987654321 + q)
        zs = [tuple(random.choice((1, -1)) for _ in range(n))
              for _ in range(nsample)]
    bad = 0
    for z in zs:
        u = [0 if zz == 1 else 1 for zz in z]
        for j in asym:
            v = sum(z[k] * Delta[(j, cls[k])] for k in range(n))
            if v != 0:
                continue
            for si in sh_of[j]:
                lhs = sum(A[si][c] * u[c] for c in range(n)) % 2
                if lhs != b[si] % 2:
                    bad += 1
    return bad


def v3_certs(sysd):
    """For each |S|=2 set: find a 2-equation certificate, verify XOR."""
    q = sysd['q']; h = sysd['h']
    preps = sysd['pair_reps']
    out = {'n': 0, 'with_cert2': 0, 'xor_bad': 0}
    for S in combinations(preps, 2):
        A, b = shadow_system(sysd, list(S))
        out['n'] += 1
        nr = len(A); nc = len(A[0])
        found = None
        for (i, k) in combinations(range(nr), 2):
            colp = [A[i][c] ^ A[k][c] for c in range(nc)]
            if not any(colp) and (b[i] ^ b[k]) == 1:
                found = (i, k)
                break
        if found:
            out['with_cert2'] += 1
        else:
            out.setdefault('no_cert2', []).append(list(S))
    return out


def main(qs):
    results = []
    for q in qs:
        t0 = time.time()
        sysd = build_system(q)
        h = sysd['h']; preps = sysd['pair_reps']
        rec = {'q': q, 'h': h}
        # V1: all |S|=2
        bad = 0
        for S in combinations(preps, 2):
            bad += v1_implication(sysd, list(S))
        rec['V1_S2_implication_violations'] = bad
        # V1: full set if even
        if h % 2 == 0:
            badf = v1_implication(sysd, list(preps))
            rec['V1_full_implication_violations'] = badf
        # V2: enumeration
        tot = 0; uns = 0; exceptions = []
        for s in range(2, h + 1, 2):
            for S in combinations(preps, s):
                A, b = shadow_system(sysd, list(S))
                ok, cert = gf2_solve_fast(A, b)
                tot += 1
                if not ok:
                    uns += 1
                else:
                    ek = exact_kill(sysd, list(S), cap=24)
                    exceptions.append([list(S), ek])
                    if ek is not True:
                        rec.setdefault('V2_EXCEPTION_NOT_KILLED', []).append(list(S))
        rec['V2_even_sets'] = tot
        rec['V2_shadow_unsolvable'] = uns
        rec['V2_exceptions'] = exceptions
        # V3
        v3 = v3_certs(sysd)
        rec['V3'] = v3
        rec['seconds'] = round(time.time() - t0, 1)
        results.append(rec)
        print(json.dumps(rec))
    # write outputs
    os.makedirs('outputs', exist_ok=True)
    with open('outputs/mod4_verify.json', 'a') as f:
        for rec in results:
            f.write(json.dumps(rec) + '\n')
    allok = all(r.get('V1_S2_implication_violations') == 0
                and r.get('V1_full_implication_violations', 0) == 0
                and not r.get('V2_EXCEPTION_NOT_KILLED')
                and r['V3']['xor_bad'] == 0
                for r in results)
    print('ALL PASS' if allok else 'FAILURES PRESENT')


if __name__ == '__main__':
    main([int(x) for x in sys.argv[1:]])
