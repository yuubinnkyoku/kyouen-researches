---
id: K2659
title: "定理群 K7B（C7 の 6 境界の厳密認証: 各境界は候補対交差多項式 P_i の bracket 内唯一根・Sturm 6/6・厳密分離区間 2e-12・両側厳密スポット検査・交差等式 x₂+x₇=2x₅ / H₁+H₇=2x₇ / x₅=3x₄ / x₆=3x₇ / x₄=−3x₇ / x₁=x₇+2x₆・混合余因子 C_i に分解・6 境界すべて非初等（k=6 の σ₆ = cot(π/11) との対比で k-ladder 初の転換）・5/6 は t の偶多項式・B1/B3/B6 は u=t² の ℚ 既約 4 次式の根）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- eps1
- k7-failure
relations:
- type: depends_on
  target: K2658
  note: 予想 C7 の 6 境界（float・幅 ~1e-16）と交換点 3 点の厳密同定を前提に、境界の交差多項式を特定して Sturm 認証した。C7 自体は本 item でも予想のまま（全称証明は次課題 k7full）
- type: related
  target: K2657
  note: k=6 では境界 σ₆ = cot(π/11) は初等因子 Re((t+i)^11) の根（K2657）。k=7 では 6 境界すべてが混合余因子の根で初等 cot 値ではない。境界の代数的性格の初等→非初等転換は k-ladder 初の現象。認証の枠組み（交差多項式・Sturm・分離区間）は K2657 の k=7 版
- type: related
  target: K2655
  note: k=6 予備調査。極値対 W/D 分解（K2658 §1）の候補表で境界の交差構造を特定した
- type: related
  target: K2656
  note: TIE 三角法。P_i の初等部分（t⁴−10t²+5 = Re5/t・t²+2t−1 ⊂ Re4・t²−3・3t²−1 = Im3/t）の特定に機械 gcd を使用
aliases:
- THEOREM K7B (exact, 0700z): each of the 6 float boundaries of the C7 failure intervals of the k=7 model (enter 1.285447943, exit 1.318922190, enter 2.170120561, exit 2.200321031, enter 3.971526550, exit 4.161670571) is the UNIQUE root in its bracket (t* +- 1e-5 and +- 1e-3, Sturm, 6/6) of an explicit integer crossing polynomial P_i (deg 13-14) arising as the value crossing between the outside W-winner candidate and the horizontal value pair: B1 x2+x7 = 2x5, B2 H1+H7 = 2x7, B3 x5 = 3x4, B4 x6 = 3x7, B5 x4 = -3x7, B6 x1 = x7+2x6 (signs at t* recorded in the kit). Exact isolating intervals of width 2e-12 (rational bisection). Exact integer spot checks: at a rational inside spot W = D = 2|x_{vr}| holds as integer equality (6/6) and at an outside spot gap = D - W > 0 (6/6).
- THEOREM K7B-FACTORS (exact, 0700z): P_i factors as (elementary) * (mixed cofactor C_i), the boundary root lives in C_i (cofactor Sturm count 1 in bracket, 6/6). C1 deg 8, C2 deg 12, C3 deg 8, C4 deg 12, C5 deg 12, C6 deg 8 (coefficients in kit). No rational roots (6/6). C1, C3, C4, C5, C6 are EVEN in t (quartics/sextics in u = t^2). The u-quartics of B1, B3, B6 are IRREDUCIBLE over Q (rational root test + integer quadratic-factor search + Gauss), so t*^2 is algebraic of degree 4 at those boundaries. NEW PHENOMENON: unlike k=6 (sigma_6 = cot(pi/11), elementary), ALL k=7 boundaries are non-elementary (roots of mixed cofactors); P_6 contains the factor t^2-3 (the sqrt3 polynomial of COLLAPSE7) and P_2 contains t^2+2t-1 (root sqrt2-1 = cot(3pi/8)).
---

## 命題

k=7 モデル（m = p⁷u クラス・30 点・K2658）の予想 C7 における 3 つの
failure 区間の 6 境界 t* について、以下がすべて機械検証された
（整数・Fraction 演算のみ・`k7bounds.py`・出力 `k7bounds.json`）。

1. **交差構造の特定**: 各境界の直近で、区間の外側の W 勝者は値 rung の
   水平対ではない候補（対の x スパン、または B2 では band の y 窓スパン）、
   内側では水平対（値 2|x_{vr}|）。D 側の min は両側で水平対候補。
   境界は両者の値の交差であり、次の整数多項式等式の根である
   （t* での符号つき数値検証済み）:
   - B1 (enter 1.285447943): x₂ + x₇ = 2x₅（x₅ < 0）
   - B2 (exit 1.318922190): H₁ + H₇ = 2x₇（x₇ < 0）
   - B3 (enter 2.170120561): x₅ = 3x₄
   - B4 (exit 2.200321031): x₆ = 3x₇
   - B5 (enter 3.971526550): x₄ = −3x₇
   - B6 (exit 4.161670571): x₁ = x₇ + 2x₆（x₆ < 0）
