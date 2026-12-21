#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""μ₅ 完全決定（機械確定）の検証器（第5push・K2259 候補）。

閉形式（μ₅ − μ₁・m = min(k, 2d−k)・鏡映対称・d≥2・0≤k≤2d）:
  k=0:        8d+4
  m=1:        14 (d=2) / 8d−4 (d≥3)
  m=2:        14 (d=3) / 20 (d=4) / 4d+8 (d≥5)
  m=3:        16 (d=4) / 4d+2 (d≥5)
  k=d:        20 (d=2) / 18 (d=3) / 4d+2 (d≥4)
  4≤m≤d−1:   min{ v ∈ {4m, 4d−2m, fam(m), [4d if m=d−1]} : v > μ₄ }
              fam(m) = 24 (m=4,5) / 30 (m=6) / 6m−12 (m≥7)
              μ₄ = 4m−4 (3m>2d+2) / 4d−2m (3m=2d+1) / 4m (else)

導出論（一般分支）: μ₄ が E1 系（4m−4）の領域では次値は A 系の 4m・
μ₄ が 4m の領域では b 系 4d−2m（2d>3m のとき >4m）と fam 系の最小。
fam 系の witness（明示構成・C3 で検証）:
  m≥7:  window [−d−1, d]（2d+2 連続）からホール {−d+2, m−d−3} を除去。
        増分 = 6m−12（要 m≥6: ホール順序 m−d−3 > −d+2 ⟺ m>5）。
  m=6:  window [−d−2, d] からホール {−d−1, −d+1, −d+3} を除去。増分 30。
  m=5:  window [−d−2, d] からホール {−d−1, −d+1, −d+2} を除去。増分 24。
  m=4:  window [−d−3, d] からホール {−d−2..−d+1}（4連続）を除去。増分 24。
  m=d−1 では右拡張系 window [−d, d+1]・ホール {d−m, d−1}（増分 4d）が
  加わり、d=5 でだけ最小になる（実測の唯一の例外ケース (d=5,m=4)→20）。

検証:
  C1: 閉形式 vs 層別 BFS（定理G により厳密）d=2..DMAX・全レジッド。
  C2: スペクトル窓全列挙（独立系統）d=2..6・全レジッド・margin 200。
  C3: fam 系の明示構成が正当な集合（2d 相異・和 = s₀）で増分が
      fam 値に一致（achievability）・m=d−1 右拡張系も同様。

使用法: python3 mu5_closed_check.py [dmin dmax]  （既定 2 50）
  d=2..50 の全体は約11分。分割実行（例: 2 20 / 21 40 / 41 50）も可。
