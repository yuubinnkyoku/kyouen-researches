#!/usr/bin/env python3
"""G-EQ split probe: with xi(P) = [Q == (P+h)%ncls] (proved closed form,
K3181 addendum), G-EQ decomposes into
  xi=1:  (-1)^P = (-1)^{[Q*>=h]} * chN * chi(c*/2) * (-1)^{Q+[Q>d]}
          (pure arithmetic given the model constant chi(c*/2))
  xi=0:  u[P] = (-1)^{[Q*>=h]+P+Q+[Q>d]} * chN * gamma_q * chi(c*/2)
          (a CLOSED FORM for the pair chart product u[P])
Also: xi closed form check, D-ODD numeric (d odd for all q).
"""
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
        dodd = d % 2 == 1
        xi_bad = g1_bad = g0_bad = xi1_tot = xi0_tot = 0
        for P in pairs:
            Q = s_map(P, h, d, ncls)
            Qs = (d - Q) % ncls
            xicf = 1 if Q == (P + h) % ncls else 0
            if xicf != xi[str(P)]:
                xi_bad += 1
            if xicf == 1:
                xi1_tot += 1
                rhs = ((-1) ** (1 if Qs >= h else 0)) * chN * chi_csh * \
                    ((-1) ** ((Q + (1 if Q > d else 0)) % 2))
                if ((-1) ** P) != rhs:
                    g1_bad += 1
            else:
                xi0_tot += 1
                ucf = ((-1) ** ((1 if Qs >= h else 0) + P + Q + (1 if Q > d else 0))) \
                    * chN * gam * chi_csh
                if u[str(P)] != ucf:
                    g0_bad += 1
        print(f"q={q}: d odd={dodd}  xi-cf {xi_bad}  G-EQ xi=1 {g1_bad}/{xi1_tot}  "
              f"u-cf {g0_bad}/{xi0_tot}  chi(c*/2)={chi_csh} gamma_q={gam} chN={chN}")


if __name__ == "__main__":
    main()
