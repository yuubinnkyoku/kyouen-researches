#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""korbitall.py -- K63-ORBITALL verifier (2026-12-26 0645z fastlane).

THEOREM PACKAGE (K63-ORBITALL; grand orbit theorem for the whole
M = 5^K q family, both gamma types, all K; q = 1 mod 12 prime,
q >= 13, pi_q = a+bi canonical a >= b >= 1; K3347 element/orbit
structure O_j = unit * pi5^j pi5c^(K-j) pi_q^eps; type R reps
{(1,0),(0,1),(5,0),(0,5)} = U6, type M reps {(3,2),(2,3),(3,4),
(4,3)}):

(G0) PASS CRITERION (all K >= 1, all 8 reps, both kx classes):
     orbit O_j passes for rep r (contributes exactly one point to
     C_kx for EACH kx in {1,5}) iff pi5^(K-2j) * r_eff mod 6 in
     U6 = {(1,0),(5,0),(0,1),(0,5)} for SOME eps, where
     r_eff = r (eps=1) or conj(r) (eps=0).
     Proof: B_j = pi5^j pi5c^(K-j) = 5^min(j,K-j) * pi5^(2j-K)
     exactly in Z[i] (pi5*pi5c = 5; negative power = conjugate);
     5^2 = 25 = 1 (mod 6) so 5 is an involution and only
     min(j,K-j) mod 2 matters; 5*U6 = U6; and u*B_j*r_eff =
     (kx,0) (mod 6) for some unit u iff B_j*r_eff in U6 (U6 is
     the unit group of Z[i]/6). kx-independence: 5*(1,0) = (5,0)
     so both classes pass together. Within each gamma type the
     criterion is rep-INDEPENDENT (finite table, check 4).

(G1) TYPE R (r in U6): passes iff pi5^(K-2j) in U6 iff
     K - 2j = 0 or 4 (mod 8)  [pi5 has order 8 mod 6:
     pi5^4 = (5,0), pi5^8 = (1,0); pi5^m in U6 only for
     m = 0,4 mod 8]. Rep-INDEPENDENT.

(G2) TYPE M, even K: all 4 reps pass iff K - 2j = 2 or 6
     (mod 8) (i.e. K - 2j = 2 mod 4). Rep-INDEPENDENT.

(G3) k VALUES (even K): k_R = K/2 + [4 | K];
     k_M = K/2 + [K = 2 mod 4]. Complementarity: the R and M
     passing sets partition all K+1 orbits (every orbit passes
     for exactly one gamma type), so k_R + k_M = K + 1 and the
     endpoint advantage alternates: K = 0 mod 4 -> type R has
     the extra endpoints (k_R = k_M + 1); K = 2 mod 4 -> type M
     (k_M = k_R + 1). Both classes nonempty, exactly one point
     per passing orbit per class (forced unit + conjugation
     lemma, K3410).

(G4) INSTANTIATIONS (all previously proved + NEW predictions):
     K=4:  R {0,2,4} k=3 (K3348),  M {1,3} k=2 (K3348)
     K=6:  R {1,3,5} k=3 (K3406),  M {0,2,4,6} k=4 (K3407)
     K=8:  R {0,2,4,6,8} k=5 (K3410), M {1,3,5,7} k=4 (K3410)
     K=10: R {1,3,5,7,9} k=5 (NEW, pure lift), M {0,2,4,6,8,10}
           k=6 (NEW, with endpoints)
     K=12: R {0,2,...,12} k=7 (NEW), M {1,3,...,11} k=6 (NEW)
     K=2:  R {1} k=1, M {0,2} k=2.

(G5) ODD-K VACUITY (NEW; remark connects to K3349 I-family):
     for odd K, m = K-2j is always ODD, and the criterion table
     shows NO odd m passes for EITHER type (type R needs
     m = 0,4; type M needs m = 2,6 mod 8 -- all even). Hence
     for every odd K and every q = 1 mod 12 prime, BOTH gamma
     types give C_1 = C_5 = EMPTY (k = 0). Verified empirically
     for K in {3,5} (check 7b). The M = 5^K q family with odd K
     contributes nothing to the class-point structure; odd-K
     structure belongs to the I-family lane (K3349).

modes:
  subcase   finite proof core: order-8 table, 5-involution,
            B_j exact identity (K=2..16), criterion table
            (8 reps x m mod 8), passing-set formulas + partition
            (K=2..16), forced-unit uniqueness (K=4,6,8,10),
            grounding K in {4,6,8,10,12}.
  sweep QMAX [QMIN]
            exhaustive orbit-level verification for
            K in {4,6,8,10}, all q < QMAX: k, orbit set,
            1-point-per-orbit, both kx.
