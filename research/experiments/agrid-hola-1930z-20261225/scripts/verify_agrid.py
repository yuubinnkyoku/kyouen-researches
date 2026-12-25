#!/usr/bin/env python3
"""verify_agrid.py — A-INTERSECT: full N-cycle class structure in
(S_{n1} x ... x S_{nd}) cap A_N (pairwise coprime odd ni) and
Hol(C_N) cap A_N (N odd).

Single-file verifier, stdlib only, deterministic.

Checks:
 1. grid_a_small      — full enumeration for small 2D pairs: all full
                        mn-cycles even, #full, classes == 2, class sizes
                        |G|/N, orbit count 1+[N square], im mu == E_N,
                        c^a ~ c iff a in E_N, ratio == 2.
 2. grid_a_structural — normalizer route for larger tuples (any d):
                        |N_Gamma(<c>)| == N*phi(N), mu(x_a) == a,
                        sign(x_a) == Lerch(a,N), fiber parity constant,
                        im mu_Gamma == U(N), im mu_G == E_N,
                        N_Gamma(<c>) subset A iff N square, ratio 2.
 3. hol_a_census      — odd N in [3,81]: full cycles all even,
                        R(Hol cap A) == R(Hol), per-orbit split rule
                        (split iff N non-square and im mu_O subset E_N
                        iff all translation-type components have even
                        exponent), im mu_{G'} == im mu_O cap E_N,
                        ratio(Hol cap A) == ratio(Hol)*(1+[non-sq]),
                        classes == ratio.
 4. lerch_cross       — direct permutation sign vs K3261 closed form on
                        all N touched, plus grid sign formula
                        sign((sigma_i)) == prod sign(sigma_i)^{N/n_i}.
 5. regressions       — K3260 A_9 data, K3262 Hol(C_9)/(C_25)/(C_27),
                        COR-ALTN m=1, Hol(C_27) cap A orbit data.
"""

import itertools
import json
import math
import os
import sys
import time

RESULTS = {}
LOG = []


def log(msg):
    LOG.append(msg)
    print(msg)


# ---------------------------------------------------------------- basics

