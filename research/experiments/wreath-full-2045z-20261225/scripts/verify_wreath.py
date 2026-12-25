#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_wreath.py — WREATH-FULL kit (K3284: wreath-full)

主張（K3284・全称は紙証明・本キットは有限アンカー）:

  THM-WREATH-FULL  W = S_m wr S_n（imprimitive 作用・点 (b,k) ↦
                  (sigma_k(b), tau(k))・N = mn 点）の full mn-cycle:

  (1) criterion: (sigma_0..sigma_{n-1}, tau) が single mn-cycle
      ⟺ tau が n-cycle かつ輪積
      P = sigma_{tau^{n-1}(0)} o ... o sigma_tau(0) o sigma_0 が
      m-cycle。（tau 非 n-cycle なら軌道は tau-orbit に閉じ
      m(n-1) 点未満・tau n-cycle なら (b,0) の軌道は
      n * (P の b 軌道)。）
  (2) 閉式: **#full = (m-1)! * (m!)^{n-1} * (n-1)! = |W|/(mn)**
      （tau は (n-1)! 個・各 tau で先頭 n-1 個の sigma は自由
      (m!)^{n-1}・末尾は P を m-cycle にする条件で m-cycle P
      ごとに一意・m-cycle は (m-1)! 個）。
  (3) 単一類 + C_W(c) = <c>・|C| = mn:
      C_{S_{mn}}(c) = <c>（N-cycle の中心化群・標準）と
      <c> ⊆ W から C_W(c) = <c>。単一類は LEM-BLOCK-RECOVER
      （c ∈ W が full なら block system = c^n の軌道分解で
      block が c から正準復元）から: 任意の共役子 g ∈ S_{mn} は
      block を block に写すので g ∈ W。
  (4) 符号: LEM-WREATH-SIGN
      sgn(pi) = (-1)^{m(n - #orbits(tau))} * prod_k sgn(sigma_k)。
      full では sgn = (-1)^{mn-1} なので
      **prod_k sgn(sigma_k) = (-1)^{m-1} が強制**。
      よって **R(W ∩ A_{mn}) = ∅ ⟺ mn 偶**（m or n 偶）・
      mn 奇（m,n とも奇）では R(W∩A) = R(W) ≠ ∅。

  COR-G-WREATH  G ≤ S_m（m ≥ 2）に対し G wr S_n でも criterion は
      同値で
      **#full = (n-1)! * |G|^{n-1} * c_G**
      （c_G = G 内の m-cycle の個数・末尾 sigma = P o Q^{-1} の
      一一対応）・**C_{G wr S_n}(c) = <c>**（C_{S_{mn}}(c) = <c> と
      c ∈ G wr S_n から・|C| = mn）・**full の共役類は G 内の
      m-cycle の G-共役類と一対一**（P の G-共役類は共役不変量・
      逆方向は明示共役子構成 gamma_{k_{j+1}} = sigma'_{m_j}
      gamma_{k_j} sigma_{k_j}^{-1}・輪周条件は P' = gamma_{k_0} P gamma_{k_0}^{-1}）。
      よって **#classes = kappa_G**（kappa_G = G 内 m-cycle の
      G-共役類数・c_G = kappa_G |G| / m・C_G(m-cycle) = <P> は
      C_{S_m}(P) = <P> から常に位数 m）。S_m では kappa = 1 で
      主定理の単一類が回復（A_3 wr S_n = 2 類・C_5 wr S_n = 4 類・
      A_5 wr S_2 = 2 類・A_4 は c_G = 0 で #full = 0）。

checks:
  1. criterion_census  S_m wr S_n 完全センサス（17 ペア・最大
      S_6 wr S_2 の 1,036,800 元）: 全要素で full ⟺ criterion
      （両方向・違反 0）・#full = 閉式・full の符号 =
      (-1)^{mn-1}・prod sgn(sigma_k) = (-1)^{m-1}。
  2. single_class      共役 BFS（スライス内生成元 + 隣接 block 交換
      で共役軌道を閉包）: 軌道 = full 全体（単一類）・類数 1。
  3. centralizer       |W| ≤ 200,000 のペアで直接数え上げ:
      C_W(c0) = mn（K3283 open「|C(c)| = 4n の一般証明」の
      機械確認・一般証明は紙）。
  4. block_recover     LEM-BLOCK-RECOVER: full c の c^n の軌道分解
      = block 分解（各 block で c^n は m-cycle）。
  5. wreath_sign       LEM-WREATH-SIGN を全要素（|W| ≤ 20,000 の
      ペア）と full 全体（全ペア）で検証。
  6. g_wreath          COR-G-WREATH: G ∈ {S_2,S_3,S_4,A_3,A_4,C_4,
      A_5,C_5} × n ∈ {2,3}（|G|^n n! ≤ 300,000）: #full = 開式・
      criterion 同値・**類数 = kappa_G**（G 内 m-cycle の G-共役
      類数を独立に BFS で計算して照合）・c_G m = kappa_G |G|。
  7. arithmetic        m,n ≤ 8: #full * mn = |W|・K3279 (m=2) と
      K3283 (m=4) の出版値回帰。
  8. conj_constructor  COR-G-WREATH 構成方向の直接検証:
      A_5 wr S_2（1,440 full）と C_4 wr S_3（64 full）で、
      P' = gamma P gamma^{-1} となる gamma ∈ G が見つかる全 full
      に対して明示共役子
      gamma_{k_{j+1}} = sigma'_{m_j} gamma_{k_j} sigma_{k_j}^{-1}
      を構成し h c0 h^{-1} = pi' を作用タプルで検証
      （輪周条件が P' = gamma P gamma^{-1} で閉じることの機械確認）。

決定性: stdlib のみ・乱数なし・別 cwd 再実行で log byte-identical
（JSON は meta.elapsed_sec 以外 byte-identical）。
"""

import itertools
import json
import os
import sys
import time

T0 = time.time()

LOG_LINES = []
JSON = {
    "meta": {
        "kit": "wreath-full-2045z-20261225",
        "theorem": "THM-WREATH-FULL (K3284)",
        "deterministic": True,
        "stdlib_only": True,
    },
    "checks": [],
}
ALL_PASS = True


def log(msg):
    LOG_LINES.append(msg)
    print(msg)


def check(name, ok, detail):
    global ALL_PASS
    ALL_PASS = ALL_PASS and ok
    JSON["checks"].append({"name": name, "status": "PASS" if ok else "FAIL", **detail})
    log(f"[{'PASS' if ok else 'FAIL'}] {name}")
    return ok


# --------------------------------------------------------------- helpers

def fact(n):
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r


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


def compose(p, q):
    """p after q: (p o q)(x) = p[q[x]]。"""
    return tuple(p[q[x]] for x in range(len(p)))


def perm_inv(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


def is_full_perm(p):
    """N 点置換 p が single N-cycle ⟺ 点 0 の軌道長 = N。"""
    N = len(p)
    x = 0
    for i in range(N):
        x = p[x]
        if x == 0:
            return i == N - 1
    return False


def orbit_partition(p):
    """置換 p の軌道分解（frozenset のリスト・index 順で決定的）。"""
    n = len(p)
    seen = [False] * n
    parts = []
    for i in range(n):
        if not seen[i]:
            j = i
            part = []
            while not seen[j]:
                seen[j] = True
                part.append(j)
                j = p[j]
            parts.append(frozenset(part))
    return parts


def ncycle_flag(tau):
    """tau が n-cycle（0 の軌道が全体）か。"""
    n = len(tau)
    k = tau[0]
    L = 1
    while k != 0:
        k = tau[k]
        L += 1
    return L == n


def num_orbits(tau):
    n = len(tau)
    seen = [False] * n
    c = 0
    for i in range(n):
        if not seen[i]:
            j = i
            while not seen[j]:
                seen[j] = True
                j = tau[j]
            c += 1
    return c


def cycle_product(sigs, tau, m, n):
    """輪積 P = sigma_{tau^{n-1}(0)} o ... o sigma_0（点 b に
    sigma_0, sigma_tau(0), ... をこの順で適用）。"""
    P = list(range(m))
    k = 0
    for _ in range(n):
        s = sigs[k]
        P = [s[x] for x in P]
        k = tau[k]
    return tuple(P)


def is_mcycle(P):
    """m 点置換 P が m-cycle ⟺ 0 の軌道長 = m。"""
    m = len(P)
    x = P[0]
    L = 1
    while x != 0:
        x = P[x]
        L += 1
    return L == m


def wreath_action(sigs, tau, m, n):
    """(sigs, tau) の N = mn 点での作用（点番号 = b*n + k）。"""
    N = m * n
    p = [0] * N
    for k in range(n):
        sk = sigs[k]
        tk = tau[k]
        for b in range(m):
            p[b * n + k] = sk[b] * n + tk
    return tuple(p)


def adjacent_transpositions(m):
    """S_m の生成元（隣接互換 j j+1・タプル表現）。"""
    out = []
    for j in range(m - 1):
        t = list(range(m))
        t[j], t[j + 1] = t[j + 1], t[j]
        out.append(tuple(t))
    return out


def wreath_generators(m, n, ggens):
    """G wr S_n の生成元（N = mn 点の作用タプル）:
    スライスごとに G の生成元 + 隣接 block 交換。"""
    gens = []
    for g in ggens:
        for k in range(n):
            sigs = list(tuple(range(m)) for _ in range(n))
            sigs[k] = g
            gens.append(wreath_action(tuple(sigs), tuple(range(n)), m, n))
    for k in range(n - 1):
        tau = list(range(n))
        tau[k], tau[k + 1] = tau[k + 1], tau[k]
        sigs = tuple(tuple(range(m)) for _ in range(n))
        gens.append(wreath_action(sigs, tuple(tau), m, n))
    return gens


# --------------------------------------------------------------- census

def census(m, n, Gset=None, ggens=None, direct_cent_threshold=200000):
    """G wr S_n（Gset=None → S_m）の完全センサス。

    戻り値 stats:
      elements / n_full（ground truth: 軌道長）/ crit_count /
      equiv（全要素で full ⟺ criterion）/ sign_ok / prod_ok
      （full の sgn = (-1)^{mn-1} と prod sgn(sigma_k) =
      (-1)^{m-1}）/ sign_lem_ok（LEM-WREATH-SIGN）/
      classes（共役 BFS の類数）/ orbit_eq_full /
      cent_direct（|W| ≤ threshold の直接数え上げ）/
      block_recover_ok（c^n 軌道 = block 分解）
    """
    if Gset is None:
        Gset = list(itertools.permutations(range(m)))
    if ggens is None:
        ggens = adjacent_transpositions(m)
    gsign = {s: perm_sign(s) for s in Gset}
    taus = list(itertools.permutations(range(n)))
    tflag = {t: ncycle_flag(t) for t in taus}
    torb = {t: num_orbits(t) for t in taus}

    N = m * n
    elements = 0
    fulls = []
    full_actions = set()
    crit_count = 0
    equiv = True
    sign_ok = True
    prod_ok = True
    sign_lem_ok = True
    sign_lem_all = (len(Gset) ** n) * fact(n) <= 20000
    full_sign_expected = -1 if (N % 2 == 0) else 1
    prod_expected = -1 if (m % 2 == 0) else 1

    for sigs in itertools.product(Gset, repeat=n):
        psig = 1
        for s in sigs:
            psig *= gsign[s]
        mexp = (-1) ** (m % 2)  # not used; keep parity precomp minimal
        for tau in taus:
            elements += 1
            act = wreath_action(sigs, tau, m, n)
            full = is_full_perm(act)
            crit = tflag[tau] and is_mcycle(cycle_product(sigs, tau, m, n))
            if full != crit:
                equiv = False
            if crit:
                crit_count += 1
            if sign_lem_all:
                exp_sign = (-1) ** (m * (n - torb[tau])) * psig
                if perm_sign(act) != exp_sign:
                    sign_lem_ok = False
            if full:
                fulls.append((sigs, tau, act))
                full_actions.add(act)
                if perm_sign(act) != full_sign_expected:
                    sign_ok = False
                if psig != prod_expected:
                    prod_ok = False

    # --- 共役 BFS（生成元で共役軌道の閉包）→ 類数
    #     共役は g e g^{-1}（生成元は一般に非対合・例: G の m-cycle）。
    gens = wreath_generators(m, n, ggens)
    ginvs = [perm_inv(g) for g in gens]
    classes = 0
    orbit_eq_full = True
    if fulls:
        remaining = set(full_actions)
        while remaining:
            c0 = min(remaining)
            orbit = {c0}
            frontier = [c0]
            while frontier:
                newf = []
                for e in frontier:
                    for g, gi in zip(gens, ginvs):
                        nxt = compose(g, compose(e, gi))  # g e g^{-1}
                        if nxt not in orbit:
                            orbit.add(nxt)
                            newf.append(nxt)
                frontier = newf
            if not orbit <= full_actions:
                orbit_eq_full = False
            remaining -= orbit
            classes += 1
        orbit_eq_full = orbit_eq_full and (classes == 1)

    # --- 直接中心化群数え（|W| ≤ threshold）
    cent_direct = None
    if fulls and elements <= direct_cent_threshold:
        c0 = fulls[0][2]
        cnt = 0
        for sigs in itertools.product(Gset, repeat=n):
            for tau in taus:
                g = wreath_action(sigs, tau, m, n)
                if compose(g, c0) == compose(c0, g):
                    cnt += 1
        cent_direct = cnt

    # --- LEM-BLOCK-RECOVER: c^n の軌道分解 = block 分解
    block_recover_ok = True
    blocks = [frozenset(b * n + k for b in range(m)) for k in range(n)]
    for (sigs, tau, act) in fulls[:3]:
        cn = act
        for _ in range(n - 1):
            cn = compose(cn, act)
        if orbit_partition(cn) != blocks:
            block_recover_ok = False

    return {
        "m": m, "n": n, "N": N,
        "elements": elements,
        "n_full": len(fulls),
        "crit_count": crit_count,
        "equiv": equiv,
        "sign_ok": sign_ok,
        "prod_ok": prod_ok,
        "sign_lem_ok": sign_lem_ok,
        "sign_lem_all": sign_lem_all,
        "classes": classes,
        "orbit_eq_full": orbit_eq_full,
        "cent_direct": cent_direct,
        "block_recover_ok": block_recover_ok,
    }


# --------------------------------------------------------------- checks

def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else "outputs"
    os.makedirs(outdir, exist_ok=True)

    pairs = [
        (1, 3), (1, 4),
        (2, 2), (2, 3), (2, 4), (2, 5), (2, 6),
        (3, 1), (3, 2), (3, 3), (3, 4),
        (4, 1), (4, 2), (4, 3),
        (5, 1), (5, 2),
        (6, 2),
    ]

    log("=" * 64)
    log("verify_wreath.py — WREATH-FULL (K3284) 検証器")
    log("THM: S_m wr S_n の full mn-cycle:")
    log("  criterion: tau n-cycle ∧ 輪積 P = sigma_{tau^{n-1}(0)} o ... o sigma_0")
    log("             が m-cycle")
    log("  #full = (m-1)! (m!)^{n-1} (n-1)! = |W|/(mn)・単一類・C_W(c) = <c>")
    log("  sgn(full) = (-1)^{mn-1}・prod_k sgn(sigma_k) = (-1)^{m-1} 強制")
    log("=" * 64)

    # ---------------- check 1: criterion census
    log("")
    log("## check 1: criterion_census（S_m wr S_n 完全センサス）")
    results = {}
    for (m, n) in pairs:
        r = census(m, n)
        results[(m, n)] = r
        log(f"  ({m},{n}): |W| = {r['elements']:,}  #full = {r['n_full']:,}  "
            f"criterion = {r['crit_count']:,}  equiv = {r['equiv']}  "
            f"sign_ok = {r['sign_ok']}  prod_ok = {r['prod_ok']}")
    ok1 = all(
        r["equiv"] and r["n_full"] == r["crit_count"]
        and r["n_full"] == fact(m - 1) * fact(m) ** (n - 1) * fact(n - 1)
        and r["sign_ok"] and r["prod_ok"]
        for (m, n), r in results.items()
    )
    check("criterion_census", ok1, {
        "pairs": [f"({m},{n})" for (m, n) in pairs],
        "n_full": {f"({m},{n})": results[(m, n)]["n_full"] for (m, n) in pairs},
        "elements": {f"({m},{n})": results[(m, n)]["elements"] for (m, n) in pairs},
        "formula": "#full = (m-1)! (m!)^{n-1} (n-1)!",
        "equiv_all": all(r["equiv"] for r in results.values()),
        "sign_all": all(r["sign_ok"] and r["prod_ok"] for r in results.values()),
    })

    # ---------------- check 2: single class
    log("")
    log("## check 2: single_class（共役 BFS・軌道 = full 全体）")
    ok2 = all(r["classes"] == 1 and r["orbit_eq_full"] for r in results.values())
    for (m, n) in pairs:
        r = results[(m, n)]
        log(f"  ({m},{n}): classes = {r['classes']}  orbit ⊆ fulls: {r['orbit_eq_full']}")
    check("single_class", ok2, {
        "classes": {f"({m},{n})": results[(m, n)]["classes"] for (m, n) in pairs},
        "expected": 1,
    })

    # ---------------- check 3: centralizer
    log("")
    log("## check 3: centralizer（|W| ≤ 200,000 で C_W(c0) を直接数え上げ）")
    cent = {}
    ok3 = True
    for (m, n) in pairs:
        r = results[(m, n)]
        if r["cent_direct"] is not None:
            cent[f"({m},{n})"] = r["cent_direct"]
            good = r["cent_direct"] == m * n
            ok3 = ok3 and good
            log(f"  ({m},{n}): |C_W(c0)| = {r['cent_direct']} (期待 {m * n}) {'ok' if good else 'NG'}")
    check("centralizer", ok3, {"cent": cent, "expected": "m*n"})

    # ---------------- check 4: block recover
    log("")
    log("## check 4: block_recover（c^n の軌道分解 = block 分解）")
    ok4 = all(r["block_recover_ok"] for r in results.values())
    log(f"  all pairs: {ok4}")
    check("block_recover", ok4, {
        "all_pairs": ok4,
        "note": "LEM-BLOCK-RECOVER: full c の block system は c^n の軌道分解として正準復元",
    })

    # ---------------- check 5: wreath sign
    log("")
    log("## check 5: wreath_sign（LEM-WREATH-SIGN・全要素検証は |W| ≤ 20,000 のペア）")
    ok5 = all(r["sign_lem_ok"] for r in results.values())
    verified_all = [f"({m},{n})" for (m, n) in pairs if results[(m, n)]["sign_lem_all"]]
    log(f"  全要素検証ペア: {verified_all}")
    log(f"  all ok: {ok5}")
    check("wreath_sign", ok5, {
        "formula": "sgn(pi) = (-1)^{m(n-#orbits(tau))} * prod_k sgn(sigma_k)",
        "all_element_pairs": verified_all,
        "full_only_pairs": [f"({m},{n})" for (m, n) in pairs if not results[(m, n)]["sign_lem_all"]],
    })

    # ---------------- check 6: G wreath
    log("")
    log("## check 6: g_wreath（COR-G-WREATH: #full = (n-1)! |G|^{n-1} c_G・類数 = kappa_G）")

    def subgroup_closure(gens, degree):
        ident = tuple(range(degree))
        seen = {ident}
        frontier = list(seen)
        while frontier:
            newf = []
            pool = frontier + list(gens)
            for a in frontier:
                for b in pool:
                    for c in (compose(a, b), compose(b, a)):
                        if c not in seen:
                            seen.add(c)
                            newf.append(c)
            frontier = newf
        return sorted(seen)

    def g_classes_of_mcycles(Gset, ggens, m):
        """G 内の m-cycle の G-共役類数 kappa_G（G 内共役 BFS で独立計算）。"""
        mc = [p for p in Gset if is_mcycle(p)]
        if not mc:
            return 0
        mcset = set(mc)
        ginvs = [perm_inv(g) for g in ggens]
        remaining = set(mcset)
        kappa = 0
        while remaining:
            c0 = min(remaining)
            orbit = {c0}
            frontier = [c0]
            while frontier:
                newf = []
                for e in frontier:
                    for g, gi in zip(ggens, ginvs):
                        nxt = compose(g, compose(e, gi))
                        if nxt in mcset and nxt not in orbit:
                            orbit.add(nxt)
                            newf.append(nxt)
                frontier = newf
            remaining -= orbit
            kappa += 1
        return kappa

    S = {d: list(itertools.permutations(range(d))) for d in (2, 3, 4, 5)}
    A = {d: [p for p in S[d] if perm_sign(p) == 1] for d in (3, 4, 5)}

    def cyclic_powers(c):
        ident = tuple(range(len(c)))
        out = [ident]
        x = compose(c, ident)
        while x != ident:
            out.append(x)
            x = compose(c, x)
        return out

    C4 = cyclic_powers((1, 2, 3, 0))
    C5 = cyclic_powers((1, 2, 3, 4, 0))

    gdefs = [
        ("S_2", 2, S[2], adjacent_transpositions(2)),
        ("S_3", 3, S[3], adjacent_transpositions(3)),
        ("S_4", 4, S[4], adjacent_transpositions(4)),
        ("A_3", 3, A[3], [(1, 2, 0)]),
        ("A_4", 4, A[4], [(1, 2, 0, 3), (0, 2, 3, 1)]),
        ("C_4", 4, C4, [(1, 2, 3, 0)]),
        ("A_5", 5, A[5], [(1, 2, 0, 3, 4), (1, 2, 3, 4, 0)]),
        ("C_5", 5, C5, [(1, 2, 3, 4, 0)]),
    ]

    gres = {}
    ok6 = True
    for (name, m, Gset, gg) in gdefs:
        closure = subgroup_closure(gg, m)
        assert closure == sorted(Gset), f"generator closure mismatch for {name}: {len(closure)} vs {len(Gset)}"
        c_G = sum(1 for p in Gset if is_mcycle(p))
        kappa_G = g_classes_of_mcycles(Gset, gg, m)
        # C_G(m-cycle) = <P>（位数 m）なので c_G = kappa_G |G| / m
        if c_G * m != kappa_G * len(Gset):
            ok6 = False
            log(f"  {name}: c_G * m != kappa_G * |G| ({c_G * m} != {kappa_G * len(Gset)}) NG")
        for n in (2, 3):
            if (len(Gset) ** n) * fact(n) > 300000:
                continue
            r = census(m, n, Gset=Gset, ggens=gg)
            pred = fact(n - 1) * (len(Gset) ** (n - 1)) * c_G
            good = r["n_full"] == pred and r["equiv"] and r["classes"] == kappa_G
            ok6 = ok6 and good
            gres[f"{name}wrS_{n}"] = {
                "elements": r["elements"], "n_full": r["n_full"],
                "pred": pred, "c_G": c_G, "kappa_G": kappa_G,
                "classes": r["classes"],
                "equiv": r["equiv"],
            }
            log(f"  {name} wr S_{n}: |G| = {len(Gset)}  c_G = {c_G}  kappa_G = {kappa_G}  "
                f"|W| = {r['elements']:,}  #full = {r['n_full']}  "
                f"pred = {pred}  classes = {r['classes']}  "
                f"{'ok' if good else 'NG'}")
    for k, v in gres.items():
        if k.startswith("S_"):
            ok6 = ok6 and v["classes"] == 1
    check("g_wreath", ok6, {
        "results": gres,
        "count_formula": "#full = (n-1)! |G|^{n-1} c_G",
        "class_formula": "#classes = kappa_G（G 内 m-cycle の G-共役類数）",
        "class_note": "単一類は kappa_G = 1 ⟺ G の m-cycle が G 内単一類（S_m は常に成立・A_3 wr S_n = 2・C_5 wr S_n = 4・A_5 wr S_2 = 2・A_4 は c_G = 0）",
    })

    # ---------------- check 7: arithmetic + regressions
    log("")
    log("## check 7: arithmetic（m,n ≤ 8 で #full * mn = |W|）+ 回帰")
    ok7 = True
    arith = {}
    for m in range(1, 9):
        for n in range(1, 9):
            nfull = fact(m - 1) * fact(m) ** (n - 1) * fact(n - 1)
            W = fact(m) ** n * fact(n)
            if nfull * m * n != W:
                ok7 = False
            arith[f"({m},{n})"] = nfull
    # K3279 回帰: m=2 は #full = 2^{n-1} (n-1)! = |Aut|/(2n)（n=2..8 算術）
    for n in range(2, 9):
        if fact(1) * 2 ** (n - 1) * fact(n - 1) * 2 * n != 2 ** n * fact(n):
            ok7 = False
    # K3279 センサス回帰: (2,n) n=2..6
    for n in range(2, 7):
        if results[(2, n)]["n_full"] != 2 ** (n - 1) * fact(n - 1):
            ok7 = False
    # K3283 回帰: m=4・n=2 → 144・n=3 → 6912（センサス値）・n=2..8 算術
    for (m, n), v in {(4, 2): 144, (4, 3): 6912}.items():
        if results[(m, n)]["n_full"] != v:
            ok7 = False
            log(f"  K3283 anchor ({m},{n}): {results[(m, n)]['n_full']} != {v} NG")
    for n in range(2, 9):
        if fact(3) * 24 ** (n - 1) * fact(n - 1) * 4 * n != 24 ** n * fact(n):
            ok7 = False
    log(f"  arithmetic m,n ≤ 8: {ok7}")
    log("  K3279 (m=2) n=2..6 センサス回帰・K3283 (m=4) anchors 144/6912: 含む")
    check("arithmetic", ok7, {
        "n_full_table": arith,
        "regressions": ["K3279 m=2: #full = 2^{n-1}(n-1)! = |Aut|/(2n)",
                        "K3283 m=4: (4,2)=144, (4,3)=6912, n=2..8 #full*4n = 24^n n!"],
    })

    # ---------------- check 8: conj constructor（COR-G-WREATH 構成方向の直接検証）
    log("")
    log("## check 8: conj_constructor（明示共役子構成の直接検証）")

    def explicit_conjugator(pi, pip, m, n, gamma0):
        """pi = (sigs, tau)・pip = (sigsp, taup) が full で
        P' = gamma0 P gamma0^{-1} を満たすときの明示共役子
        h = (gammas, rho) を構成（COR-G-WREATH 構成方向）:
        rho(tau^j(0)) = taup^j(0)・gamma_{k_0} = gamma0・
        gamma_{k_{j+1}} = sigma'_{m_j} gamma_{k_j} sigma_{k_j}^{-1}
        （共役公式 sigma'_{rho(k)} = gamma_{tau(k)} sigma_k gamma_k^{-1}
        の輪岳・輪周条件は P' = gamma_{k_0} P gamma_{k_0}^{-1}）。"""
        sigs, tau = pi
        sigsp, taup = pip
        ks = []
        k = 0
        for _ in range(n):
            ks.append(k)
            k = tau[k]
        ms = []
        m0 = 0
        for _ in range(n):
            ms.append(m0)
            m0 = taup[m0]
        rho = [0] * n
        for j in range(n):
            rho[ks[j]] = ms[j]
        gamma = {ks[0]: gamma0}
        for j in range(n):
            # gamma_{k_{j+1}} = sigma'_{m_j} gamma_{k_j} sigma_{k_j}^{-1}
            nxt = ks[(j + 1) % n]
            gamma[nxt] = compose(sigsp[ms[j]], compose(gamma[ks[j]], perm_inv(sigs[ks[j]])))
        gammas = tuple(gamma[i] for i in range(n))
        return wreath_action(gammas, tuple(rho), m, n)

    def run_constructor(Gset, ggens, m, n, label):
        """c0 = 最初の full。P' = gamma P gamma^{-1} (gamma ∈ G) が
        見つかる全 full に対して h c0 h^{-1} = pi' を検証。
        戻り値: (検証本数, 類数整合, 逆方向の non-conjugate が
        実在することのカウント)。"""
        r = census(m, n, Gset=Gset, ggens=ggens)
        assert r["n_full"] > 0
        # fulls を (sigs, tau) で再列挙（census は action のみ返すので再構成）
        taus = list(itertools.permutations(range(n)))
        tflag = {t: ncycle_flag(t) for t in taus}
        fulls_st = []
        for sigs in itertools.product(Gset, repeat=n):
            for tau in taus:
                if tflag[tau] and is_mcycle(cycle_product(sigs, tau, m, n)):
                    fulls_st.append((sigs, tau))
        assert len(fulls_st) == r["n_full"]
        c0 = fulls_st[0]
        P0 = cycle_product(c0[0], c0[1], m, n)
        verified = 0
        same_class = 0
        for pip in fulls_st:
            Pp = cycle_product(pip[0], pip[1], m, n)
            found = None
            for g in Gset:
                if compose(g, compose(P0, perm_inv(g))) == Pp:
                    found = g
                    break
            if found is None:
                continue
            same_class += 1
            h = explicit_conjugator(c0, pip, m, n, found)
            hi = perm_inv(h)
            c0act = wreath_action(c0[0], c0[1], m, n)
            pipact = wreath_action(pip[0], pip[1], m, n)
            if compose(h, compose(c0act, hi)) != pipact:
                return (verified, same_class, r["classes"], False)
            verified += 1
        return (verified, same_class, r["classes"], True)

    ok8 = True
    cons = {}
    for (label, m, Gset, gg, n) in [
        ("A_5", 5, A[5], [(1, 2, 0, 3, 4), (1, 2, 3, 4, 0)], 2),
        ("C_4", 4, C4, [(1, 2, 3, 0)], 3),
    ]:
        verified, same_class, classes, good = run_constructor(Gset, gg, m, n, label)
        ok8 = ok8 and good and (verified == same_class)
        cons[label] = {"verified": verified, "same_class": same_class, "classes": classes, "ok": good}
        log(f"  {label} wr S_{n}: P の G-類が一致する full {same_class} 本すべてで"
            f"明示共役子が構成・検証成功（census 類数 {classes}）: {'ok' if good else 'NG'}")
    check("conj_constructor", ok8, {
        "results": cons,
        "note": "COR-G-WREATH の構成方向（明示共役子）の完全検証: 同一 G-類の full 全本で h c0 h^{-1} = pi' が成立",
    })

    # ---------------- summary
    log("")
    log("=" * 64)
    status = "ALL PASS" if ALL_PASS else "FAIL"
    log(f"RESULT: {status}  ({len(JSON['checks'])} checks)")
    log("=" * 64)

    JSON["meta"]["elapsed_sec"] = round(time.time() - T0, 3)
    JSON["meta"]["all_pass"] = ALL_PASS
    with open(os.path.join(outdir, "verify_wreath.json"), "w", encoding="utf-8") as f:
        json.dump(JSON, f, indent=1, sort_keys=True, ensure_ascii=False)
        f.write("\n")
    with open(os.path.join(outdir, "verify_wreath.log"), "w", encoding="utf-8") as f:
        f.write("\n".join(LOG_LINES) + "\n")

    sys.exit(0 if ALL_PASS else 1)


if __name__ == "__main__":
    main()
