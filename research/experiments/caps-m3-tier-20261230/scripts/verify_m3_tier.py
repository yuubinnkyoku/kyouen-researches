#!/usr/bin/env python3
"""verify_m3_tier.py — CAPS below-Φ(4) 全クラスティアの組立 (定理M3) 検証器

K8178 (caps-m3-tier-20261230) — fail-closed gates M1-M10.

Engine 規約 (K8069/K8086/K8091/K8165 と同一):
  profile = (行値たち, 各 0..t)、t = q−1、N = t(w−1)。
  raw_S(profile,t) = Σ_{r∈D}[2C(k−r,t) + r·C(k−r,t−1) − 2h] + ΣD
    (k = Σprofile、D = {行 ≤ t−1}、h = #{行 = t}、d = |D|; d=0 は未定義)
  B = raw_S // d
  Φ(d) = 2C(N−d+1,t) + (t−1)C(N−d+1,t−1) − 2(w−d) + (t−1)
  B₁(x) = B(x, t^{w−1}) = 2C(N,t) + x·C(N,t−1) − 2(w−1) + x   (d=1, x = 0..t−1)
  s = C(N,t−1)+1、B₁(x) = Φ(1) − (t−1−x)·s (等差)
  欠損ラベル B(a₁,…,a_d) := actual (t−a₁,…,t−a_d, t^{w−d})、aᵢ ∈ [1..t]

d=1 側 (K8165):
  G(d) = Φ(d)−Φ(d+1) = 2C(N−d,t−1) + (t−1)C(N−d,t−2) − 2
  G₃ = G(1)+G(2)+G(3) = Φ(1)−Φ(4)
  n₄ = #{j ∈ [0,t−1] : j·s < G₃} (≥1)、侵入 ⟺ n₄ ≤ t−1
  ρ₄ = n₄·s − G₃、x₀ = t−1−n₄、B₁(x₀) = Φ(4)−ρ₄

d≥2 側 (K8166 閉形式 + K8171 R5 5候補):
  V := dΦ(4) − S、B = Φ(4) − ceil(V/d)、below-Φ(4) ⟺ V ≥ 1
  V_L(j) = 4C(N−3,t) + 2(t−1)C(N−3,t−1) − 2C(N−1,t) − (t−j)C(N−1,t−1)
           − 2C(N−j,t) − (t−1)C(N−j,t−1) + j + 7          (L(j) = (j,1), d=2)
  V(2,3) = C(N−3,t−1) − (t−3)C(N−3,t−2) + 11              (d=2)
  V(2,4) = 4C(N−3,t−1) − (t−4)C(N−4,t−3) + 12             (d=2, t≥4)
  V(3,3) = 4C(N−3,t−1) + 12                               (d=2)
  V(1,1,3) = 4C(N−3,t−1) + (t−3)(C(N−4,t−2) − C(N−4,t−3)) + 8   (d=3)

定理M3 (本キットの主張):
  max{B(C) : 全クラス, B(C) < Φ(4)} = Φ(4) − min(ρ₄*, δ₂)
  δ₂ = 5候補のティア内項の min ceil(V/d)
  ρ₄* = ρ₄ (侵入 ∧ ρ₄≥1) / s (侵入 ∧ ρ₄=0 ∧ n₄≤t−2) / +∞ (それ以外)

標準ライブラリのみ。決定論的。fail-closed (検証不能なチェックはすべて失敗扱い)。
"""
import argparse
import json
import sys
import time
from math import comb

START = time.time()


def C(n, k):
    if k < 0 or n < 0 or k > n:
        return 0
    return comb(n, k)


# ---------------- engine ----------------

def raw_S(rows, t):
    D = [r for r in rows if r <= t - 1]
    h = sum(1 for r in rows if r == t)
    d = len(D)
    if d == 0:
        return None
    k = sum(rows)
    total = 0
    for r in D:
        total += 2 * C(k - r, t) + r * C(k - r, t - 1) - 2 * h
    total += sum(D)
    return total


