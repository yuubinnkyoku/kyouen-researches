#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
holc_pk_orbits_verify.py — K3262 HOLC-PK-ORBITS 検証器 (stdlibのみ・決定的)

検証対象 (K3262-holc-pk-orbits):
  COR-PK (全称・p 奇素数・k≥1):
    Hol(C_{p^k}) = {x↦ax+b} の正則巡回部分群集合 R 上の軌道構造:
    (1) #full(Hol(C_{p^k})) = (p−1)·p^{2k−2}・|R| = p^{k−1}・ratio = p^{k−1}
    (2) 軌道はちょうど k 個 (タイプ j = 0..k−1・ord_U(a) = p^j で分類)
        軌道 j のサイズ = (p−1)·p^{j−1} (j≥1)・軌道 0 = {⟨t⟩}
    (3) im μ_j = 1 + p^j·Z/p^k (位数 p^{k−j})・im μ_0 = U(p^k)
    (4) 類数 = ratio = p^{k−1} = Σ_j (p−1)p^{j−1}
    (5) タイプ j 部分群の分類: ⟨m_{a,c}⟩ = ⟨m_{a,c'}⟩ ⟺ c'c⁻¹ ≡ 1 (mod p^j)
  COR-PK2 (全称・p=2・k≥2):
    #full = 2^{2k−3}・軌道数 = k−1・ratio = 2^{k−2}
    タイプ j (2≤j≤k−2) のサイズ = 2^{j−1}・im μ_j = 1+2^j Z/2^k
    タイプ 1 (a = 1+2^{k−1}) はサイズ 1・im μ_1 = U(2^k)
  COR-CRT (全称): N = 2^{k_0}·∏ p_i^{k_i} に対し
    Hol(C_N) ≅ ∏ Hol(C_{q^{k}}) (CRT・成分別作用) なので
    #full・|R|・軌道数・軌道サイズ・im μ・ratio は全て素冪成分の積
    (2^1 および奇素因数 1 個の成分は自明因子)
  ORBIT-CENSUS (computed・N ≤ 60 ∪ {63,64,72,81} 完全):
    Hol(C_N) の #full・|R|・軌道数・軌道サイズ・im μ・ratio の完全センサス
    (#orbits ≥ 3 の初例: Hol(C_27) 3軌道・Hol(C_81) 4軌道 = K3260 open #3 の解決)

checks:
  1 census        Hol(C_N) センサス (N=2..60, 63, 64, 72, 81)・THM-COUNT 整合
  2 cor_pk        COR-PK (p^k ∈ {9,25,27,49,81}) + COR-PK2 (2^k ∈ {4,8,16,32,64})
  3 cor_crt       COR-CRT 積構造の全センサス照合 (軌道数・#full・ratio の積予言)
  4 orbit3        #orbits ≥ 3 の例の詳細 (N=27, 81) + センサス内の全該当 N
  5 k3260_regression  Hol(C_5)/Hol(C_7)/Hol(C_8)/Hol(C_9) の K3260 出版値回帰
"""

import json
import sys
import time
from math import gcd, isqrt

LOG_LINES = []


def log(s=""):
    LOG_LINES.append(s)
    print(s)


def factorize(n):
    fs = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            e = 0
            while n % d == 0:
                n //= d
                e += 1
            fs.append((d, e))
        d += 1
    if n > 1:
        fs.append((n, 1))
    return fs


def phi(n):
    r = n
    for p, _ in factorize(n):
        r = r // p * (p - 1)
    return r


def units(n):
    return [a for a in range(1, n) if gcd(a, n) == 1]


def mult_order(a, m):
    t, x = 1, a % m
    while x != 1:
        x = x * a % m
        t += 1
    return t


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def inverse(p):
    inv = [0] * len(p)
    for i, v in enumerate(p):
        inv[v] = i
    return tuple(inv)


def affine(a, b, n):
    return tuple((a * x + b) % n for x in range(n))


def is_full(p):
    n = len(p)
    seen = [False] * n
    j = 0
    cnt = 0
    while not seen[j]:
        seen[j] = True
        j = p[j]
        cnt += 1
    return cnt == n


def subgroup_key(h):
    n = len(h)
    els = []
    p = tuple(range(n))
    for _ in range(n):
        els.append(p)
        p = compose(h, p)
    return frozenset(els)


def full_gen(sub):
    for cand in sub:
        if is_full(cand):
            return cand
    raise ValueError("no full generator in subgroup")


def hol_analysis(n):
    """Hol(C_n) の完全解析: #full, R, 軌道, im μ, THM-COUNT 整合."""
    els = [affine(a, b, n) for a in units(n) for b in range(n)]
    hol_order = len(els)
    fulls = [p for p in els if is_full(p)]
    n_full = len(fulls)
    # R: 正則巡回部分群 (full cycle の生成する部分群)
    rset = {}
    for h in fulls:
        key = subgroup_key(h)
        rset.setdefault(key, h)
    rkeys = sorted(rset.keys())  # frozenset 同士の sorted は不可能
    # -> 代わりに順序固定のため正準化: ソート済み要素列のタプルで順序づけ
    canon = {}
    for key in rset:
        canon[key] = tuple(sorted(key))
    rlist = sorted(canon.items(), key=lambda kv: kv[1])
    rlist = [k for k, _ in rlist]
    # 生成系: t_1 と m_{u,0} (u ∈ U(n))
    gens = [affine(1, 1, n)] + [affine(u, 0, n) for u in units(n)]
    ginvs = [inverse(g) for g in gens]
    # 軌道計算 (BFS)
    visited = set()
    orbits = []
    for key in rlist:
        if key in visited:
            continue
        orb = {key}
        frontier = [key]
        while frontier:
            nxt = []
            for sub in frontier:
                h = full_gen(sub)
                for g, gi in zip(gens, ginvs):
                    img = compose(compose(g, h), gi)
                    k2 = subgroup_key(img)
                    if k2 not in orb:
                        orb.add(k2)
                        nxt.append(k2)
            frontier = nxt
        visited |= orb
        orbits.append(orb)
    # 軌道ごとの im μ
    orbit_info = []
    for orb in orbits:
        rep = sorted(orb, key=lambda s: tuple(sorted(s)))[0]
        h = full_gen(rep)
        index_map = {}
        p = tuple(range(n))
        for k in range(n):
            index_map[p] = k
            p = compose(h, p)
        imu = set()
        for g in els:
            gi = inverse(g)
            img = compose(compose(g, h), gi)
            if img in rep:
                imu.add(index_map[img])
        # 乗数 a の位数 (タイプ判定用)
        a_mult = (h[1] - h[0]) % n
        orbit_info.append({
            "size": len(orb),
            "imu": sorted(imu),
            "imu_order": len(imu),
            "mult_order": mult_order(a_mult, n) if gcd(a_mult, n) == 1 else 0,
            "contribution": phi(n) // len(imu),
        })
    # THM-COUNT 整合
    classes = sum(oi["contribution"] for oi in orbit_info)
    ratio_ok = (n_full * n % hol_order == 0)
    ratio = n_full * n // hol_order if ratio_ok else None
    tccount_ok = (classes * hol_order == n_full * n)
    # 軌道サイズの軌道・安定化群恒等式: |O| = |Hol| / (N·|im μ|)
    stab_ok = all(oi["size"] * n * oi["imu_order"] == hol_order
                  for oi in orbit_info)
    return {
        "n": n, "hol_order": hol_order, "n_full": n_full,
        "n_R": len(rlist), "n_orbits": len(orbits),
        "orbits": orbit_info, "classes": classes,
        "ratio": ratio, "thm_count_ok": bool(tccount_ok and stab_ok),
    }


def check_census():
    ns = list(range(2, 61)) + [63, 64, 72, 81]
    census = {}
    bad = 0
    for n in ns:
        r = hol_analysis(n)
        census[n] = r
        if not r["thm_count_ok"]:
            bad += 1
        if r["n_full"] != r["n_R"] * phi(n):
            bad += 1
        log(f"  N={n}: |Hol|={r['hol_order']} #full={r['n_full']} "
            f"|R|={r['n_R']} orbits={r['n_orbits']} "
            f"sizes={[o['size'] for o in r['orbits']]} "
            f"imu_orders={[o['imu_order'] for o in r['orbits']]} "
            f"classes={r['classes']} ratio={r['ratio']} "
            f"ok={r['thm_count_ok']}")
    multi = {n: c["n_orbits"] for n, c in census.items()
             if c["n_orbits"] >= 3}
    log(f"  census: N={len(ns)} bad={bad} orbits_ge3={dict(sorted(multi.items()))}")
    return bad == 0, {"census": {str(n): {
        "hol_order": c["hol_order"], "n_full": c["n_full"],
        "n_R": c["n_R"], "n_orbits": c["n_orbits"],
        "sizes": [o["size"] for o in c["orbits"]],
        "imu_orders": [o["imu_order"] for o in c["orbits"]],
        "classes": c["classes"], "ratio": c["ratio"],
    } for n, c in census.items()}, "orbits_ge3": {str(k): v for k, v in multi.items()}}


def check_cor_pk():
    bad = 0
    for p, k in [(3, 2), (5, 2), (7, 2), (3, 3), (3, 4)]:
        n = p ** k
        r = hol_analysis(n)
        exp_full = (p - 1) * p ** (2 * k - 2)
        exp_r = p ** (k - 1)
        exp_orbits = k
        exp_sizes = [1] + [(p - 1) * p ** (j - 1) for j in range(1, k)]
        # im μ 位数: 軌道 0 は φ(p^k)・タイプ j は p^{k-j}
        exp_imu = [phi(n)] + [p ** (k - j) for j in range(1, k)]
        ok = (r["n_full"] == exp_full)
        ok &= (r["n_R"] == exp_r)
        ok &= (r["n_orbits"] == exp_orbits)
        ok &= (sorted(o["size"] for o in r["orbits"]) == sorted(exp_sizes))
        ok &= (sorted(o["imu_order"] for o in r["orbits"]) == sorted(exp_imu))
        ok &= (r["classes"] == exp_r)
        ok &= (r["ratio"] == exp_r)
        # タイプ判定: im μ 位数 p^{k-j} の軌道の代表の乗数位数 = p^j
        for o in r["orbits"]:
            io = o["imu_order"]
            if io == phi(n):
                ok &= (o["mult_order"] == 1)
            else:
                j = k - log_int(io, p)
                ok &= (o["mult_order"] == p ** j)
                # im μ 集合 == 1 + p^j Z/p^k
                expect = set(x for x in units(n) if x % (p ** j) == 1)
                ok &= (set(o["imu"]) == expect)
        if not ok:
            bad += 1
        log(f"  p={p} k={k} N={n}: #full={r['n_full']}/{exp_full} "
            f"|R|={r['n_R']}/{exp_r} orbits={r['n_orbits']}/{exp_orbits} "
            f"sizes={sorted(o['size'] for o in r['orbits'])} "
            f"ratio={r['ratio']}/{exp_r} ok={ok}")
    # COR-PK2 (p=2, k>=2)
    for k in range(2, 7):
        n = 2 ** k
        r = hol_analysis(n)
        exp_full = 2 ** (2 * k - 3)
        exp_orbits = k - 1
        exp_ratio = 2 ** (k - 2)
        if k == 2:
            # N=4: a≡1 mod 4 は a=1 のみ (1+2^{k−1}=3 は 3 mod 4 で非正則)
            exp_sizes = [1]
            exp_imu = [phi(n)]
        else:
            exp_sizes = [1, 1] + [2 ** (j - 1) for j in range(2, k - 1)]
            exp_imu = [phi(n), phi(n)] + [2 ** (k - j) for j in range(2, k - 1)]
        ok = (r["n_full"] == exp_full)
        ok &= (r["n_orbits"] == exp_orbits)
        ok &= (r["ratio"] == exp_ratio)
        ok &= (r["classes"] == exp_ratio)
        ok &= (sorted(o["size"] for o in r["orbits"]) == sorted(exp_sizes))
        ok &= (sorted(o["imu_order"] for o in r["orbits"]) == sorted(exp_imu))
        # タイプ判定: 乗数位数 2^j (j=0,1) は im μ = U・j>=2 は 1+2^j Z
        for o in r["orbits"]:
            mo = o["mult_order"]
            if mo <= 2:
                ok &= (o["imu_order"] == phi(n))
                ok &= (set(o["imu"]) == set(units(n)))
            else:
                j = log_int(mo, 2)
                ok &= (o["imu_order"] == 2 ** (k - j))
                expect = set(x for x in units(n) if x % (2 ** j) == 1)
                ok &= (set(o["imu"]) == expect)
        if not ok:
            bad += 1
        log(f"  p=2 k={k} N={n}: #full={r['n_full']}/{exp_full} "
            f"orbits={r['n_orbits']}/{exp_orbits} "
            f"sizes={sorted(o['size'] for o in r['orbits'])} "
            f"ratio={r['ratio']}/{exp_ratio} ok={ok}")
    return bad == 0, {"bad": bad}


def predict_component(q, k):
    """素冪成分 q^k の予言値 (COR-PK / COR-PK2)."""
    if q == 1:
        return {"full": 1, "orbits": 1, "ratio": 1}
    if q == 2:
        if k <= 1:
            return {"full": 1, "orbits": 1, "ratio": 1}
        return {"full": 2 ** (2 * k - 3), "orbits": k - 1,
                "ratio": 2 ** (k - 2)}
    return {"full": (q - 1) * q ** (2 * k - 2), "orbits": k,
            "ratio": q ** (k - 1)}


def check_cor_crt():
    bad = 0
    cases = 0
    for n in list(range(2, 61)) + [63, 64, 72, 81]:
        cases += 1
        r = hol_analysis(n)
        pf = 1
        po = 1
        pr = 1
        for q, k in factorize(n):
            c = predict_component(q, k)
            pf *= c["full"]
            po *= c["orbits"]
            pr *= c["ratio"]
        ok = (r["n_full"] == pf and r["n_orbits"] == po
              and r["ratio"] == pr)
        if not ok:
            bad += 1
            log(f"  CRT MISMATCH N={n}: full={r['n_full']}/{pf} "
                f"orbits={r['n_orbits']}/{po} ratio={r['ratio']}/{pr}")
    log(f"  cor_crt: cases={cases} bad={bad}")
    return bad == 0, {"cases": cases, "bad": bad}


def log_int(x, b):
    e = 0
    while x > 1:
        assert x % b == 0
        x //= b
        e += 1
    return e


def check_orbit3():
    bad = 0
    for n, exp in [(27, {"sizes": [1, 2, 6], "imu_orders": [18, 9, 3],
                         "ratio": 9}),
                   (81, {"sizes": [1, 2, 6, 18], "imu_orders": [54, 27, 9, 3],
                         "ratio": 27})]:
        r = hol_analysis(n)
        ok = (r["n_orbits"] == len(exp["sizes"]))
        ok &= (sorted(o["size"] for o in r["orbits"]) == sorted(exp["sizes"]))
        ok &= (sorted(o["imu_order"] for o in r["orbits"])
               == sorted(exp["imu_orders"]))
        ok &= (r["ratio"] == exp["ratio"])
        ok &= (r["classes"] == exp["ratio"])
        if not ok:
            bad += 1
        log(f"  N={n}: orbits={r['n_orbits']} "
            f"sizes={sorted(o['size'] for o in r['orbits'])} "
            f"imu_orders={sorted(o['imu_order'] for o in r['orbits'])} "
            f"ratio={r['ratio']} ok={ok}")
    return bad == 0, {"bad": bad}


def check_k3260_regression():
    bad = 0
    # K3260 出版値: Hol(C_5) 4/1/1・Hol(C_7) 6/1/1・
    # Hol(C_8) 8 full/2 classes/2 orbits/ratio 2・
    # Hol(C_9) 18 full/3 classes/2 orbits/ratio 3 (im μ 第2軌道 {1,4,7})
    for n, exp_full, exp_classes, exp_orbits, exp_ratio in [
        (5, 4, 1, 1, 1), (7, 6, 1, 1, 1),
        (8, 8, 2, 2, 2), (9, 18, 3, 2, 3),
    ]:
        r = hol_analysis(n)
        ok = (r["n_full"] == exp_full and r["classes"] == exp_classes
              and r["n_orbits"] == exp_orbits and r["ratio"] == exp_ratio)
        if not ok:
            bad += 1
        log(f"  N={n}: #full={r['n_full']}/{exp_full} "
            f"classes={r['classes']}/{exp_classes} "
            f"orbits={r['n_orbits']}/{exp_orbits} "
            f"ratio={r['ratio']}/{exp_ratio} ok={ok}")
    # Hol(C_9) 第2軌道の im μ = {1,4,7}
    r9 = hol_analysis(9)
    imu_sets = [set(o["imu"]) for o in r9["orbits"]]
    ok = ({1, 4, 7} in imu_sets) and (set(units(9)) in imu_sets)
    if not ok:
        bad += 1
    log(f"  N=9 imu sets: {sorted(sorted(s) for s in imu_sets)} ok={ok}")
    # Hol(C_8) 軌道サイズ・im μ
    r8 = hol_analysis(8)
    log(f"  N=8 detail: sizes={[o['size'] for o in r8['orbits']]} "
        f"imu={[o['imu'] for o in r8['orbits']]}")
    return bad == 0, {"bad": bad}


def main():
    t0 = time.time()
    log("holc_pk_orbits_verify.py — K3262 HOLC-PK-ORBITS")
    log(f"python={sys.version.split()[0]}")
    results = {}
    allpass = True
    for name, fn in [
        ("census", check_census),
        ("cor_pk", check_cor_pk),
        ("cor_crt", check_cor_crt),
        ("orbit3", check_orbit3),
        ("k3260_regression", check_k3260_regression),
    ]:
        ok, detail = fn()
        results[name] = {"pass": bool(ok), "detail": detail}
        allpass &= bool(ok)
        log(f"[{'PASS' if ok else 'FAIL'}] {name}")
    elapsed = time.time() - t0
    log(f"ALL {'PASS' if allpass else 'FAIL'}")
    print(f"elapsed={elapsed:.1f}s")
    out = {
        "kit": "holc-pk-orbits-1315z-20261225",
        "k_item": "K3262-holc-pk-orbits",
        "meta": {"checks": len(results), "all_pass": bool(allpass),
                 "elapsed_sec": round(elapsed, 3),
                 "deterministic": True,
                 "note_nondet": "meta.elapsed_sec is the only nondeterministic field"},
        "checks": results,
    }
    with open("holc_pk_orbits_verify.json", "w") as f:
        json.dump(out, f, sort_keys=True, indent=1)
    with open("holc_pk_orbits_verify.log", "w") as f:
        f.write("\n".join(LOG_LINES) + "\n")
    return 0 if allpass else 1


if __name__ == "__main__":
    sys.exit(main())
