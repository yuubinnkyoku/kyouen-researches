#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Master three-block exchange family Omega(a,b,e,f) at register (2m, m).

Rel coords: A=0, hole H=m, B=4m, W = [0..m-1] u [m+1..4m]  (2d = 4m stones).

  Omega(a,b,e,f):  remove {A+a, A+m-b, A+4m-e},  add {A-f, A+m, A+4m+g}
    g = a+f-b-e   (forced by sum preservation: sum(remove)-sum(add) = a-b-e+f-g)
    inc = 2m(4g+4e+b) + (f^2+g^2-a^2-b^2-e^2)   (A-free)

  Constructive chain (every step a legal census unit exchange: block-bottom
  down x->x-1 paired with block-top up y->y+1, sum-preserving, norm-increasing):
    left:   exit 0->-1->...->-f            (f downs)
            shift 1->0, 2->1, ..., a->a-1  (a downs)
    hole:   b>=1: staircase m-1->m, ..., m-b->m-b+1   (b ups)
            b<=-1: cascade m+1->m, ..., m+c->m+c-1    (c=-b downs)
    right:  e>=1: staircase 4m->4m+1, ..., 4m-e->4m-e+1 (e+1 ups)
            climb 4m+1->4m+2, ..., 4m+g-1->4m+g        (g-1 ups)
            e=0:  climb 4m->4m+1, ..., 4m+g-1->4m+g    (g ups)
    length = a+f+max(0,-b) = max(0,b)+e+g   (balanced by the g-relation)

  Chain validity conditions:
    b >= 1:  0 <= a, 1 <= b, a+b <= m-1, 0 <= e <= 3m-1, f >= 1, g >= 1
             (generalizes H(p;x1): a=x1, b=p+x1-1, a+b=2x1+p-1 <= m-1
              is exactly H's validity 2x1+p <= k)
    b <= -1: c=-b: 1 <= c, c+e <= 3m-1, 0 <= a <= m-1, f >= 1, g >= 1
             (K(p,c): c+e = c <= 3m-1 is exactly K's validity)

  Subsumption (witness sets identical):
    H(p;x1) = Omega(x1, p+x1-1, 0, p)   [GA = H(1;1) = Omega(1,1,0,1),
                                          GC = H(2;0) = Omega(0,1,0,2)]
    K(p,c)  = Omega(0, -c, 0, p)
    L(p)    = Omega(1, 1, 0, p)         [K2283]
    M(p)    = Omega(0, 1, p-2, p)       [K2283]
    L'(p)   = Omega(1, 1, p-1, p)       [new, m=58 residual 18m+2]
    Q(c)    = Omega(0, -c, c, 1)        [new, m=58 residual 20m-6]
    R       = Omega(2, 1, 1, 1)   = 18m-4    [new, cap-20m fifth layer]
    S       = Omega(3, 2, 1, 1)   = 20m-12   [new]
    T       = Omega(3, 2, 0, 1)   = 20m-8    [new]
    U       = Omega(2, 2, 1, 2)   = 20m-4    [new]
  NOT subsumed (different exchange patterns): G/G2 (2 left + 1 hole-side),
  F(p,q)=G(p,q,1), J_c(p,q) and N(p,q) (4-stone).

Checks:
  VO1: inc identity + g-determination, A-free (Fraction, box).
  VO2: witness validity (|X|=2d distinct, sum=s0), box.
  VO3: chain simulation box (params <= 8, m in 13..120), full census-step
       legality via jk simulate().
  VO4: subsumption: witness sets and values of H/K/L/M/L'/Q == Omega slices;
       R/S/T/U values; GA/GC identities.
  VO5: coverage scan cap 20m, ALL m in [33,100]: census extras subset of
       pool E u model M u G/G2/H (F) u J/K (JK) u N u Omega(16)  [X1];
       non-dup Omega(16)/N values in (mu14, cap] all observed [X2,
       also proved constructively by VO3 chains].
       Informational: m in [13,32] X1.
  VO6: cap-monotonicity: census values <= C identical for caps C and C+4m
       (m in {50,58,64}, C in {16m,20m}).
  VO7: merged mu-index beyond mu_48 at cap 20m, m in {50,58,64,100}:
       affine fit + tag attribution.
  VO8: non-dup m-domains of the six new values over m in [33,120].
"""
import sys
from fractions import Fraction

sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of
from d2m_deep_model import model_values, T_set
from d2m_deep_census import census, census_states, blocks_of
from family_coverage import family_values, h_val, g_val, g2_val
from jk_family_check import jk_values, k_val, simulate, W_rel
from lmn_family_check import l_val, m_val, n_val, lmn_values
from lpq_family_check import lp_val, q_val, lpq_values


def omega_g(a, b, e, f):
    return a + f - b - e


def omega_val(m, a, b, e, f):
    g = omega_g(a, b, e, f)
    return 2 * m * (4 * g + 4 * e + b) + (f * f + g * g - a * a - b * b - e * e)


def valid_omega(m, a, b, e, f):
    """Witness validity + chain validity (see module docstring)."""
    if f < 1:
        return False
    g = omega_g(a, b, e, f)
    if g < 1:
        return False
    if b >= 1:
        if not (0 <= a and a + b <= m - 1):
            return False
        if not (0 <= e <= 3 * m - 1):
            return False
    elif b <= -1:
        c = -b
        if not (0 <= a <= m - 1 and c + e <= 3 * m - 1):
            return False
    else:
        return False  # b=0 would remove the hole stone H
    return True


def omega_witness_rel(m, a, b, e, f):
    S = W_rel(m)
    return (S - {a, m - b, 4 * m - e}) | {-f, m, 4 * m + omega_g(a, b, e, f)}


def omega_chain(a, b, e, f, m):
    g = omega_g(a, b, e, f)
    downs = []
    cur = 0
    for _ in range(f):
        downs.append((cur, cur - 1))
        cur -= 1
    for j in range(1, a + 1):
        downs.append((j, j - 1))
    ups = []
    if b >= 1:
        for j in range(b):
            ups.append((m - 1 - j, m - j))
    else:
        c = -b
        for j in range(1, c + 1):
            downs.append((m + j, m + j - 1))
    if e >= 1:
        for j in range(e + 1):
            ups.append((4 * m - j, 4 * m - j + 1))
        start = 1
    else:
        start = 0
    for j in range(start, g):
        ups.append((4 * m + j, 4 * m + j + 1))
    assert len(downs) == len(ups), (a, b, e, f, len(downs), len(ups))
    return downs, ups


def omega_values(m, cap, pmax=16):
    vals = {}
    for a in range(0, pmax + 1):
        for b in range(-pmax, pmax + 1):
            if b == 0:
                continue
            for e in range(0, pmax + 1):
                for f in range(1, pmax + 1):
                    if not valid_omega(m, a, b, e, f):
                        continue
                    v = omega_val(m, a, b, e, f)
                    if 0 < v <= cap:
                        vals.setdefault(v, []).append(f"O({a},{b},{e},{f})")
    return vals


def vo1():
    bad = []
    box = [(13, 2, 1, 1, 1), (33, 3, -2, 0, 2), (50, 1, 1, 3, 4),
           (58, 2, 1, 1, 1), (64, 0, -3, 2, 5), (100, 4, 2, 1, 1),
           (120, 5, -1, 0, 3), (40, 3, 2, 1, 1), (45, 2, 2, 1, 2)]
    for (m, a, b, e, f) in box:
        g = omega_g(a, b, e, f)
        if g < 1:
            continue
        for A in [Fraction(-60), Fraction(-7), Fraction(0), Fraction(13)]:
            H = A + m
            B = A + 4 * m
            inc = ((A - f) ** 2 + H ** 2 + (B + g) ** 2
                   - (A + a) ** 2 - (H - b) ** 2 - (B - e) ** 2)
            if inc != omega_val(m, a, b, e, f):
                bad.append(("inc", m, a, b, e, f, str(A)))
        # g-determination: sum preservation forces g = a+f-b-e
        srem = a + (m - b) + (4 * m - e)
        sadd = (-f) + m + (4 * m + g)
        if srem != sadd:
            bad.append(("sum", m, a, b, e, f))
        # any other g breaks sum preservation
        for g2 in [g - 2, g - 1, g + 1, g + 2]:
            if a + (m - b) + (4 * m - e) == (-f) + m + (4 * m + g2):
                bad.append(("g-not-unique", m, a, b, e, f, g2))
    return bad


def vo2():
    bad = []
    for m in [13, 20, 33, 50, 58, 64, 100, 120]:
        d, k = 2 * m, m
        s0 = (d - k) % (2 * d)
        W = tuple(candidate(d, s0))
        A = W[0]
        H = A + k
        B = A + 2 * d
        Ws = set(W)
        for a in range(0, 9):
            for b in range(-8, 9):
                if b == 0:
                    continue
                for e in range(0, 9):
                    for f in range(1, 9):
                        if not valid_omega(m, a, b, e, f):
                            continue
                        g = omega_g(a, b, e, f)
                        X = (Ws - {A + a, H - b, B - e}) | {A - f, H, B + g}
                        if len(set(X)) != 2 * d or sum(X) != s0:
                            bad.append((m, a, b, e, f))
    return bad


def vo3(errors):
    cnt = 0
    for m in range(13, 121):
        for a in range(0, 9):
            for b in range(-8, 9):
                if b == 0:
                    continue
                for e in range(0, 9):
                    for f in range(1, 9):
                        if not valid_omega(m, a, b, e, f):
                            continue
                        v = omega_val(m, a, b, e, f)
                        downs, ups = omega_chain(a, b, e, f, m)
                        simulate(m, downs, ups, omega_witness_rel(m, a, b, e, f),
                                 v, f"O({a},{b},{e},{f})@m={m}", errors)
                        cnt += 1
    return cnt



def vo3b(errors):
    """Supplementary chain box: params <= 16 at m in {33, 58, 100}
    (matches the Omega(16) enumeration used in VO5 coverage)."""
    cnt = 0
    for m in (33, 58, 100):
        for a in range(0, 17):
            for b in range(-16, 17):
                if b == 0:
                    continue
                for e in range(0, 17):
                    for f in range(1, 17):
                        if not valid_omega(m, a, b, e, f):
                            continue
                        v = omega_val(m, a, b, e, f)
                        downs, ups = omega_chain(a, b, e, f, m)
                        simulate(m, downs, ups, omega_witness_rel(m, a, b, e, f),
                                 v, f"O16({a},{b},{e},{f})@m={m}", errors)
                        cnt += 1
    return cnt


def vo4(errors):
    """Subsumption: witness sets + values of named families == Omega slices."""
    from family_coverage import family_values  # noqa
    bad = 0
    for m in [13, 20, 33, 50, 58, 64, 100, 120]:
        # H(p;x1) = Omega(x1, p+x1-1, 0, p)
        for p in range(1, 10):
            for x1 in range(0, 10):
                if 2 * x1 + p > m or p + x1 < 2:
                    continue
                a, b, e, f = x1, p + x1 - 1, 0, p
                if not valid_omega(m, a, b, e, f):
                    errors.append(("H-not-valid-omega", m, p, x1))
                    bad += 1
                    continue
                if h_val(m, p, x1) != omega_val(m, a, b, e, f):
                    errors.append(("H-value", m, p, x1))
                    bad += 1
        # K(p,c) = Omega(0,-c,0,p)
        for p in range(1, 10):
            for c in range(1, 10):
                if c > 3 * m - 1 or p + c > 3 * m:
                    continue
                if k_val(m, p, c) != omega_val(m, 0, -c, 0, p):
                    errors.append(("K-value", m, p, c))
                    bad += 1
        # L(p) = Omega(1,1,0,p); M(p) = Omega(0,1,p-2,p)
        for p in range(1, 10):
            if m >= 4 and l_val(m, p) != omega_val(m, 1, 1, 0, p):
                errors.append(("L-value", m, p))
                bad += 1
            if p >= 2 and p <= 3 * m + 1 and m_val(m, p) != omega_val(m, 0, 1, p - 2, p):
                errors.append(("M-value", m, p))
                bad += 1
        # L'(p) = Omega(1,1,p-1,p); Q(c) = Omega(0,-c,c,1)
        for p in range(1, 10):
            if p <= 3 * m and lp_val(m, p) != omega_val(m, 1, 1, p - 1, p):
                errors.append(("L'-value", m, p))
                bad += 1
        for c in range(1, 10):
            if c <= 3 * m - 1 and 2 * c <= 3 * m - 1:
                if q_val(m, c) != omega_val(m, 0, -c, c, 1):
                    errors.append(("Q-value", m, c))
                    bad += 1
        # witness-set identity for the m=58 residuals and RSTU
        if m == 58:
            import lpq_family_check as L
            if tuple(sorted(omega_witness_rel(m, 1, 1, 1, 2))) != tuple(sorted(L.lp_witness_rel(m, 2))):
                errors.append(("L'(2)-witness", m))
                bad += 1
            if tuple(sorted(omega_witness_rel(m, 0, -2, 2, 1))) != tuple(sorted(L.q_witness_rel(m, 2))):
                errors.append(("Q(2)-witness", m))
                bad += 1
    # K2285 (parallel 1930z lane) families: L'(p) and R(p) subsumption.
    # L'(p) = Omega(1,1,p-1,p) (identical family, independent rediscovery);
    # R(p) = Omega(0,-2,2,p) with published inc 8mp+2p^2+12m-8 (new here).
    for m in range(13, 121):
        for p in range(1, 10):
            if p <= 3 * m:
                if lp_val(m, p) != 8 * m * p + 2 * m + 2 * p - 2:
                    errors.append(("K2285-L'-inc", m, p))
                    bad += 1
            if omega_val(m, 0, -2, 2, p) != 8 * m * p + 2 * p * p + 12 * m - 8:
                errors.append(("K2285-R-inc", m, p))
                bad += 1
        # R(1) = 20m-6 coincides with Q(2) value (same witness set)
        if omega_val(m, 0, -2, 2, 1) != q_val(m, 2):
            errors.append(("K2285-R1-eq-Q2", m))
            bad += 1
    # R/S/T/U closed forms
    for m in range(13, 121):
        if omega_val(m, 2, 1, 1, 1) != 18 * m - 4:
            errors.append(("R", m))
        if omega_val(m, 3, 2, 1, 1) != 20 * m - 12:
            errors.append(("S", m))
        if omega_val(m, 3, 2, 0, 1) != 20 * m - 8:
            errors.append(("T", m))
        if omega_val(m, 2, 2, 1, 2) != 20 * m - 4:
            errors.append(("U", m))
    return bad


def known_sets(m, cap, pmax=16):
    vals, M, E = model_values(m, cap=cap)
    F = family_values(m, cap)
    JK = jk_values(m, cap, pmax=pmax)
    LMN = lmn_values(m, cap, pmax=pmax)
    OM = omega_values(m, cap, pmax=pmax)
    known = {}
    for src, pre in ((JK, "JK"), (LMN, "LMN"), (OM, "O")):
        for v, tags in src.items():
            known.setdefault(v, []).extend(tags)
    return E, M, F, JK, LMN, OM, known


def vo5(errors, mlo=33, mhi=100, cap_mult=20):
    n_nondup_m = 0
    rows = []
    for m in range(mlo, mhi + 1):
        cap = cap_mult * m
        _, values, cap, wit, discharged, nstates = census(m, cap)
        E, M, F, JK, LMN, OM, known = known_sets(m, cap)
        extras = sorted(v for v in values if v not in E and v not in M and v not in F)
        unexplained = [v for v in extras if v not in known]
        mu14 = 10 * m - 40
        # X2: non-dup Omega(16)/LMN values in (mu14, cap] must be observed.
        # Chain validity for params<=16 at m>=33: a+b<=32<=m-1, c+e<=32<=3m-1
        # -> all Omega(16) witnesses chain-reachable (VO3), so no phantoms.
        exp = sorted(v for v in known if mu14 < v <= cap and v not in E and v not in M
                     and v not in F)
        missing = [v for v in exp if v not in values]
        if unexplained or missing:
            errors.append(("VO5", m, "unexplained", unexplained[:8], "missing", missing[:8]))
        # genuinely-new Omega values (not covered by F/JK/LMN)
        new_om = sorted(v for v in OM if mu14 < v <= cap and v not in E and v not in M
                        and v not in F and v not in JK and v not in LMN)
        if new_om:
            n_nondup_m += 1
        rows.append((m, nstates, new_om, unexplained, missing))
        if unexplained or missing or new_om:
            print(f"    m={m}: nstates={nstates} newOmega={new_om} "
                  f"unexplained={unexplained[:6]} missing={missing[:6]}")
    return n_nondup_m, rows


def vo5_small(errors, mlo=13, mhi=32, cap_mult=20):
    """Informational X1 for small m (Omega chain-validity not guaranteed for
    params<=16 when a+b can exceed m-1; treat as coverage data only)."""
    out = []
    for m in range(mlo, mhi + 1):
        cap = cap_mult * m
        _, values, cap, wit, discharged, nstates = census(m, cap)
        E, M, F, JK, LMN, OM, known = known_sets(m, cap)
        extras = sorted(v for v in values if v not in E and v not in M and v not in F)
        unexplained = [v for v in extras if v not in known]
        out.append((m, unexplained))
        if unexplained:
            print(f"    m={m}: unexplained={unexplained[:8]}")
    return out


def vo6(errors, samples=(50, 58, 64)):
    for m in samples:
        for Cmult in (16, 20):
            C = Cmult * m
            _, v1, _, _, _, _ = census(m, C)
            _, v2, _, _, _, _ = census(m, C + 4 * m)
            s1 = set(v for v in v1 if 0 < v <= C)
            s2 = set(v for v in v2 if 0 < v <= C)
            if s1 != s2:
                errors.append(("VO6", m, Cmult, sorted(s1 - s2)[:6], sorted(s2 - s1)[:6]))
            print(f"    m={m} C={Cmult}m: |values<=C|={len(s1)} identical={s1 == s2}")


def vo7(samples=(58, 64, 100), cap_mult=20, jstart=49):
    """Merged mu-index beyond mu_48 at cap 20m.

    Position stability is checked on m in {58,64,100} (m=50 has sporadic
    pool insertions, cf. K2283 section 5). Beyond the last stable index the
    table switches to a band inventory: family values in (mu48, 20m] with
    closed forms + pool interleave count.
    """
    data = {}
    for m in samples:
        cap = cap_mult * m
        _, values, cap, wit, discharged, nstates = census(m, cap)
        E, M, F, JK, LMN, OM, known = known_sets(m, cap)
        data[m] = (sorted(v for v in values if v > 0), E, M, F, JK, LMN, OM)
    n = min(len(data[m][0]) for m in samples)

    def tag(m, v):
        E, M, F, JK, LMN, OM = data[m][1:]
        if v in M and v not in F and v not in JK and v not in LMN and v not in OM:
            return "model:" + "/".join(M[v][:2])
        if v in F:
            return "fam:" + "/".join(F[v][:2])
        if v in JK:
            return "JK:" + "/".join(JK[v][:2])
        if v in LMN:
            return "LMN:" + "/".join(LMN[v][:2])
        if v in OM:
            return "Omega:" + "/".join(OM[v][:3])
        return "pool"

    # stability scan on {58,64,100}
    stable_upto = jstart - 1
    for j in range(jstart, n + 1):
        vals = [data[m][0][j - 2] for m in samples]
        a = (vals[1] - vals[0]) / (samples[1] - samples[0])
        b = vals[0] - a * samples[0]
        ok = all(abs(v - (a * mm + bb)) < 1e-9 for v, mm, bb in
                 zip(vals, samples, [b] * len(samples)))
        if ok and abs(a - round(a)) < 1e-9 and abs(b - round(b)) < 1e-9:
            fit = f"{round(a)}m{'+' if round(b) >= 0 else ''}{round(b) if round(b) else ''}"
            stable_upto = j
            print(f"  mu_{j} | {vals} | {fit} | STABLE | {tag(100, vals[-1])}")
        else:
            print(f"  mu_{j} | {vals} | NON-AFFINE | - | {tag(100, vals[-1])}")
            if j > stable_upto + 1:
                break
    print(f"  position-stable up to mu_{stable_upto} on m in {{58,64,100}}")

    # band inventory at m=100: (mu48, 20m]
    m = 100
    cap = cap_mult * m
    mu48 = 14 * m - 14
    merged, E, M, F, JK, LMN, OM = data[m]
    band = [v for v in merged if mu48 < v <= cap]
    fam_band = {}
    pool_ct = 0
    for v in band:
        tg = tag(m, v)
        if tg == "pool":
            pool_ct += 1
        fam_band[v] = tg
    print(f"  band (14m-14, 20m] at m=100: {len(band)} values, "
          f"pool {pool_ct}, family {len(band) - pool_ct}")
    for v in sorted(fam_band):
        print(f"    {v}: {fam_band[v]}")
    return stable_upto


def vo8(mlo=33, mhi=120, cap_mult=20):
    """Non-dup m-domains of the six new master values over [mlo, mhi].

    non-dup = value not in pool E, model M, G/G2/H (F), J/K (JK), L/M/N (LMN)
    — i.e. genuinely new vs the pre-Omega knowledge (matches VO5 newOmega).
    """
    targets = [("L'(2)=18m+2", lambda m: 18 * m + 2),
               ("Q(2)=20m-6", lambda m: 20 * m - 6),
               ("R=18m-4", lambda m: 18 * m - 4),
               ("S=20m-12", lambda m: 20 * m - 12),
               ("T=20m-8", lambda m: 20 * m - 8),
               ("U=20m-4", lambda m: 20 * m - 4)]
    domains = {name: [] for name, _ in targets}
    for m in range(mlo, mhi + 1):
        cap = cap_mult * m
        E, M, F, JK, LMN, OM, known = known_sets(m, cap)
        for name, fn in targets:
            v = fn(m)
            if v > cap:
                continue
            if v not in E and v not in M and v not in F and v not in JK \
                    and v not in LMN:
                domains[name].append(m)
    for name, dom in domains.items():
        print(f"  {name}: non-dup at {len(dom)} m in [{mlo},{mhi}]: {dom}")
    return domains



def vo9(errors):
    """VO9: identity with the K2286 V-family (parallel 2050z lane).

    V(i,j;b,c) has holes {a, m-b, 4m-c} and extensions {-i, 4m+j} with
    a = b+c+j-i and inc = (8j+2b+8c)m + (i^2+j^2-a^2-b^2-c^2).
    Claim: V(i,j;b,c) = Omega(b+c+j-i, b, c, i) exactly (same witness
    set and same inc).  K2286's four m=100 closure values
    V(1,1;1,1)=18m-4, V(1,1;2,1)=20m-12, V(1,2;2,0)=20m-8, V(2,1;2,1)=20m-4
    are then the R/S/T/U slices found here from the m in [33,100] sweep.
    """
    bad = 0
    # symbolic identity of the two inc formulas (A-free, Fraction)
    for m in (13, 25, 33, 50, 58, 64, 100, 125):
        for i in range(1, 5):
            for j in range(1, 5):
                for b in range(-2, 9):
                    if b == 0:
                        continue
                    for c in range(0, 9):
                        a = b + c + j - i
                        if a < 0 or a == m - b or a == 4 * m - c \
                                or a == m or m - b == 4 * m - c \
                                or m - b == m or 4 * m - c == m:
                            continue  # degenerate: remove point must be a stone
                        g = a + i - b - c
                        if g != j:
                            errors.append(("V-omega-g", m, i, j, b, c))
                            bad += 1
                            continue
                        v_inc = (8 * j + 2 * b + 8 * c) * m \
                            + (i * i + j * j - a * a - b * b - c * c)
                        o_inc = omega_val(m, a, b, c, i)
                        if v_inc != o_inc:
                            errors.append(("V-omega-inc", m, i, j, b, c))
                            bad += 1
                        # final-state identity: same stone set
                        vw = (set(range(0, 4 * m + 1))
                              - {a, m - b, 4 * m - c}) | {-i, 4 * m + j}
                        ow = omega_witness_rel(m, a, b, c, i)
                        if vw != ow:
                            errors.append(("V-omega-witness", m, i, j, b, c))
                            bad += 1
    # K2286 four closure values == R/S/T/U slices
    for m in range(13, 121):
        if omega_val(m, 2, 1, 1, 1) != 18 * m - 4:
            errors.append(("V-R", m)); bad += 1
        if omega_val(m, 3, 2, 1, 1) != 20 * m - 12:
            errors.append(("V-S", m)); bad += 1
        if omega_val(m, 3, 2, 0, 1) != 20 * m - 8:
            errors.append(("V-T", m)); bad += 1
        if omega_val(m, 2, 2, 1, 2) != 20 * m - 4:
            errors.append(("V-U", m)); bad += 1
    return bad


def main():
    errors = []
    print("== VO1: inc identity + g-determination (A-free, Fraction)")
    bad = vo1()
    print(f"  VO1 {'PASS' if not bad else 'FAIL'} {bad[:5]}")

    print("== VO2: witness validity (box)")
    bad = vo2()
    print(f"  VO2 {'PASS' if not bad else 'FAIL'}  bad={len(bad)} {bad[:5]}")

    print("== VO3: chain simulation box (params<=8, m in 13..120)")
    c3 = vo3(errors)
    print(f"  VO3 chains: {c3}  errors: {len(errors)}")
    for e in errors[:5]:
        print("   ", e)
    e3 = len(errors)

    print("== VO3b: chain box params<=16 at m in {33,58,100}")
    c3b = vo3b(errors)
    print(f"  VO3b chains: {c3b}  errors: {len(errors)}")

    print("== VO4: subsumption H/K/L/M/L'/Q/K2285-R(p) == Omega slices; R/S/T/U values")
    bad = vo4(errors)
    print(f"  VO4 mismatches: {bad}  (errors now: {len(errors)})")
    for e in errors[e3:e3 + 5]:
        print("   ", e)
    e4 = len(errors)

    print("== VO5: coverage scan cap 20m, ALL m in [33,100]")
    n_nondup, rows = vo5(errors)
    print(f"  VO5: m with genuinely-new Omega values: {n_nondup}/68; "
          f"errors: {len(errors) - e4}")

    print("== VO5b: small-m X1 (informational, m in [13,32])")
    small = vo5_small(errors)
    n_small_bad = sum(1 for _, u in small if u)
    print(f"  VO5b: m with unexplained extras: {n_small_bad}/20")

    print("== VO6: cap-monotonicity (m in {50,58,64})")
    vo6(errors)

    print("== VO7: merged mu-index at cap 20m (m=50,58,64,100), mu_49..")
    vo7()

    print("== VO8: non-dup m-domains of the six new values, m in [33,120]")
    vo8()

    print("== VO9: identity with K2286 V-family: V(i,j;b,c)=Omega(b+c+j-i,b,c,i)")
    e8 = len(errors)
    bad = vo9(errors)
    print(f"  VO9 mismatches: {bad}  (errors now: {len(errors)})")
    for e in errors[e8:e8 + 5]:
        print("   ", e)

    print()
    if errors:
        print(f"OMEGA FAMILY CHECK: FAIL ({len(errors)} errors)")
        for e in errors[:20]:
            print("   ", e)
        sys.exit(1)
    print("OMEGA FAMILY CHECK: ALL PASS")


if __name__ == "__main__":
    main()