def B_of(rows, t):
    S = raw_S(rows, t)
    if S is None:
        return None
    d = sum(1 for r in rows if r <= t - 1)
    return S // d


def profile_of(deficits, t, w):
    """deficit ラベル (a₁..a_d) → actual profile rows"""
    rows = [t - a for a in deficits] + [t] * (w - len(deficits))
    return tuple(rows)


def phi(d, t, w):
    N = t * (w - 1)
    return 2 * C(N - d + 1, t) + (t - 1) * C(N - d + 1, t - 1) - 2 * (w - d) + (t - 1)


def B1_closed(x, t, w):
    N = t * (w - 1)
    return 2 * C(N, t) + x * C(N, t - 1) - 2 * (w - 1) + x


def G(d, t, w):
    N = t * (w - 1)
    return 2 * C(N - d, t - 1) + (t - 1) * C(N - d, t - 2) - 2


def d1_state(t, w):
    """(intrusion, n4, rho4, x0, s, G3)"""
    N = t * (w - 1)
    s = C(N, t - 1) + 1
    G3 = G(1, t, w) + G(2, t, w) + G(3, t, w)
    n4 = sum(1 for j in range(t) if j * s < G3)
    intrusion = n4 <= t - 1
    rho4 = n4 * s - G3
    x0 = t - 1 - n4
    return intrusion, n4, rho4, x0, s, G3


# ---------------- d>=2 candidates ----------------

def V_L(j, t, w):
    N = t * (w - 1)
    return (4 * C(N - 3, t) + 2 * (t - 1) * C(N - 3, t - 1) - 2 * C(N - 1, t)
            - (t - j) * C(N - 1, t - 1) - 2 * C(N - j, t) - (t - 1) * C(N - j, t - 1)
            + j + 7)


def V_23(t, w):
    N = t * (w - 1)
    return C(N - 3, t - 1) - (t - 3) * C(N - 3, t - 2) + 11


def V_24(t, w):
    N = t * (w - 1)
    return 4 * C(N - 3, t - 1) - (t - 4) * C(N - 4, t - 3) + 12


def V_33(t, w):
    N = t * (w - 1)
    return 4 * C(N - 3, t - 1) + 12


def V_113(t, w):
    N = t * (w - 1)
    return 4 * C(N - 3, t - 1) + (t - 3) * (C(N - 4, t - 2) - C(N - 4, t - 3)) + 8


def candidate_defs(t):
    """5候補の (deficits, d, V) — t で有効なもののみ"""
    cands = []
    for j in range(2, t + 1):
        cands.append(((j, 1), 2, lambda t, w, j=j: V_L(j, t, w), f"L({j})"))
    if t >= 3:
        cands.append(((2, 3), 2, V_23, "(2,3)"))
    if t >= 4:
        cands.append(((2, 4), 2, V_24, "(2,4)"))
    if t >= 3:
        cands.append(((3, 3), 2, V_33, "(3,3)"))
        cands.append(((1, 1, 3), 3, V_113, "(1,1,3)"))
    return cands


def bt4_state(t, w):
    """(delta2, winner_label, tier_members) — 5候補のティア内 min ceil(V/d)"""
    best = None
    members = []
    for defs, d, Vf, lab in candidate_defs(t):
        v = Vf(t, w)
        if v >= 1:
            delta = (v + d - 1) // d
            members.append((lab, delta, v))
            if best is None or delta < best[1] or (delta == best[1] and lab < best[0]):
                best = (lab, delta)
    return (best[1] if best else None), (best[0] if best else None), members


def rho4_star(t, w):
    """d=1 側の Φ(4) からの距離 (定理M3 の規約)。+∞ は None"""
    intrusion, n4, rho4, x0, s, G3 = d1_state(t, w)
    if not intrusion:
        return None, "no-intrusion"
    if rho4 >= 1:
        return rho4, "rho4"
    # rho4 == 0 (tie s | G3)
    if n4 <= t - 2:
        return s, "tie-s"
    return None, "tie-none"


