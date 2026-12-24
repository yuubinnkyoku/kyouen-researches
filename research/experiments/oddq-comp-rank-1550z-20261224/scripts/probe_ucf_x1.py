#!/usr/bin/env python3
"""On xi=1 pairs, u[P] deviates from U-CF by a factor. Identify it."""
import sys
sys.path.insert(0, '.')
from anchor_full import extract
from probe_t3proof import chi


def s_map(P, h, d, ncls):
    return min((P + h) % ncls, (d - P - h) % ncls)


def main():
    primes = [int(x) for x in sys.argv[1:]] or [5, 7, 11, 13, 17, 19, 23]
    for q in primes:
        r = extract(q)
        ncls = r['ncls']; d = r['d']; h = r['h']
        pairs = r['pair_reps']
        chN = r['chN']; gam = r['gamma_q']
        xi = r['xi']; u = r['u']
        cstar = r['cstar_gfq']
        chi_csh = chi(q, (cstar * ((q + 1) // 2)) % q)
        C = chN * gam * chi_csh
        rows = []
        for P in pairs:
            Q = s_map(P, h, d, ncls)
            Qs = (d - Q) % ncls
            ucf = ((-1) ** ((1 if Qs >= h else 0) + P + Q + (1 if Q > d else 0))) * C
            ratio = u[str(P)] * ucf  # +1 if match, -1 if deviate
            rows.append((P, xi[str(P)], Q, Qs, ratio))
        dev = [x for x in rows if x[4] == -1]
        print(f"q={q}: devs {len(dev)}/{len(rows)}  all-dev-xi " +
              str(sorted(set(x[1] for x in dev))))
        for (P, x, Q, Qs, rt) in dev[:6]:
            # candidate corrections
            cands = {
                '(-1)^P': (-1) ** P, '(-1)^Q': (-1) ** Q,
                '(-1)^{P+Q}': (-1) ** ((P + Q) % 2),
                '(-1)^{[Q>d]}': -1 if Q > d else 1,
                '(-1)^{[Qs>=h]}': -1 if Qs >= h else 1,
                'gam': gam, 'chN': chN, 'chi_csh': chi_csh,
                '-1': -1,
            }
            matches = [k for k, v in cands.items() if v == -1]
            print(f"  P={P} xi={x} Q={Q} Qs={Qs}: need factor -1; candidates: {matches}")
        if dev:
            # uniform factor?
            uf = set()
            for (P, x, Q, Qs, rt) in dev:
                uf.add(((-1) ** P, (-1) ** Q, -1 if Q > d else 1, -1 if Qs >= h else 1))
            print(f"  dev rows (P,Q parities, [Q>d], [Qs>=h]): {sorted(uf)}")


if __name__ == "__main__":
    main()
