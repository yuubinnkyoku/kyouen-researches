"""
Theorem OK / SK verifier for the odd-q norm model (fastlane 2210z kit
oddq-zkill-oddcase-2210z-20261223).

Universally proved statements (see notes/odd-kill-proof.md):

  Theorem SK (single-row kill characterization).
    For an asymmetric rep row j and a nonempty mixed set S of quadric
    pairs, the single row equation admits NO sign assignment (the row
    alone kills S)  iff  |S| is odd and tau_j not in S.

  Theorem OK (odd-case universal C').
    For every odd q and every nonempty S with |S| odd and S != full
    pair set, any row j with tau_j not in S kills S; such rows exist
    (h - |S| >= 1).  Hence C'(z-kill) holds for all odd-size proper S.

This script verifies, per q, the structural premises and the mechanism:

  K1  d is odd and the class pairs {i, d-i} partition Z_{q+1}.
      d odd is proved by the one-line identity
      chi_{GF(q^2)}(tau^2) = tau^{q^2-1} = -1  (tau in K^-);
      the field identity tau^{q^2} = -tau is re-verified here.
  K2  tau: asymmetric M-pairs <-> quadric pairs is a bijection, and the
      two tangent classes of row j (the classes with |Delta| = 1) are
      exactly the class pair of tau_j.
  K3  row form (Lemma R): for asymmetric j and pair P:
      P != tau_j  ->  exactly one class of P carries Delta = +-2, the
      other 0;   P = tau_j  ->  both classes carry Delta = +-1;  the
      class pairs partition Z_{q+1}, so this describes the whole row.
  K4  mechanism: for every nonempty proper S with |S| odd and every
      P* not in S, on row j* = tau^{-1}(P*) the |S| entries standing on
      classes(S) are +-2 at pairwise distinct classes (odd number of
      +-2 -> the row sum never vanishes).
  K5  brute-force characterization: for nonempty proper S and
      asymmetric row j, "some sign assignment zeroes row j on S"
      holds iff (|S| even or tau_j in S).  Full brute force for all S
      with |S| <= K5_MAXK (all q) and all S for q <= K5_FULLQ;
      seeded random samples of larger S otherwise.
  K6  bookkeeping cross-check (full brute force for q <= K6_FULLQ,
      derived + sampled above): the vset criterion used for the
      'single' count in the 2015z/2115z runs fires for exactly the
      2^h - 2 proper S, while genuine single-row kills are exactly the
      odd proper S: 2^(h-1) - [h odd].  Even proper S are killed only
      jointly by >= 2 rows (the K3078 single/multi attribution is
      corrected; the killed_all verdicts are unaffected).
"""
import sys
import os
import json
import time
from itertools import combinations
from random import Random

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def chi(q, x):
    x %= q
    if x == 0:
        return 0
    return 1 if pow(x, (q - 1) // 2, q) == 1 else -1


def build(q):
    """Geometry + per-(row, class) Delta, tangent pairs, pair data."""
    from oddq_norm_model import labels_and_nmat, verify_cmat, GF4
    from oddq_norm_model_fast import build_geometry_fast as build_geometry
    from oddq_census_q19 import apply_patch, structure

    F0 = GF4(q)
    apply_patch(F0)
    G = build_geometry(q, verbose=False)
    orb_label, nmat, Klog = labels_and_nmat(G)
    verify_cmat(G, nmat)
    st = structure(q, G, orb_label, nmat, Klog, do_B5=False, verbose=False)
    M = G['M']; F = M['F']
    tau = M['tau']; g2 = M['g2']
    fadd, fsub, trace_K = M['fadd'], M['fsub'], M['trace_K']
    tau_K = F._pow(g2, (q + 1) // 2)
    kappa = F.mul(tau_K, tau_K)
    beta = F.mul(tau, tau)
    m2 = F.mul(beta, kappa)          # m^2 = tau^2 tau_K^2
    inv2 = (q + 1) // 2
    d = st['d']
    ncls = q + 1
    h = ncls // 2
    n_po = 2 * (q + 1)
    lab2orb = {l: o for o, l in enumerate(orb_label)}
    point_list = G['point_list']; line_list = G['line_list']
    line_orbit = G['line_orbit']

    rep_line = {}
    for li in range(len(line_list)):
        j = line_orbit[li]
        if j not in rep_line:
            rep_line[j] = li

    asym_pairs = st['asym_pairs']; twin_pairs = st['twin_pairs']
    mpairs = twin_pairs + asym_pairs

    # t per M-pair rep (kept for reference / debugging)
    t_mpair = {}
    for (a, b) in mpairs:
        li = rep_line[a]
        u, v = point_list[line_list[li][0]], point_list[line_list[li][1]]
        m = fsub(F.mul(F.frob2[u], v), F.mul(u, F.frob2[v]))
        mt = F.mul(m, F.inv(tau))
        s = F.mul(mt, F.inv(tau_K))
        v2 = F.mul(v, F.inv(s))
        n = fadd(F.mul(F.frob2[u], v2), F.mul(u, F.frob2[v2]))
        Nu = F._pow(u, q * q + 1)
        Nv = F._pow(v2, q * q + 1)
        Gk = fsub(F.mul(n, F.frob(n)), F.mul(F.mul(4 % q, Nu), F.frob(Nv)))
        t_mpair[(a, b)] = (trace_K(Gk) * inv2) % q

    pair_reps = sorted({min(i, (d - i) % ncls) for i in range(ncls)})
    pair_of = {i: min(i, (d - i) % ncls) for i in range(ncls)}
    tP = {}; epsP = {}
    chi2 = chi(q, 2)
    for i in pair_reps:
        uc = (i + h) % ncls
        c = F._pow(g2, uc)
        sP = F._pow(c, q - 1)
        a_ = F.mul(m2, sP)
        b_ = F.mul(F.frob(m2), F.inv(sP))
        sm = fadd(a_, b_)
        tP[i] = ((q - sm) % q * inv2) % q
        w = F._pow(sP, (q + 1) // 2)
        epsP[i] = chi2 * (1 if w == 1 else -1)

    # tangent pair (class-rep) per asym M-pair
    tang_cls = {}
    for (a, b) in asym_pairs:
        ones = [i for i in range(ncls)
                if nmat[lab2orb[i]][a] + nmat[lab2orb[(i + q + 1) % n_po]][a] == 1]
        assert len(ones) == 2 and pair_of[ones[0]] == pair_of[ones[1]]
        tang_cls[(a, b)] = pair_of[ones[0]]

    # Delta per (M-pair rep row, class)
    Delta = {}
    for (a, b) in mpairs:
        j = a
        for i in range(ncls):
            Delta[(j, i)] = (nmat[lab2orb[i]][j]
                             - nmat[lab2orb[(i + q + 1) % n_po]][j])
    return dict(q=q, d=d, ncls=ncls, h=h, n_po=n_po, F=F, tau=tau, g2=g2,
                asym_pairs=asym_pairs, twin_pairs=twin_pairs,
                pair_reps=pair_reps, pair_of=pair_of, tP=tP, epsP=epsP,
                tang_cls=tang_cls, Delta=Delta, t_mpair=t_mpair)


def verify(q, k5_maxk=4, k5_fullq=13, k5_sample=60, k6_fullq=23,
           k6_sample=200, seed=1234):
    B = build(q)
    d = B['d']; ncls = B['ncls']; h = B['h']; n_po = B['n_po']
    pair_reps = B['pair_reps']; pair_of = B['pair_of']
    asym = B['asym_pairs']; Delta = B['Delta']; tang_cls = B['tang_cls']
    out = {'q': q, 'h': h, 'd': d}
    t0 = time.time()

    # ---- K1: d odd, class pairs partition Z_{q+1} ----
    F = B['F']; tau = B['tau']
    # tau in K^- : tau^{q^2} = -tau  (frob2 = q^2-Frobenius on GF(q^4));
    # hence chi_{GF(q^2)}(tau^2) = tau^{q^2-1} = -1, i.e. d = Klog(tau^2)
    # mod (q+1) is odd.
    tau_q2 = F.frob2[tau]                          # tau^{q^2}
    neg1 = q - 1                                    # field element -1
    chi_identity = (tau_q2 == F.mul(neg1, tau))     # tau^{q^2} = -tau
    k1 = (d % 2 == 1) and chi_identity
    # class pairs {i, d-i} partition Z_{q+1}: every pair rep collects
    # exactly its two classes, and the reps are h in number
    from collections import Counter
    cnt = Counter(pair_of[i] for i in range(ncls))
    if sorted(cnt) != sorted(pair_reps) or any(v != 2 for v in cnt.values()):
        k1 = False
    for i in range(ncls):
        if (d - i) % ncls == i:
            k1 = False
    out['K1_chi_identity_tau_q2_eq_minus_tau'] = chi_identity
    out['K1_d_odd_class_partition'] = k1

    # ---- K2: tau bijection + tangent classes = class pair of tau_j ----
    tau_map = {(a, b): tang_cls[(a, b)] for (a, b) in asym}
    tau_of = {a: tang_cls[(a, b)] for (a, b) in asym}
    tau_inv = {v: k for k, v in tau_map.items()}
    k2 = (len(asym) == h) and (sorted(tau_map.values()) == sorted(pair_reps))
    for (a, b) in asym:
        tc = tau_map[(a, b)]
        for i in range(ncls):
            in_pair = (pair_of[i] == tc)
            if in_pair != (abs(Delta[(a, i)]) == 1):
                k2 = False
    out['K2_tau_bijection_tangent_classes'] = k2

    # ---- K3: row form ----
    k3 = True
    sec_class = {}   # (row a, pair P) -> the class carrying +-2
    for (a, b) in asym:
        covered = set()
        for P in pair_reps:
            i1, i2 = P, (d - P) % ncls
            d1, d2 = Delta[(a, i1)], Delta[(a, i2)]
            if P == tau_map[(a, b)]:
                if not (abs(d1) == 1 and abs(d2) == 1):
                    k3 = False
            else:
                if (abs(d1) == 2 and d2 == 0):
                    sec_class[(a, P)] = i1
                elif (d1 == 0 and abs(d2) == 2):
                    sec_class[(a, P)] = i2
                else:
                    k3 = False
            covered.add(i1); covered.add(i2)
        if covered != set(range(ncls)):
            k3 = False
    out['K3_row_form'] = k3

    # ---- zeroability of a single row on S (exact, signs brute force) ----
    def row_zeroable(a, S):
        """True iff some sign assignment on classes(S) zeroes row a."""
        contribs = []
        for P in S:
            i1, i2 = P, (d - P) % ncls
            d1, d2 = Delta[(a, i1)], Delta[(a, i2)]
            vals = {z1 * d1 + z2 * d2 for z1 in (1, -1) for z2 in (1, -1)}
            contribs.append(vals)
        sums = {0}
        for vals in contribs:
            sums = {s + v for s in sums for v in vals}
        return 0 in sums

    # ---- K4: mechanism for odd S ----
    k4 = True
    k4_checks = 0
    for k in range(1, h, 2):
        for S in combinations(pair_reps, k):
            Sset = set(S)
            for Pstar in pair_reps:
                if Pstar in Sset:
                    continue
                j = tau_inv[Pstar][0]
                cls = [sec_class[(j, P)] for P in S]
                if len(set(cls)) != len(cls):
                    k4 = False
                for P in S:
                    if abs(Delta[(j, sec_class[(j, P)])]) != 2:
                        k4 = False
                k4_checks += 1
    out['K4_odd_mechanism'] = k4
    out['K4_checks'] = k4_checks

    # ---- K5: brute-force characterization ----
    # claim: row a on S is zeroable  iff  (|S| even or tau_a in S)
    k5 = True
    k5_checks = 0
    rng = Random(seed)
    for k in range(1, h):
        Ss = list(combinations(pair_reps, k))
        if not (q <= k5_fullq or k <= k5_maxk):
            Ss = [Ss[i] for i in rng.sample(range(len(Ss)),
                                            min(k5_sample, len(Ss)))]
        for S in Ss:
            Sset = set(S)
            for (a, b) in asym:
                z = row_zeroable(a, S)
                c = (len(S) % 2 == 0) or (tau_of[a] in Sset)
                if z != c:
                    k5 = False
                k5_checks += 1
    out['K5_kill_characterization'] = k5
    out['K5_checks'] = k5_checks

    # ---- K6: vset-single vs genuine single counts ----
    def vset_single(S):
        # fires iff some row where every pair of S can contribute nonzero,
        # i.e. (by K3) some row whose tangent pair is outside S
        for (a, b) in asym:
            ok = True
            for P in S:
                i2 = (d - P) % ncls
                d1, d2 = Delta[(a, P)], Delta[(a, i2)]
                if 0 in {z1 * d1 + z2 * d2 for z1 in (1, -1) for z2 in (1, -1)}:
                    ok = False
                    break
            if ok:
                return True
        return False

    exp_vset = 2 ** h - 2
    exp_genuine = 2 ** (h - 1) - (1 if h % 2 == 1 else 0)
    nproper = 2 ** h - 2
    if q <= k6_fullq:
        nvset = 0; ngenuine = 0; nmulti = 0
        for k in range(1, h):
            for S in combinations(pair_reps, k):
                if vset_single(S):
                    nvset += 1
                if any(not row_zeroable(a, S) for (a, b) in asym):
                    ngenuine += 1
                else:
                    nmulti += 1
        k6 = (nvset == exp_vset and ngenuine == exp_genuine
              and nmulti == nproper - exp_genuine)
        out['K6_mode'] = 'full'
        out['K6_vset_single_count'] = nvset
        out['K6_genuine_single_count'] = ngenuine
        out['K6_genuinely_multi_count'] = nmulti
    else:
        # derived counts (from the K5-verified characterization) plus a
        # seeded sample spot-check of both counters
        nvset = 0; ngenuine = 0; nsamp = 0
        for k in range(1, h):
            Ss = list(combinations(pair_reps, k))
            for S in rng.sample(Ss, min(k6_sample, len(Ss))):
                nsamp += 1
                if vset_single(S):
                    nvset += 1
                if any(not row_zeroable(a, S) for (a, b) in asym):
                    ngenuine += 1
        # sampled expectation: vset fires for every proper S; genuine
        # single iff |S| odd
        k6 = all(True for _ in ())  # placeholder replaced below
        samp_vset_expect = nsamp
        samp_genuine_expect = sum(1 for _ in ())  # recomputed below
        # recompute sampled expectation exactly
        rng2 = Random(seed)
        sv = 0; sg = 0; n2 = 0
        for k in range(1, h):
            Ss = list(combinations(pair_reps, k))
            for S in rng2.sample(Ss, min(k6_sample, len(Ss))):
                n2 += 1
                sv += 1                      # vset fires for all proper S
                if k % 2 == 1:
                    sg += 1
        k6 = (nvset == sv and ngenuine == sg)
        out['K6_mode'] = 'derived+sample'
        out['K6_sample_size'] = n2
        out['K6_vset_single_count'] = exp_vset
        out['K6_genuine_single_count'] = exp_genuine
        out['K6_genuinely_multi_count'] = nproper - exp_genuine
    out['K6_vset_single_expected'] = exp_vset
    out['K6_genuine_single_expected'] = exp_genuine
    out['K6_multi_expected'] = nproper - exp_genuine
    out['K6_ok'] = k6
    out['time'] = round(time.time() - t0, 1)
    return out


def main():
    qs = [int(x) for x in sys.argv[1:]] or [3, 5, 7, 11, 13]
    results = []
    allpass = True
    for q in qs:
        r = verify(q)
        ok = (r['K1_d_odd_class_partition']
              and r['K1_chi_identity_tau_q2_eq_minus_tau']
              and r['K2_tau_bijection_tangent_classes'] and r['K3_row_form']
              and r['K4_odd_mechanism'] and r['K5_kill_characterization']
              and r['K6_ok'])
        allpass = allpass and ok
        print(f"q={q}: K1={r['K1_d_odd_class_partition']}/{r['K1_chi_identity_tau_q2_eq_minus_tau']} "
              f"K2={r['K2_tau_bijection_tangent_classes']} K3={r['K3_row_form']} "
              f"K4={r['K4_odd_mechanism']}({r['K4_checks']}) "
              f"K5={r['K5_kill_characterization']}({r['K5_checks']}) "
              f"K6={r['K6_ok']}[{r['K6_mode']}] "
              f"(vset {r['K6_vset_single_count']}=={r['K6_vset_single_expected']}, "
              f"genuine {r['K6_genuine_single_count']}=={r['K6_genuine_single_expected']}, "
              f"multi {r['K6_genuinely_multi_count']}) [{r['time']}s] "
              f"{'PASS' if ok else 'FAIL'}", flush=True)
        results.append(r)
    print('ALL PASS' if allpass else 'FAIL')
    outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          '..', 'outputs')
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, 'odd_kill.json'), 'w') as f:
        json.dump({'results': results, 'all_pass': allpass}, f, indent=1)


if __name__ == '__main__':
    main()
