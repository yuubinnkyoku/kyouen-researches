---
id: K2287
title: "s0放物線モーメント曲線 Ω族=V族同一性と統一族の全称構成チェーン（V(i,j;b,c)=Ω(b+c+j−i,b,c,i)・1,113,636チェーンでK2286未完の到達可能性を全称化・H(p;x₁)一般subsumption・Q(c)族・cap 20m m∈[33,100]連続68レジスタ完全被覆・μ₄₉..μ₅₃）"
kind: proposition
status: proved
date: 2026-12-13
topics: [s0-parabola-moment-curve, mu-spectrum, multi-exchange, value-model, exchange-graph]
aliases: [omega-family, omega-v-identity, constructive-chain-unification, q-family, cap-20m-completeness]
relations:
  - type: extends
    target: K2286
    note: "V族と Ω族の同一性 V(i,j;b,c)=Ω(b+c+j−i,b,c,i) を確立（VO9・inc・最終状態・g=j 全有効状態一致）。K2286 §8 の未完課題「構成チェーン（未作成）」「box外パラメータの全称到達可能性」を Ω 明示チェーン（VO3/VO3b: 1,113,636チェーン・chain条件付き全称）で完了、「H(p;x1)(p≥2)の状態identity」を値レベル全称で完了"
  - type: extends
    target: K2285
    note: "L′(p)=Ω(1,1,p−1,p) は同一族の独立再発見（K2285 が先行出版）。R(p)=Ω(0,−2,2,p) としての包含と K2285 公開 inc 式（8mp+2p²+12m−8）との m∈[13,120] 全点照合は本項が新規"
  - type: extends
    target: K2283
    note: "cap 20m 被覆を4標本から m∈[33,100] 連続68レジスタへ拡張（K2286 の10散布標本より密）。§5 open課題への追加回答"
  - type: depends_on
    target: K2282
    note: "Ω構成チェーンは Lemma C と同一の単位交換規則（ブロック底 x→x−1・頂 y→y+1）で全ステップ合法・正増分を検証"
  - type: depends_on
    target: K2281
    note: "G/G2/H 族・pool・模型値・census手順を土台に使用（VO5の説明スタック）"
  - type: related
    target: K2284
    note: "μ₄₉..μ₅₃ = 14m−8..14m+8 の position 安定は K2286 §6 block-sporadic モデル（s(m)=16(m−7) の歩行）と整合。本項は m=100 band inventory（112値=pool 19+family 93）で補完"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-omega-master-1950z-20261213
    role: experiment-kit
    note: "Ω族 verifier（VO1..VO9+VO3b）・L'/Q層verifier・探索5新規スクリプト+verbatim依存7本・ログ5本・MANIFEST-sha256"
  - path: research/experiments/parabola-ddim-moment-curve-s0-omega-master-1950z-20261213/scripts/omega_family_check.py
    role: verifier
    note: "VO1 inc恒等式+g一意性（A-自由・Fraction）/ VO2 witness妥当性 / VO3 構成チェーン794,376本（params≤8・m∈[13,120]）/ VO3b 319,260本（params≤16・m∈{33,58,100}）/ VO4 subsumption+K2285照合 / VO5 cap 20m 68レジスタ完全性 / VO5b cap 16m m∈[13,32] / VO6 cap単調性 / VO7 μ-index / VO8 non-dupドメイン / VO9 K2286 V族identity。ALL PASS・2回実行 byte-identical・キット内self-test同一出力"
---

# Ω族 = V族同一性と統一族の全称構成チェーン

## 1. 対象と主張

d = 2m レジスタ、W = candidate(2m, m) = [A, H−1] ∪ [H+1, B]
（A = min W, H = A+m, B = A+4m, 単一ホール H）。単位交換は
「ブロック底 x → x−1・ブロック頂 y → y+1」（和保存・正増分）。

