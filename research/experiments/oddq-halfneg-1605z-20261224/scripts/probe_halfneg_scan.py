#!/usr/bin/env python3
"""Many-prime scan of the HALF-NEG constant chi(c*/2) via the lightweight
exact model replication (halfneg_light.run). Writes outputs/halfneg_scan.json.

Per q records: d, e (=dlog_{g2}(tau^2)), k=(e-d)/(q+1), c*, chi(c*),
chi(2), chi(c*/2), halfneg (chi(c*/2)==-1), and the proved-identity
self-checks (chi(c*) == (-1)^{k+1}, halfneg == ((-1)^k == chi(2))).
"""
import json
import sys
import time

sys.path.insert(0, 'scripts')
from halfneg_light import run


def primes_upto(n):
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            for j in range(i*i, n+1, i):
                sieve[j] = False
    return [p for p in range(3, n+1, 2) if sieve[p]]


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 150
    out = {}
    t0 = time.time()
    for q in primes_upto(N):
        r = run(q)
        out[str(q)] = dict(d=r['d'], e=r['e'], k=r['k'], cstar=r['cstar'],
                           chi_cstar=r['chi_cstar'], chi2=r['chi2'],
                           chi_csh=r['chi_csh'], halfneg=r['halfneg'])
        print(f"q={q:>4} d={r['d']:>3} k={r['k']:>3} c*={r['cstar']:>3} "
              f"chi(c*/2)={r['chi_csh']:>2} HALFNEG={r['halfneg']}", flush=True)
    with open('outputs/halfneg_scan.json', 'w') as f:
        json.dump(out, f, indent=1, sort_keys=True)
    fails = [q for q in out if not out[q]['halfneg']]
    print(f"{len(out)} primes up to {N} in {time.time()-t0:.1f}s; "
          f"HALF-NEG failures: {fails}")


if __name__ == "__main__":
    main()