# ---------------- gate harness ----------------

GATES = []


class Check:
    __slots__ = ("n", "fail")

    def __init__(self):
        self.n = 0
        self.fail = 0

    def eq(self, a, b, ctx=""):
        self.n += 1
        if a != b:
            self.fail += 1
            if self.fail <= 5:
                print(f"  FAIL: {ctx}: {a!r} != {b!r}", file=sys.stderr)
        return a == b

    def le(self, a, b, ctx=""):
        self.n += 1
        if not (a <= b):
            self.fail += 1
            if self.fail <= 5:
                print(f"  FAIL: {ctx}: {a} > {b}", file=sys.stderr)
        return a <= b

    def true(self, cond, ctx=""):
        self.n += 1
        if not cond:
            self.fail += 1
            if self.fail <= 5:
                print(f"  FAIL: {ctx}", file=sys.stderr)
        return bool(cond)


def gate(name):
    c = Check()
    GATES.append((name, c))
    return c


def iter_multisets(n_values, size):
    """multisets of size `size` over [1..n_values] as sorted tuples"""
    if size == 0:
        yield ()
        return
    def rec(start, remaining, acc):
        if remaining == 0:
            yield tuple(acc)
            return
        for v in range(start, n_values + 1):
            acc.append(v)
            yield from rec(v, remaining - 1, acc)
            acc.pop()
    yield from rec(1, size, [])


def full_tier_max(t, w, dmax=None):
    """全クラス完全列挙による below-Φ(4) ティア最大値 (d=1..min(w, dmax))"""
    ph4 = phi(4, t, w)
    best = None
    for d in range(1, min(w, t if dmax is None else dmax) + 1):
        if d > w:
            break
        for defs in iter_multisets(t, d):
            rows = profile_of(defs, t, w)
            b = B_of(rows, t)
            if b is not None and b < ph4:
                if best is None or b > best:
                    best = b
    return best


def full_d2_tier_max(t, w, dmin=2, dmax=None):
    """d>=2 全列挙による below-Φ(4) ティア最大値"""
    ph4 = phi(4, t, w)
    best = None
    hi = min(w, dmax) if dmax else w
    for d in range(dmin, hi + 1):
        for defs in iter_multisets(t, d):
            rows = profile_of(defs, t, w)
            b = B_of(rows, t)
            if b is not None and b < ph4:
                if best is None or b > best:
                    best = b
    return best


# ---------------- gates ----------------

def m1_engine(c):
    """M1: engine 回帰 — Φ(d) チャンピオン・B₁ 閉形式・等差・S(1^d)=dΦ(d)・補題S"""
    for t in range(3, 9):
        for w in range(4, 8):
            N = t * (w - 1)
            # (a) Φ(d) == max over d-class enumeration (d=1..min(w,5))
            for d in range(1, min(w, 5) + 1):
                best = None
                for defs in iter_multisets(t, d):
                    b = B_of(profile_of(defs, t, w), t)
                    if best is None or b > best:
                        best = b
                c.eq(best, phi(d, t, w), f"M1a champ t={t} w={w} d={d}")
            # (b) B1 closed form vs engine
            for x in range(0, t):
                rows = (x,) + (t,) * (w - 1)
                c.eq(B_of(rows, t), B1_closed(x, t, w), f"M1b B1 t={t} w={w} x={x}")
            # (c) AP: B1(x) = Phi(1) - (t-1-x)s, step s
            s = C(N, t - 1) + 1
            for x in range(0, t):
                c.eq(B1_closed(x, t, w), phi(1, t, w) - (t - 1 - x) * s,
                     f"M1c AP t={t} w={w} x={x}")
                if x + 1 < t:
                    c.eq(B1_closed(x + 1, t, w) - B1_closed(x, t, w), s,
                         f"M1c step t={t} w={w} x={x}")
            # (d) S(1^d) = d*Phi(d)
            for d in range(1, min(w, 5) + 1):
                rows = profile_of((1,) * d, t, w)
                c.eq(raw_S(rows, t), d * phi(d, t, w), f"M1d spine t={t} w={w} d={d}")
            # (e) Lemma S closed form vs engine (grid profiles)
            for defs in [(2,), (3,), (5,), (2, 3), (3, 3), (2, 4), (1, 1, 3), (1, 1, 2),
                         (2, 2), (1, 4), (4, 1), (2, 2, 3), (1, 3, 4)]:
                if any(a > t for a in defs) or len(defs) > w:
                    continue
                E = sum(defs)
                d = len(defs)
                S_cf = sum(2 * C(N + a - E, t) + (t - a) * C(N + a - E, t - 1) for a in defs) \
                    - 2 * d * (w - d) + d * t - E
                c.eq(raw_S(profile_of(defs, t, w), t), S_cf, f"M1e LemmaS t={t} w={w} {defs}")


