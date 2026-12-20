---
id: K2732
title: "コア 62 の構成的導出 [COMPUTED k=8..15 両窓]: mid spot (純粋) におけるコア達成部分集合 (onlyM/onlyP 7 形式・計 62) は「(1) 形式の符号付き原子差を実現する恒等式ペア (argmax/argmin 2 点) を全ペア走査 + (2) 残り 3 点の branch 座標が厳密に窓内範囲内 (窓内順序一定・K2729 補題より mid spot 判定で十分) + (3) 恒等式 branch が開区間窓全域で支配 (gap > 0) または uv 恒等式 (両 branch 同一恒等式・gap ≡ 0 の場合は『他 branch も恒等式なら達成』の例外条件)」の構成的完全列挙で過不足なく導出され、raw 全列挙 (achieveLight mid spot・C(4k+2,5) 完全) と全 16 (k,窓) で完全一致 (constructed = observed = 62・全形式一致)。**θ₀ 端点 degeneracy**: コア部分集合の支配 gap は窓の開区間で正だが閉端点 θ₀ でちょうど 0 (R 族 degeneracy: θ₀ で g{X−2} = '1'・両 branch 同値・K2729 の θ₀ 値クラスと整合)。grid 支配判定は両端点を除外 (g = 1..NGRID−1) する必要がある。**構成パターンの k 普遍性 [COMPUTED]** (patnorm.js): 相対 rung 記法 (R = K − rung・R0 = 窓端点を含む最上位 rung) と X = 2K 相対形式名に正規化した恒等式ペアパターン (形式・branch・ペア rung・pass 数・uv 数) は k=8..15 両窓で完全同一 (ep−・ep+ 各 26 行・全 (k,窓) で allSame = true)。cand 数 (範囲内候補 3 点組) は k 依存 (+2g{X−2}: 18 (k=8) → 32 (k=15)) だが支配条件が中位 rung の候補を弾くため pass 数は不変 → 62 定数性の構成的説明 (K2729 から継続の未解決「コア 62 の定数性の組合せ論的説明」への回答)。**62 の内訳 (uv 重複除去で導出)**: +2g{X−2}: 4+4−2 = 6・+g{X−4}+g{X}: 10×4−6 = 34・−f{X−10}+g{X}: 1×4 = 4・−f{X−6}+g{X−2}: 1×4 = 4・−f{X−4}+f{X}: 1×4 = 4・−f{X−4}+g{X−4}: 4×4−8 = 8・+f{X−4}+g{X−4}: 1×4−2 = 2 → 合計 62 ✓。決定性: outputs/inv4-results.json 2 回実行 byte 一致"
kind: computation
status: computed
aliases: []
topics:
- core-62
- constructive-derivation
- identity-pair
- dominance-gap
- theta0-degeneracy
- rung-notation
- k-universality
- branch-identity
- window-involution
- conditional-forms
relations:
- type: depends_on
  target: K2685
  note: 窓領域 (ep− = (π/(4k−3), π/(4k−4))・ep+ = (π/(4k−4), π/(4k−5)))・pin 形式・原子 trig 正規化 (N^k·√2 共通因子) は定理 QG の構成を使用
- type: depends_on
  target: K2701
  note: GEN-K-ATOMID の有限形式宇宙 (support≤2・係数 {±1,±2})。構成列挙・raw 列挙ともこの宇宙で実施
- type: extends
  target: K2731
  note: K2731 が確立したコア 62 定数性・branch identity 機構の構成的導出。恒等式 branch の開区間窓全域支配 (= K2731 の達成区間 [[0,1]]) を構成条件として前向きに列挙し、raw 全列挙と完全一致
- type: extends
  target: K2729
  note: K2729 から継続の未解決「コア 62 の定数性の組合せ論的説明」に回答: 構成パターンが相対 rung 記法で k 普遍 (pass 数不変・cand 数は k 依存だが支配条件が中位 rung を弾く)。θ₀ 端点 degeneracy は K2729 の θ₀ 値クラスと整合
- type: related
  target: K2728
  note: FAMDEBUT ATLAS の 7 形式窓依存 involution のコア達成部分集合族の生成機構を構成規則として特定
---

## 概要

K2731 は mid spot (純粋 spot) のコア達成部分集合が全 (k, 窓) で計数 62
の定数であること (K2729 successor 計数と同一) と、全達成部分集合が
branch identity (su ≡ formTrig または sv ≡ formTrig) であることを
確立した。本項はその**前向きの構成的導出**を与える: 62 個のコア部分
集合が「恒等式ペア + 範囲内候補 3 点 + 開区間窓全域支配 (uv 例外)」
の構成規則で過不足なく列挙できることを、raw 全列挙との完全一致で
検証した (inv4.js・k=8..15 両窓・全 16 点で constructed = observed
= 62・allMatch = true・全形式一致)。

## 構成規則

