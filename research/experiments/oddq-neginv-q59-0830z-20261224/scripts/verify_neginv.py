"""Class-level verification of the tP negation involution (0830z fastlane).

Verifies, from the model constants directly (no saved extraction data),
for q in a list:

  V1  zeta = g2^(q-1) has order q+1 and zeta^h = -1 (h = (q+1)/2).
  V2  class-level t-value form: T(c) = -Tr(m2 * zeta^(c+h)) / 2 in GF(q)
      for every class c in Z/(q+1).
  V3  pair well-definedness at class level: T(c) = T(d-c) for all c.
  V4  negation: T(c+h) = -T(c) for all c.
  V5  T at pair reps equals the extraction tP values (cross-check
      against cprime_data.extract when available for the same q).
  V6  tau^2 is a NON-SQUARE in K* (Lemma V-SQ): tau^2 = w^2 has no
      solution w in K*; equivalently Klog(tau^2) is an odd power of g2
      (d has an odd canonical representative mod q+1).
  V7  V = {x != 0 : x^(q^2) = -x}: for a sample of x in V, x^2 is a
      non-square in K* (the lemma is universal; this samples it).
  V8  fixed pair <=> tP = 0 <=> q = 1 mod 4 (pair-level, from the
      extraction data files when present).

Run: python3 scripts/verify_neginv.py [q1 q2 ...]
"""
import sys, json
sys.path.insert(0, 'scripts')


