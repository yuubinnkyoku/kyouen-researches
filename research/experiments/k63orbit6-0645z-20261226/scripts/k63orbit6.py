#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
k63orbit6.py — K63-ORBIT6 検証器（2026-12-26 0645z fastlane 第2成果）

主張（全称・手証明は kit README）:
  T-O1 (unit forcing): M = 5^K q（q ≠ 5 素数, K>=0, q は強制 residue class）の
      基底 b = pi5^a5 pi5c^(K-a5) piq^eps に対し、クラス合同条件
      im(u*b) ≡ 0 (mod 6) ∧ re(u*b) ≡ kx (mod 6) を満たす unit u は高々1つ。
  T-O2 (conjugate pairing): 軌道 O_a の2基底は正確に共役。両候補 x = u*b,
      x' = u'*conj(b) は re(x') = re(x) ∧ im(x') = -im(x)（x は実でない）。
      よって通過軌道はちょうど1つのクラス点を生む。
  T-TABLE (mod-6 type table): 通過軌道集合は piq mod 6 の unit orbit（タイプ）
      だけで決まる。有限計算で確定:
        I4R1 (K=4, q≡1 mod12): type R (piq≡±1,±i) -> {0,2,4}, k=3
                                type M (piq≡3±2i,±2+3i) -> {1,3}, k=2
        I1I5 (K=5, q≡5 mod12): type A (piq≡assoc(1+2i)) -> {1,3,5}, k=3
                                type B (piq≡assoc(1-2i)) -> {0,2,4}, k=3
      k は w0x 非依存（kx=1,5 で同じ基底集合が通過）。
  T-F (fam1 type forcing): fam1 (s^2+9 = 25q / 125q, s even, 3∤s) なら
      alpha0 = 3+si の q 部分の mod 6 計算より piq は I4R1 では必ず type R、
      I1I5 では必ず type A。よって type M / type B の q は決して fam1 にならない
      （fam1 探索空間の制限）。これは K3346 と独立な fam1⟹k=3 の再証明ルート。

modes:
  table [K_MAX]   mod-6 タイプ表の有限計算（K=0..K_MAX、両 family）＋構造検証
  pattern BOUND_M I4R1/I1I5 全クラス掃引: 逐次クラス O1/O2 センサス検証・
                  タイプ⟺(k, 軌道集合) 完全一致・fam1⟹タイプ検証
  fam1type        T-F のサブクラス毎の記号 mod-6 計算＋実インスタンス照合
