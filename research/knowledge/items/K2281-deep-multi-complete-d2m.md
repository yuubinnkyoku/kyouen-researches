---
id: K2281
title: "s0放物線モーメント曲線 深窓multi完全決定（d=2m・16標本点census）と 3-for-3 交換族 G/G2/H の代数（F/GB/GA/GC の統一）・マージμ-index予想 μ₁₅..μ₃₅"
kind: proposition
status: computed
date: 2026-12-13
topics: [s0-parabola-moment-curve, mu-spectrum, multi-exchange, value-model]
aliases: [deep-multi-complete-determination-d2m, G-family, G2-family, H-family, merged-mu-index-conjecture, theorem-P]
relations:
  - type: depends_on
    target: K2269
    note: "鏡映三角分解 Ê = T(k)∪T(2d−k)∪A（全称）: 深窓censusのpool側の正本"
  - type: depends_on
    target: K2278
    note: "μ₈..μ₁₄ モデルと census手順（C2と同一の単位交換BFS・cap以下完全列挙）を土台に使用"
  - type: extends
    target: K2278
    note: "μ₁₄ = 10m−40 より深い窓（cap = 模型μ₃₀以下）の完全決定。非干渉により μ₈..μ₁₄ 側は不変"
  - type: generalizes
    target: K2277
    note: "F(u) 族（定理W）は G(p,q,x) の x=1 特殊例 F(p,q)=G(p,q,1) に吸収"
  - type: generalizes
    target: K2279
    note: "GA = H(1;1)、GC = H(2;0)、GB_k = F(2) = G(2,1,1)（witness一致）: 3無限族が H/G に統一"
  - type: related
    target: K2280
    note: "命題O（F順序・(P,−c) 辞書式）は模型内部の順序として正当だが、F専用模型のμ₁₅..μ₂₅閉形式は G/G2/H と pool の介在を欠き真のμ-indexではない（本項のマージ表が置き換え）"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-deep-multi-1530z-20261213
    role: experiment-kit
    note: "census・族被覆・完全性検査・マージ閉形式・チェーン抽出のスクリプト8本と統合ログ・MANIFEST-sha256"
  - path: research/experiments/parabola-ddim-moment-curve-s0-deep-multi-1530z-20261213/output/all_checks.log
    role: data
    note: "X1/X2/X3 完全性検査（16標本点）・マージ表・チェーン・A1..A6 の統合実行ログ"
  - path: research/experiments/parabola-ddim-moment-curve-s0-deep-multi-1530z-20261213/scripts/exactness_check.py
    role: verifier
    note: "X1: BFS余分値⊆族、X2: 族値⊆観測（phantomなし）、X3: 正規witness到達可能性、の3検査"
---

# 定理P: 深窓multi完全決定（d=2m）

## 1. 対象と方法

d=2m 中間レジスタ（s₀ = m mod 4m）、正規候補 W = candidate(2m, m)、
A = W[0], H = A+m, B = A+4m。深窓を μ₁₄ = 10m−40 < v ≤ cap(m)
（cap = 模型μ₃₀、大mでは 14m−70）と定義し、W からの単位交換
（ブロック底 x → x−1 と ブロック頂 y → y+1、和保存・norm単調増）の
BFS で cap 以下の状態を完全列挙する（K2278 C2 と同一手順）。

標本点: m ∈ {13, 15, 19, 21, 25, 30, 33, 40, 50, 58, 64, 100, 150, 200, 250, 300}。
状態数は m ≥ 19 で一定 41。

## 2. 族の代数（proved・全称・A-自由）

- **G(p,q,x)**（x ≥ 1, p ≠ q ≥ 1, 2x+p+q < k）:
  remove {A, A+x, H−x−p−q}, add {A−p, A−q, H},
  inc = 2(x+p+q)(k−x) − 2pq。
  F(p,q) = G(p,q,1)。GB_k = F(2) = G(2,1,1)（witnessも一致）。
- **G2(p,q;x₁,x₂)**（1 ≤ x₁ < x₂, x₁+x₂+p+q+x₂ < k）:
  remove {A+x₁, A+x₂, H−x₁−x₂−p−q}, add {A−p, A−q, H},
  inc = p²+q²+k²−x₁²−x₂²−(k−x₁−x₂−p−q)²。
- **H(p;x₁)**（p ≥ 1, x₁ ≥ 0, 2x₁+p ≤ k, p+x₁ ≥ 2）:
  remove {A+x₁, A+k+1−p−x₁, B}, add {A−p, H, B+1},
  inc = p²+k²+4d+1−x₁²−(k+1−p−x₁)²。
  GA = H(1;1)（inc = 4d+2k = 10m）、GC = H(2;0)（inc = 4d+2k+4 = 10m+4）。

