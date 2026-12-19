#!/usr/bin/env python3
"""k6collapse.py — k=6 モデルの衝突格子における点多重度構造の厳密列挙と
t = sqrt(3) での W = D = 0 崩壊の直接厳密検証（0511z 追補・COLLAPSE）。

すべて整数演算（ℤ と ℚ(sqrt3) の対表現）。float は参照値の t_cot のみ。

主張:
  (C1) 実 t > 1（phi = arctan(1/t) in (0, pi/4)）について、26 エントリ
       モデルリストのある 1 点の多重度が 5 以上 ⟺ phi = pi/6（t = sqrt3）。
       そこでは多重度はちょうど 5（点 (0, +-R)・rung {0,3,6}）で
       W = D = 0（gap = 0・failure）。
  (C2) 格子上の他の 19 phi 値では最大多重度 <= 3（W > 0）。
       境界 t = 1（phi = pi/4・領域外）では多重度 7（rung {0,2,4,6}）。
       注意: k6ang.json の collision_cot_lattice_k6 は 25 エントリだが
       distinct な phi 値は 20 個（phi が異なる s で重複するため）。
       proof.md §3 の「25 個の phi 値」は 20 個の訂正（本追補で確定）。
  (C3) t = sqrt3 における全 C(26,5) = 65,780 部分集合の W・D を
       ℚ(sqrt3) の厳密演算で直接計算すると W = D = 0。

方法:
  - 多重度 >= 2 ⟺ rung 衝突 ⟺ phi が格子（proof.md §3・手証明）。
    格子は 25 phi 値（k6ang.json と一致検証）なので、格子上の構造は
    完全列挙で決定される。格子外は多重度 1（W > 0）。
  - 格子上の構造: phi = pi*m/n のとき rung r の方向角 theta_r = 2rm*pi/n。
    (|sin|,|cos|) 類（= 4 符号集合）は c_r = min((2rm) mod n, n - (2rm) mod n)
    で決まる。類 c = 0 は x_r = 0（点 (0,+-R)）: rung 0 は 1 エントリ/点、
    rung r >= 1 は 2 エントリ/点。類 c > 0 は s 個の rung が各 1 エントリ/点。
  - (C3) は独立経路: t = sqrt3 で z_j = (t-i)^{12-j}(t+i)^j を
    ℤ[i][sqrt3] で厳密計算し、26 エントリの重複度と全部分集合 W/D を直接評価。

決定性: 乱数なし。出力は outputs/k6collapse.json（fresh 2 回で byte 一致）。
"""

import json
import sys
import time
from fractions import Fraction
from math import gcd
from pathlib import Path

K = 6
OUT = Path(__file__).resolve().parent.parent / "outputs"


# ---------------------------------------------------------------- lattice

def lattice_phis():
    """衝突しうるすべての phi/pi = m/n（既約・(0,1/4)）を列挙。"""
    vals = set()
    for a in range(0, K + 1):
        for b in range(a + 1, K + 1):
            for s in (a + b, b - a):
                if s == 0:
                    continue
                # 2*s*phi = k*pi  ->  phi/pi = k/(2s)
                for k in range(1, 2 * s):
                    f = Fraction(k, 2 * s)
                    if Fraction(0, 1) < f < Fraction(1, 4):
                        vals.add(f)
    return sorted(vals)


def rung_class(r, m, n):
    c = (2 * r * m) % n
    return min(c, n - c)


def lattice_structure(f):
    """phi/pi = f における類分解・多重度・W=D=0 判定（完全整数演算）。"""
    m, n = f.numerator, f.denominator
    classes = {}
    for r in range(0, K + 1):
        classes.setdefault(rung_class(r, m, n), []).append(r)
    groups, maxmult, distinct, entries = [], 0, 0, 0
    collapse = False
    for c in sorted(classes):
        rungs = sorted(classes[c])
        if c == 0:
            # 点 (0,+-R): rung 0 は 1 エントリ/点、r>=1 は 2 エントリ/点
            k1 = len([r for r in rungs if r >= 1])
            mult = 1 + 2 * k1
            ent = 2 + 4 * k1
            dis = 2
        else:
            s = len(rungs)
            mult = s
            ent = 4 * s
            dis = 4
        maxmult = max(maxmult, mult)
        distinct += dis
        entries += ent
        if len(rungs) >= 2:
            groups.append({"class": c, "rungs": rungs, "mult_per_point": mult})
        if mult >= 5:
            collapse = True
    assert entries == 26, ("entry count", f, entries)
    return {
        "phi_over_pi": str(f),
        "m": m, "n": n,
        "t_cot_ref": float(cot_ref(f)),
        "colliding_groups": groups,
        "max_point_multiplicity": maxmult,
        "distinct_points": distinct,
        "wd0_collapse": collapse,
    }