def factorize(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def phi(n):
    r = 1
    for p, e in factorize(n).items():
        r *= (p - 1) * p ** (e - 1)
    return r


def sf(n):
    r = 1
    for p, e in factorize(n).items():
        if e % 2 == 1:
            r *= p
    return r


def is_square(n):
    r = math.isqrt(n)
    return r * r == n


def jacobi(a, n):
    a %= n
    r = 1
    while a != 0:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            r = -r
        a %= n
    return r if n == 1 else 0


def lerch_sign(a, N):
    """K3261 THM-LERCH closed form: sgn(x->ax) on Z/N for a in U(N)."""
    e0 = factorize(N).get(2, 0)
    if e0 == 0:
        return jacobi(a, sf(N))
    if e0 == 1:
        return 1
    return -1 if a % 4 == 3 else 1


def unit_group(N):
    return [a for a in range(1, N) if math.gcd(a, N) == 1]


def e_group(N):
    return [a for a in unit_group(N) if lerch_sign(a, N) == 1]


def unit_gens(N):
    """small deterministic generating set of U(N) (multiplicative)."""
    return _mult_gens(unit_group(N), N)


def e_gens(N):
    """small deterministic generating set of E_N (multiplicative)."""
    return _mult_gens(e_group(N), N)


def _mult_gens(group_list, N):
    U = group_list
    sub = {1}
    gens = []
    for u in U:
        if u in sub:
            continue
        gens.append(u)
        frontier = list(sub)
        cur = set(sub)
        while frontier:
            new = []
            for x in frontier:
                for g in gens:
                    y = (x * g) % N
                    if y not in cur:
                        cur.add(y)
                        new.append(y)
            frontier = new
        sub = cur
        if len(sub) == len(U):
            break
    return gens


# ---------------------------------------------------------------- perms

def perm_sign(p):
    n = len(p)
    seen = [False] * n
    s = 1
    for i in range(n):
        if not seen[i]:
            j = i
            l = 0
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            if l % 2 == 0:
                s = -s
    return s


def perm_compose(p, q):
    """(p o q)(i) = p(q(i))."""
    return tuple(p[q[i]] for i in range(len(p)))


def perm_inv(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


def is_full_cycle(p):
    n = len(p)
    x = 0
    for i in range(n):
        x = p[x]
        if x == 0:
            return i == n - 1
    return False


def powers_of(c):
    """[id, c, c^2, ..., c^{N-1}] for full N-cycle c."""
    n = len(c)
    out = [tuple(range(n))]
    for _ in range(n - 1):
        out.append(perm_compose(c, out[-1]))
    return out


def cyclic_set(c):
    return frozenset(powers_of(c))


def all_perms(n):
    return list(itertools.permutations(range(n)))


def bfs_orbits(reps, gens, act):
    """orbits of action act(g, r) under group generated by gens."""
    seen = set()
    orbits = []
    for r in reps:
        if r in seen:
            continue
        orb = {r}
        frontier = [r]
        seen.add(r)
        while frontier:
            new = []
            for e in frontier:
                for g in gens:
                    y = act(g, e)
                    if y not in orb:
                        orb.add(y)
                        seen.add(y)
                        new.append(y)
            frontier = new
        orbits.append(orb)
    return orbits


def subgroups_of(fulls):
    """map subgroup (frozenset) -> one generator, via covered-set."""
    sub2gen = {}
    covered = set()
    for c in fulls:
        if c in covered:
            continue
        pw = powers_of(c)
        H = frozenset(pw)
        sub2gen[H] = c
        covered.update(pw)
    return sub2gen


# ---------------------------------------------------------------- grid (d-dim)

def grid_strides(ns):
    d = len(ns)
    strides = [1] * d
    for i in range(d - 2, -1, -1):
        strides[i] = strides[i + 1] * ns[i + 1]
    return strides


def grid_perm(ns, sigmas):
    d = len(ns)
    strides = grid_strides(ns)
    N = strides[0] * ns[0]
    p = [0] * N
    for i in range(N):
        r = i
        j = 0
        for k in range(d):
            j += sigmas[k][r // strides[k]] * strides[k]
            r %= strides[k]
        p[i] = j
    return tuple(p)


def grid_sign_formula(ns, sigmas):
    N = grid_strides(ns)[0] * ns[0]
    s = 1
    for k in range(len(ns)):
        if perm_sign(sigmas[k]) == -1 and (N // ns[k]) % 2 == 1:
            s = -s
    return s


def grid_gens_G(ns):
    """generators of G = Gamma cap A_N for pairwise coprime odd ns."""
    d = len(ns)
    gens = []
    id_sigs = [tuple(range(n)) for n in ns]
    for k1 in range(d):
        for k2 in range(k1 + 1, d):
            for i in range(ns[k1] - 1):
                t1 = list(range(ns[k1]))
                t1[i], t1[i + 1] = t1[i + 1], t1[i]
                for j in range(ns[k2] - 1):
                    t2 = list(range(ns[k2]))
                    t2[j], t2[j + 1] = t2[j + 1], t2[j]
                    sig = list(id_sigs)
                    sig[k1] = tuple(t1)
                    sig[k2] = tuple(t2)
                    gens.append(grid_perm(ns, sig))
    for k in range(d):
        if ns[k] >= 3:
            for i in range(ns[k] - 2):
                t = list(range(ns[k]))
                a, b, c = i, i + 1, i + 2
                t[a], t[b], t[c] = b, c, a
                sig = list(id_sigs)
                sig[k] = tuple(t)
                gens.append(grid_perm(ns, sig))
    return gens


def grid_case_full(m, n):
    """full enumeration for small 2D pair."""
    N = m * n
    ns = (m, n)
    if m == 1:
        gamma = all_perms(n)  # grid (1,n) is just S_n on n points
    else:
        gamma = [grid_perm(ns, (s, t))
                 for s in all_perms(m) for t in all_perms(n)]
    G = [p for p in gamma if perm_sign(p) == 1]
    fulls = [p for p in G if is_full_cycle(p)]
    sub2gen = subgroups_of(fulls)
    reps = list(sub2gen.keys())
    gens = grid_gens_G(ns)

    def act_sub(g, H):
        c = sub2gen[H]
        return cyclic_set(perm_compose(perm_compose(g, c), perm_inv(g)))

    orbits = bfs_orbits(reps, gens, act_sub)

    def act_el(g, c):
        return perm_compose(perm_compose(g, c), perm_inv(g))

    classes = bfs_orbits(fulls, gens, act_el)
    im_mu = []
    for orb in orbits:
        H = next(iter(orb))
        c = sub2gen[H]
        cpow = {p: k for k, p in enumerate(powers_of(c))}
        imu = set()
        for g in G:
            y = perm_compose(perm_compose(g, c), perm_inv(g))
            if y in cpow:
                imu.add(cpow[y])
        im_mu.append(sorted(imu))
    return {
        "N": N, "absG": len(G), "absGamma": len(gamma),
        "nfull": len(fulls), "nsub": len(reps),
        "orbits": sorted(len(o) for o in orbits),
        "nclasses": len(classes),
        "class_sizes": sorted(len(c) for c in classes),
        "im_mu": im_mu,
        "E": sorted(e_group(N)), "U": sorted(unit_group(N)),
    }


def grid_normalizer(ns, full_mu_check=True):
    """structural enumeration of N_Gamma(<c>) for canonical
    c = (shift_1, ..., shift_d); returns (c, entries) where each entry
    is (element, sigmas, a, sign). Requires pairwise coprime ns."""
    d = len(ns)
    N = grid_strides(ns)[0] * ns[0]
    shifts = [tuple((i + 1) % n for i in range(n)) for n in ns]
    c = grid_perm(ns, tuple(shifts))
    assert is_full_cycle(c)
    orders = []
    for k in range(d):
        o = [0]
        x = shifts[k][0]
        while x != 0:
            o.append(x)
            x = shifts[k][x]
        orders.append(o)
    cpow = {p: k for k, p in enumerate(powers_of(c))}
    entries = []
    idx = 0
    for a in unit_group(N):
        pis = []
        for k in range(d):
            nk = ns[k]
            ak = a % nk
            p = [0] * nk
            for t in range(nk):
                p[orders[k][t]] = orders[k][(ak * t) % nk]
            pis.append(tuple(p))
        for ks in itertools.product(*[range(n) for n in ns]):
            sig = []
            for k in range(d):
                cur = list(range(ns[k]))
                for _ in range(ks[k]):
                    cur = [shifts[k][cur[t]] for t in range(ns[k])]
                sig.append(tuple(cur[pis[k][t]] for t in range(ns[k])))
            # sign via verified formula (LEM-CRT-SIGN); direct check on
            # canonical elements (ks all zero) and every 97th element.
            sgn = grid_sign_formula(ns, tuple(sig))
            do_direct = (all(k == 0 for k in ks)) or (idx % 97 == 0)
            if full_mu_check or do_direct:
                el = grid_perm(ns, tuple(sig))
                assert perm_sign(el) == sgn, ("sign mismatch", ns, a)
                y = perm_compose(perm_compose(el, c), perm_inv(el))
                assert cpow[y] == a, ("mu mismatch", ns, a)
            entries.append((tuple(sig), a, sgn))
            idx += 1
    return c, entries


def grid_case_structural(ns):
    N = grid_strides(ns)[0] * ns[0]
    full_check = N <= 120
    c, els = grid_normalizer(ns, full_mu_check=full_check)
    signs = {}
    fibers = {}
    for (sig, a, sgn) in els:
        signs[a] = sgn
        fibers.setdefault(a, []).append(sgn)
    fiber_const = all(len(set(v)) == 1 for v in fibers.values())
    sign_ok = all(signs[a] == lerch_sign(a, N) for a in signs)
    imu_gamma = sorted(signs.keys())
    imu_G = sorted(a for a in signs if signs[a] == 1)
    N_in_A = all(v == 1 for v in signs.values())
    E = sorted(e_group(N))
    absG = 1
    for n in ns:
        absG *= math.factorial(n)
    absG //= 2
    nfull = 1
    for n in ns:
        nfull *= math.factorial(n - 1)
    ratio = nfull * N // absG
    pred_in_A = is_square(N)
    if pred_in_A:
        norbits, imu_po = 2, [sorted(unit_group(N))] * 2
    else:
        norbits, imu_po = 1, [E]
    classes = sum(phi(N) // len(im) for im in imu_po)
    return {
        "ns": list(ns), "N": N, "absN_norm": len(els),
        "exp_absN_norm": N * phi(N), "full_mu_check": full_check,
        "fiber_const": fiber_const, "sign_matches_lerch": sign_ok,
        "imu_gamma_is_U": imu_gamma == sorted(unit_group(N)),
        "imu_G": imu_G, "E": E, "imu_G_is_E": imu_G == E,
        "N_norm_in_A": N_in_A, "pred_in_A": pred_in_A,
        "absG": absG, "nfull": nfull, "ratio": ratio,
        "orbits": norbits, "classes": classes,
    }


# ---------------------------------------------------------------- hol

def hol_elements(N):
    els = []
    for a in unit_group(N):
        for b in range(N):
            els.append((tuple((a * x + b) % N for x in range(N)), a, b))
    return els


def hol_case(N):
    els = hol_elements(N)
    fulls = [(p, a, b) for (p, a, b) in els if is_full_cycle(p)]
    all_even = all(perm_sign(p) == 1 for (p, a, b) in fulls)
    Gp = [(p, a, b) for (p, a, b) in els if perm_sign(p) == 1]
    sub2gen = subgroups_of([p for (p, a, b) in fulls])
    reps = list(sub2gen.keys())
    t = tuple((x + 1) % N for x in range(N))
    gensH = [t] + [tuple((u * x) % N for x in range(N))
                   for u in unit_gens(N)]
    gensG = [t] + [tuple((u * x) % N for x in range(N))
                   for u in e_gens(N)]

    def act_sub(g, H):
        c = sub2gen[H]
        return cyclic_set(perm_compose(perm_compose(g, c), perm_inv(g)))

    orbitsH = bfs_orbits(reps, gensH, act_sub)
    orbitsG = bfs_orbits(reps, gensG, act_sub)

    def act_el(g, c):
        return perm_compose(perm_compose(g, c), perm_inv(g))

    classesH = bfs_orbits([p for (p, a, b) in fulls], gensH, act_el)
    classesG = bfs_orbits([p for (p, a, b) in fulls], gensG, act_el)
    E = set(e_group(N))
    square = is_square(N)
    per_orbit = []
    g_index = {}
    for i, orb in enumerate(orbitsG):
        for H in orb:
            g_index[H] = i
    fac = factorize(N)
    for orb in orbitsH:
        H = next(iter(orb))
        c = sub2gen[H]
        cpow = {p: k for k, p in enumerate(powers_of(c))}
        imu_O, imu_Gp = set(), set()
        for (p, a, b) in els:
            y = perm_compose(perm_compose(p, c), perm_inv(p))
            if y in cpow:
                imu_O.add(cpow[y])
                if perm_sign(p) == 1:
                    imu_Gp.add(cpow[y])
        split_pred = (not square) and (imu_O <= E)
        # component-type prediction: rep multiplier a of c = m_{a,b}
        a_rep = (c[1] - c[0]) % N
        comp_pred = not square
        for q, k in fac.items():
            pk = q ** k
            if a_rep % pk == 1:  # translation-type component
                if k % 2 == 1:
                    comp_pred = False
        gidx = {}
        for H2 in orb:
            gidx[g_index[H2]] = gidx.get(g_index[H2], 0) + 1
        measured_split = len(gidx) > 1
        gsize = {i2: len(orbitsG[i2]) for i2 in gidx}
        ok_refine = all(s in (len(orb), len(orb) // 2)
                        for s in gsize.values())
        ok_imu = imu_Gp == (imu_O & E)
        cls_pred = sum(phi(N) // len(imu_Gp) for _ in gidx)
        per_orbit.append({
            "sizeH": len(orb), "a_rep": a_rep,
            "im_mu_O": sorted(imu_O), "im_mu_Gp": sorted(imu_Gp),
            "split_pred": split_pred, "comp_pred": comp_pred,
            "measured_split": measured_split, "ok_refine": ok_refine,
            "ok_imu": ok_imu, "classes_pred": cls_pred,
        })
    absHol = N * phi(N)
    absG = len(Gp)
    nfull = len(fulls)
    ratioH = nfull * N // absHol
    ratioG = nfull * N // absG
    return {
        "N": N, "absHol": absHol, "absG": absG, "nfull": nfull,
        "all_full_even": all_even,
        "orbitsH": sorted(len(o) for o in orbitsH),
        "orbitsG": sorted(len(o) for o in orbitsG),
        "nclassesH": len(classesH), "nclassesG": len(classesG),
        "ratioH": ratioH, "ratioG": ratioG, "square": square,
        "per_orbit": per_orbit,
    }


# ---------------------------------------------------------------- checks

def check_grid_a_small():
    cases = [(1, 3), (1, 5), (1, 7), (1, 9), (3, 5), (3, 7)]
    ok = True
    out = []
    for (m, n) in cases:
        N = m * n
        r = grid_case_full(m, n)
        exp_full = math.factorial(m - 1) * math.factorial(n - 1)
        exp_absG = math.factorial(m) * math.factorial(n) // 2
        c1 = r["nfull"] == exp_full
        c2 = r["absG"] == exp_absG
        c3 = r["nclasses"] == 2
        c4 = sorted(set(r["class_sizes"])) == [exp_absG // N]
        c5 = (len(r["orbits"]) == (2 if is_square(N) else 1)
              and sum(r["orbits"]) == r["nsub"])
        c6 = all(im == r["E"] for im in r["im_mu"])
        c7 = r["nfull"] * N == 2 * exp_absG
        c8 = sum(phi(N) // len(im) for im in r["im_mu"]) == r["nclasses"]
        allok = all([c1, c2, c3, c4, c5, c6, c7, c8])
        ok = ok and allok
        out.append({"m": m, "n": n, "N": N, "nfull": r["nfull"],
                    "absG": r["absG"], "nclasses": r["nclasses"],
                    "class_sizes": r["class_sizes"], "orbits": r["orbits"],
                    "im_mu": r["im_mu"], "E": r["E"], "nsub": r["nsub"],
                    "checks": [c1, c2, c3, c4, c5, c6, c7, c8]})
        log(f"  ({m},{n}): N={N} #full={r['nfull']} |G|={r['absG']} "
            f"cls={r['nclasses']} sizes={r['class_sizes']} "
            f"orbits={r['orbits']} im_mu={r['im_mu']} "
            f"-> {'OK' if allok else 'FAIL'}")
    RESULTS["grid_a_small"] = {"ok": ok, "cases": out}
    return ok


def check_grid_a_structural():
    cases = [(3, 5), (3, 7), (5, 7), (5, 9), (7, 9), (3, 25),
             (9, 25), (1, 9), (1, 15), (1, 21), (3, 5, 7), (1, 3, 25)]
    ok = True
    out = []
    for ns in cases:
        r = grid_case_structural(ns)
        c = (r["absN_norm"] == r["exp_absN_norm"]
             and r["fiber_const"] and r["sign_matches_lerch"]
             and r["imu_gamma_is_U"] and r["imu_G_is_E"]
             and r["N_norm_in_A"] == r["pred_in_A"]
             and r["ratio"] == 2 and r["classes"] == 2)
        ok = ok and c
        out.append(r)
        log(f"  {ns}: N={r['N']} |N_Gamma|={r['absN_norm']} "
            f"fiber_const={r['fiber_const']} "
            f"lerch={r['sign_matches_lerch']} "
            f"im_mu_G=E:{r['imu_G_is_E']} in_A={r['N_norm_in_A']}"
            f"(pred {r['pred_in_A']}) ratio={r['ratio']} "
            f"cls={r['classes']} -> {'OK' if c else 'FAIL'}")
    RESULTS["grid_a_structural"] = {"ok": ok, "cases": out}
    return ok


def check_hol_a_census():
    Ns = sorted(set(list(range(3, 82, 2)) + [63, 75, 81]))
    ok = True
    out = []
    for N in Ns:
        r = hol_case(N)
        ca = r["all_full_even"]
        cb = sum(r["orbitsH"]) == sum(r["orbitsG"])
        exp_ratioG = r["ratioH"] * (1 if r["square"] else 2)
        cc = r["ratioG"] == exp_ratioG
        cd = (r["nclassesG"] == r["ratioG"]
              and r["nclassesH"] == r["ratioH"])
        ce = all(po["split_pred"] == po["measured_split"]
                 == po["comp_pred"]
                 and po["ok_refine"] and po["ok_imu"]
                 for po in r["per_orbit"])
        cf = sum(po["classes_pred"] for po in r["per_orbit"]) == r["nclassesG"]
        allok = all([ca, cb, cc, cd, ce, cf])
        ok = ok and allok
        out.append({"N": N, "absHol": r["absHol"], "absG": r["absG"],
                    "nfull": r["nfull"], "orbitsH": r["orbitsH"],
                    "orbitsG": r["orbitsG"], "ratioH": r["ratioH"],
                    "ratioG": r["ratioG"], "nclassesG": r["nclassesG"],
                    "square": r["square"], "per_orbit": r["per_orbit"],
                    "checks": [ca, cb, cc, cd, ce, cf]})
        log(f"  N={N}: |Hol|={r['absHol']} |G'|={r['absG']} "
            f"#full={r['nfull']} even={ca} oH={r['orbitsH']} "
            f"oG={r['orbitsG']} rH={r['ratioH']} rG={r['ratioG']} "
            f"cls={r['nclassesG']} sq={r['square']} "
            f"-> {'OK' if allok else 'FAIL'}")
    RESULTS["hol_a_census"] = {"ok": ok, "cases": out}
    return ok


def check_lerch_cross():
    Ns = set(range(3, 82, 2)) | {8, 12, 16, 20, 24, 32, 48, 64, 225}
    ok = True
    cnt = 0
    for N in sorted(Ns):
        for a in unit_group(N):
            p = tuple((a * x) % N for x in range(N))
            if perm_sign(p) != lerch_sign(a, N):
                ok = False
                log(f"  lerch FAIL N={N} a={a}")
            cnt += 1
    pairs = [(1, 3), (1, 5), (1, 7), (3, 5), (3, 7), (5, 5), (4, 6),
             (1, 9), (2, 3), (4, 5)]
    gok = True
    gcnt = 0
    for (m, n) in pairs:
        for sigma in all_perms(m):
            for tau in all_perms(n):
                p = grid_perm((m, n), (sigma, tau))
                if perm_sign(p) != grid_sign_formula((m, n), (sigma, tau)):
                    gok = False
                    log(f"  grid sign formula FAIL ({m},{n})")
                gcnt += 1
    ok = ok and gok
    log(f"  lerch: {cnt} pairs OK={ok}; grid sign formula: {gcnt} "
        f"pairs OK={gok}")
    RESULTS["lerch_cross"] = {"ok": ok, "pairs": cnt, "grid_pairs": gcnt}
    return ok


def check_regressions():
    ok = True
    out = {}
    r = grid_case_full(1, 9)
    a9_ok = (r["orbits"] == [3360, 3360] and r["nfull"] == 40320
             and r["nclasses"] == 2 and r["im_mu"] == [r["U"], r["U"]]
             and r["absG"] == 181440
             and r["absG"] // r["orbits"][0] == 54)
    out["A9"] = {"orbits": r["orbits"], "nfull": r["nfull"],
                 "nclasses": r["nclasses"], "ok": a9_ok}
    ok = ok and a9_ok
    log(f"  A_9: orbits={r['orbits']} #full={r['nfull']} "
        f"cls={r['nclasses']} |N(c)|={r['absG'] // r['orbits'][0]} "
        f"-> {'OK' if a9_ok else 'FAIL'}")
    for N, exp_rH, exp_noH in [(9, 3, 2), (25, 5, 2), (27, 9, 3)]:
        h = hol_case(N)
        h_ok = (h["ratioH"] == exp_rH and len(h["orbitsH"]) == exp_noH
                and h["nclassesH"] == exp_rH)
        if N == 9:
            h_ok = h_ok and h["ratioG"] == 3 and h["absG"] == h["absHol"]
        if N == 25:
            h_ok = h_ok and h["ratioG"] == 5 and h["absG"] == h["absHol"]
        if N == 27:
            h_ok = (h_ok and h["ratioG"] == 18
                    and h["absG"] == h["absHol"] // 2
                    and h["orbitsG"] == [1, 1, 1, 3, 3]
                    and h["nclassesG"] == 18)
        out[f"Hol{N}"] = {"orbitsH": h["orbitsH"], "ratioH": h["ratioH"],
                          "orbitsG": h["orbitsG"], "ratioG": h["ratioG"],
                          "ok": h_ok}
        ok = ok and h_ok
        log(f"  Hol(C_{N}): oH={h['orbitsH']} rH={h['ratioH']} "
            f"oG={h['orbitsG']} rG={h['ratioG']} "
            f"-> {'OK' if h_ok else 'FAIL'}")
    h27 = hol_case(27)
    po_ok = (len(h27["per_orbit"]) == 3
             and h27["per_orbit"][0]["sizeH"] == 1
             and h27["per_orbit"][0]["measured_split"] is False
             and h27["per_orbit"][1]["measured_split"] is True
             and h27["per_orbit"][2]["measured_split"] is True)
    out["Hol27capA"] = {"per_orbit": h27["per_orbit"], "ok": po_ok}
    ok = ok and po_ok
    log(f"  Hol(C_27)capA per-orbit: "
        f"{[(p['sizeH'], p['measured_split']) for p in h27['per_orbit']]} "
        f"-> {'OK' if po_ok else 'FAIL'}")
    for n in (3, 5, 7):
        r = grid_case_full(1, n)
        c = (r["nclasses"] == 2 and r["nfull"] == math.factorial(n - 1)
             and r["absG"] == math.factorial(n) // 2)
        out[f"A{n}"] = {"ok": c, "nclasses": r["nclasses"],
                        "nfull": r["nfull"]}
        ok = ok and c
        log(f"  A_{n}: #full={r['nfull']} cls={r['nclasses']} "
            f"-> {'OK' if c else 'FAIL'}")
    RESULTS["regressions"] = {"ok": ok, "data": out}
    return ok


def main():
    t0 = time.time()
    log("verify_agrid.py start (A-INTERSECT: grid cap A, Hol cap A)")
    checks = [
        ("grid_a_small", check_grid_a_small),
        ("grid_a_structural", check_grid_a_structural),
        ("hol_a_census", check_hol_a_census),
        ("lerch_cross", check_lerch_cross),
        ("regressions", check_regressions),
    ]
    all_ok = True
    for name, fn in checks:
        log(f"check {name}:")
        all_ok = fn() and all_ok
    dt = time.time() - t0
    log(f"ALL {'PASS' if all_ok else 'FAIL'} ({dt:.1f}s)")
    results = {
        "meta": {"verifier": "verify_agrid.py",
                 "elapsed_sec": round(dt, 2), "all_pass": all_ok,
                 "checks": len(checks)},
        "results": RESULTS,
    }
    outdir = sys.argv[1] if len(sys.argv) > 1 else "outputs"
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "verify_agrid.json"), "w") as f:
        json.dump(results, f, indent=1, sort_keys=True)
    with open(os.path.join(outdir, "verify_agrid.log"), "w") as f:
        f.write("\n".join(LOG) + "\n")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
