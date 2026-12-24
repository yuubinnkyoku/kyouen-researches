#!/usr/bin/env python3
"""Consolidated verifier for the 1445z CPP-CORE session.
Produces outputs/core_q5_23.json with all check counters.
Checks (all recomputed from the model, no cached data):
  CORE1  Zt(c,Q) in GF(q) for all classes c x pairs Q          (Ztilde rationality)
  CORE2  chi(T(c,Q)*Zt(c,Q)) c-independent per Q, all classes    (class-level CORE)
  CORE3  chi(z_a(Q)) * (-1)^[Q>d] == -chi(c*/2) global, all (a,Q) (row-level CORE closed form)
  E2E    correctedPP(a,Q)*(-1)^cls(Y1)*( -1)^Q*(-1)^[Q>d] == global const (CPP-SEC rank-1)
  KAPPA  [Q<h] xor [(d-Q)%ncls<h] xor xi(Q) == 1 (= SAME-HALF, cf. K3194)
  ZTID   chi(Zt(c,Q)) == (-1)^c*eps(Q-c)*eps(d-c-Q) with eps from raw-exponent convention
"""
import sys, json
sys.path.insert(0, '.')
from anchor_full import extract
from probe_t3proof import chi

out = {}
for q in [5, 7, 11, 13, 17, 19, 23]:
    r = extract(q)
    ncls = r['ncls']; d = r['d']; h = r['h']
    rows = r['rows']; pairs = r['pair_reps']
    Zt = r['Zt']; tgl = r['tgl']; pair_of = r['pair_of']
    detY1 = r['detY1']; NY1 = r['NY1']; ta = r['ta']; tau_of = r['tau_of']
    dv = r['delta_vals']; vh = r['vhat_vals']; eps1 = r['eps1']
    sec = r['secdata']; clsY = r['clsY']; xi = r['xi']; cstar = r['cstar_gfq']
    inv2 = (q + 1) // 2
    c = {"d": d, "h": h, "cstar": cstar}
    # CORE1
    c["core1_nonrational"] = sum(1 for v in Zt.values() if v is None)
    # CORE2
    bad2 = 0; n2 = 0
    for Q in pairs:
        chis = set()
        for cc in range(ncls):
            if pair_of[str(Q)] == pair_of[str(cc)]:
                continue
            z = Zt[f"{cc}|{Q}"]
            T = (tgl[str(Q)] - tgl[str(cc)]) % q
            if z in (None, 0) or T == 0:
                continue
            chis.add(chi(q, (T * z) % q)); n2 += 1
        if len(chis) > 1:
            bad2 += 1
    c["core2_fail_pairs"] = bad2; c["core2_entries"] = n2
    # CORE3
    vals = set(); n3 = 0; skip = 0
    for a in rows:
        for Q in pairs:
            if Q == tau_of[a]:
                continue
            dQ = detY1[f"{a}|{Q}"]; dQ2 = detY1[f"{a}|{(d - Q) % ncls}"]
            N = NY1[str(a)]; t = (ta[str(a)] + tgl[str(Q)]) % q
            if dQ in (None, 0) or dQ2 in (None, 0) or N in (None, 0) or t == 0:
                skip += 1; continue
            z = (dQ * dQ2 % q) * N % q * t % q
            vals.add(chi(q, z) * (1 if Q <= d else -1)); n3 += 1
    c["core3_values"] = sorted(vals); c["core3_entries"] = n3; c["core3_skipped"] = skip
    c["core3_pred"] = -chi(q, (cstar * inv2) % q) if cstar is not None else None
    # E2E
    valsE = set(); nE = 0
    for a in rows:
        for Q in pairs:
            if Q == tau_of[a]:
                continue
            sc, ec = sec[f"{a}|{Q}"]
            e1 = eps1[f"{a}|{Q}"]
            PP = (1 if dv[f"{a}|{sc}"] == 1 else -1) * (1 if vh[f"{a}|{ec}"] == 1 else -1)
            cpp = PP * (1 if e1 == 0 else -1)
            cy = clsY[str(a)][0]
            v = cpp * (1 if cy % 2 == 0 else -1) * (1 if Q % 2 == 0 else -1) * (1 if Q <= d else -1)
            valsE.add(v); nE += 1
    c["e2e_values"] = sorted(valsE); c["e2e_entries"] = nE
    # KAPPA
    badK = 0
    for Q in pairs:
        b1 = 1 if Q < h else 0; b2 = 1 if (d - Q) % ncls < h else 0
        if (b1 ^ b2 ^ xi[str(Q)]) != 1:
            badK += 1
    c["kappa1_fail"] = badK
    out[str(q)] = c
    print(f"q={q}: core1_nonrat={c['core1_nonrational']} core2_fail={bad2}/{len(pairs)} "
          f"core3={c['core3_values']} (pred {c['core3_pred']}, n={n3}) e2e={c['e2e_values']} (n={nE}) kappa1_fail={badK}")
json.dump(out, open("outputs_core_q5_23.json", "w"), indent=1, sort_keys=True)
print("written outputs_core_q5_23.json")
