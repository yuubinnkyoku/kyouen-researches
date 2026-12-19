---
id: K2654
title: "命題 CC4/CC5（k=4/k=5 一致点の完全決定）: 有効直線上で W(t) = 2|H_i(t)| となる実点は k=4 でちょうど 10 個（すべて W-piece 内部・境界一致 0）・k=5 でちょうど 19 個（内部 18 + 境界 1 = σ₁ で W(σ₁) = 2H₁(σ₁)）。「一致点は区分境界」予想は k=4 で反例・k=5 は両型共存"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- machine-proof
- eps1
aliases:
- PROPOSITION CC4 (coincidence census for k=4, machine proof on the certified C4 map, 0440z): the set of points of the valid line where W(t) = 2*|H_i(t)| for some rung i is EXACTLY 10 points, ALL interior to W-pieces (0 boundary coincidences): t ~ 1.188342762796 (i=3,-), 1.310102508144 (i=4,+), 1.657456948201 (i=1,+), 1.702458769304 (i=4,-), 1.793604493335 (i=2,-), 2.760905632954 (i=3,-), 3.571935566626 (i=2,+), 3.829415531014 (i=4,-), 5.628764986623 (i=3,+), 7.179577995119 (i=4,+); squarefree minpoly degrees 6-8; NO recognition hits (none is sqrt3, 1+sqrt2, 2+sqrt3, sigma4, an O8 root, or any k=4/k=5 boundary or crossing-poly root); TWO of the ten (1.702458769304 and 7.179577995119, both i=4 with opposite signs) SHARE the squarefree polynomial [1,4,-28,-28,70,28,-28,-4,1] (degree 8, squarefree, no rational roots; irreducibility over Q not decided)
- PROPOSITION CC5 (coincidence census for k=5): EXACTLY 19 points = 18 interior + 1 BOUNDARY. Interior 18: t ~ 1.151794962096 (i=3,-, deg 6), 1.371696010786 (i=1,+), 1.379461840145 (i=4,+), 1.385718628816 (i=1,+), 1.551299413994 (i=1,+), 1.687822467917 (i=4,-), 1.765294306486 (i=5,+), 1.846228314671 (i=2,-), 2.183114536860 (i=5,-), 3.061291898849 (i=2,+), 3.089085069069 (i=3,-), 3.114008433085 (i=2,+), 3.363428362448 (i=2,+), 3.960121094473 (i=4,-), 4.935005084092 (i=3,+), 5.079985086087 (i=5,-, deg 9), 6.927069504882 (i=4,+), 8.190181093939 (i=5,+) (degrees 6-10, no recognition hits, no shared squarefree polys). The single boundary coincidence is sig1 = b13 ~ 1.496605762665 (the failure-interval-1 interior winner-alternation point, root of O8 with closed form (sqrt2-1)+sqrt(4-2*sqrt2), K2652) with W(sig1) = 2*H_1(sig1) (i=1, sign +, attributed identically from BOTH adjacent W-pieces 8 and 9, consistent with the winner tie x3 = x5 at sig1); brute at sig1 +- 1e-9 gives D = W on both sides (inside the failure region (a1,b1))
- STRUCTURAL CONTRAST k=3/4/5 (answers K2648's seed question "do coincidence points occur at piece boundaries?"): k=3 the unique point 2+sqrt3 IS a boundary; k=4 all 10 are interior (conjecture refuted); k=5 both types coexist, and the only boundary coincidence sits at the failure-region winner-alternation point sig1 where the tied winner value equals rung height 1 exactly
relations:
- type: depends_on
  target: K2653
  note: 同一機械（原子根分離・zone 分類）の系として census を決定。(★)₄/₅ の有理性除外が鋭敏であることの実証
- type: depends_on
  target: K2650
  note: C4 認証済み W/D 地図（22 W-piece への集約含む）
- type: depends_on
  target: K2652
  note: C5 認証済み W/D 地図。σ₁ の O8 根としての同定・閉形式・failure 区間内交代点としての性質は K2652 から継承
- type: related
  target: K2648
  note: k=3 の一致点 census CC3（唯一点 2+√3 は境界）の k=4/k=5 拡張。「一致点は区分境界か」の種予想への回答（k=4 で反例・k=5 は両型共存）
artifacts:
- path: research/experiments/star45-proof-0440z-20261219/scripts/star45.py
  role: proof
  note: census 本体（zone 分類: 内部 / 境界 gcd 同一根 / 別根は separate 厳密二分・隣接 W-piece 間で境界番号により重複排除・帰属は原子との gcd 共有根で認証）
- path: research/experiments/star45-proof-0440z-20261219/outputs/star4-report.json
  role: evidence
  note: CC4 の機械可読 census（zone・squarefree minpoly・帰属・認識・approx）
- path: research/experiments/star45-proof-0440z-20261219/outputs/star5-report.json
  role: evidence
  note: CC5 の機械可読 census（内部 18 + 境界 σ₁・at_wboundary=13）
- path: research/experiments/star45-proof-0440z-20261219/scripts/posstruct.py
  role: proof
  note: 追補（共有 poly の mod-p 既約証明書・Sturm 根配置・共役性の認証）・決定的
- path: research/experiments/star45-proof-0440z-20261219/outputs/posstruct-report.json
  role: evidence
  note: 既約性証明書（mod 3/7/13/17/23）・実根 census の機械可読形
- path: research/experiments/star45-proof-0440z-20261219/proof.md
  role: proof
  note: 主張・方法（同一根テスト・重複排除）・検証・結果表・k=3/4/5 構造比較・付録 A
---

## 命題

**CC4**: 有効直線上で W(t) = 2|H_i(t)| となる実点はちょうど
10 個。すべて W-piece 内部（'w' 境界一致 0 個）。帰属 (i, sign)
と squarefree minpoly は kit の表のとおり（次数 6–8・認識表
への一致なし）。2 点（t ≈ 1.7025・7.1796・とも i=4・符号逆）
が同一 squarefree 多項式 [1,4,−28,−28,70,28,−28,−4,1] を共有。

**CC5**: ちょうど 19 個 = 内部 18 + 境界 1。境界一致は σ₁
= b13（failure 区間 1 の内部勝者交代点・O8 の根・K2652）で
W(σ₁) = 2H₁(σ₁)。両側 W-piece 8/9 の両 w から同一帰属
（交代点での勝者 tie と整合）。

**構造比較（k=3/4/5）**: k=3 の唯一点 2+√3 は境界。k=4 の
10 点はすべて内部（「一致点は区分境界」予想の反例）。k=5 は
両型共存し、唯一の境界一致は failure 区間内の勝者交代点 σ₁
（tie した勝者値がちょうど rung 高さ 1 に一致）。

**共役対（付録 A.1）**: CC4 の 2 点（1.7025・7.1796・とも
i=4・符号逆）は同一の ℚ 上既約 8 次多項式
1 + 4t − 28t² − 28t³ + 70t⁴ + 28t⁵ − 28t⁶ − 4t⁷ + t⁸
の根（ℚ 共役・totally real・(1, ∞) の実根はちょうどこの
2 本）。i=0 を帰属にもつ一致点は k=4/k=5 に存在しない
（(P0)・K2653 付録 A.2）。

## 対象範囲

k=4/k=5 の有効直線（すべての W-piece 有効領域）の実点の完全
決定。有限実験ではなく、全原子根の厳密分類による閉形式のない
完全列挙（機械証明）。

## 現在の根拠

- 各 W-piece の原子 w ± 2H_i の全根を Sturm zone に隔離
  （OVERLAPS 監査空）。各 zone を (a) 境界 zone の外=内部、
  (b) 境界 zone と gcd 共有根=境界一致、(c) 重なるが別根=
  separate() 厳密二分で左右判定、に分類。
- 境界一致は隣接 W-piece 間で境界番号で重複排除。帰属 (i, sign)
  は原子との gcd 共有根で認証。
- σ₁ 独立確認: b13 zpoly 根での O8 数値 ≈ 2.3e-13・σ₁ ± 10⁻⁹
  の brute で両側 D = W。
- スポット brute 1002 点（k=5）・842 点（k=4）で map/star/pos
  全一致。決定的（レポート byte 一致 ×2）。

## 限界

- 認証済み walk state（K2650/K2652）に条件づく。
- minpoly 記録は zpoly の squarefree 部分（点の真の最小多項式は
  その因子上）。CC4 の 2 点の共有 poly は ℚ 上既約と確定済み
  （mod-p 証明書つき・付録 A.1）で 2 点は ℚ 共役。他の census
  点の minpoly の既約性は未判定。
- 一致点の「なぜ 10 個/19 個か」への一般則は未提出（k=6 での
  個数は未調査）。Lean 形式化未実施。check.py/build.py 未実施
  （repo checkout なし・慣例開示）。verdicts 不消費。
  11×11 空盤 UNKNOWN 不変。