inc 恒等式は A に依存しない（Fraction 記号検証・`family_coverage.py` A1）、
witness は |X| = 2d・相異なる・和保存（A2・m ∈ {13,...,34} の全有効パラメータで機械検証）。

**非干渉（proved・全称）**: 新規値（G x≥2 / G2 / H から GA・GC を除く）の
最小値は G(1,2,2) = 10m−24、G2(1,2;1,2) = 12m−36、H(1;2) = 12m−6 で、
すべて μ₁₄ = 10m−40 を超える ⟹ μ₁..μ₁₄（K2278・K2279）は無影響。

## 3. census完全性（computed・16標本点）

各 m で (X1) BFS値から pool（Ê）と模型値（F/GA/GC/GB）を除いた余分値は
すべて G/G2/H 値、(X2) μ₁₄ 超 cap 以下の G/G2/H 非pool値はすべて BFS で
観測（値レベル phantom なし）、(X3) それらの正規 witness 状態はすべて
BFS 到達可能。よって cap 以下の真スペクトル =
Ê ∪ 模型値 ∪ G/G2/H 値 が厳密に成立（16点すべて PASS）。

m=13 の余分値 [116, 122, 128, 138, 142, 146, 148, 150] をはじめ、
全標本点の余分値はすべて族値で説明される（例: 116 = G(1,2,3)、
128 = G2(1,2;1,3)、150 = H(1;2) = G2(1,3;2,3)、366@30 = H(3;0)）。

**訂正記録**: 作業過程で「G(1,2,2) witness は m=13,15 で到達不能」という
暫定観測があったが、これは witness を F族放電リスト（census の wit 辞書・
キーは状態）への所属で検査した検査バグであった。BFS seen 集合で検査し直すと
全標本点で到達可能であり、値レベル・状態レベルの phantom は存在しない。
「構成可能性 ≠ 到達可能性」は本データでは支持されない（未公表のまま解消）。

## 4. マージμ-index（conjectured・m ≥ 33・16点検証）

真スペクトル（pool ∪ 模型 ∪ 族）の窓順序は m ≥ 33 で安定し:

| j | μ_j | 閉形式 | tag |
|---|-----|--------|-----|
| 15 | 10m−30 | pool（T(m) slice s=5, r=m−3） |
| 16 | 10m−24 | G(1,2,2) |
| 17 | 10m−20 | pool |
| 18 | 10m−16 | F(1,3) = G(1,3,1) |
| 19 | 10m−10 | pool |
| 20 | 10m | GA = H(1;1)（pool重複） |
| 21 | 10m+4 | GC = H(2;0) |
| 22 | 12m−60 | pool |
| 23 | 12m−48 | pool |
| 24 | 12m−40 | G(1,2,3) |
| 25 | 12m−36 | G2(1,2;1,2)（pool重複） |
| 26 | 12m−30 | G(1,3,2) |
| 27 | 12m−24 | F(2,3) = G(2,3,1)（pool重複） |
| 28 | 12m−20 | F(1,4) = G(1,4,1) |
| 29 | 12m−12 | pool |
| 30 | 12m−6 | H(1;2) |
| 31 | 12m−4 | pool |
| 32 | 12m | H(2;1)（pool重複） |
| 33 | 12m+6 | H(3;0) |
| 34 | 14m−84 | pool |
| 35 | 14m−70 | pool（= cap） |

F専用模型のμ₁₅..μ₂₅閉形式 [10m−30, 10m−20, 10m−16, 10m−10, 10m, 10m+4,
12m−60, 12m−48, 12m−36, 12m−24, 12m−20] は真スペクトルの部分集合だが、
G(1,2,2)=10m−24、G(1,2,3)=12m−40、G(1,3,2)=12m−30、H(1;2)=12m−6、
H(2;1)=12m、H(3;0)=12m+6、pool の 12m−12・12m−4 が介在するため
μ-index としては誤りだった。

## 5. チェーン構造（observed）

各族 witness への BFS チェーンは右側階段（H−1 → H−(x+p+q) を1歩ずつ、
左側は有界なダンス）で、長さは G: x+p+q、G2: x₁+x₂+p+q、H: p+x₁。
m = 58/64/100 でアフィン構造は一様（`chain_extract.py`）。
全称チェーン補題の明示と記号検証は今後課題。

## 6. 限界と今後

- マージμ-index の全称化には「cap 以下に他値なし」の構造定理が必要
  （状態数41の閉形式特徴づけが自然な路线）。
- μ₃₆以降（cap を上げた場合）のより深い族層と pool の交錯は未探査。
- 11×11 空盤は UNKNOWN のまま。check.py/build.py は実行していない
  （repo checkout なし・fast-lane慣例。generated 領域には触れていない）。
