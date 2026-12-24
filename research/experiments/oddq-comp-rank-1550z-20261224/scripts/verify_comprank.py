#!/usr/bin/env python3
"""Consolidated verifier for the 1550z COMP-RANK results (K3197).

All quantities recomputed from the model (anchor_full.extract); no
published outputs are consumed.

Checks:
  DODD : d is odd (proved K3177; independent one-line proof in notes S1;
         numeric re-verification here)
  SINV : s_map is an involution on pair reps
  SEC  : on the sec domain (Q != tau_a), P != tau_{rho a} always holds
         (T1c corollary 1, K3183; numeric re-verification)
  XICF : xi(P) = [Q == (P+h) mod ncls]  (proved closed form, K3181/K3183)
  W1   : WRAP lemma numerically: X(a,P) := (-1)^{m(c2(rho a,P))} * base^eps1
         equals X0(P) on eps1=0 and X1(P) on eps1=1
         (X0 = -(-1)^{[(d-Q)%ncls>=h]}, X1 = (-1)^{[Q>=h]}*chN*(-1)^{P+Q})
  P1   : PAIR-EQ: X0(P) = X1(P) for all pairs (proved, notes S3)
  R1   : COMP-RANK end-to-end: S(a,P) = (-1)^{crossed_a} * X(P) on ALL sec
         entries, X(P) = X0(P)  (proved: T1c + WRAP + PAIR-EQ; verified)
  M1   : XIMATCH: [Q>=h] = [Q>d] on xi=1 pairs (proved, notes S5)
  G1   : G-EQ xi=1 branch: (-1)^P = (-1)^{[Q*>=h]}*chN*chi(c*/2)*(-1)^{Q+[Q>d]}
         (equivalent to HALF-NEG chi(c*/2)=-1 given PAIR-EQ+XIMATCH)
  U0   : U-CF: u[P] = (-1)^{[Q*>=h]+P+Q+[Q>d]}*chN*gamma_q*chi(c*/2)
         on xi=0 pairs (computed; FAILS on xi=1 pairs by design)
  UC   : u[P]*u[sP] = chN*(-1)^{P+sP} = (-1)^{xi(P)} (re-verification)
"""
import sys
import json
sys.path.insert(0, '.')
from anchor_full import extract
from probe_t3proof import chi


def s_map(P, h, d, ncls):
    return min((P + h) % ncls, (d - P - h) % ncls)


def main():
    primes = [int(x) for x in sys.argv[1:]] or [5, 7, 11, 13, 17, 19, 23]
    out = {}
    for q in primes:
        r = extract(q)
        ncls = r['ncls']; d = r['d']; h = r['h']
        rows = r['rows']; pairs = r['pair_reps']
        chN = r['chN']; gam = r['gamma_q']
        eps1 = r['eps1']; xi = r['xi']; u = r['u']
        secdata = r['secdata']; tau_of = r['tau_of']; rho = r['rho']
        sig = r['sig']
        cstar = r['cstar_gfq']
        chi_csh = chi(q, (cstar * ((q + 1) // 2)) % q)
        c = {}
        c['d_odd_bad'] = 0 if d % 2 == 1 else 1
        # SINV
        c['sinv_bad'] = sum(1 for P in pairs
                            if s_map(s_map(P, h, d, ncls), h, d, ncls) != P)
        # pair-level quantities
        X0 = {}; X1 = {}; xicf = {}
        for P in pairs:
            Q = s_map(P, h, d, ncls)
            Qs = (d - Q) % ncls
            X0[P] = -((-1) ** (1 if Qs >= h else 0))
            X1[P] = ((-1) ** (1 if Q >= h else 0)) * chN * ((-1) ** ((P + Q) % 2))
            xicf[P] = 1 if Q == (P + h) % ncls else 0
        c['xicf_bad'] = sum(1 for P in pairs if xicf[P] != xi[str(P)])
        c['p1_bad'] = sum(1 for P in pairs if X0[P] != X1[P])
        # M1, G1, U0
        m1_bad = g1_bad = g1_tot = u0_bad = u0_tot = uc_bad = 0
        for P in pairs:
            Q = s_map(P, h, d, ncls)
            Qs = (d - Q) % ncls
            if xicf[P] == 1:
                g1_tot += 1
                if (1 if Q >= h else 0) != (1 if Q > d else 0):
                    m1_bad += 1
                rhs = ((-1) ** (1 if Qs >= h else 0)) * chN * chi_csh * \
                    ((-1) ** ((Q + (1 if Q > d else 0)) % 2))
                if ((-1) ** P) != rhs:
                    g1_bad += 1
            else:
                u0_tot += 1
                ucf = ((-1) ** ((1 if Qs >= h else 0) + P + Q + (1 if Q > d else 0))) \
                    * chN * gam * chi_csh
                if u[str(P)] != ucf:
                    u0_bad += 1
            sP = s_map(P, h, d, ncls)
            if u[str(P)] * u[str(sP)] != chN * ((-1) ** ((P + sP) % 2)):
                uc_bad += 1
            if u[str(P)] * u[str(sP)] != (-1) ** xi[str(P)]:
                uc_bad += 10
        c['m1_bad'] = m1_bad; c['g1_bad'] = g1_bad; c['g1_tot'] = g1_tot
        c['u0_bad'] = u0_bad; c['u0_tot'] = u0_tot; c['uc_bad'] = uc_bad
        # W1, R1, SEC over the sec domain
        w1_bad = r1_bad = sec_bad = w_tot = 0
        for a in rows:
            ra = rho[a]
            crossed = 1 if sig[str(a)] == 'swap' else 0
            for P in pairs:
                Q = s_map(P, h, d, ncls)
                if Q == tau_of[a]:
                    continue  # tangent column (TC domain), not sec
                if P == tau_of[ra]:
                    sec_bad += 1  # must never happen (T1c corollary 1)
                    continue
                c2 = secdata[f"{ra}|{P}"][0]
                m2 = 1 if c2 + h >= ncls else 0
                e1 = eps1[f"{a}|{Q}"]
                base = -chN * ((-1) ** ((P + Q) % 2))
                X = ((-1) ** m2) * (base if e1 else 1)
                S = ((-1) ** (m2 + crossed)) * (base if e1 else 1)
                w_tot += 1
                if X != (X0[P] if e1 == 0 else X1[P]):
                    w1_bad += 1
                if S != ((-1) ** crossed) * X0[P]:
                    r1_bad += 1
        c['w1_bad'] = w1_bad; c['w1_tot'] = w_tot
        c['r1_bad'] = r1_bad; c['sec_bad'] = sec_bad
        c['chi_csh'] = chi_csh; c['d'] = d
        out[str(q)] = c
        print(f"q={q}: d={d} DODD {c['d_odd_bad']} SINV {c['sinv_bad']} "
              f"XICF {c['xicf_bad']} P1 {c['p1_bad']} M1 {m1_bad}/{g1_tot} "
              f"G1 {g1_bad}/{g1_tot} U0 {u0_bad}/{u0_tot} UC {uc_bad} "
              f"W1 {w1_bad}/{w_tot} R1 {r1_bad}/{w_tot} SEC {sec_bad}")
    json.dump(out, open("outputs_comprank_q5_23.json", "w"), indent=1, sort_keys=True)
    print("written outputs_comprank_q5_23.json")


if __name__ == "__main__":
    main()