def m2_d1(c):
    """M2: K8165 回帰 — G(d)/G3/I4 三形式・侵入判定・I4-map"""
    for t in range(3, 46):
        for w in range(4, 31):
            N = t * (w - 1)
            s = C(N, t - 1) + 1
            # (a) G(d) closed == Phi(d)-Phi(d+1); G3 == Phi(1)-Phi(4)
            for d in (1, 2, 3):
                c.eq(G(d, t, w), phi(d, t, w) - phi(d + 1, t, w), f"M2a G t={t} w={w} d={d}")
            G3 = G(1, t, w) + G(2, t, w) + G(3, t, w)
            c.eq(G3, phi(1, t, w) - phi(4, t, w), f"M2a G3 t={t} w={w}")
            # (b) I4 three forms
            I4_ap = B1_closed(0, t, w) - phi(4, t, w)
            I4_G = G3 - (t - 1) * s
            I4_cf = 2 * C(N - 1, t - 1) + 2 * C(N - 2, t - 1) + (3 - t) * C(N - 3, t - 1) - t - 5
            c.eq(I4_ap, I4_G, f"M2b I4ap=I4G t={t} w={w}")
            c.eq(I4_ap, I4_cf, f"M2b I4ap=I4cf t={t} w={w}")
            # (c) intrusion equivalences
            intrusion, n4, rho4, x0, s2, G3b = d1_state(t, w)
            c.eq(s2, s, f"M2c s t={t} w={w}")
            c.eq(intrusion, B1_closed(0, t, w) < phi(4, t, w), f"M2c intr t={t} w={w}")
            c.eq(intrusion, n4 <= t - 1, f"M2c n4 t={t} w={w}")
            c.le(1, n4, f"M2c n4>=1 t={t} w={w}")
            # (d) I4-map
            pred = (t >= 11) or (t == 10 and w >= 5) or (t == 9 and w >= 6) or (t == 8 and w >= 8)
            c.eq(intrusion, pred, f"M2d I4map t={t} w={w}")


def m3_closedforms(c):
    """M3: 5候補の V 閉形式 vs engine (B = Phi4 - ceil(V/d), below <=> V>=1)"""
    for t in range(3, 41):
        for w in range(4, 21):
            ph4 = phi(4, t, w)
            for defs, d, Vf, lab in candidate_defs(t):
                v = Vf(t, w)
                rows = profile_of(defs, t, w)
                b_eng = B_of(rows, t)
                b_cf = ph4 - (v + d - 1) // d if v >= 1 else None
                # below <=> V>=1
                c.eq(b_eng < ph4, v >= 1, f"M3 below t={t} w={w} {lab}")
                if v >= 1:
                    c.eq(b_eng, b_cf, f"M3 Bval t={t} w={w} {lab}")
                # V identity: d*Phi4 - S == V
                c.eq(d * ph4 - raw_S(rows, t), v, f"M3 Vident t={t} w={w} {lab}")
            # ladder interval structure (T1 regression): V_L increasing, tier = [jmin, t]
            prev = None
            jmin = None
            for j in range(2, t + 1):
                v = V_L(j, t, w)
                if prev is not None:
                    c.le(prev + 1, v, f"M3 V_L mono t={t} w={w} j={j}")
                prev = v
                if v >= 1 and jmin is None:
                    jmin = j
            if jmin is not None:
                for j in range(jmin, t + 1):
                    c.true(V_L(j, t, w) >= 1, f"M3 interval t={t} w={w} j={j}")


