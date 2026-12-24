#!/usr/bin/env python3
"""Discrete-log analysis of m2 and friends."""
import sys
sys.path.insert(0, '.')
import oddq_norm_model as ONM
from oddq_census_q19 import apply_patch, structure
from oddq_norm_model_fast import build_geometry_fast as build_geometry
from anchor_full import extract

for q in [5, 7, 11, 13, 17, 19, 23]:
    r = extract(q)
    F0 = ONM.GF4(q)
    apply_patch(F0)
    G = build_geometry(q, verbose=False)
    orb_label, nmat, Klog = ONM.labels_and_nmat(G)
    M = G['M']; F = M['F']
    g2 = M['g2']; tau = M['tau']
    tau_K = F._pow(g2, (q + 1) // 2)
    beta = F.mul(tau, tau)
    m2 = F.mul(beta, F.mul(tau_K, tau_K))
    d = r['d']; h = r['h']
    # brute dlog base g2 in K* (order q^2-1)
    def dlog(x):
        cur = 1; L = F._pow(g2, 0)
        # F._pow(g2, k) is fast; but we need search: use baby-step? q^2-1 small enough for q<=23 (528)
        for k in range(q * q - 1):
            if F._pow(g2, k) == x:
                return k
        return None
    Lm2 = dlog(m2)
    Ltau2 = dlog(beta)
    Ltauk2 = dlog(F.mul(tau_K, tau_K))
    LD = dlog(F.frob(g2))  # g2^q
    print(f"q={q} d={d} h={h} q^2-1={q*q-1}: L(m2)={Lm2} L(tau^2)={Ltau2} L(tauK^2)={Ltauk2} L(g2^q)={LD}")
    if Lm2 is not None:
        print(f"   L(m2) mod (q-1)={Lm2 % (q-1)} L(m2) mod 2={Lm2 % 2} L(m2)*2 mod (q^2-1)={(2*Lm2) % (q*q-1)}")
