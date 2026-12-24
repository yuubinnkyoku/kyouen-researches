#!/usr/bin/env python3
"""Rank-1 identity analysis (1445z fastlane session).

Goal: identify closed forms f(a), g(P) with
  T3(a,P) = E[a][sP]*E[rho a][P] = chi(kappa_1(a)) * f(a) * g(P)
for all asym rows a and pair reps P, q = 5..23.
Then the rank-1 identity (1100z S8-4) reduces to the closed forms.
"""
import sys, json, itertools
sys.path.insert(0, '.')
from anchor_full import extract
from probe_t3proof import chi

def s_map_of(P, h, d, ncls):
    i1 = (P + h) % ncls
    i2 = (d - P - h) % ncls
    return min(i1, i2)

def analyze(q, verbose=False):
    r = extract(q)
    ncls = r['ncls']; h = r['h']; d = r['d']
    rows = r['rows']; pairs = r['pair_reps']
    chN = r['chN']
    E = r['E']; eps1 = r['eps1']; T3 = r['T3']
    u = r['u_full']; kap = r['kap_full']; sig = r['sig']
    sec = r['secdata']  # (sc, ec) per (a,P); tangent pair: (P, d-P) rep first
    tau_of = r['tau_of']; rho = r['rho']
    LDd = r['LDd']; clsY = r['clsY']; tgl = r['tgl']
    xi = r['xi']  # per P bit
    dv = r['delta_vals']; vh = r['vhat_vals']
    s_map = lambda P: s_map_of(P, h, d, ncls)

    # sanity: rank-1 of T3
    a0, P0 = rows[0], pairs[0]
    lam = {a: T3[f"{a}|{P0}"] for a in rows}
    mu = {P: T3[f"{a0}|{P}"] * T3[f"{a0}|{P0}"] for P in pairs}  # T3(a0,P)/T3(a0,P0), T3^2=1
    rank1_bad = sum(1 for a in rows for P in pairs
                    if T3[f"{a}|{P}"] != lam[a] * mu[P])
    # chi(kappa_1)
    ck1 = {a: chi(q, kap[str(a)][0]) for a in rows}
    f = {a: lam[a] * ck1[a] for a in rows}
    g = dict(mu)

    # per-(a,Q) chart quantities
    # S(a,Q) = delta(a,c_Q)*vhat(a,ec_Q)*(-1)^[ec_Q<h]  (sec pairs only)
    # G(a,Q) = S * u[Q]^eps1(a,Q) * u[sQ]^eps2(rho a, sQ)
    per = {}
    for a in rows:
        ra = rho[a]
        for Q in pairs:
            if Q == tau_of[a]:
                continue  # tangent pair of row a: handled as P side
            sc, ec = sec[f"{a}|{Q}"]
            e1 = eps1[f"{a}|{Q}"]
            dlt = dv[f"{a}|{sc}"]
            vhat_ec = vh[f"{a}|{ec}"]
            mfac = (-1) ** (1 if ec < h else 0)
            S = dlt * vhat_ec * mfac
            # eps2(rho a, P=sQ): E-class of pair sQ for row rho a
            P = s_map(Q)
            sc2, ec2 = sec[f"{ra}|{P}"]
            e2 = 0 if sc2 == P else 1
            G = S * (u[str(Q)] ** e1) * (u[str(P)] ** e2)
            flip = 1 if (sig[str(a)] == 'swap') else 0
            per[(a, Q)] = dict(sc=sc, ec=ec, e1=e1, e2=e2, dlt=dlt,
                               vhat_ec=vhat_ec, m=mfac, S=S, G=G,
                               flip=flip, P=P)
    # check: T3(a,P) with P = sQ equals chi(k1)*chN*(-1)^flip*G(a,Q)?
    transfer_bad = 0; transfer_tot = 0
    for (a, Q), dd in per.items():
        P = dd['P']
        pred = ck1[a] * chN * ((-1) ** dd['flip']) * dd['G']
        transfer_tot += 1
        if pred != T3[f"{a}|{P}"]:
            transfer_bad += 1
    # is (-1)^flip * G rank-1 in (a,Q)?
    H = {k: ((-1) ** v['flip']) * v['G'] for k, v in per.items()}
    Qs = [Q for Q in pairs if (rows[0], Q) in per]
    h_bad = 0; h_tot = 0
    k0 = next(iter(H))
    for k1_, k2_ in itertools.product(H, H):
        a1, Q1 = k1_; a2, Q2 = k2_
        if (a1, Q2) not in H or (a2, Q1) not in H:
            continue
        h_tot += 1
        if H[k1_] * H[(a2, Q2)] != H[(a1, Q2)] * H[(a2, Q1)]:
            h_bad += 1
    return dict(r=r, rows=rows, pairs=pairs, lam=lam, mu=mu, f=f, g=g,
                ck1=ck1, rank1_bad=rank1_bad, per=per, H=H,
                transfer_bad=transfer_bad, transfer_tot=transfer_tot,
                h_bad=h_bad, h_tot=h_tot, chN=chN)

if __name__ == '__main__':
    for q in [5, 7, 11, 13, 17, 19, 23]:
        A = analyze(q)
        r = A['r']
        print(f"q={q} rank1_bad={A['rank1_bad']} transfer {A['transfer_bad']}/{A['transfer_tot']} H-rank1 {A['h_bad']}/{A['h_tot']}")
        print("  f:", {a: A['f'][a] for a in A['rows']})
        print("  g:", {P: A['g'][P] for P in A['pairs']})
        print("  u:", r['u_full'], " xi:", r['xi'])