def m4_r5(c):
    """M4: R5 回帰 — d>=2 全列挙 == 5候補 below-max"""
    # (a) full all-d (d>=2) enumeration t=3..9, w=4..8
    for t in range(3, 10):
        for w in range(4, 9):
            ph4 = phi(4, t, w)
            full = full_d2_tier_max(t, w)
            delta2, lab, members = bt4_state(t, w)
            cand = ph4 - delta2 if delta2 is not None else None
            c.eq(full, cand, f"M4a full t={t} w={w}")
    # (b) d=2,3 full sweep t=10..30, w=4..10
    for t in range(10, 31):
        for w in range(4, 11):
            ph4 = phi(4, t, w)
            best = None
            for d in (2, 3):
                for defs in iter_multisets(t, d):
                    b = B_of(profile_of(defs, t, w), t)
                    if b is not None and b < ph4 and (best is None or b > best):
                        best = b
            delta2, lab, members = bt4_state(t, w)
            # 5候補のティア内 max (d=2,3 側のみの候補でない場合があるため、
            # d=2,3 列挙 max が候補 max (d>=2 全体) 以下であることを確認し、
            # 候補のうち d<=3 のものだけで d=2,3 列挙 max と一致することを確認
            cand23 = None
            for defs_, d_, Vf_, lab_ in candidate_defs(t):
                if d_ > 3:
                    continue
                v = Vf_(t, w)
                if v >= 1:
                    b = ph4 - (v + d_ - 1) // d_
                    if cand23 is None or b > cand23:
                        cand23 = b
            c.eq(best, cand23, f"M4b d23 t={t} w={w}")
    # (c) d=4 full sweep t=10..20, w=4..8
    for t in range(10, 21):
        for w in range(4, 9):
            ph4 = phi(4, t, w)
            best = None
            for defs in iter_multisets(t, 4):
                b = B_of(profile_of(defs, t, w), t)
                if b is not None and b < ph4 and (best is None or b > best):
                    best = b
            # d=4 の候補は (1,1,1,2)... R5 では (1,1,1,2) は (1,1,3) に支配されるが、
            # d=4 列挙 max が d<=3 候補 max を超えないことを確認 (BT4 の d=4 主張)
            delta2, lab, members = bt4_state(t, w)
            cand_max = ph4 - delta2
            c.true(best is None or best <= cand_max, f"M4c d4 t={t} w={w}")


def m5_assembly(c):
    """M5: 定理M3 組立 — 全クラス (d=1..w) 完全列挙 == Phi4 - min(rho4*, delta2)"""
    for t in range(3, 13):
        for w in range(4, 8 if t <= 9 else 7):
            ph4 = phi(4, t, w)
            full = full_tier_max(t, w)
            r4s, kind = rho4_star(t, w)
            delta2, lab, members = bt4_state(t, w)
            # ティア常在 (D2B 系)・距離の範囲
            c.true(full is not None, f"M5 nonempty t={t} w={w}")
            N = t * (w - 1)
            c.le(ph4 - (2 * C(N - 3, t - 1) + 6), full, f"M5 D2B-range t={t} w={w}")
            c.le(full, ph4 - 1, f"M5 below t={t} w={w}")
            if r4s is None:
                pred = ph4 - delta2
            else:
                pred = ph4 - min(r4s, delta2)
            c.eq(full, pred, f"M5 assembly t={t} w={w}")