**Ω(a,b,e,f)**（a ≥ 0, b ≠ 0, e ≥ 0, f ≥ 1）:
remove {A+a, A+m−b, A+4m−e} → add {A−f, A+m, A+4m+g}、
**g = a+f−b−e（和保存で強制される一意値）**、
**inc = 2m(4g+4e+b) + f² + g² − a² − b² − e²**（全称・A-自由）。

## 2. Ω = V identity（VO9・全称・本項の主成果）

並走 2050z レーンの V族（K2286）:

- V(i,j;b,c): 穴 {a, m−b, 4m−c}（a = b+c+j−i）・拡張 {−i, 4m+j}、
  inc = (8j+2b+8c)m + (i²+j²−a²−b²−c²)

**同一性: V(i,j;b,c) = Ω(b+c+j−i, b, c, i)**。
g = a+f−b−e = (b+c+j−i)+i−b−c = j が自動的に成立し、inc 式は
項ごとに一致、最終状態（石集合）も一致。機械検証 VO9:
m ∈ {13,25,33,50,58,64,100,125} × box (i,j ∈ [1,4], b ∈ [−2,8],
c ∈ [0,8]) の全有効状態（退化: remove点が石でない場合を除く）で
inc・g・最終状態が完全一致・0ミスマッチ。
K2286 の m=100 残余4値 V(1,1;1,1) = 18m−4・V(1,1;2,1) = 20m−12・
V(1,2;2,0) = 20m−8・V(2,1;2,1) = 20m−4 は本レーンが m ∈ [33,100]
全走査の第5層から独立に特定した R/S/T/U スライス
Ω(2,1,1,1)/Ω(3,2,1,1)/Ω(3,2,0,1)/Ω(2,2,1,2) と同一
（m ∈ [13,120] 全点値一致）。**独立2レーンが別の入口
（K2286: m=100 の残余4値 / 本項: m∈[33,100] 全走査の第5層）から
同一の統一族に到達した相互検証**。

## 3. 構成チェーン（proved・全称・K2286 §8 未完の完了）

K2286 は「構成チェーンは今回作成していない」「box外パラメータの
全称到達可能性」を今後課題とした。Ω の明示的構成チェーンが
これを全称に与える:

- left exit f + shift a（f+a 手）: A → A−f の階段、A+1 → A, …,
  A+a → A+a−1 の押し戻し
- hole staircase ±b（|b| 手）: b ≥ 1 では H−1 → H, H−2 → H−1, …
  （穴を左へ埋め右端を露出）、b ≤ −1 では H+1 → H, … （穴を右へ）
- right staircase e + climb g−1（e+g−1 手）: B−e+1 → B−e+2, … の
  階段と露出点の B+g までの上昇

**chain 条件: b ≥ 1 では a+b ≤ m−1、b ≤ −1 では |b|+e ≤ 3m−1**
（H族の妥当条件 2x₁+p ≤ k・K族の条件と正確に一致）。この条件下で
全ステップが合法・正増分・終点が族 witness と一致:
VO3: 794,376チェーン（params ≤ 8・m ∈ [13,120]）・
VO3b: 319,260チェーン（params ≤ 16・m ∈ {33,58,100}）・0エラー。

## 4. subsumption（VO4・0ミスマッチ・全称）

| 族 | Ωスライス | 出典 |
|---|---|---|
| H(p;x₁)（GA/GC含む） | Ω(x₁, p+x₁−1, 0, p) | K2281（**p一般の値一致は本項**・K2286はH(1;x₁)のみ） |
| K(p,c) | Ω(0, −c, 0, p) | K2283 |
| L(p) | Ω(1, 1, 0, p) | K2283 |
| M(p) | Ω(0, 1, p−2, p) | K2283 |
| L′(p) | Ω(1, 1, p−1, p) | K2285（同一族・独立再発見） |
| R(p) | Ω(0, −2, 2, p) | K2285（**包含は本項**） |
| Q(c) | Ω(0, −c, c, 1) | **本項の新族**: inc = 6mc+8m+2−2c²・Q(1) = 14m ∈ T(m) |
| R/S/T/U | Ω(2,1,1,1)/Ω(3,2,1,1)/Ω(3,2,0,1)/Ω(2,2,1,2) | 本項とK2286（同一・独立） |