def cot_ref(f):
    """参照値: t = cot(pi*f)（float・主張には使わない）。"""
    import math
    return Fraction(0) if False else 1.0 / math.tan(math.pi * float(f))


# ------------------------------------------- Q(sqrt3) pair arithmetic
# p = (a, b) は a + b*sqrt(3)（a,b は int / Fraction）。すべて厳密。

def q3add(p, q):
    return (p[0] + q[0], p[1] + q[1])


def q3sub(p, q):
    return (p[0] - q[0], p[1] - q[1])


def q3neg(p):
    return (-p[0], -p[1])


def q3mul(p, q):
    # (a + b r)(c + d r) = (ac + 3bd) + (ad + bc) r,  r = sqrt(3)
    a, b = p
    c, d = q
    return (a * c + 3 * b * d, a * d + b * c)


def q3sign(p):
    """a + b*sqrt3 の符号（-1/0/1・厳密）。"""
    a, b = p
    if a == 0 and b == 0:
        return 0
    if b == 0:
        return 1 if a > 0 else -1
    if a == 0:
        return 1 if b > 0 else -1
    if a > 0 and b > 0:
        return 1
    if a < 0 and b < 0:
        return -1
    aa, bb = a * a, 3 * b * b
    if a > 0:  # b < 0: 正 ⟺ a^2 > 3b^2
        return 1 if aa > bb else -1
    # a < 0, b > 0: 正 ⟺ 3b^2 > a^2
    return 1 if bb > aa else -1


def q3cmp(p, q):
    return q3sign(q3sub(p, q))


# ------------------------- complex over Q(sqrt3): (re, im) 各 q3 ペア

def cmul(z, w):
    ar, ai = z
    br, bi = w
    return (q3sub(q3mul(ar, br), q3mul(ai, bi)),
            q3add(q3mul(ar, bi), q3mul(ai, br)))


def model_entries_sqrt3():
    """t = sqrt3 での 26 エントリ（(x, H)・各座標 q3 ペア・厳密）。"""
    tsqrt = (0, 1)          # t = 0 + 1*sqrt3
    one = (1, 0)
    zminus = (tsqrt, q3neg(one))   # t - i
    zplus = (tsqrt, one)           # t + i
    entries = []
    for j in range(0, K + 1):
        z = ((1, 0), (0, 0))
        for _ in range(K + 1 - j):
            z = cmul(z, zminus)
        for _ in range(j):
            z = cmul(z, zplus)
        H, x = z[0], z[1]   # H_r = Re z_j, x_r = Im z_j, rung r = K - j
        r = K - j
        if r == 0:
            entries.append((x, H))
            entries.append((x, q3neg(H)))
        else:
            for sx in (1, -1):
                for sh in (1, -1):
                    entries.append((x if sx > 0 else q3neg(x),
                                   H if sh > 0 else q3neg(H)))
    assert len(entries) == 26
    return entries


def brute_wd_sqrt3(entries):
    """全 C(26,5) = 65,780 部分集合の W・D を ℚ(sqrt3) で厳密計算。"""
    from itertools import combinations
    best_w = None
    best_d = None
    n = len(entries)
    for idx in combinations(range(n), 5):
        xs = [entries[i][0] for i in idx]
        hs = [entries[i][1] for i in idx]
        # W = max(xspan, hspan)
        xmin = xmax = xs[0]
        hmin = hmax = hs[0]
        for v in xs[1:]:
            if q3cmp(v, xmin) < 0:
                xmin = v
            if q3cmp(v, xmax) > 0:
                xmax = v
        for v in hs[1:]:
            if q3cmp(v, hmin) < 0:
                hmin = v
            if q3cmp(v, hmax) > 0:
                hmax = v
        w = max(q3sub(xmax, xmin), q3sub(hmax, hmin),
                key=lambda p: (q3sign(p), p[0], p[1]))
        # D: (u, v) = (x - h, x + h)
        us = [q3sub(x, h) for x, h in zip(xs, hs)]
        vs = [q3add(x, h) for x, h in zip(xs, hs)]
        umin = umax = us[0]
        vmin = vmax = vs[0]
        for v in us[1:]:
            if q3cmp(v, umin) < 0:
                umin = v
            if q3cmp(v, umax) > 0:
                umax = v
        for v in vs[1:]:
            if q3cmp(v, vmin) < 0:
                vmin = v
            if q3cmp(v, vmax) > 0:
                vmax = v
        d = max(q3sub(umax, umin), q3sub(vmax, vmin),
                key=lambda p: (q3sign(p), p[0], p[1]))
        if best_w is None or q3cmp(w, best_w) < 0:
            best_w = w
        if best_d is None or q3cmp(d, best_d) < 0:
            best_d = d
    return best_w, best_d