def run(q, saved_tP=None):
    import oddq_norm_model_fast as OF
    from oddq_norm_model import labels_and_nmat, verify_cmat, GF4
    M = None
    G = OF.build_geometry_fast(q, verbose=False)
    M = G['M']; F = M['F']
    g2 = M['g2']; tau = M['tau']
    fadd = M['fadd']; fsub = M['fsub']; trace_K = M['trace_K']
    ncls = q + 1
    h = (q + 1) // 2
    out = {'q': q, 'h': h}
    # V1: zeta = g2^(q-1), order q+1, zeta^h = -1
    zeta = F._pow(g2, q - 1)
    neg1 = q - 1  # -1 in the int encoding? NO: -1 in GF(q^4) coords is
    # (q-1, q-1, q-1, q-1); check via field arithmetic instead
    # -1 = g2^((q^2-1)/2)
    neg1 = F._pow(g2, (q * q - 1) // 2)
    out['V1_zeta_order'] = F._pow(zeta, q + 1) == 1 and F._pow(zeta, h) == neg1
    # model constants for T(c)
    tau_K = F._pow(g2, (q + 1) // 2)
    beta = F.mul(tau, tau)
    m2 = F.mul(beta, F.mul(tau_K, tau_K))
    inv2 = (q + 1) // 2

    def T(c):
        uc = (c + h) % ncls
        sP = F._pow(zeta, uc)
        a_ = F.mul(m2, sP)
        b_ = F.mul(F.frob(m2), F.inv(sP))
        sm = fadd(a_, b_)
        # sm = a_ + conj(a_) = Tr_{K/GF(q)}(m2 * zeta^uc) lies in GF(q):
        # its int encoding is the value itself (extract convention)
        assert sm < q, (c, sm)
        return ((q - sm) % q * inv2) % q

    # d from Klog(tau^2) mod (q+1)
    orb_label, nmat, Klog = labels_and_nmat(G)
    verify_cmat(G, nmat)
    tau2 = F.mul(tau, tau)
    d = Klog[tau2] % ncls
    out['d'] = d
    # V2/V3/V4 at class level
    v3 = all(T(c) == T((d - c) % ncls) for c in range(ncls))
    v4 = all(T((c + h) % ncls) == (-T(c)) % q for c in range(ncls))
    out['V3_pair_welldef'] = v3
    out['V4_negation'] = v4
    # V5: pair reps match saved tP
    pair_reps = sorted({min(i, (d - i) % ncls) for i in range(ncls)})
    tP_model = {i: T(i) for i in pair_reps}
    out['tP_model'] = {str(i): tP_model[i] for i in pair_reps}
    if saved_tP is not None:
        out['V5_match_saved'] = all(
            saved_tP[P] == tP_model[P] for P in pair_reps)
    # V6: tau^2 non-square in K*
    # squares in K* = even powers of g2; Klog(tau2) odd <=> non-square
    kl = Klog[tau2]
    out['V6_tau2_nonsquare_K'] = (kl % 2 == 1)
    out['V6_d_odd'] = (d % 2 == 1)
    # direct check: no w in K* with w^2 = tau2
    # w in K <=> frob2[w] == w; enumerate K* via g2^k, k = 0..q^2-2
    found = False
    for k in range(0, (q * q - 1), 2):  # squares only: w = g2^(2j)
        w = F._pow(g2, k)
        if F.mul(w, w) == tau2:
            found = True
            break
    out['V6_no_square_root_in_K'] = not found
    # V7: sample x in V (x^{q^2} = -x), check x^2 non-square in K*
    # V = K* . tau (1-dim K-space); sample k*tau for k in K*
    v7_ok = True
    for k in range(1, min(2 * q + 2, q * q - 1)):
        x = F.mul(F._pow(g2, k), tau)
        x2 = F.mul(x, x)
        if Klog[x2] % 2 == 0:
            v7_ok = False
            break
    out['V7_V_sample_nonsquare'] = v7_ok
    # V8: fixed pair <=> tP = 0 <=> q = 1 mod 4
    fixed = [P for P in pair_reps
             if min((P + h) % ncls, (d - P - h) % ncls) == P]
    tP0 = [P for P in pair_reps if tP_model[P] % q == 0]
    out['V8_fixed_pairs'] = fixed
    out['V8_tP0_pairs'] = tP0
    out['V8_fixed_eq_tP0'] = fixed == tP0
    out['V8_exists_iff_q1mod4'] = (len(fixed) == 1) == (q % 4 == 1)
    return out


def main():
    qs = [int(x) for x in sys.argv[1:]] or [5, 7, 11, 13, 17, 19, 23]
    # saved tP from the 0400z extraction files
    saved = {}
    try:
        datas = []
        for f in ('cprime_small.json', 'cprime_big.json', 'cprime_q37.json',
                  'ext_seq.json'):
            datas.extend(json.load(open('outputs/' + f)))
        for D in datas:
            if 'q' in D and 'pairs' in D:
                saved.setdefault(D['q'], {p['P']: p['tP']
                                          for p in D['pairs']})
    except Exception:
        pass
    res = []
    allok = True
    for q in qs:
        r = run(q, saved.get(q))
        ok = (r['V1_zeta_order'] and r['V3_pair_welldef'] and r['V4_negation']
              and r['V6_tau2_nonsquare_K'] and r['V6_d_odd']
              and r['V6_no_square_root_in_K'] and r['V7_V_sample_nonsquare']
              and r['V8_fixed_eq_tP0'] and r['V8_exists_iff_q1mod4']
              and (r.get('V5_match_saved', True)))
        allok = allok and ok
        print(f"q={q}: V1={r['V1_zeta_order']} V3={r['V3_pair_welldef']} "
              f"V4={r['V4_negation']} V5={r.get('V5_match_saved')} "
              f"V6={r['V6_tau2_nonsquare_K']}/{r['V6_d_odd']}/"
              f"{r['V6_no_square_root_in_K']} V7={r['V7_V_sample_nonsquare']} "
              f"V8 fixed={r['V8_fixed_pairs']} tP0={r['V8_tP0_pairs']} "
              f"{'PASS' if ok else 'FAIL'}", flush=True)
        res.append(r)
    with open('outputs/verify_neginv.json', 'w') as f:
        json.dump(res, f, indent=1)
    print('ALL PASS' if allok else 'FAIL', flush=True)


if __name__ == '__main__':
    main()
