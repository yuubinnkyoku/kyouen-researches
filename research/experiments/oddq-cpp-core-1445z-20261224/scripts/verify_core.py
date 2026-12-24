#!/usr/bin/env python3
"""CORE check: z_a(Q) = det(Y1,g_Q)*det(Y1,g_{d-Q})*N(Y1)*(t_a+t(Q)) in GF(q);
is chi(z_a(Q)) row-independent? Is z_a(Q) = z_a'(Q) * square?"""
import sys
sys.path.insert(0, '.')
from anchor_full import extract
from probe_t3proof import chi

for q in [5, 7, 11, 13, 17, 19, 23]:
    r = extract(q)
    ncls = r['ncls']; d = r['d']; h = r['h']
    rows = r['rows']; pairs = r['pair_reps']
    detY1 = r['detY1']; NY1 = r['NY1']; ta = r['ta']; tgl = r['tgl']
    tau_of = r['tau_of']
    pair_of = r['pair_of']
    # z_a(Q) for sec pairs
    Z = {}
    for a in rows:
        for Q in pairs:
            if Q == tau_of[a]:
                continue
            dQ = (d - Q) % ncls
            z = (detY1[f"{a}|{Q}"] * detY1[f"{a}|{dQ}"] % q) * NY1[str(a)] % q
            z = z * ((ta[str(a)] + tgl[str(Q)]) % q) % q
            Z[(a, Q)] = z % q
    # row-independence of chi(z) per Q
    bad_chi = 0; bad_eq = 0; tot = 0
    for Q in pairs:
        vals = {}
        for a in rows:
            if (a, Q) in Z:
                vals[a] = Z[(a, Q)]
        if len(vals) < 2:
            continue
        chis = {chi(q, v) for v in vals.values()}
        tot += 1
        if len(chis) > 1:
            bad_chi += 1
        # exact-equality or square-ratio?
        vas = list(vals.values())
        ref = vas[0]
        if any((v * pow(ref, q-2, q)) % q == 0 or chi(q, (v * pow(ref, q-2, q)) % q) != 1 for v in vas[1:]):
            bad_eq += 1
    print(f"q={q}: pairs_checked={tot} chi-row-indep_fail={bad_chi} square-ratio_fail={bad_eq}")