"""
import sys, json, math
from collections import Counter

_MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)

def is_prime(n):
    if n < 2:
        return False
    for p in _MR_BASES:
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in _MR_BASES:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        ok = False
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                ok = True
                break
        if not ok:
            return False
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

# ---------------- Gaussian integers ----------------
def gmul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])
def gconj(z):
    return (z[0], -z[1])
def gnorm(z):
    return z[0] * z[0] + z[1] * z[1]
UNITS = [(1, 0), (0, 1), (-1, 0), (0, -1)]
PI5 = (2, 1)
PI5C = (2, -1)

def p5_power(a5, K):
    """pi5^a5 * pi5c^(K-a5) as exact Gaussian integer"""
    w = (1, 0)
    for _ in range(a5):
        w = gmul(w, PI5)
    for _ in range(K - a5):
        w = gmul(w, PI5C)
    return w

def all_elements(K, pi_q):
    """all elements of norm 5^K q: units x pi5^a5 pi5c^(K-a5) piq^aq"""
    els = set()
    for a5 in range(K + 1):
        base = p5_power(a5, K)
        for aq in (1, 0):
            v = gmul(base, pi_q if aq == 1 else gconj(pi_q))
            for u in UNITS:
                els.add(gmul(u, v))
    return els

def orbit_of_element(w, pi_q, K):
    for a5 in range(K + 1):
        base = p5_power(a5, K)
        for aq in (1, 0):
            rest = gmul(base, pi_q if aq == 1 else gconj(pi_q))
            for u in UNITS:
                if gmul(u, rest) == w:
                    return a5 if aq == 1 else K - a5
    raise AssertionError(f"element {w} not found")

# ---------------- mod-6 type machinery ----------------
def m6(z):
    return (z[0] % 6, z[1] % 6)

def m6_mul(z, w):
    return ((z[0] * w[0] - z[1] * w[1]) % 6, (z[0] * w[1] + z[1] * w[0]) % 6)

M6_UNITS = [(1, 0), (0, 1), (5, 0), (0, 5)]

def unit_orbit_m6(z):
    return sorted(set(m6_mul(u, z) for u in M6_UNITS))

def piq_residues_m6(qmod12):
    """all (a mod 6, b mod 6) with a^2+b^2 = q (mod 12) realizable by piq=a+bi"""
    res = set()
    for a in range(12):
        for b in range(12):
            if (a * a + b * b) % 12 == qmod12:
                res.add((a % 6, b % 6))
    return res

def qmod12_for_K(K):
    """M = 5^K q must be 1 mod 3 for class points (K3353); q = 1 mod 4 forced.
    K even -> q = 1 mod 12; K odd -> q = 5 mod 12."""
    return 1 if K % 2 == 0 else 5

def passing_table(K, piq_rep_m6, kx):
    """mod-6 finite computation: bases (a5, eps) passing class congruences.
    Returns dict orbit -> list of (a5, eps, unit_m6)."""
    out = {}
    piqc = (piq_rep_m6[0], (-piq_rep_m6[1]) % 6)
    for a5 in range(K + 1):
        base = (1, 0)
        for _ in range(a5):
            base = m6_mul(base, m6(PI5))
        for _ in range(K - a5):
            base = m6_mul(base, m6(PI5C))
        for eps, pq in ((1, piq_rep_m6), (0, piqc)):
            b = m6_mul(base, pq)
            for u in M6_UNITS:
                w = m6_mul(u, b)
                if w[1] % 6 == 0 and w[0] % 6 == kx:
                    orb = a5 if eps == 1 else K - a5
                    out.setdefault(orb, []).append((a5, eps, u))
                    break
    return out

def type_of(family, pi_q):
    """family 'I4R1' (K=4) or 'I1I5' (K=5); pi_q exact rep -> 'R'/'M' or 'A'/'B'"""
    r = m6(pi_q)
    if family == "I4R1":
        return "R" if r in [(1, 0), (5, 0), (0, 1), (0, 5)] else "M"
    return "A" if r in [(1, 2), (4, 1), (5, 4), (2, 5)] else "B"

def predicted_orbits(family, typ):
    if family == "I4R1":
        return {0, 2, 4} if typ == "R" else {1, 3}
    return {1, 3, 5} if typ == "A" else {0, 2, 4}

# ---------------- mode: table ----------------
def mode_table(k_max=8):
    out = dict(mode="table", families=[])
    ok = True
    for K in range(0, k_max + 1):
        qmod = qmod12_for_K(K)
        residues = piq_residues_m6(qmod)
        uorbits = []
        for r in sorted(residues):
            if not any(r in o for o in uorbits):
                uorbits.append(unit_orbit_m6(r))
        fam = dict(K=K, qmod12=qmod, residues=sorted(residues),
                   n_unit_orbits=len(uorbits), types=[])
        for o in uorbits:
            rep = o[0]
            tor = dict(unit_orbit=o, passing={})
            for kx in (1, 5):
                tab = passing_table(K, rep, kx)
                orbs = sorted(tab)
                # structural assertions (machine-checked finite core):
                # (a) every passing orbit has exactly 2 passing bases,
                #     conjugate-labeled (a,1) and (K-a,0)
                for a, bases in tab.items():
                    labs = sorted((b[0], b[1]) for b in bases)
                    want = sorted([(a, 1), (K - a, 0)])
                    assert labs == want, f"K={K} rep={rep} kx={kx} orbit {a}: {labs} != {want}"
                # (b) same orbit set for kx=1 and 5
                tor["passing"][str(kx)] = orbs
            assert tor["passing"]["1"] == tor["passing"]["5"], \
                f"K={K} rep={rep}: kx-dependent orbit set"
            tor["k"] = len(tor["passing"]["1"])
            fam["types"].append(tor)
        # pairwise disjointness of unit orbits, coverage of residues
        for i in range(len(uorbits)):
            for j in range(i + 1, len(uorbits)):
                assert not (set(uorbits[i]) & set(uorbits[j])), "unit orbits overlap"
        covered = set()
        for o in uorbits:
            covered |= set(o)
        assert covered == residues, "unit orbits do not cover residues"
        out["families"].append(fam)
        print(f"K={K} qmod12={qmod}: {len(uorbits)} types -> " +
              "; ".join(f"rep={t['unit_orbit'][0]} k={t['k']} orbits={t['passing']['1']}"
                        for t in fam["types"]), file=sys.stderr)
    out["all_ok"] = True
    return out

# ---------------- mode: pattern ----------------
def class_points(els, w0x):
    kx = (6 - w0x) % 6
    return sorted(w for w in els if w[1] > 0 and w[1] % 6 == 0 and w[0] % 6 == kx)

def verify_class(family, K, pi_q, w0x, checks, pred=None):
    """full per-class census verification of O1/O2 + type prediction.
    Returns (k, orbits_with_points, violations:list)."""
    kx = (6 - w0x) % 6
    els = all_elements(K, pi_q)
    assert len(els) == 8 * (K + 1)
    typ = None
    if pred is None:
        typ = type_of(family, pi_q)
        pred = predicted_orbits(family, typ)
    violations = []
    pts_per_orbit = {}
    for a in range(K + 1):
        # orbit O_a = {(a,1),(K-a,0)} x units
        members = []
        for (a5, eps) in ((a, 1), (K - a, 0)):
            base = gmul(p5_power(a5, K), pi_q if eps == 1 else gconj(pi_q))
            per_base_pass = 0
            for u in UNITS:
                w = gmul(u, base)
                if w[1] % 6 == 0 and w[0] % 6 == kx:
                    members.append(w)
                    per_base_pass += 1
            checks["base_unit_le1"] += 1
            if per_base_pass > 1:
                violations.append(f"O1: base ({a5},{eps}) has {per_base_pass} passing units")
        checks["orbits"] += 1
        if len(members) == 0:
            pts_per_orbit[a] = 0
            if a in pred:
                violations.append(f"orbit {a} predicted passing but no congruence element")
            continue
        if len(members) != 2:
            violations.append(f"O2: orbit {a} has {len(members)} congruence elements (want 0/2)")
            pts_per_orbit[a] = len(members)
            continue
        x, y = members
        if x[0] != y[0] or x[1] != -y[1]:
            violations.append(f"O2: orbit {a} pair not (re, -im): {x} {y}")
        pos = [w for w in members if w[1] > 0]
        if len(pos) != 1:
            violations.append(f"O2: orbit {a} has {len(pos)} positive-im elements")
        pts_per_orbit[a] = len(pos)
        if a not in pred:
            violations.append(f"orbit {a} passing but not predicted")
    # class points vs per-orbit census
    pts = class_points(els, w0x)
    if len(pts) != sum(pts_per_orbit.values()):
        violations.append(f"k mismatch: points {len(pts)} vs census {sum(pts_per_orbit.values())}")
    orbs_pts = set(orbit_of_element(w, pi_q, K) for w in pts)
    if orbs_pts != pred:
        violations.append(f"orbit set {sorted(orbs_pts)} != predicted {sorted(pred)}")
    if any(pts_per_orbit[a] > 1 for a in pts_per_orbit):
        violations.append("some orbit has >1 point")
    return len(pts), sorted(orbs_pts), typ, violations

def mode_pattern(bound_M):
    out = dict(mode="pattern", bound_M=bound_M, families=[])
    for family, K in (("I4R1", 4), ("I1I5", 5)):
        f5 = 5 ** K
        qmax = bound_M // f5
        qmod = qmod12_for_K(K)
        checks = Counter()
        tally = Counter()
        fam1_recs = []
        violations = []
        samples = []
        for q in range(2, qmax + 1):
            if q == 5 or q % 12 != qmod or not is_prime(q):
                continue
            pi_q = sumsq_rep(q)
            assert pi_q is not None
            M = f5 * q
            # fam1 flag: exists s even > 4, 3 !| s, s^2 = M/25 - 9 (I4R1) / M/25 - 9 with
            # s^2 = -9 mod 125 (I1I5): n25 = M/25; fam1 iff n25 - 9 is an even square
            # with s^2 + 9 = n25 and s in the right residue (K3346 census definition)
            n25 = M // 25
            sq = n25 - 9
            r = math.isqrt(sq)
            fam1 = (r * r == sq and r > 4 and r % 2 == 0 and r % 3 != 0)
            if fam1:
                div = 25 if family == "I4R1" else 125
                fam1 = (r * r + 9) % div == 0
            k1, orbs1, typ, viol1 = verify_class(family, K, pi_q, 1, checks)
            k5, orbs5, typ5, viol5 = verify_class(family, K, pi_q, 5, checks)
            assert typ == typ5
            for v in viol1 + viol5:
                violations.append(f"M={M} q={q} w0x: {v}")
            if k1 != k5:
                violations.append(f"M={M} q={q}: k w0x-dependent {k1} vs {k5}")
            # type -> k prediction (table)
            pred_k = len(predicted_orbits(family, typ))
            if k1 != pred_k:
                violations.append(f"M={M} q={q}: type {typ} predicts k={pred_k} got {k1}")
            if fam1:
                want_typ = "R" if family == "I4R1" else "A"
                if typ != want_typ:
                    violations.append(f"M={M} q={q}: fam1 but type {typ} != {want_typ}")
                fam1_recs.append(dict(q=q, M=M, type=typ, k=k1, orbits=orbs1))
            tally[(typ, k1, tuple(orbs1), fam1)] += 1
            checks["classes"] += 1
            if len(samples) < 400 or (fam1 and len(samples) < 400):
                samples.append(dict(q=q, M=M, type=typ, k=k1, orbits=orbs1, fam1=fam1))
        out["families"].append(dict(
            family=family, K=K, qmod12=qmod, qmax=qmax,
            tally=[dict(type=t[0], k=t[1], orbits=list(t[2]), fam1=t[3], count=c)
                   for t, c in sorted(tally.items())],
            fam1_records=fam1_recs,
            n_classes=checks["classes"],
            n_violations=len(violations),
            violations=violations[:50],
            checks=dict(checks),
            samples=samples[:400]))
        print(f"{family}: classes={checks['classes']} violations={len(violations)} " +
              f"fam1={len(fam1_recs)} tally={[(t[0], t[1], t[2], t[3], c) for t, c in sorted(tally.items())]}", file=sys.stderr)
    out["all_ok"] = all(f["n_violations"] == 0 for f in out["families"])
    return out

# ---------------- mode: fam1type (Lemma F) ----------------
FAM1_SUBCLASSES = {
    # family -> list of (residue r mod L, L, j, Kp)
    "I4R1": [(4, 150, 2, 2), (104, 150, 2, 2), (46, 150, 0, 2), (146, 150, 0, 2)],
    "I1I5": [(46, 750, 0, 3), (296, 750, 0, 3), (454, 750, 3, 3), (704, 750, 3, 3)],
}

def mode_fam1type(s_max=60000):
    """Lemma F: for each fam1 sub-class, the q-part of alpha0 = 3+si has
    class-constant mod-6 residue; piq = beta (c=1) or -conj(beta) (c=0);
    verify piq type is R (I4R1) / A (I1I5) for the whole class, and check
    every real fam1 instance (s <= s_max) against sumsq_rep ground truth."""
    out = dict(mode="fam1type", subclasses=[], instances=[], all_ok=True)
    ok = True
    for family, subs in FAM1_SUBCLASSES.items():
        K = 4 if family == "I4R1" else 5
        for (r, L, j, Kp) in subs:
            # symbolic: s = r mod L -> s mod 6 fixed (6 | L)
            s_m6 = r % 6
            assert s_m6 in (2, 4), f"s mod 6 = {s_m6} not even-nonzero-mod-3"
            # beta = alpha0 / F, F = pi5^Kp (j=Kp) or pi5c^Kp (j=0)
            # alpha0 * conj(F) / N(F); N(F) = 25 (I4R1) / 125 (I1I5)
            F = (1, 0)
            for _ in range(Kp if j == Kp else 0):
                F = gmul(F, PI5)
            for _ in range(0 if j == Kp else Kp):
                F = gmul(F, PI5C)
            nF = gnorm(F)
            # numerator = (3 + s i) * conj(F): affine in s
            # re = 3*F0 + s*F1, im = 3*F1... compute: (3+si)(F0 - F1 i)
            #   = 3F0 + s F1 + i(3*(-F1) + s F0) = (3F0 + sF1) + i(sF0 - 3F1)
            F0, F1 = F
            num_re = lambda s: 3 * F0 + s * F1
            num_im = lambda s: s * F0 - 3 * F1
            inv = pow(nF, -1, 6)  # nF = 25 or 125, coprime to 6
            # beta mod 6 as function of s mod 6 (class-constant since 6 | L)
            beta_m6 = ((num_re(s_m6) * inv) % 6, (num_im(s_m6) * inv) % 6)
            c = 1 if j == Kp else 0
            if c == 1:
                piq_m6 = beta_m6
            else:
                piq_m6 = ((-beta_m6[0]) % 6, beta_m6[1] % 6)  # -conj(beta)
            typ = type_of(family, (piq_m6[0], piq_m6[1]))
            want = "R" if family == "I4R1" else "A"
            entry = dict(family=family, residue=r, mod=L, j=j, c=c, s_mod6=s_m6,
                        beta_m6=list(beta_m6), piq_m6=list(piq_m6), type=typ)
            if typ != want:
                entry["violation"] = f"type {typ} != {want}"
                ok = False
            # ground-truth check on real instances of this sub-class
            n_inst = 0
            for s in range(r, s_max + 1, L):
                if s <= 4 or s % 3 == 0:
                    continue
                div = 25 if family == "I4R1" else 125
                q_num = s * s + 9
                if q_num % div:
                    continue
                q = q_num // div
                if q <= 1 or not is_prime(q):
                    continue
                pi_q = sumsq_rep(q)
                got_typ = type_of(family, pi_q)
                n_inst += 1
                if got_typ != want:
                    entry["violation"] = f"instance s={s} q={q} type {got_typ} != {want}"
                    ok = False
                if len(out["instances"]) < 200:
                    out["instances"].append(dict(family=family, s=s, q=q,
                                                 type=got_typ))
            entry["n_instances"] = n_inst
            out["subclasses"].append(entry)
            print(f"{family} s={r} mod {L} (j={j},c={c}): beta_m6={beta_m6} piq_m6={piq_m6} -> type {typ} (want {want}), {n_inst} instances checked", file=sys.stderr)
    out["all_ok"] = ok
    return out

# ---------------- mode: kscan (general-K empirical check) ----------------
def mode_kscan(bound_M, k_max=8):
    """for each K in 0..k_max: scan all q (prime != 5, forced residue class)
    with 5^K q <= bound_M; per-class full verification vs the mod-6 table."""
    out = dict(mode="kscan", bound_M=bound_M, families=[])
    ok = True
    for K in range(0, k_max + 1):
        f5 = 5 ** K
        qmax = bound_M // f5
        qmod = qmod12_for_K(K)
        checks = Counter()
        tally = Counter()
        violations = []
        for q in range(2, qmax + 1):
            if q == 5 or q % 12 != qmod or not is_prime(q):
                continue
            pi_q = sumsq_rep(q)
            assert pi_q is not None
            # type: unit orbit of piq mod 6; table lookup by rep
            r6 = m6(pi_q)
            uo = unit_orbit_m6(r6)
            rep = uo[0]
            tab = passing_table(K, rep, 1)
            pred = set(tab)
            k1, orbs1, _typ, viol1 = verify_class("K%d" % K, K, pi_q, 1, checks, pred=pred)
            k5, orbs5, _t5, viol5 = verify_class("K%d" % K, K, pi_q, 5, checks, pred=pred)
            for v in viol1 + viol5:
                violations.append(f"K={K} q={q}: {v}")
            if k1 != k5 or orbs1 != orbs5:
                violations.append(f"K={K} q={q}: w0x-dependence {k1}/{orbs1} vs {k5}/{orbs5}")
            if set(orbs1) != pred or k1 != len(pred):
                violations.append(f"K={K} q={q}: got k={k1} orbits={orbs1} predicted {sorted(pred)}")
            tally[(tuple(uo), k1, tuple(orbs1))] += 1
            checks["classes"] += 1
        fam = dict(K=K, qmod12=qmod, qmax=qmax, n_classes=checks["classes"],
                   n_violations=len(violations), violations=violations[:20],
                   tally=[dict(unit_orbit=list(t[0]), k=t[1], orbits=list(t[2]), count=c)
                          for t, c in sorted(tally.items())])
        out["families"].append(fam)
        if violations:
            ok = False
        print(f"K={K}: classes={checks['classes']} violations={len(violations)} " +
              f"tally={[(t[0][0], t[1], t[2], c) for t, c in sorted(tally.items())]}",
              file=sys.stderr)
    out["all_ok"] = ok
    return out

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "table"
    if mode == "table":
        kmax = int(sys.argv[2]) if len(sys.argv) > 2 else 8
        res = mode_table(kmax)
    elif mode == "pattern":
        bound = int(sys.argv[2]) if len(sys.argv) > 2 else 10**9
        res = mode_pattern(bound)
    elif mode == "fam1type":
        smax = int(sys.argv[2]) if len(sys.argv) > 2 else 60000
        res = mode_fam1type(smax)
    elif mode == "kscan":
        bound = int(sys.argv[2]) if len(sys.argv) > 2 else 2 * 10**7
        kmax = int(sys.argv[3]) if len(sys.argv) > 3 else 8
        res = mode_kscan(bound, kmax)
    else:
        print(f"unknown mode {mode}", file=sys.stderr)
        return 2
    print(json.dumps(res, sort_keys=True))
    return 0

if __name__ == "__main__":
    sys.exit(main())
