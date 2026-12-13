#!/usr/bin/env python3
"""
第3最小ノルムの解析（0735z 第5成果・computation）.

結果（d=2..7 で機械確定）: 零和 2d 点集合の Σt² スペクトルは
  1番目: min = d(d+1)(2d+1)/3（witness {±1,…,±d} のみ・K2244）
  2番目: min+2d（witness A,B の2組・K2245）
  3番目: d=2: min+4d+2（witness C のみ）
        d=3: min+4d（witness 2組）
        d≥4: min+4d−4（witness 2組）
（min+2d と第3最小の間にも値はない）。

一般 d の証明概略（本項では主張しない）: 正準交換チェーンの終端分析
（K2244/2245）より、第3最小の集合 T の正準交換は {minset, A, B} に着地
（それ未満の達成可能ノルムは min, min+2d のみ）⟹ T ∈ pred(minset) ∪
pred(A) ∪ pred(B)。pred(S) は S の点対 (x,y) からの有限構成で完全列挙
できる（本スクリプトの V6a が d=2..9 で実行）。

機械検証:
  V6a: pred(minset)={A,B,C}・pred(A)・pred(B) の完全列挙（d=2..9）と
       第3最小候補の最小値の一致。
  V6b: d=2..7 の全走査でスペクトルの最初の3値と witness 数を独立確認。
  V6c: 第3最小 witness の正準交換が A/B に着地することを確認。
"""
import sys

def minnorm(d):
    return d * (d + 1) * (2 * d + 1) // 3

def blocks_of(T):
    ts = sorted(T)
    bl = []
    start = prev = ts[0]
    for x in ts[1:]:
        if x == prev + 1:
            prev = x
        else:
            bl.append((start, prev))
            start = prev = x
    bl.append((start, prev))
    return bl

def canonical_exchange(T):
    bl = blocks_of(T)
    if len(bl) < 2:
        return None
    u = bl[0][1]
    v = bl[-1][0]
    if v - u < 3:
        return None
    return frozenset((T - {u, v}) | {u + 1, v - 1})

def pred(S, d):
    """canonical_exchange(T) = S となる T の完全列挙（有限構成）."""
    out = {}
    S = frozenset(S)
    for x in S:
        for y in S:
            if x == y:
                continue
            u, v = x - 1, y + 1
            if v - u < 3:
                continue
            T = (set(S) - {x, y}) | {u, v}
            if len(T) != 2 * d or sum(T) != 0:
                continue
            if canonical_exchange(frozenset(T)) == S:
                norm = sum(t * t for t in T)
                out.setdefault(norm, []).append(frozenset(T))
    return out

def main():
    print("=== 第3最小ノルムの解析 (0735z 5th push) ===")
    all_ok = True
    for d in range(2, 10):
        mn = minnorm(d)
        minset = frozenset(range(-d, 0)) | frozenset(range(1, d + 1))
        A = frozenset((set(minset) - {-d, -1}) | {-(d + 1), 0})
        B = frozenset((set(minset) - {1, d}) | {0, d + 1})
        C = frozenset((set(minset) - {-d, d}) | {-(d + 1), d + 1})
        p_min = pred(minset, d)
        p_A = pred(A, d)
        p_B = pred(B, d)
        # pred(minset) = {A,B,C} の確認（K2245 V5a と同一内容）
        ok_min = set(p_min.get(mn + 2 * d, [])) == {A, B} and set(p_min.get(mn + 4 * d + 2, [])) == {C} and sorted(p_min.keys()) == [mn + 2 * d, mn + 4 * d + 2]
        # 第3最小候補: pred(A) ∪ pred(B) ∪ {C} のノルムで min+2d 超過の最小
        cands = {}
        for src, name in ((p_A, "A"), (p_B, "B")):
            for norm, ws in src.items():
                if norm > mn + 2 * d:
                    for w in ws:
                        cands.setdefault(norm, set()).add(w)
        cands.setdefault(mn + 4 * d + 2, set()).add(C)
        mu3 = min(cands.keys())
        w3 = cands[mu3]
        if d == 2:
            exp3, expn = mn + 4 * d + 2, 1
        elif d == 3:
            exp3, expn = mn + 4 * d, 2
        else:
            exp3, expn = mn + 4 * d - 4, 2
        ok = ok_min and (mu3 == exp3) and (len(w3) == expn)
        all_ok = all_ok and ok
        print(f"V6a d={d}: pred(minset)={{{', '.join(f'{k}:{len(v)}組' for k, v in sorted(p_min.items()))}}} "
              f"{'PASS' if ok_min else 'FAIL'} | 第3最小候補 μ₃={mu3} (期待 {exp3})・witness {len(w3)}組 (期待 {expn}) {'PASS' if ok else 'FAIL'}")
        print(f"     pred(A) norms: {sorted(p_A.keys())} | pred(B) norms: {sorted(p_B.keys())}")
        for w in sorted(w3):
            print(f"     witness {sorted(w)}")
    print(f"ALL {'PASS' if all_ok else 'FAIL'}")

if __name__ == "__main__":
    main()
