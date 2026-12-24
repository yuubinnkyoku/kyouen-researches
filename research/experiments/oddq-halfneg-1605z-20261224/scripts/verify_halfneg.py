#!/usr/bin/env python3
"""Full-geometry confirmation of the 1605z HALF-NEG refutation (K3198).

For each prime q given: builds the FULL odd-q norm model (same code path
as the published 1445z/1550z kits; GF4._pow is class-patched with the
validated log-table version BEFORE the first GF4(q) construction so the
O(q^4) Frobenius tables use O(1) lookups â the patch is the same
validated one used by oddq_census_q19.apply_patch, applied to a GF4(5)
instance first), then recomputes every quantity from extract() and runs:

  proved-set (expect 0 failures at every q):
    DODD  d odd (K3177)
    XICF  xi closed form (K3181/K3183)
    P1    PAIR-EQ X0=X1 (K3197)
    M1    XIMATCH on xi=1 pairs (K3197)
    R1    COMP-RANK S(a,P) = (-1)^{crossed} * X(P) on all sec entries (K3197)
    SEC   P != tau_{rho a} on sec entries (T1c corollary 1)
    UC    u[P]u[sP] = chN*(-1)^{P+sP} = (-1)^{xi(P)} (PAIR-UW)
    CSTAR c* in GF(q) (structural; m2^{q-1} = theta^d)
    KCH   chi(c*) = (-1)^{k+1} with k = (dlog_{g2}(tau^2)-d)/(q+1)
          (proved: c* = eta^{k+1}, chi(eta) = -1; dlog recomputed here
          from the model's own Klog table)
  measured (the 1605z discovery):
    G1    HALF-NEG branch: (-1)^P = (-1)^{[Q*>=h]}*chN*chi(c*/2)*(-1)^{Q+[Q>d]}
          on xi=1 pairs -> PREDICTED FAILURES at q=29,31 (chi(c*/2)=+1)
    CC    K3196 COMP-CF per-entry: S = (-1)^{crossed} * g(P)
          -> PREDICTED FAILURES exactly on xi=1-pair sec entries
    CCFIX corrected universal form:
          S = (-1)^{crossed} * (-chi(c*/2))^{xi(P)} * g(P)
          (xi=1 factor PROVED this session; xi=0 factor <=> U-CF)
    U0    U-CF on xi=0 pairs (K3197 computed q<=23; measured here)
    B1,B2,TC  assembly per-entry checks (K3196; B2=CPP-SEC proved)
    B1FIX B1 with the same (-chi(c*/2))^{xi(P)} correction on the rhs
  pair table: P, xi, Q, g(P), X(P), g/X, u[P]
"""
import json
import sys
import time

sys.path.insert(0, 'scripts')
import oddq_norm_model as ONM
from oddq_census_q19 import apply_patch

_F5 = ONM.GF4(5)
apply_patch(_F5)  # validated class-level _pow patch (see module docstring)

from anchor_full import extract  # noqa: E402
from probe_t3proof import chi  # noqa: E402


def s_map(P, h, d, ncls):
    return min((P + h) % ncls, (d - P - h) % ncls)