K2285 公開 inc 式との m ∈ [13,120] × p ∈ [1,9] 全点照合 0 違反。
Q(2) = 20m−6 = R(1) は同値・同一 witness。Q(c) = V(1,1;−c,c) は
K2286 の検証 box（b ∈ [−2,8]）外の c > 2 では同レーン未検証。
**包含外**: G/G2（3石・左3個パターン）、J/N（4石交換）。

## 5. cap 20m 完全性（VO5・computed・連続68レジスタ）

census extras が pool ∪ 模型 ∪ G/G2/H ∪ J/K ∪ L/M/N ∪ L′/Q ∪
Ω(16)（params ≤ 16）に **m ∈ [33,100] の連続68レジスタ全点で吸収**
（unexplained = []・missing = []）。K2283/K2285 の4標本・K2286 の
10散布標本から連続区間へ拡張。cap 16m 側（VO5b, m ∈ [13,32]）は
m=22 のみ残余 422（4石パターン remove rel {0,1,3,9} →
add {−4,−3,−2,22}・Ω(29) にも非所属・観測記録）。

## 6. μ₄₉..μ₅₃ と non-dup ドメイン（computed）

- **μ₄₉..μ₅₃** = [14m−8, 14m−4, 14m, 14m+4, 14m+8]
  （H(2;2), J_1(2,1), H(3;1), K(1,1), H(4;0)）が m ∈ {58,64,100}
  で position 安定（K2286 §6 block-sporadic モデルと整合:
  偶数 m ≥ 52 と m ≥ 61 で成り立つ）。μ₅₄ で pool 挿入により
  NON-AFFINE 化。m=100 の band (14m−14, 20m] は 112値 =
  pool 19 + family 93（全タグ付きinventoryはログ）。
- **non-dup ドメイン**（VO8・m ∈ [33,120]）: 6新値が
  G/G2/pool/模型/J/K/L/M/N と重複しない m は L′(2) 61・Q(2) 48・
  R 64・S 47・T 49・U 43個。「m=58のみ」は4標本のアーティファクト
  （K2285 §4・K2286 §4 の coincidence-gap 機構と整合）。
- **cap 単調性**（VO6・observed）: m ∈ {50,58,64}・C ∈ {16m,20m}
  で cap C と C+4m の値集合（≤C）が完全一致。

## 7. エピステミック状態と限界

- **Ω族の代数（inc恒等式・g一意性・witness妥当性・構成チェーン
  合法性・subsumption・Ω=V identity）: proved**（全称・A-自由
  Fraction 記号検証 + 1,113,636チェーン box シミュレーション）。
  Ω=V identity はパラメータ変換の代数的恒等式（全称）+ 有限box
  での機械照合。
- **cap 20m 完全性（VO5）: computed**（m ∈ [33,100]・有限完全列挙。
  全 m での成立は有限検証による外挿）。
- **μ₄₉..μ₅₃ 安定: computed**（3点・K2286 の11標本 block-sporadic
  モデルがより広い検証）。**cap 単調性: observed**。
- cap 20m 到達可能状態集合の閉形式特徴づけ（Theorem Q の cap 20m
  版）は依然 open。Ω 全パラメータでの値集合の構造（重複・間隔・
  μ-indexへの影響範囲）は未整理。J/N の4穴一般化族（「W族」・
  K2286 §8）も未着手。
- 11×11 空盤は UNKNOWN のまま。check.py/build.py 未実行
  （repo checkout なし・fast-lane 慣例。generated 領域には不接触）。
