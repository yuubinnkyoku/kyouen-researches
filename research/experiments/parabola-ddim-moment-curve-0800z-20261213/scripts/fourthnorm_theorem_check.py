#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fourthnorm_theorem_check.py — 第4最小ノルム定理（一般 d ≥ 2）の機械検証 (U1–U6)

定理（0800z 第3push・全 d ≥ 2）:
  零和 2d 点相異整数集合の Σt² スペクトルの第4値 μ₄ と witness:
    d=2:  μ₄ = min+6d+4 = 26・witness 3組（P4w・鏡像・C∖{−1,1}∪{−2,2}（自明鏡像））
    d=3:  μ₄ = min+4d+2 = 42・witness 1組（C）
    d=4,5: μ₄ = min+4d・witness 2組（P1w・鏡像）
    d=6:  μ₄ = min+4d = 206・witness 4組（P1w・鏡像・P2c・鏡像）— 唯一の例外的次元
    d≥7:  μ₄ = min+4d・witness 2組（P1w・鏡像）
  で、μ₃ と μ₄ の間に達成可能値は存在しない。
  ここで P1w = A∖{−(d+1),−2}∪{−(d+2),−1}（μ₃ witness・d≥3）・
  P2w = A∖{−(d−1),−2}∪{−d,−1}（μ₃ witness・d≥4）・
  P2c = P2w∖{−(d−2),−3}∪{−(d−1),−2}（pred(P2w) の最小ノルム元・d≥6）。

証明の構成要素（紙証明・README 成果4参照）:
  L1: pred(A) の完全特徴づけ（K2246 amend・4対 P1–P4）。
  L3: pred(P2w) の完全特徴づけ: P2w のブロック構造
      [−(d+1),−d] ∪ [−(d−2),−3] ∪ [−1,d]（d≥5・d=4 は中間ブロック無し）から
      x ∈ {−(d+1),−(d−2),−1}・y ∈ {−d,−3,d} の9対を検証して
        d=4:  {min+8d}（1対）
        d=5:  {min+6d−6, min+8d−6, min+8d}（3対）
        d≥6:  {min+6d−12, min+6d−6, min+8d−6, min+8d}（4対・各1 witness）
  L4: pred(P1w) の完全特徴づけ: P1w = {−(d+2)} ∪ [−(d−1),−3] ∪ [−1,d]（d≥4）から
        d≥4: {min+6d, min+8d+6}（2対）・d=3: {58}（1対）
  L5: pred(C)（d=2: {26,30,30,34}・d=3: {52,56,56,60}）・
      pred(P4w)（d=2: {38,42}）・pred(自明鏡像 witness)（d=2: {40}）
  L6: チェーン論法の拡張: norm ≤ μ₄ の集合のチェーンは
      X₁ ∈ pred(minset)={A,B,C} → X₂ ∈ pred(X₁) → X₃ ∈ pred(X₂) と降りて
      各段で norm ≤ μ₄ の候補が L1/L3/L4/L5 により閉じる。
      d≥4 では C（norm min+4d+2 > μ₄）がチェーンに現れず
      X₂ ∈ {P2w, P1w}・X₃ ∈ pred(P2w) のみが分岐（d=6 で P2c が μ₄ に到達）。

検証項目:
  U1: pred(P2w) のブルートフォース列挙が L3 の予言と d=4..12 で厳密一致。
  U2: pred(P1w) が L4 の予言と d=3..12 で厳密一致。
  U3: pred(C)（d=2,3）・pred(P4w)（d=2）・pred(自明鏡像 witness)（d=2）が
      L5 の予言と厳密一致。
  U4: 独立枝刈り全数列挙（norm ≤ μ₄）でスペクトル [min, μ₄] が
      ちょうど {min, min+2d, μ₃, μ₄}・witness 数 {1, 2, w₃, w₄}・
      μ₄ witness が予言集合と厳密一致することを d=2..7 で確認。
  U5: μ₄ 公式の pred 経由確認（d=2..12）: pred 多段プールから
      μ₄ = min{norm > μ₃} が公式と一致し witness 数も一致。
  U6: U4 の枝刈り DFS が naive 全数列挙と d=2..5 で完全一致。