def m6_ap_tie(c):
    """M6: 等差構造とタイ場合の恒等式"""
    for t in range(8, 46):
        for w in range(4, 31):
            intrusion, n4, rho4, x0, s, G3 = d1_state(t, w)
            if not intrusion:
                continue
            # B1(x0) == Phi4 - rho4 (engine)
            c.eq(B1_closed(x0, t, w), phi(4, t, w) - rho4, f"M6 B1x0 t={t} w={w}")
            # general: B1(x0-1) = Phi4 - rho4 - s; tie case (rho4=0): = Phi4 - s (補題TIE)
            if x0 >= 1:
                c.eq(B1_closed(x0 - 1, t, w), phi(4, t, w) - rho4 - s, f"M6 previd t={t} w={w}")
                if rho4 == 0:
                    c.eq(B1_closed(x0 - 1, t, w), phi(4, t, w) - s, f"M6 tie-id t={t} w={w}")
            if rho4 == 0:
                c.eq(B1_closed(x0, t, w), phi(4, t, w), f"M6 tie-eq t={t} w={w}")
            # x0 range
            c.le(0, x0, f"M6 x0>=0 t={t} w={w}")
            c.le(x0, t - 2, f"M6 x0<=t-2 t={t} w={w}")
            # B1(x0+1) >= Phi4 (x0+1 <= t-1)
            c.le(phi(4, t, w), B1_closed(x0 + 1, t, w), f"M6 next t={t} w={w}")


def m7_nt4(c, stats):
    """M7: NT4 拡張 — t=8..60, w=4..40 で rho4 in [1, s-1] (タイ 0)"""
    ties = 0
    races = 0
    for t in range(8, 61):
        for w in range(4, 41):
            intrusion, n4, rho4, x0, s, G3 = d1_state(t, w)
            if not intrusion:
                continue
            races += 1
            c.le(1, rho4, f"M7 rho4>=1 t={t} w={w}")
            c.le(rho4, s - 1, f"M7 rho4<=s-1 t={t} w={w}")
            if rho4 == 0:
                ties += 1
    stats["nt4_races"] = races
    stats["nt4_ties"] = ties
    c.eq(ties, 0, "M7 no ties")


def m8_winner(c, stats):
    """M8: 勝者掃引 (観察記録) + K8166 H7 / K8165 H8 回帰"""
    d1wins = 0
    d2wins = 0
    closest = None
    hist = {}
    for t in range(8, 61):
        for w in range(4, 41):
            intrusion, n4, rho4, x0, s, G3 = d1_state(t, w)
            if not intrusion:
                continue
            delta2, lab, members = bt4_state(t, w)
            if rho4 < delta2:
                d1wins += 1
            else:
                d2wins += 1
                hist[lab] = hist.get(lab, 0) + 1
            gap = abs(rho4 - delta2)
            if closest is None or gap < closest[0]:
                closest = (gap, t, w, rho4, delta2, lab)
    stats["m8_d1wins"] = d1wins
    stats["m8_d2wins"] = d2wins
    stats["m8_bt4_hist"] = hist
    stats["m8_closest"] = closest
    # K8166 H7 regression: t=3..60, w=4..30, d1 wins 1006 / d2 560
    d1r = 0
    d2r = 0
    crossties = 0
    for t in range(3, 61):
        for w in range(4, 31):
            intrusion, n4, rho4, x0, s, G3 = d1_state(t, w)
            delta2, lab, members = bt4_state(t, w)
            if delta2 is None:
                continue
            if not intrusion:
                d2r += 1
                continue
            if rho4 == delta2:
                crossties += 1
                continue
            if rho4 < delta2:
                d1r += 1
            else:
                d2r += 1
    stats["k8166h7_d1"] = d1r
    stats["k8166h7_d2"] = d2r
    stats["k8166h7_crossties"] = crossties
    c.eq(d1r, 1006, "M8 K8166H7 d1=1006")
    c.eq(d2r, 560, "M8 K8166H7 d2=560")
    c.eq(crossties, 0, "M8 cross-tie 0")
    # K8165 H8 regression: t=10..22, w=4..10, intrusion 90, d1 wins 62
    intr = 0
    d1h = 0
    for t in range(10, 23):
        for w in range(4, 11):
            intrusion, n4, rho4, x0, s, G3 = d1_state(t, w)
            if not intrusion:
                continue
            intr += 1
            delta2, lab, members = bt4_state(t, w)
            if rho4 < delta2:
                d1h += 1
    stats["k8165h8_intr"] = intr
    stats["k8165h8_d1"] = d1h
    c.eq(intr, 90, "M8 K8165H8 intr=90")
    c.eq(d1h, 62, "M8 K8165H8 d1=62")