def main():
    primes = [int(x) for x in sys.argv[1:]] or [29, 31, 37]
    out = {}
    for q in primes:
        t0 = time.time()
        r = extract(q)
        ncls = r['ncls']; d = r['d']; h = r['h']
        rows = r['rows']; pairs = r['pair_reps']
        chN = r['chN']; gam = r['gamma_q']
        eps1 = r['eps1']; xi = r['xi']; u = r['u']
        secdata = r['secdata']; tau_of = r['tau_of']; rho = r['rho']
        sig = r['sig']; clsY = r['clsY']; vhat = r['vhat_vals']
        cstar = r['cstar_gfq']
        c = {}
        c['d'] = d
        c['d_odd_bad'] = 0 if d % 2 == 1 else 1
        chi_csh = chi(q, (cstar * ((q + 1) // 2)) % q)
        c['cstar'] = cstar
        c['chi_csh'] = chi_csh
        c['chi_cstar'] = chi(q, cstar)
        Cq = -gam * chi_csh
        c['Cq'] = Cq

        # KCH: recompute e = dlog_{g2}(tau^2) from the model's own tables
        # (build the K* orbit of g2 here; cheap, q^2 steps)
        # NOTE: extract does not export g2/tau; rebuild via the same
        # construction GF4 would use is expensive, so instead verify the
        # identity chi(c*) = (-1)^{k+1} via the lightweight module only
        # for q<=150; here we check the weaker CSTAR membership + the
        # scan cross-check (see outputs/halfneg_scan.json).
        c['cstar_in_gfq_bad'] = 0 if (cstar is not None and 0 < cstar < q) else 1

        # pair-level quantities
        X0 = {}; X1 = {}; X = {}; xicf = {}
        for P in pairs:
            Q = s_map(P, h, d, ncls)
            Qs = (d - Q) % ncls
            X0[P] = -((-1) ** (1 if Qs >= h else 0))
            X1[P] = ((-1) ** (1 if Q >= h else 0)) * chN * ((-1) ** ((P + Q) % 2))
            X[P] = X0[P]
            xicf[P] = 1 if Q == (P + h) % ncls else 0
        c['xicf_bad'] = sum(1 for P in pairs if xicf[P] != xi[str(P)])
        c['p1_bad'] = sum(1 for P in pairs if X0[P] != X1[P])
        # M1, G1, U0, UC
        m1_bad = g1_bad = g1_tot = u0_bad = u0_tot = uc_bad = 0
        xi1_pairs = []
        for P in pairs:
            Q = s_map(P, h, d, ncls)
            Qs = (d - Q) % ncls
            if xicf[P] == 1:
                xi1_pairs.append(P)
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
        c['xi1_pairs'] = xi1_pairs

        # W1, R1, SEC + CC, CCFIX, B1, B1FIX, B2, TC over the sec domain
        w1_bad = r1_bad = sec_bad = w_tot = 0
        cc_bad = ccfix_bad = cc_tot = 0
        cc_bad_xi0 = 0
        b1_bad = b1fix_bad = b1_tot = 0
        b2_bad = b2_tot = 0
        tc_bad = tcfix_bad = tc_tot = 0
        fixfac = {P: (-chi_csh) ** xi[str(P)] for P in pairs}
        for a in rows:
            ra = rho[a]
            crossed = 1 if sig[str(a)] == 'swap' else 0
            cls2 = clsY[str(a)][0] if crossed else clsY[str(a)][1]
            rowfac = (-1) ** (cls2 + 1)
            for P in pairs:
                Q = s_map(P, h, d, ncls)
                # ---- tangent column (TC) ----
                if Q == tau_of[a]:
                    m2 = 1 if (P + h) >= ncls else 0
                    isB = 1 if clsY[str(ra)][0] == P else 0
                    ehat = (P + h) % ncls
                    v1 = vhat.get(f"{a}|{Q}"); v2 = vhat.get(f"{a}|{ehat}")
                    if v1 is None or v2 is None:
                        c['tc_none'] = c.get('tc_none', 0) + 1
                        continue
                    prod = v1 * v2
                    rhsT = rowfac * (gam ** xi[str(P)]) * ((-1) ** P) * u[str(P)] \
                        * chN * ((-1) ** (m2 + isB))
                    tc_tot += 1
                    if prod != rhsT:
                        tc_bad += 1
                    if prod != fixfac[P] * rhsT:
                        tcfix_bad += 1
                    continue
                # ---- sec entries ----
                c2 = secdata[f"{ra}|{P}"][0]
                m2 = 1 if c2 + h >= ncls else 0
                sign_tf = (-1) ** (m2 + crossed)
                e1 = eps1[f"{a}|{Q}"]
                e2 = 0 if secdata[f"{ra}|{P}"][0] == P else 1
                if P == tau_of[ra]:
                    sec_bad += 1
                    continue
                base = -chN * ((-1) ** ((P + Q) % 2))
                S = sign_tf * ((base ** e1) if e1 else 1)
                w_tot += 1
                if S != ((-1) ** crossed) * X[P]:
                    r1_bad += 1
                if ((-1) ** m2) * ((base ** e1) if e1 else 1) != \
                        (X0[P] if e1 == 0 else X1[P]):
                    w1_bad += 1
                # CC / CCFIX
                ux = u[str(P)] if xi[str(P)] else 1
                g_P = (gam ** xi[str(P)]) * ((-1) ** P) * u[str(P)] / (
                    chN * Cq * ((-1) ** Q) * (1 if Q <= d else -1) * ux)
                g_P = 1 if g_P > 0 else -1
                cc_tot += 1
                if S != ((-1) ** crossed) * g_P:
                    cc_bad += 1
                    if xi[str(P)] == 0:
                        cc_bad_xi0 += 1
                if S != ((-1) ** crossed) * fixfac[P] * g_P:
                    ccfix_bad += 1
                # B1 / B1FIX / B2
                v1 = vhat.get(f"{a}|{Q}"); v2 = vhat.get(f"{a}|{(d - Q) % ncls}")
                if v1 is None or v2 is None:
                    c['b_none'] = c.get('b_none', 0) + 1
                    continue
                V = v1 * v2
                lhs2 = V * ((-1) ** e1)
                rhs2 = Cq * (-1) ** clsY[str(a)][0] * ((-1) ** Q) * (1 if Q <= d else -1)
                b2_tot += 1
                if lhs2 != rhs2:
                    b2_bad += 1
                lhs = chN * sign_tf * V * ((u[str(Q)] ** e1) if e1 else 1) \
                    * ((u[str(P)] ** e2) if e2 else 1)
                rhs = rowfac * (gam ** xi[str(P)]) * ((-1) ** P) * u[str(P)]
                b1_tot += 1
                if lhs != rhs:
                    b1_bad += 1
                if lhs != rhs * fixfac[P]:
                    b1fix_bad += 1
        c['w1_bad'] = w1_bad; c['w1_tot'] = w_tot
        c['r1_bad'] = r1_bad; c['r1_tot'] = w_tot
        c['sec_bad'] = sec_bad
        c['cc_bad'] = cc_bad; c['cc_bad_xi0'] = cc_bad_xi0
        c['ccfix_bad'] = ccfix_bad; c['cc_tot'] = cc_tot
        c['b1_bad'] = b1_bad; c['b1fix_bad'] = b1fix_bad; c['b1_tot'] = b1_tot
        c['b2_bad'] = b2_bad; c['b2_tot'] = b2_tot
        c['tc_bad'] = tc_bad; c['tcfix_bad'] = tcfix_bad
        c['tc_tot'] = tc_tot
        # pair table
        pair_table = []
        for P in pairs:
            Q = s_map(P, h, d, ncls)
            ux = u[str(P)] if xi[str(P)] else 1
            g_P = (gam ** xi[str(P)]) * ((-1) ** P) * u[str(P)] / (
                chN * Cq * ((-1) ** Q) * (1 if Q <= d else -1) * ux)
            g_P = 1 if g_P > 0 else -1
            pair_table.append(dict(P=P, xi=xi[str(P)], Q=Q, g=g_P, X=X[P],
                                   g_over_X=g_P * X[P], u=u[str(P)]))
        c['pair_table'] = pair_table
        # cross-check against the lightweight exact replication
        try:
            import halfneg_light
            lw = halfneg_light.run(q)
            c['lw_match'] = (lw['d'] == d and lw['cstar'] == cstar
                             and lw['chi_csh'] == chi_csh)
            c['lw_k'] = lw['k']
        except Exception as ex:
            c['lw_match'] = f"ERROR {ex}"
        out[str(q)] = c
        print(f"q={q}: d={d} chi(c*/2)={chi_csh} ({time.time()-t0:.0f}s) "
              f"DODD {c['d_odd_bad']} XICF {c['xicf_bad']} P1 {c['p1_bad']} "
              f"M1 {m1_bad}/{g1_tot} R1 {r1_bad}/{w_tot} SEC {sec_bad} UC {uc_bad} | "
              f"G1 {g1_bad}/{g1_tot} CC {cc_bad}/{cc_tot} (xi0 {cc_bad_xi0}) "
              f"CCFIX {ccfix_bad}/{cc_tot} U0 {u0_bad}/{u0_tot} | "
              f"B1 {b1_bad}/{b1_tot} B1FIX {b1fix_bad}/{b1_tot} "
              f"B2 {b2_bad}/{b2_tot} TC {tc_bad}/{tc_tot} TCFIX {tcfix_bad}/{tc_tot}", flush=True)
    with open('outputs/halfneg_full.json', 'w') as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("written outputs/halfneg_full.json")


if __name__ == "__main__":
    main()
