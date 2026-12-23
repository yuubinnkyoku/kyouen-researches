"""
Analyze the 2-row kill mechanisms for even |S| (esp. |S|=2) in the z-system.

For S = {P1, P2} and each killing pair of rows {j, j'}, classify:
  - case: both rows secant-secant (tau not in S), one tangent, two tangent
  - for both-secant: whether the kill is the "same class choice, opposite
    delta-product" pattern: c_{P1}(j) == c_{P1}(j'), c_{P2}(j) == c_{P2}(j')
    and delta products differ
  - for tangent-involving: the exact contradiction structure
"""
import sys, json
from itertools import combinations

sys.path.insert(0, 'scripts')
from oddq_norm_model import labels_and_nmat, verify_cmat, GF4
from oddq_norm_model_fast import build_geometry_fast as build_geometry
from oddq_census_q19 import apply_patch, structure


def chi(q, x):
    x %= q
    if x == 0:
        return 0
    return 1 if pow(x, (q - 1) // 2, q) == 1 else -1


def build_system(q):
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
    m2 = F.mul(beta, kappa)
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

    def line_t(u, v):
        m = fsub(F.mul(F.frob2[u], v), F.mul(u, F.frob2[v]))
        mt = F.mul(m, F.inv(tau))
        s = F.mul(mt, F.inv(tau_K))
        v2 = F.mul(v, F.inv(s))
        n = fadd(F.mul(F.frob2[u], v2), F.mul(u, F.frob2[v2]))
        Nu = F._pow(u, q * q + 1)
        Nv = F._pow(v2, q * q + 1)
        Gk = fsub(F.mul(n, F.frob(n)), F.mul(F.mul(4 % q, Nu), F.frob(Nv)))
        return (trace_K(Gk) * inv2) % q

    asym_pairs = st['asym_pairs']
    t_mpair = {}
    for (a, b) in asym_pairs:
        li = rep_line[a]
        u, v = point_list[line_list[li][0]], point_list[line_list[li][1]]
        t_mpair[(a, b)] = line_t(u, v)
    pair_reps = sorted({min(i, (d - i) % ncls) for i in range(ncls)})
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
    pair_of = {}
    for i in range(ncls):
        pair_of[i] = min(i, (d - i) % ncls)
    # Delta rows and tangent pairs
    Delta = {}
    tang_pair = {}
    for (a, b) in asym_pairs:
        j = a
        ones = [i for i in range(ncls)
                if nmat[lab2orb[i]][j] + nmat[lab2orb[(i + q + 1) % n_po]][j] == 1]
        tang_pair[j] = pair_of[ones[0]]
        for i in range(ncls):
            Delta[(j, i)] = (nmat[lab2orb[i]][j]
                             - nmat[lab2orb[(i + q + 1) % n_po]][j])
    return dict(q=q, d=d, h=h, ncls=ncls, asym=[a for (a, b) in asym_pairs],
                t_mpair=t_mpair, tP=tP, epsP=epsP, Delta=Delta,
                tang_pair=tang_pair, pair_reps=pair_reps,
                lab2orb=lab2orb, nmat=nmat, n_po=n_po)


def analyze_pair_kills(S, sysd, verbose=True):
    q = sysd['q']; h = sysd['h']; ncls = sysd['ncls']; d = sysd['d']
    Delta = sysd['Delta']; tang = sysd['tang_pair']
    asym = sysd['asym']
    P1, P2 = S
    i1, i1b = P1, (d - P1) % ncls
    i2, i2b = P2, (d - P2) % ncls
    results = []
    for (j, jj) in combinations(asym, 2):
        # is the 2-row system unsolvable?
        rows = [j, jj]
        # brute force over 4 signs
        import itertools
        solvable = False
        for z1a, z1b, z2a, z2b in itertools.product((1, -1), repeat=4):
            v1 = z1a * Delta[(j, i1)] + z1b * Delta[(j, i1b)]
            v2 = z2a * Delta[(j, i2)] + z2b * Delta[(j, i2b)]
            w1 = z1a * Delta[(jj, i1)] + z1b * Delta[(jj, i1b)]
            w2 = z2a * Delta[(jj, i2)] + z2b * Delta[(jj, i2b)]
            if v1 + v2 == 0 and w1 + w2 == 0:
                solvable = True
                break
        if solvable:
            continue
        # classify
        tj_in = tang[j] in S
        tjj_in = tang[jj] in S
        case = ('T' if tj_in else 'S') + ('T' if tjj_in else 'S')
        results.append({'rows': (j, jj), 'case': case,
                        'tang_j': tang[j], 'tang_jj': tang[jj]})
    return results


if __name__ == '__main__':
    qs = [int(x) for x in sys.argv[1:]] or [7, 11, 13]
    for q in qs:
        sysd = build_system(q)
        d = sysd['d']; ncls = sysd['ncls']
        pair_reps = sysd['pair_reps']
        from collections import Counter
        cnt = Counter()
        details = []
        for S in combinations(pair_reps, 2):
            res = analyze_pair_kills(list(S), sysd)
            cnt[len(res)] += 1
            for r in res:
                cnt['case_' + r['case']] += 1
            details.append((S, res))
        print(f"q={q}: |S|=2 sets: {len(details)}, killing row-pairs per S "
              f"(histogram): { {k: v for k, v in cnt.items() if isinstance(k, int)} }")
        print(f"   case histogram: { {k: v for k, v in cnt.items() if isinstance(k, str)} }")
        # print a few examples
        for S, res in details[:4]:
            print(f"   S={S}: {len(res)} killing pairs, e.g.",
                  [(r['rows'], r['case'], r['tang_j'], r['tang_jj']) for r in res[:3]])