2. **Sturm 認証**: 各交差多項式 P_i（次数 13–14）は (t*−1e-5, t*+1e-5)
   と (t*−1e-3, t*+1e-3) の両 bracket 内に実根をちょうど 1 つ持つ（6/6）。
   float 境界 t* は P_i の根（|P_i(t*)| はスケールに対して零）で、近傍に
   他の根はない。
3. **厳密分離区間**: 厳密有理二分法により各境界根の分離区間
   [lo, hi]（幅 2e-12・分数表記）を出力（6/6）。
4. **両側厳密スポット検査**: 境界の内側の有理点（t* ± 2e-6・同次化整数
   W/D）で W = D = 2|x_{vr}| が整数として厳密に成立（6/6・failure 確認）、
   外側の有理点で gap = D − W > 0 が整数として厳密に成立（6/6・非failure
   確認）。P_i の両側符号は failure 側と整合（6/6）。
5. **因子分解**: P_i = (初等因子)·(混合余因子 C_i)。境界根は C_i の根
   （C_i の bracket 内根数 1・6/6）。6/6 で有理根なし。B1/B3/B4/B5/B6 の
   C_i は t の偶多項式（u = t² の 4 次が B1/B3/B6、6 次が B4/B5）。
   B1/B3/B6 の u-四次式は ℚ 上既約（有理根テスト + ℤ 二次因子探索 +
   Gauss）→ t*² は次数 4 の代数的数。
6. **新現象（k=6 との対比）**: k=6 の境界は初等因子の根（σ₆ = cot(π/11)・
   K2657）だったが、k=7 の 6 境界はすべて混合余因子の根で**初等 cot 値で
   はない**。k-ladder で境界の代数的性格が初等から非初等に転換した初例。
   副次的: P₆ は COLLAPSE7 の √3 の多項式 t²−3 を因子に持つ。P₂ は
   t²+2t−1（√2−1 = cot(3π/8)）を因子に持つ。

これにより C7 の 9 特殊点（3 交換点 + 6 境界）はすべて厳密同定された
（交換点: cot(5π/24)・cot(3π/22)・cot(π/13) は K2658 §5 で厳密・境界:
本 item）。

## 対象範囲

- 対象: k=7 モデル（実 t > 1）の C7 の 6 境界。
- 主張のレベル: 各境界の同定（P_i の bracket 内唯一根・分離区間）と
  両側 1 点ずつの厳密 failure/非failure 構造確認まで。
- **含まない**: 「failure 集合 = 3 区間 + √3」という全称命題
  （全区間で他の全候補が 2|x_r| を上回ることの証明・k=6 の K2652/K2657
  型の全称機械証明は次課題 k7full）。

## 現在の根拠

- kit `research/experiments/k7-bounds-0700z-20261219/`
  （scripts/k7bounds.py・k7bounds_explore.py・outputs/k7bounds.json・
  proof.md・README.md・MANIFEST-sha256.txt）。
- 手順: (1) float 探索（k7bounds_explore.py）で各境界の内外の候補表
  （勝者対・束縛・値）を特定 → 交差等式を推定。(2) 交差多項式 P_i を
  モデル多項式から構成し、t* での近似的零を確認。(3) Sturm 根計数
  （bracket ±1e-5/±1e-3）・有理点での厳密符号・分離区間二分法。
  (4) WD_int による同次化整数 W/D で内外スポットの厳密検査。
  (5) 初等因子 gcd（pgcd・既知恒等式 3/3 で selftest）による因子分解
  と余因子抽出・有理根テスト・u-四次式の ℤ 二次因子探索。
- 決定性: k7bounds.json は fresh 2 回実行で byte 一致。

## 限界

- 境界を定める候補の特定は float 探索に基づくが、認証（P_i の根である
  こと・符号・スポット検査の三重整合）は厳密で float に依存しない。
  候補の取り違えは根の一致（1e-9）・符号の整合・スポットでの W/D 主張
  のいずれかで検出される。
- B2（y 窓スパン交差）は窓の構成員が t とともに変わりうるが、
  bracket 内では固定である（探索で確認・スポット検査がこれを検証）。
- B4/B5/B2 の C_i の既約性は未主張（次数 12・探索コスト）。
- C7 全体の全称証明（k7full）が次課題。k=8 予備調査も残る。
- check.py/build.py 未実施（repo checkout なし・慣例開示）。
  Lean 形式化未実施。verdicts 不消費。11×11 空盤 UNKNOWN 不変。
