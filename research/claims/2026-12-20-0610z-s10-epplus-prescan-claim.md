# 2026-12-20 0610z claim (task 2): s=10 ep+ prescan + crossing structure (fast lane s11)

## Status: OPEN

## Scope

s=10, ep>0 (Re(z^10) < 0, phi in (pi/20, pi/19)) の q0 rank prescan。
0610z セッション第 1 タスク (K2695, s=10 ep<0 交差構造) の対称分岐。

1. **prescan [COMPUTED]**: B<=40 の s=10 ep+ spot で C(26,5)=65,780 集合を
   BigInt 全列挙し、box_q0 (ep+ 閉形式 2*Im(z^12) = f12+g12・達成確認は
   q0count>0 で pin) 未満の達成値を原子線形形式で同定。
   常時形式 / 条件付き形式 / rank 分布 / 達成値総数 / 交差 (float 二分 +
   整数多項式化 + pairwise gcd) を s10epminus-prescan-0500z と同一の
   手法で収集。
2. **交差構造 [PROVED] (できれば)**: 検出交差に K2695 と同じ枠組
   (有理根定理 + Sturm 厳密根個数 + 厳密二分 + 境界 minpoly) を適用し、
   交差の無理数性・窓内一意性・相異性を証明。境界 (t0 = cot(pi/20) が
   t 窓の右端・cot(pi/19) が左端) の退化機構も特定する。

## Epistemic status (planned)

- prescan 部: [COMPUTED] (有限列挙)。
- 交差無理数性等: [PROVED] にできれば K item 化 (K2695 の ep+ 姉妹)。
- rank の値: 観測のみ。11x11 空盤 UNKNOWN (不変)。verdicts 不消費。

## Notes

- 0540z (K2694 s=8 ep+)・0610z 第 1 タスク (K2695) ともスコープ不同。
- ep+ の box_q0 = 2*Im(z^12) は K2685 定理 QG (s>=6 ep>0: 2Im(z^{s+2}))
  による。列挙での達成確認を最初に検証する。