コア達成部分集合 (5 点組 {p1..p5}) は次の 3 条件で構成される:

1. **恒等式ペア**: 形式 F の符号付き原子差を branch 座標の恒等式として
   実現する 2 点 (argmax 点・argmin 点) を全ペアから走査する。ペアの
   branch (u または v) が恒等式 branch、もう一方が相手 branch。
2. **範囲内候補**: 残り 3 点は相手 branch 座標が窓内で厳密に範囲内
   (窓内で点の順序は一定・K2729 補題より mid spot での判定で十分)。
3. **開区間窓全域支配**: 恒等式 branch が窓の**開区間**全域で
   max(su, sv) を支配 (gap > 0)、または uv 恒等式 (両 branch が同一
   恒等式・gap ≡ 0) の場合は「相手 branch も恒等式なら達成」の例外
   条件を課す。

## 構造的発見

- **θ₀ 端点 degeneracy**: コア部分集合の支配 gap は開区間で正だが、
  閉端点 θ₀ でちょうど 0 になる (R 族 degeneracy: θ₀ では
  g{X−2} 原子が定数 '1' に落ち、両 branch が同値)。これは K2729 の
  θ₀ 値クラス (端点で形式値が縮退) と整合する。grid による支配判定は
  両端点を除外 (g = 1..NGRID−1) しないと偽陰性が出る。
- **uv 例外**: 両 branch が同一恒等式の部分集合は支配 gap が恒等的に
  0 なので、条件 3 の例外として「他 branch も恒等式なら達成」を課す。
  これを入れないと +2g{X−2} や −f{X−4}+g{X−4} の uv 由来の達成が
  漏れる。
- **構成パターンの k 普遍性**: 恒等式ペアのパターン (どの形式のどの
  branch がどの相対 rung のペアで何個 pass し何個 uv か) は相対 rung
  記法 (R = K − rung) で正規化すると k=8..15 両窓で完全同一
  (ep−: +2g{X−2} 2 ペア (R1p3,R1p0)/(R1p2,R1p1) 各 pass 4・uv 2 →
  6、+g{X−4}+g{X} 4 ペア各 pass 10・uv 3 → 34、−f{X−10}+g{X}・
  −f{X−6}+g{X−2}・−f{X−4}+f{X} 各 4 ペア pass 1 → 各 4、
  −f{X−4}+g{X−4} 4 ペア pass 4・uv 4 → 8、+f{X−4}+g{X−4} 4 ペア
  pass 1・uv 1 → 2。ep+ は f/g を交代させた鏡像 26 行)。
- **cand 数と pass 数の分離**: 範囲内候補 3 点組の数 (cand) は k 依存
  (+2g{X−2}: 18 (k=8) → 32 (k=15)) だが、支配条件が中位 rung の
  候補を弾くため pass 数は k 非依存。これが 62 定数性の構成的説明
  である (K2729 から継続の未解決事項への回答)。

## 検証方法と決定性

- inv4.js: 構成列挙 (恒等式ペア全走査 × 範囲内候補全組 × 開区間
  grid 支配判定) と raw 全列挙 (achieveLight mid spot) を同一
  モデル (model.js・sha256 56eaf81d…) で対照。全 16 (k,窓) で
  constructed = observed = 62・allMatch = true・全形式一致。
  outputs/inv4-results.json は 2 回実行で byte 一致
  (sha256 7c78fad1…)。
- patnorm.js: outputs/inv4-results.json から pass>0 の恒等式ペアを
  相対 rung 記法・X 相対形式名で正規化し、全 (k,窓) で同一パターン
  (26 行) であることを機械検証 (allSame = true・exit 0)。

## 意義と接続

- K2731 の branch identity 機構 (逆方向の分類) に対し、本項は前向き
  の生成規則を与える。両者の一致は機構の完全性を示す。
- 構成規則は列挙の事前フィルタとして使える: 達成部分集合を列挙する
  際、恒等式ペア (各形式 2〜4 ペア) と範囲内候補だけを走査すれば
  C(4k+2,5) 完全列挙を回避できる。11×11 長期レーンの達成判定
  高速化への接続候補。
- 汚染部分集合 (境界近傍のみで達成) は同じ branch identity だが支配
  区間が真部分区間 (K2731)。本構成規則の条件 3 を「区間が spot を
  含む」に緩めると汚染部分集合の構成的導出になるはずだが、これは
  今回検証していない (次課題)。

## 未解決・次課題

- 構成規則の k ≥ 16 延長と全称化 (現状は k=8..15 の有限計算。
  相対 rung パターンの k 普遍性は全 k で成立すると予想されるが
  未証明)。
- 汚染部分集合の構成的導出 (条件 3 を spot 含有に緩めた場合の
  完全性)。
- 支配 gap の閉形式 (θ₀ degeneracy を除く窓内での gap の最小値の
  明示式) と、K2731 の支配区間境界 w* との関係。