出力: stdout（ログ）。全項目 PASS で最後に ALL PASS・exit 0。
"""
import os
import sys
import json
from math import isqrt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from thirdnorm_theorem_check import (  # noqa: E402
    minval, minset, A_set, B_set, C_set, norm, canonical_exchange, pred,
    mirror, fkey, predicted_predA, enum_zero_sum_at_most,
)


def P1w(d):
    return frozenset((set(A_set(d)) - {-(d + 1), -2}) | {-(d + 2), -1})


def P2w(d):
    return frozenset((set(A_set(d)) - {-(d - 1), -2}) | {-d, -1})


def P4w(d):
    return frozenset((set(A_set(d)) - {-(d + 1), d}) | {-(d + 2), d + 1})


def P2c(d):
    # pred(P2w) の最小ノルム元（d≥6）: 対 (−(d−2),−3)
    return frozenset((set(P2w(d)) - {-(d - 2), -3}) | {-(d - 1), -2})


def mu3_of(d):
    mn = minval(d)
    if d == 2:
        return mn + 4 * d + 2
    if d == 3:
        return mn + 4 * d
    return mn + 4 * d - 4


def mu4_of(d):
    mn = minval(d)
    if d == 2:
        return mn + 6 * d + 4
    if d == 3:
        return mn + 4 * d + 2
    return mn + 4 * d


def w3_of(d):
    return 1 if d == 2 else 2


def w4_of(d):
    if d == 2:
        return 3
    if d == 3:
        return 1
    if d == 6:
        return 4
    return 2


def mu4_witnesses(d):
    """μ₄ witness の予言リスト（frozenset のリスト・重複なし）。"""
    if d == 2:
        p4 = P4w(d)
        selfm = frozenset((set(C_set(d)) - {-1, 1}) | {-2, 2})
        return [p4, mirror(p4), selfm]
    if d == 3:
        return [C_set(d)]
    p1 = P1w(d)
    if d == 6:
        p2c = P2c(d)
        return [p1, mirror(p1), p2c, mirror(p2c)]
    return [p1, mirror(p1)]


# ---------- U1: pred(P2w) の完全特徴づけ ----------

def predicted_pred_P2w(d):
    """L3 の予言: (witness, norm) のリスト。"""
    mn = minval(d)
    T = P2w(d)
    if d == 4:
        pairs = [(-(d + 1), d, mn + 8 * d)]
    elif d == 5:
        pairs = [(-(d + 1), -3, mn + 6 * d - 6),
                 (-(d - 2), d, mn + 8 * d - 6),
                 (-(d + 1), d, mn + 8 * d)]
    else:
        pairs = [(-(d - 2), -3, mn + 6 * d - 12),
                 (-(d + 1), -3, mn + 6 * d - 6),
                 (-(d - 2), d, mn + 8 * d - 6),
                 (-(d + 1), d, mn + 8 * d)]
    res = []
    for x, y, nrm in pairs:
        assert x in T and y in T and y > x, (d, x, y)
        W = frozenset((set(T) - {x, y}) | {x - 1, y + 1})
        assert len(W) == 2 * d and canonical_exchange(W) == T
        res.append((W, nrm))
    return res


def check_u1(dmax=12):
    ok = True
    detail = {}
    for d in range(4, dmax + 1):
        T = P2w(d)
        assert norm(T) == mu3_of(d)
        got = sorted((norm(W), fkey(W)) for W in pred(T))
        want = sorted((n, fkey(W)) for W, n in predicted_pred_P2w(d))
        norms_got = [n for n, _ in got]
        line_ok = (got == want and len(norms_got) == len(set(norms_got)))
        ok = ok and line_ok
        detail[d] = {"pred_P2w_norms": sorted(set(norms_got)),
                     "exact_match": got == want}
        print(f"U1 d={d}: pred(P2w) norms {sorted(set(norms_got))} "
              f"exact={got == want} {'PASS' if line_ok else 'FAIL'}")
    return ok, detail


# ---------- U2: pred(P1w) の完全特徴づけ ----------

def predicted_pred_P1w(d):
    mn = minval(d)
    T = P1w(d)
    if d == 3:
        # P1w(d=3) = {−5} ∪ [−1,3] の2ブロック: 有効対は (−5,3) のみ
        pairs = [(-5, 3, 58)]
    else:
        pairs = [(-(d + 2), -3, mn + 6 * d),
                 (-(d + 2), d, mn + 8 * d + 6)]
    res = []
    for x, y, nrm in pairs:
        assert x in T and y in T and y > x, (d, x, y)
        W = frozenset((set(T) - {x, y}) | {x - 1, y + 1})
        assert len(W) == 2 * d and canonical_exchange(W) == T
        res.append((W, nrm))
    return res


def check_u2(dmax=12):
    ok = True
    detail = {}
    for d in range(3, dmax + 1):
        T = P1w(d)
        expect_norm = mu4_of(d) if d >= 4 else mu3_of(d)
        assert norm(T) == expect_norm, (d, norm(T), expect_norm)
        got = sorted((norm(W), fkey(W)) for W in pred(T))
        want = sorted((n, fkey(W)) for W, n in predicted_pred_P1w(d))
        line_ok = (got == want)
        ok = ok and line_ok
        detail[d] = {"pred_P1w_norms": sorted(n for n, _ in got),
                     "exact_match": got == want}
        print(f"U2 d={d}: pred(P1w) norms {sorted(n for n, _ in got)} "
              f"exact={got == want} {'PASS' if line_ok else 'FAIL'}")
    return ok, detail


# ---------- U3: pred(C)・pred(P4w)・pred(自明鏡像 witness)（d=2,3） ----------

def check_u3():
    ok = True
    detail = {}
    # d=2: pred(C) = {26, 30, 30, 34}
    d = 2
    C2 = C_set(d)
    got = sorted((norm(W), fkey(W)) for W in pred(C2))
    want_sets = [
        frozenset((set(C2) - {-1, 1}) | {-2, 2}),        # 26（自明鏡像）
        frozenset((set(C2) - {-3, 1}) | {-4, 2}),        # 30
        frozenset((set(C2) - {-1, 3}) | {-2, 4}),        # 30（鏡像）
        frozenset((set(C2) - {-3, 3}) | {-4, 4}),        # 34
    ]
    want = sorted((norm(W), fkey(W)) for W in want_sets)
    u3a = (got == want)
    ok = ok and u3a
    detail["pred_C_d2"] = {"norms": sorted(n for n, _ in got), "match": u3a}
    print(f"U3 d=2: pred(C) norms {sorted(n for n, _ in got)} "
          f"exact={u3a} {'PASS' if u3a else 'FAIL'}")
    # d=2: pred(P4w) = {38, 42}
    got = sorted((norm(W), fkey(W)) for W in pred(P4w(d)))
    want_sets = [
        frozenset((set(P4w(d)) - {-4, 1}) | {-5, 2}),    # 38
        frozenset((set(P4w(d)) - {-4, 3}) | {-5, 4}),    # 42
    ]
    want = sorted((norm(W), fkey(W)) for W in want_sets)
    u3b = (got == want)
    ok = ok and u3b
    detail["pred_P4w_d2"] = {"norms": sorted(n for n, _ in got), "match": u3b}
    print(f"U3 d=2: pred(P4w) norms {sorted(n for n, _ in got)} "
          f"exact={u3b} {'PASS' if u3b else 'FAIL'}")
    # d=2: pred(自明鏡像 witness {−3,−2,2,3}) = {40}
    selfm = frozenset((set(C2) - {-1, 1}) | {-2, 2})
    got = sorted((norm(W), fkey(W)) for W in pred(selfm))
    want_sets = [frozenset((set(selfm) - {-3, 3}) | {-4, 4})]  # 40
    want = sorted((norm(W), fkey(W)) for W in want_sets)
    u3c = (got == want)
    ok = ok and u3c
    detail["pred_selfm_d2"] = {"norms": sorted(n for n, _ in got), "match": u3c}
    print(f"U3 d=2: pred(self-mirror) norms {sorted(n for n, _ in got)} "
          f"exact={u3c} {'PASS' if u3c else 'FAIL'}")
    # d=3: pred(C) = {52, 56, 56, 60}
    d = 3
    C3 = C_set(d)
    got = sorted((norm(W), fkey(W)) for W in pred(C3))
    want_sets = [
        frozenset((set(C3) - {-2, 2}) | {-3, 3}),        # 52
        frozenset((set(C3) - {-4, 2}) | {-5, 3}),        # 56
        frozenset((set(C3) - {-2, 4}) | {-3, 5}),        # 56（鏡像）
        frozenset((set(C3) - {-4, 4}) | {-5, 5}),        # 60
    ]
    want = sorted((norm(W), fkey(W)) for W in want_sets)
    u3d = (got == want)
    ok = ok and u3d
    detail["pred_C_d3"] = {"norms": sorted(n for n, _ in got), "match": u3d}
    print(f"U3 d=3: pred(C) norms {sorted(n for n, _ in got)} "
          f"exact={u3d} {'PASS' if u3d else 'FAIL'}")
    return ok, detail


# ---------- U4: スペクトル独立全数列挙（norm ≤ μ₄） ----------

def check_u4(dmax=7):
    ok = True
    detail = {}
    for d in range(2, dmax + 1):
        mn = minval(d)
        mu3 = mu3_of(d)
        mu4 = mu4_of(d)
        sets = enum_zero_sum_at_most(d, mu4)
        by_norm = {}
        for T in sets:
            by_norm.setdefault(norm(T), []).append(T)
        vals = sorted(v for v in by_norm if mn <= v <= mu4)
        w4 = w4_of(d)
        u4a = (vals == [mn, mn + 2 * d, mu3, mu4])
        u4b = (len(by_norm.get(mn, [])) == 1
               and minset(d) in by_norm.get(mn, []))
        u4c = (len(by_norm.get(mn + 2 * d, [])) == 2)
        u4d = (len(by_norm.get(mu3, [])) == w3_of(d))
        u4e = (len(by_norm.get(mu4, [])) == w4)
        got_wit = sorted(by_norm.get(mu4, []), key=fkey)
        want_wit = sorted(mu4_witnesses(d), key=fkey)
        u4f = (got_wit == want_wit)
        line_ok = u4a and u4b and u4c and u4d and u4e and u4f
        ok = ok and line_ok
        detail[d] = {
            "mu4": mu4, "spectrum_upto_mu4": vals,
            "witness_counts": {v: len(by_norm[v]) for v in vals},
            "total_sets_le_mu4": len(sets),
            "u4a_spectrum": u4a, "u4e_count": u4e, "u4f_identity": u4f,
        }
        print(f"U4 d={d}: spectrum[min..mu4]={vals} "
              f"counts={[len(by_norm[v]) for v in vals]} "
              f"(enum {len(sets)} sets) {'PASS' if line_ok else 'FAIL'}")
    return ok, detail


# ---------- U5: μ₄ 公式の pred 経由確認 ----------

def check_u5(dmax=12):
    ok = True
    detail = {}
    for d in range(2, dmax + 1):
        mn = minval(d)
        mu3 = mu3_of(d)
        mu4 = mu4_of(d)
        w4 = w4_of(d)
        # チェーンで現れうる pred プール（norm ≤ μ₄ のみ残す）
        pool = []
        pool += pred(minset(d))                     # {A,B,C}
        for X in [A_set(d), B_set(d)]:
            pool += [W for W in pred(X) if norm(W) <= mu4]
        # pred(A)/pred(B) の μ₄ 以下の元 = P2w/P1w 系（d=2 は P4w）からもう1段
        for W in list(pool):
            if norm(W) > mn + 2 * d and norm(W) <= mu4:
                pool += [Z for Z in pred(W) if norm(Z) <= mu4]
        over = sorted({norm(W) for W in pool if norm(W) > mu3})
        mu4_got = over[0] if over else None
        u5a = (mu4_got == mu4)
        wits = [W for W in pool if norm(W) == mu4_got]
        u5b = (len(wits) == w4)
        got_wit = sorted(wits, key=fkey)
        want_wit = sorted(mu4_witnesses(d), key=fkey)
        u5c = (got_wit == want_wit)
        line_ok = u5a and u5b and u5c
        ok = ok and line_ok
        detail[d] = {"mu4": mu4_got, "mu4_formula": u5a,
                     "witness_count": len(wits), "witness_identity": u5c}
        print(f"U5 d={d}: mu4={mu4_got} (exp {mu4}) witnesses={len(wits)} "
              f"(exp {w4}) identity={u5c} {'PASS' if line_ok else 'FAIL'}")
    return ok, detail


# ---------- U6: 枝刈り列挙の naive 交叉 ----------

def check_u6(dmax=5):
    from itertools import combinations
    ok = True
    detail = {}
    for d in range(2, dmax + 1):
        mu4 = mu4_of(d)
        fast = {T for T in enum_zero_sum_at_most(d, mu4)}
        B = isqrt(mu4)
        naive = set()
        for combi in combinations(range(-B, B + 1), 2 * d):
            if sum(combi) == 0 and sum(t * t for t in combi) <= mu4:
                naive.add(frozenset(combi))
        line_ok = (fast == naive)
        ok = ok and line_ok
        detail[d] = {"fast": len(fast), "naive": len(naive), "match": line_ok}
        print(f"U6 d={d}: pruned={len(fast)} naive={len(naive)} "
              f"{'PASS' if line_ok else 'FAIL'}")
    return ok, detail


def main():
    print("=== 第4最小ノルム定理（一般 d ≥ 2）の機械検証 — 0800z 第3push ===")
    all_ok = True
    print("--- U1: pred(P2w) 完全特徴づけ (d=4..12) ---")
    ok1, det1 = check_u1(12)
    all_ok = all_ok and ok1
    print("--- U2: pred(P1w) 完全特徴づけ (d=3..12) ---")
    ok2, det2 = check_u2(12)
    all_ok = all_ok and ok2
    print("--- U3: pred(C)/pred(P4w)/pred(自明鏡像) (d=2,3) ---")
    ok3, det3 = check_u3()
    all_ok = all_ok and ok3
    print("--- U4: スペクトル独立全数列挙 norm<=mu4 (d=2..7) ---")
    ok4, det4 = check_u4(7)
    all_ok = all_ok and ok4
    print("--- U5: mu4 公式の pred 経由確認 (d=2..12) ---")
    ok5, det5 = check_u5(12)
    all_ok = all_ok and ok5
    print("--- U6: 枝刈り列挙の naive 交叉 (d=2..5) ---")
    ok6, det6 = check_u6(5)
    all_ok = all_ok and ok6
    print("ALL PASS" if all_ok else "FAILURES PRESENT")
    result = {
        "u1": {str(k): v for k, v in det1.items()},
        "u2": {str(k): v for k, v in det2.items()},
        "u3": det3,
        "u4": {str(k): v for k, v in det4.items()},
        "u5": {str(k): v for k, v in det5.items()},
        "u6": {str(k): v for k, v in det6.items()},
        "all_pass": all_ok,
    }
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "..", "output", "fourthnorm_theorem_check.json"),
              "w") as f:
        json.dump(result, f, indent=1, sort_keys=True)
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