"""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from s0_minnorm_theorem import candidate, norm_of, all_sets_norm_le
from mu4_hierarchy_check import layers, mus_from_layers, spectrum


def mu5_gap(d, k):
    """μ₅ − μ₁ の閉形式。"""
    if k == 0 or k == 2 * d:
        return 8 * d + 4
    if k == d:
        if d == 2: return 20
        if d == 3: return 18
        return 4 * d + 2
    m = min(k, 2 * d - k)
    if m == 1:
        return 14 if d == 2 else 8 * d - 4
    if m == 2:
        if d == 3: return 14
        if d == 4: return 20
        return 4 * d + 8
    if m == 3:
        if d == 4: return 16
        return 4 * d + 2
    fam = 24 if m in (4, 5) else (30 if m == 6 else 6 * m - 12)
    if 3 * m > 2 * d + 2:
        mu4 = 4 * m - 4
    elif 3 * m == 2 * d + 1:
        mu4 = 4 * d - 2 * m
    else:
        mu4 = 4 * m
    cands = [v for v in (4 * m, 4 * d - 2 * m, fam) if v > mu4]
    if m == d - 1:
        cands.append(4 * d)
    return min(cands)


def fam_witness(d, m):
    """fam 系の明示構成（4≤m≤d−1）。戻り値: (set, inc) or None。"""
    if m >= 7:
        win = list(range(-d - 1, d + 1))
        holes = {-d + 2, m - d - 3}
    elif m == 6:
        win = list(range(-d - 2, d + 1))
        holes = {-d - 1, -d + 1, -d + 3}
    elif m == 5:
        win = list(range(-d - 2, d + 1))
        holes = {-d - 1, -d + 1, -d + 2}
    elif m == 4:
        win = list(range(-d - 3, d + 1))
        holes = set(range(-d - 2, -d + 2))
    else:
        return None
    if not holes.issubset(set(win)) or len(holes) != len(win) - 2 * d:
        return None
    X = tuple(sorted(t for t in win if t not in holes))
    if len(set(X)) != 2 * d:
        return None
    return X


def right_ext_witness(d, m):
    """m=d−1 右拡張系: window [−d, d+1]・ホール {d−m, d−1}。"""
    if m != d - 1:
        return None
    win = list(range(-d, d + 2))
    holes = {d - m, d - 1}
    if not holes.issubset(set(win)):
        return None
    X = tuple(sorted(t for t in win if t not in holes))
    if len(set(X)) != 2 * d:
        return None
    return X


def check(dmin, dmax):
    results = []

    # C1: closed form vs layered BFS
    n = 0
    for d in range(dmin, dmax + 1):
        for k in range(0, 2 * d + 1):
            s0 = (d - k) % (2 * d)
            W, Ps = layers(d, s0, depth=4)
            mus = mus_from_layers(Ps, jmax=5)
            act = mus[3]
            pred = mu5_gap(d, k)
            n += 1
            if act != pred:
                results.append(("C1", f"d={d} k={k} actual={act} pred={pred}"))
    results.append(("C1", f"OK d={dmin}..{dmax} residues={n} closed-form match" if not
                   any(r[0] == "C1" and not r[1].startswith("OK") for r in results)
                   else "C1 FAIL"))

    # C2: spectrum cross-check (independent), d=2..6 only
    n = 0
    for d in range(max(dmin, 2), min(dmax, 6) + 1):
        for k in range(0, 2 * d + 1):
            s0 = (d - k) % (2 * d)
            mus_spec, mu1 = spectrum(d, s0, 200)
            act = (mus_spec[4] - mu1) if len(mus_spec) >= 5 else None
            pred = mu5_gap(d, k)
            n += 1
            if act != pred:
                results.append(("C2", f"d={d} k={k} spectrum={act} pred={pred}"))
    if dmin <= 6:
        ok = not any(r[0] == "C2" and "spectrum=" in r[1] for r in results)
        results.append(("C2", f"OK spectrum d={max(dmin,2)}..{min(dmax,6)} residues={n}" if ok else "C2 FAIL"))

    # C3: explicit family constructions
    n = 0
    for d in range(max(dmin, 2), dmax + 1):
        for m in range(4, d):
            k = m
            s0 = (d - k) % (2 * d)
            W = tuple(candidate(d, s0))
            mu1 = norm_of(W)
            fam = 24 if m in (4, 5) else (30 if m == 6 else 6 * m - 12)
            X = fam_witness(d, m)
            if X is None:
                results.append(("C3", f"d={d} m={m} construction invalid"))
                continue
            if sum(X) != s0:
                results.append(("C3", f"d={d} m={m} sum {sum(X)} != s0 {s0}"))
                continue
            inc = norm_of(X) - mu1
            n += 1
            if inc != fam:
                results.append(("C3", f"d={d} m={m} fam inc {inc} != {fam}"))
            Xr = right_ext_witness(d, m)
            if Xr is not None:
                if sum(Xr) != s0:
                    results.append(("C3", f"d={d} m={m} right-ext sum {sum(Xr)} != {s0}"))
                elif norm_of(Xr) - mu1 != 4 * d:
                    results.append(("C3", f"d={d} m={m} right-ext inc != 4d"))
                else:
                    n += 1
    ok = not any(r[0] == "C3" and "OK" not in r[1] and ("invalid" in r[1] or "!=" in r[1] or "sum" in r[1]) for r in results)
    results.append(("C3", f"OK explicit family constructions valid d={max(dmin,2)}..{dmax} checks={n}" if ok else "C3 FAIL"))
    return results


def main():
    dmin, dmax = 2, 50
    if len(sys.argv) >= 3:
        dmin, dmax = int(sys.argv[1]), int(sys.argv[2])
    print(f"mu5_closed_check: d={dmin}..{dmax}")
    results = check(dmin, dmax)
    fails = 0
    for tag, msg in results:
        flag = "PASS" if msg.startswith("OK") else "FAIL"
        if flag == "FAIL":
            fails += 1
        print(f"[{tag}] {msg}" if flag == "PASS" else f"[{tag}] {msg}")
    print(f"mu5_closed_check: {'ALL PASS' if fails == 0 else f'{fails} FAILURES'}")


if __name__ == "__main__":
    main()
