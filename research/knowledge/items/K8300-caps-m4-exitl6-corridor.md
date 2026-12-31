---
id: K8300
title: "CAPS クロス除数問題 m=4 行: d=2 側 L(6)=(6,1) は初の非多項式則退出、回廊 3v−13 ≤ e(v) ≤ 3v 両端タイト (e(2)=6=3v, e(200)=587=3v−13、定理EXITL6-C)"
kind: proposition
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, exit-corridor]
relations:
  - extends K8287
  - extends K8292
  - extends K8295
  - extends K8296
  - extends K8297
  - extends K8298
  - extends K8299
artifacts:
  - research/experiments/caps-m4row-exitL6-20261231/README.md
  - research/experiments/caps-m4row-exitL6-20261231/scripts/verify_exitL6_corridor.py
  - research/experiments/caps-m4row-exitL6-20261231/output/exitL6_verification.json
  - research/experiments/caps-m4row-exitL6-20261231/MANIFEST.sha256
scope: |
  全称 (grade: universal, 手証明 + 機械対照): 定理EXITL6-C — L(6)=(6,1) は
  t ≥ 4, w ≥ 4 で (i) V(t,v) ≤ 0 ∀t ≥ 3v+1, v ≥ 2、(ii) V(3v−13,v) ≥ 17
  ∀v ≥ 6、(iii) 系として e(v) := max{t ≥ 4: V ≥ 1} は有限で
  **3v−13 ≤ e(v) ≤ 3v ∀v ≥ 6** (回廊、両端達成: e(2)=6=3v、
  e(200)=587=3v−13 厳密)。**m=4 家族で初の非多項式則退出**: 生閉形式は
  初の3基底レベル形状 V = 17+4C(N−4,t)+2(t−1)C(N−4,t−1)−2C(N−1,t)
  −(t−6)C(N−1,t−1)−2C(N−6,t)−(t−1)C(N−6,t−1)、各レベルの主釣り合い
  O(v⁵) 項が 2−1−1=0 で厳密相殺し多項式則が消える。有理 Pascal 形
  V·D* = C(N−6,t−1)·NumL6+17·D*、D* = t(tv)(tv−1)(tv−2)(tv−3)(tv−4)、
  NumL6 は t の7次式 (t⁷ 係数 −(v⁴+8v³+10v²+5v+1) < 0 ∀v ≥ 1)。
  証明: (i) 8層負カスケード E_k(v) := ΔᵏNumL6(3v+1,v) < 0 for k=0..7,
  全 v ≥ 2 (scale bound nb ≤ 356) + 帰納恒等式 Δᵏ(t+1)=Δᵏ(t)+Δᵏ⁺¹(t)
  による降下 (Δ⁷ = −5040(v⁴+8v³+10v²+5v+1) < 0 から NumL6 < 0 on
  [3v+1,∞)) + 符号移転鎖 C(N−6,t−1) > 17·D* (Pascal ステップ (tv−5)/t、
  D* ステップ (t+1)(t+2)⁵/t⁶、組立 H(t) = (2t−5)t⁵−(t+1)(t+2)⁵ ≥ 0
  for t ≥ 25 nb=492、基底: v ∈ [6,60] 厳密 grid、v ≥ 61 は粗評価
  C ≥ v^{3v} > 69632v¹¹ ≥ 17D*、v ∈ {2..5} は [3v+1,25] 直接走査 + t=25
  基底)。(ii) 端点多項式 P(v) = NumL6(3v−13,v) (9次・先頭 +93798、
  positive_forall_ge from 6 nb=24991) ⟹ V·D* = C·P+17D* ≥ 17D* ⟹ V ≥ 17。
  観察 (grade: observation): δ(v) := 3v−e(v) ∈ [0,13] for v ≤ 1000 厳密、
  δ=13 at v ∈ {200,500,1000} (安定化候補・未証明)、δ ヒストグラム
  v=2..200 は {…,11:22, 12:64, 13:79} で 13 支配的。below-set 単一区間
  [4,e(v)] は v ≤ 60・t ≤ 500 (grade: finite、全称化は残課題・NumL6
  単峰性 5層正カスケード必要)。
  構造的意義: K8296〜K8298 の主釣り合いルール (線形/二次退出則) は
  O(v⁵) 釣り合いが残る形状に限る、という適用範囲の限定が L(6) で
  構造的に確定。L(7)=(7,1) にも 2−1−1 型相殺が期待され手法の直接
  流用候補 (次標的)。
  スコープ外: t=3、行内位置、11×11 判定、ゲーム勝敗、w=3、q ≤ 3、
  d=1/d ≥ 3 側、L(7) 退出境界、δ=13 安定化の全称証明、
  below-set 単一区間の全称化、K8287 残課題①④。
evidence: |
  検証器 verify_exitL6_corridor.py (標準ライブラリのみ、fail-closed、
  1.9秒): G1 engine回帰+生3レベル形式一致 (t=4..35×w=4..24) 1,344 /
  G2 補題P_L6 (Pascal恒等式 grid t=7..40×w=4..15 厳密整数 + NumL6
  7次閉形式 + t⁷ 先頭符号 + Δ⁷ 定数) 1,070 / G3 負カスケード (E_k 恒等式
  + negative_forall_ge nb≤356 + 直接 grid v≤500 + 帰納ステップ恒等式 +
  カスケード対照) 21,175 / G4 符号移転鎖 (Pascal/D*/組立ステップ + H(t)
  nb=492 + 基底3分類 grid/粗評価/直接走査 + tail 対照) 20,392 / G5 下側
  端点 (P(v) nb=24991 + grid v≤3000 + V grid) 3,146 / G6 組立 (e(v) 厳密
  v=2..200 二分探索 + 回廊全 v + タイトさ e(2)=6/e(200)=587 + 単一区間
  v≤60 + engine end-to-end + B-level) 5,900。
  計 53,027 チェック・0 失敗・ALL GATES PASS。
  半直線符号判定は neg_bound/positive_forall_ge (浮動小数点なし)。
  check.py / build.py は未実行 (PC 到達不可)。
---

# K8300: CAPS m=4 行 L(6)=(6,1) の退出は初の非多項式則、回廊 3v−13 ≤ e ≤ 3v

d=2 側6図形目。**L(6) で m=4 家族初の「多項式則でない退出」**。

## 定理EXITL6-C (全称)

(i) V ≤ 0 ∀t ≥ 3v+1 (8層負カスケード + 符号移転鎖)、(ii) V ≥ 17 at t=3v−13 ∀v ≥ 6 (9次端点多項式)、(iii) **3v−13 ≤ e(v) ≤ 3v ∀v ≥ 6**、両端タイト (e(2)=6=3v、e(200)=587=3v−13)。

## 構造: 2−1−1 相殺

生閉形式は初の3基底レベル形状 (N−1/N−4/N−6)。各レベルの主釣り合い O(v⁵) が 2−1−1=0 で厳密相殺し、NumL6 (t の7次) の先頭は O(v⁴)。よって退出は多項式則でなく 3v−δ(v)、δ は有界 (v ≤ 1000 で [0,13])。K8296〜K8298 の主釣り合いルールの適用範囲が構造的に確定した。

## 残課題への接続

- L(7)=(7,1): 同アーキテクチャ (NumL7 回廊) の直接次標的。
- δ=13 安定化の全称証明 (観察grade からの昇格候補)。
- below-set 単一区間の全称化: NumL6 の [4,3v−13] 単峰性、5層正カスケードが必要。
- K8287 残課題① (候補集合十分性、d=2 側部品が揃った): 宣言推奨。