Deterministic, stdlib only.
"""

import json
import math
import sys

def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True

def sumsq_rep(q):
    a = math.isqrt(q)
    while a >= 1:
        b2 = q - a * a
        if b2 >= 0:
            b = math.isqrt(b2)
            if b * b == b2 and a >= b >= 1:
                return (a, b)
        a -= 1
    return None

def gmul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])

UNITS = [(1, 0), (0, 1), (-1, 0), (0, -1)]
PI5, PI5C = (2, 1), (2, -1)
U6 = [(1, 0), (5, 0), (0, 1), (0, 5)]
TYPE_R = [(1, 0), (0, 1), (5, 0), (0, 5)]
TYPE_M = [(3, 2), (2, 3), (3, 4), (4, 3)]
ALL_REPS = TYPE_R + TYPE_M

def p5_power(a5, KK):
    w = (1, 0)
    for _ in range(a5):
        w = gmul(w, PI5)
    for _ in range(KK - a5):
        w = gmul(w, PI5C)
    return w

def p5_pow_mod(m):
    """pi5^m mod 6 for m >= 0 (m reduced mod 8)."""
    m %= 8
    w = (1, 0)
    for _ in range(m):
        w = ((w[0] * 2 - w[1] * 1) % 6, (w[0] * 1 + w[1] * 2) % 6)
    return w

def m6_mul(z, w):
    return ((z[0] * w[0] - z[1] * w[1]) % 6, (z[0] * w[1] + z[1] * w[0]) % 6)

def in_u6(z):
    return (z[0] % 6, z[1] % 6) in [(1, 0), (5, 0), (0, 1), (0, 5)]

def all_elements(KK, piq):
    els = set()
    for j in range(KK + 1):
        base = p5_power(j, KK)
        for aq in (1, 0):
            v = gmul(base, piq if aq == 1 else (piq[0], -piq[1]))
            for u in UNITS:
                els.add(gmul(u, v))
    return els

def class_points(els, kx):
    return sorted(w for w in els
                  if w[1] > 0 and w[1] % 6 == 0 and w[0] % 6 == kx)

def orbit_eps_of(w, piq, KK):
    for j in range(KK + 1):
        for aq in (1, 0):
            base = gmul(p5_power(j, KK), piq if aq == 1 else (piq[0], -piq[1]))
            for u in UNITS:
                if gmul(u, base) == w:
                    return (j if aq == 1 else KK - j, aq)
    raise AssertionError(f"element {w} not found")

def predict_passing(K, typ):
    mods = (0, 4) if typ == "R" else (2, 6)
    return [j for j in range(K + 1) if (K - 2 * j) % 8 in mods]

def predict_k(K, typ):
    if typ == "R":
        return K // 2 + (1 if K % 4 == 0 else 0)
    return K // 2 + (1 if K % 4 == 2 else 0)

def check_q_orbits(q, K):
    """Orbit-level check at family K: (ok, detail)."""
    rep = sumsq_rep(q)
    if not rep:
        return (False, "no rep")
    a, b = rep
    rep6 = (a % 6, b % 6)
    if rep6 not in ALL_REPS:
        return (False, f"rep {rep6}")
    typ = "R" if rep6 in TYPE_R else "M"
    piq = (a, b)
    els = all_elements(K, piq)
    exp = predict_passing(K, typ)
    for kx in (1, 5):
        c = class_points(els, kx)
        if len(c) != len(exp):
            return (False, f"k={len(c)} != {len(exp)}")
        lab = {}
        for w in c:
            ox, e = orbit_eps_of(w, piq, K)
            if ox in lab:
                return (False, f"orbit {ox} twice")
            lab[ox] = e
        if sorted(lab) != exp:
            return (False, f"orbits {sorted(lab)} != {exp}")
    return (True, "ok")

# ---------------- mode: subcase ----------------

def mode_subcase():
    out = dict(mode="subcase", checks=[], all_ok=True)

    def chk(name, cond, detail=""):
        out["checks"].append(dict(name=name, ok=bool(cond),
                                  detail=str(detail)[:300]))
        if not cond:
            out["all_ok"] = False

    # (1) order-8 table: pi5^m mod 6, pi5^8 = 1, membership only 0,4
    ok = True
    for m in range(0, 12):
        z = p5_pow_mod(m)
        if m % 8 == 0 and z != (1, 0):
            ok = False
        if in_u6(z) != (m % 8 in (0, 4)):
            ok = False
    chk("pi5 has order 8 mod 6 (pi5^4 = (5,0), pi5^8 = (1,0)); "
        "pi5^m in U6 iff m = 0 or 4 mod 8", ok)

    # (2) 5 is an involution mod 6 and 5*U6 = U6
    ok = (25 % 6 == 1) and all(in_u6(m6_mul((5, 0), u)) for u in U6)
    chk("5^2 = 1 mod 6 (involution); 5*U6 = U6", ok)

    # (3) B_j exact identity: pi5^j pi5c^(K-j) =
    #     5^min(j,K-j) * pi5^(2j-K) (exact in Z[i], K = 2..16,
    #     all j; negative power = conjugate), plus mod-6 reduction
    #     5^min(j,K-j) = 5^(min mod 2) (involution).
    ok = True
    for K in range(2, 17):
        for j in range(K + 1):
            lhs = p5_power(j, K)
            d = 2 * j - K
            if d >= 0:
                pw = (1, 0)
                for _ in range(d):
                    pw = gmul(pw, PI5)
            else:
                pw = (1, 0)
                for _ in range(-d):
                    pw = gmul(pw, PI5C)
            rhs = (1, 0)
            for _ in range(min(j, K - j)):
                rhs = gmul(rhs, (5, 0))
            rhs = gmul(rhs, pw)
            if lhs != rhs:
                ok = False
            # mod-6 reduction: 5^min = 5^(min mod 2)
            m5a = pow(5, min(j, K - j), 6)
            m5b = pow(5, min(j, K - j) % 2, 6)
            if m5a != m5b:
                ok = False
    chk("B_j identity: pi5^j pi5c^(K-j) = 5^min(j,K-j) pi5^(2j-K) "
        "exact in Z[i] for K = 2..16, all j; 5 involution mod 6",
        ok)

    # (4) criterion table: 8 reps x m mod 8, BOTH eps (rep and
    #     conj(rep)); pass iff either lands in U6
    ok = True
    table = {}
    for rep in ALL_REPS:
        row = []
        for m in range(8):
            z1 = m6_mul(p5_pow_mod(m), rep)
            z2 = m6_mul(p5_pow_mod(m), (rep[0], (-rep[1]) % 6))
            okm = in_u6(z1) or in_u6(z2)
            row.append(okm)
            table[f"{rep}_{m}"] = okm
        want = ([m in (0, 4) for m in range(8)] if rep in TYPE_R
                else [m in (2, 6) for m in range(8)])
        if row != want:
            ok = False
    out["criterion_table"] = {k: v for k, v in table.items()}
    chk("criterion table (8 reps x m mod 8, both eps): type R "
        "passes iff m = 0,4; type M iff m = 2,6 (mod 8); NO odd m "
        "passes for either type => odd-K vacuity (G5)", ok)

    # (5) passing-set formulas + partition for K = 2..16 (even)
    ok = True
    info = {}
    for K in range(2, 17, 2):
        pr = predict_passing(K, "R")
        pm = predict_passing(K, "M")
        if len(pr) != predict_k(K, "R") or len(pm) != predict_k(K, "M"):
            ok = False
        if sorted(pr + pm) != list(range(K + 1)) or set(pr) & set(pm):
            ok = False
        if len(pr) + len(pm) != K + 1:
            ok = False
        info[f"K{K}"] = {"R": pr, "M": pm,
                         "kR": len(pr), "kM": len(pm)}
    out["predicted"] = info
    chk("passing sets partition all orbits for even K = 2..16; "
        "k_R = K/2 + [4|K], k_M = K/2 + [K=2 mod 4]; k_R + k_M = K+1",
        ok)

    # (6) forced-unit uniqueness for K in {4,6,8,10}
    ok = True
    for K in (4, 6, 8, 10):
        for rep in ALL_REPS:
            typ = "R" if rep in TYPE_R else "M"
            exp = set(predict_passing(K, typ))
            for ox in range(K + 1):
                for kx in (1, 5):
                    for aq in (1, 0):
                        j = ox if aq == 1 else K - ox
                        base = p5_power(j, K)
                        bm6 = (base[0] % 6, base[1] % 6)
                        rep_eff = rep if aq == 1 else (rep[0], (-rep[1]) % 6)
                        w = m6_mul(bm6, rep_eff)
                        n = sum(1 for u in UNITS
                                if m6_mul(u, w)[1] % 6 == 0
                                and m6_mul(u, w)[0] % 6 == kx % 6)
                        want = 1 if ox in exp else 0
                        if n != want:
                            ok = False
    chk("forced-unit uniqueness: exactly one unit per (rep, passing "
        "orbit, kx, aq) and zero per failing orbit, K in {4,6,8,10} "
        "(=> exactly one point per passing orbit per class)", ok)

    # (7) grounding: K in {4,6,8,10,12}, smallest 3 instances per type
    ground = []
    ok = True
    for K in (4, 6, 8, 10, 12):
        found = {"R": 0, "M": 0}
        q = 13
        while q < 300000 and (found["R"] < 3 or found["M"] < 3):
            if q % 12 == 1 and is_prime(q):
                rep = sumsq_rep(q)
                if rep:
                    rep6 = (rep[0] % 6, rep[1] % 6)
                    if rep6 in ALL_REPS:
                        typ = "R" if rep6 in TYPE_R else "M"
                        if found[typ] < 3:
                            okq, det = check_q_orbits(q, K)
                            ground.append(dict(K=K, q=q, typ=typ,
                                               ok=okq,
                                               detail=str(det)[:80]))
                            if okq:
                                found[typ] += 1
                            else:
                                ok = False
            q += 1
        if found["R"] < 3 or found["M"] < 3:
            ok = False
    chk("grounding: K in {4,6,8,10,12}, 3 smallest instances per "
        "type satisfy k + orbit set + 1-per-orbit + both kx "
        "(K=10 and K=12 are NEW predictions)", ok)
    out["ground"] = ground

    # (7b) odd-K vacuity: K in {3,5,7}, 3 smallest instances per
    #      type: k = 0 for both kx (C_1 = C_5 = empty)
    ok = True
    vac = []
    for K in (3, 5, 7):
        found = {"R": 0, "M": 0}
        q = 13
        while q < 300000 and (found["R"] < 3 or found["M"] < 3):
            if q % 12 == 1 and is_prime(q):
                rep = sumsq_rep(q)
                if rep:
                    rep6 = (rep[0] % 6, rep[1] % 6)
                    if rep6 in ALL_REPS:
                        typ = "R" if rep6 in TYPE_R else "M"
                        if found[typ] < 3:
                            els = all_elements(K, (rep[0], rep[1]))
                            k1 = len(class_points(els, 1))
                            k5 = len(class_points(els, 5))
                            vac.append(dict(K=K, q=q, typ=typ,
                                            k1=k1, k5=k5))
                            if k1 == 0 and k5 == 0:
                                found[typ] += 1
                            else:
                                ok = False
            q += 1
        if found["R"] < 3 or found["M"] < 3:
            ok = False
    out["vacuity"] = vac
    chk("odd-K vacuity: K in {3,5,7}, 3 smallest instances per "
        "type have k = 0 for both kx (C_1 = C_5 empty)", ok)
    return out

# ---------------- mode: sweep ----------------

def mode_sweep(qmax, qmin=13):
    out = dict(mode="sweep", qmin=qmin, qmax=qmax,
               perK={}, violations=[], all_ok=True)
    for K in (4, 6, 8, 10):
        st = dict(qs=0, classes=0, R=0, M=0)
        q = qmin
        while q < qmax:
            if q % 12 == 1 and is_prime(q):
                rep = sumsq_rep(q)
                if rep and (rep[0] % 6, rep[1] % 6) in ALL_REPS:
                    ok, det = check_q_orbits(q, K)
                    st["qs"] += 1
                    st["classes"] += 2
                    typ = "R" if (rep[0] % 6, rep[1] % 6) in TYPE_R else "M"
                    st[typ] += 1
                    if not ok:
                        out["all_ok"] = False
                        out["violations"].append(
                            dict(K=K, q=q, detail=str(det)[:150]))
                        if len(out["violations"]) > 20:
                            return out
            q += 1
        out["perK"][f"K{K}"] = st
    return out

def main(argv):
    if len(argv) < 2:
        print("usage: korbitall.py subcase | sweep QMAX [QMIN]")
        return 1
    if argv[1] == "subcase":
        out = mode_subcase()
    elif argv[1] == "sweep":
        qmax = int(argv[2])
        qmin = int(argv[3]) if len(argv) > 3 else 13
        out = mode_sweep(qmax, qmin)
    else:
        print("unknown mode", argv[1])
        return 1
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0 if out["all_ok"] else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv))