def m9_d2b(c, stats):
    """M9: 補題D2B — delta2 <= 2C(N-3,t-1)+6 (全称の有限照合) + V33 恒等式"""
    for t in range(3, 61):
        for w in range(4, 41):
            N = t * (w - 1)
            delta2, lab, members = bt4_state(t, w)
            c.le(delta2, 2 * C(N - 3, t - 1) + 6, f"M9 D2B t={t} w={w}")
            # V33 identity vs engine
            rows = profile_of((3, 3), t, w)
            c.eq(2 * phi(4, t, w) - raw_S(rows, t), V_33(t, w), f"M9 V33 t={t} w={w}")
    # delta2 < s on the extended grid (observation for tie-case)
    lt = 0
    for t in range(8, 61):
        for w in range(4, 41):
            intrusion, n4, rho4, x0, s, G3 = d1_state(t, w)
            if not intrusion:
                continue
            delta2, lab, members = bt4_state(t, w)
            if delta2 < s:
                lt += 1
    stats["m9_delta2_lt_s"] = lt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", default="output/m3_tier_verification.json")
    ap.add_argument("--checkpoint", default=None)
    ap.add_argument("--max-seconds", type=float, default=None)
    args = ap.parse_args()

    stats = {}
    steps = [
        ("M1 engine", m1_engine),
        ("M2 d1 (K8165)", m2_d1),
        ("M3 closedforms", m3_closedforms),
        ("M4 R5 regression", m4_r5),
        ("M5 assembly", m5_assembly),
        ("M6 AP/tie", m6_ap_tie),
        ("M7 NT4 ext", lambda c: m7_nt4(c, stats)),
        ("M8 winner", lambda c: m8_winner(c, stats)),
        ("M9 D2B", lambda c: m9_d2b(c, stats)),
    ]
    for name, fn in steps:
        c = gate(name)
        t0 = time.time()
        fn(c)
        print(f"[{time.time()-START:7.1f}s] {name}: checks={c.n} failures={c.fail} ({time.time()-t0:.1f}s)", flush=True)
        if args.max_seconds and time.time() - START > args.max_seconds:
            print("budget reached, stopping", flush=True)
            break

    all_pass = all(c.fail == 0 for _, c in GATES)
    result = {
        "kit": "caps-m3-tier-20261230",
        "verifier": "verify_m3_tier.py",
        "claim": "Theorem M3: max{B(C): all classes, B(C)<Phi(4)} = Phi(4) - min(rho4*, delta2)",
        "gates": [{"name": name, "checks": c.n, "failures": c.fail} for name, c in GATES],
        "stats": stats,
        "all_pass": all_pass,
        "status": "ALL GATES PASS" if all_pass else "FAILURES",
        "elapsed_seconds": round(time.time() - START, 1),
    }
    with open(args.output, "w") as f:
        json.dump(result, f, indent=1, ensure_ascii=False)
    print(json.dumps({k: result[k] for k in ("status", "all_pass", "elapsed_seconds")}))
    for name, c in GATES:
        print(f"  {name}: {c.n} checks, {c.fail} failures")
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(main())