def q3str(p):
    a, b = p
    if isinstance(a, Fraction):
        a = str(a)
    if isinstance(b, Fraction):
        b = str(b)
    if b == 0:
        return str(a)
    return "(%s)+(%s)*sqrt3" % (a, b)


def main():
    t0 = time.time()
    report = {"mode": "k6collapse", "K": K}

    # --- 格子列挙 ---
    phis = lattice_phis()
    lat = [lattice_structure(f) for f in phis]
    collapses = [e for e in lat if e["wd0_collapse"]]
    maxmults = sorted(set(e["max_point_multiplicity"] for e in lat))

    # k6ang.json の格子と一致検証（distinct phi 集合 + 各 pair の類一致）
    ang_path = OUT / "k6ang.json"
    ang = json.loads(ang_path.read_text(encoding="utf-8"))
    ang_entries = ang["collision_cot_lattice_k6"]
    ang_phis = sorted(set(e["phi_over_pi"] for e in ang_entries))
    my_phis = sorted(e["phi_over_pi"] for e in lat)
    lattice_match = ang_phis == my_phis
    pair_class_ok = True
    for e in ang_entries:
        f = Fraction(e["phi_over_pi"])
        m, n = f.numerator, f.denominator
        for a, b in e["pairs"]:
            if rung_class(a, m, n) != rung_class(b, m, n):
                pair_class_ok = False

    # 境界 t=1（phi = pi/4・開区間外）の構造（参考・同じ類計算）
    t1 = lattice_structure(Fraction(1, 4))

    # --- t = sqrt3 直接厳密検証 ---
    entries = model_entries_sqrt3()
    # 多重度: 同一エントリの個数
    buckets = {}
    for e in entries:
        key = (q3str(e[0]), q3str(e[1]))
        buckets.setdefault(key, 0)
        buckets[key] += 1
    mults = sorted(buckets.values(), reverse=True)
    distinct_direct = len(buckets)

    # W/D 全列挙（厳密）
    best_w, best_d = brute_wd_sqrt3(entries)

    # --- 検証 ---
    c1_ok = (len(collapses) == 1
             and collapses[0]["phi_over_pi"] == "1/6"
             and collapses[0]["max_point_multiplicity"] == 5
             and q3sign(best_w) == 0 and q3sign(best_d) == 0)
    c2_ok = all(e["max_point_multiplicity"] <= 3
                for e in lat if e["phi_over_pi"] != "1/6")
    # t=sqrt3: クラス {0,3,6}（点 (0,+-R)・多重度 5）と
    # クラス {1,2,4,5}（4 点・多重度 4）→ distinct 6・spectrum [5,5,4,4,4,4]
    c3_ok = (distinct_direct == 6
             and mults == [5, 5, 4, 4, 4, 4])

    report.update({
        "lattice_count": len(lat),
        "lattice_matches_k6ang": lattice_match,
        "k6ang_entry_count": len(ang_entries),
        "k6ang_distinct_phi_count": len(ang_phis),
        "k6ang_pair_class_check": pair_class_ok,
        "lattice": lat,
        "boundary_t1_reference": {
            "phi_over_pi": "1/4",
            "note": "t=1 は開区間 (1,infty) の境界（phi=pi/4）。類計算は同じ式。",
            "colliding_groups": t1["colliding_groups"],
            "max_point_multiplicity": t1["max_point_multiplicity"],
            "distinct_points": t1["distinct_points"],
            "wd0_collapse": t1["wd0_collapse"],
        },
        "sqrt3_direct": {
            "entries": 26,
            "distinct_entries": distinct_direct,
            "multiplicity_spectrum": mults,
            "max_multiplicity": mults[0],
            "W_exact": q3str(best_w),
            "D_exact": q3str(best_d),
            "gap_exact": q3str(q3sub(best_d, best_w)),
            "subsets_enumerated": 65780,
        },
        "C1_ok": c1_ok,
        "C2_ok": c2_ok,
        "C3_ok": c3_ok,
        "maxmult_spectrum_on_lattice": maxmults,
        "all_ok": bool(c1_ok and c2_ok and c3_ok and lattice_match
                       and pair_class_ok),
    })

    out = OUT / "k6collapse.json"
    out.write_text(json.dumps(report, indent=1, sort_keys=True) + "\n",
                   encoding="utf-8")
    print("elapsed_sec:", round(time.time() - t0, 3))
    print("all_ok:", report["all_ok"], "| lattice:", len(lat),
          "| collapses:", [e["phi_over_pi"] for e in collapses],
          "| sqrt3 distinct:", distinct_direct, "mult spectrum:", mults,
          "| W:", report["sqrt3_direct"]["W_exact"],
          "D:", report["sqrt3_direct"]["D_exact"])
    print("wrote", out)


if __name__ == "__main__":
    main()
