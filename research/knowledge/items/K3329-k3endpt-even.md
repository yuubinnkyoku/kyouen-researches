---
id: K3329
title: "EQ-LOW-ENDPT（全称）: 偶 q0（≥4）の k=3 type d 類は K3328 の EQ-LOW-SPACE 13 形オープンコアのうち 8 端点形 (z,D_x,D_y) ∈ {(1,0,1),(2,0,1),(2,0,2),(1,0,2),(3,0,1),(3,0,2),(3,0,3),(−1,0,1)} をひとつも実現しない。必要条件群 LOW/ME-A/KEY/C1/C3/PAR/CONC/CEN/EQ-GAP2（ME-A は K3325 の master equation の偶 q0 再導出）と非有界族 U1（g₁=D_y）/U2（g₂=D_y）/U3（D_y=3,g₂=2）の閉形式 d(t) による手証明 + 有界部（g ≤ 12）の決定的機械全数（ME 整数解ちょうど 17 件・全滅）で証明。系: EQ-LOW のオープンコアは 13 形 → 5 kernel 形（4 形@q0=4 + 1 形@q0=6）に純化。census M ≤ 2e7 回帰: 141,946 類・端点 88,086 類で必要条件違反 0・D ∈ {4,5} は既知 10 類のみ"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
- parity
aliases:
- ME-EVEN (proved, universal): the endpoint-shape framework for even q0. With p = x-max, q = x-min, r the middle point (D_x = 0 forces distinct x), g1 = x_r - x_q, g2 = x_p - x_r, X = g1+g2, z = X - (y_p+y_q), D_y = y_r - min(y_p,y_q), d = |y_p - y_q|, the necessary conditions are LOW (X - z >= 2), ME-A: d*[X*D_y + g1(X-z)] = X*[D_y(D_y+X-z) - g1*g2] (radius elimination, independent re-derivation of K3325's master equation, parity-free), KEY: (g1-D_y)(g2-D_y) <= D_y(2D_y-z) =: K (ME-A's RHS >= 0), C1 (D_y <= g1), C3 (D_y - d <= g2), PAR (d >= 0 integer, d = X-z mod 2, y_q >= 1), CONC (d*g1 < D_y*X, strict concavity), CEN (center c = frac(X/2 + d(X-z)/(2X)) in (0,1), q0 = denom(c) even >= 4), EQ-GAP2 ((q0/2) | g1 and (q0/2) | g2, K3328). Case B (y_q > y_p) reduces to Case A by the mirror x -> -x (g1 <-> g2, mirrored class center (q0-w0x)/q0).
- EQ-LOW-ENDPT (proved, universal): no even-q0 (>= 4) k=3 type d class realizes any of the 8 endpoint shapes of the K3328 EQ-LOW-SPACE open core. Proof: S2 (2,0,1) and S5 (3,0,1) die on KEY immediately (K = 0 resp. -1 < the product of two factors >= 1 forced by EQ-GAP2's g >= 2); S1 (1,0,1) forces g1 = g2 = 2 hence d = 0 by ME-A, contradicting PAR (X - z = 3 odd); S8 (-1,0,1) has 5 KEY-bounded candidates, all dying on non-integer d or PAR; S3/S4/S6/S7 die on the U1/U2/U3 closed forms (e.g. U1: d = (D_y+t)(2D_y-z)/(2t+2D_y-z), S7 t=3 gives d=2 but y_q = 1/2 not integral) plus the machine exhaustion of the bounded part (g1,g2 <= D_y+K <= 12). Machine: GMAX=1e6 over all 8 shapes gives exactly 17 ME-integer solutions (each listed), 0 survivors; each dies on PAR (12), c = 0 (1), or c = 1/2 with denominator < 4 (6).
- COROLLARY (with K3328): EQ-LOW (D >= 4 on even q0) is now equivalent to excluding only the 5 kernel shapes: (-2,2,0), (-1,2,0), (-1,2,1), (-3,2,0) at q0 = 4 and (-3,3,0) at q0 = 6. D = 1 is fully excluded; D = 2 reduces to (-2,2,0)@q0=4; D = 3 to 4 shapes.
- E-EQ-LOW-ENDPT (finite census, deterministic, M <= 2e7, q0 2..48): 141,946 even-q0 classes (exact K3328 match), 88,086 of them endpoint (D_x = 0); meFail 0, condFail 0 (all necessary conditions hold on every real endpoint class - implementation cross-check); D >= 4 with D in {4,5} exactly the 10 known K3326 violators; minD per q0: 4:4, 6:4, 8:4, 10:5, 12:7, 14:8, 16:9. Sharpness (finite observation): the smallest realized endpoint shape at z=2 has D_y = 3 (M=425, D=4), i.e. exactly one step above the theorem's excluded band D_y in {1,2}; z=1 has D_y >= 10, z=3 has D_y >= 6, z=-1 has D_y >= 34 (M <= 2e7).
relations:
- type: depends_on
  target: K3328
  note: EQ-LOW-SPACE の 13 形オープンコアの定義と EQ-GAP2・EQ-CONF・L-CONC を継承。本項目で 8 端点形を排除し、コアは 5 kernel 形に
- type: depends_on
  target: K3325
  note: ENDPT の master equation ME を偶 q0 に再導出（ME-A・q0 偶奇不使用）。K3325 は奇 q0 帯の端点形排除
- type: depends_on
  target: K3326
  note: 偶 q0 レジーム・EQ-0/EQ-2・census 列挙ロジック（k3evenq0.js から逐語移植）を継承
- type: depends_on
  target: K3320
  note: D・z・D_x・D_y・L-CONC・Q3-C（q0 | 2g）の定義と補題を継承
- type: related
  target: K3327
  note: K3-RED-FINAL 決着後の EQ-LOW プログラム（K3328）の第 1 段階
artifacts:
- path: research/experiments/k3endpt-even-0330z-20261226/README.md
  role: experiment-report
  note: ME-EVEN フレームワーク・必要条件・手証明（閉形式表・17 件の ME 整数解全数リスト）・機械検証・鋭さ観測の全文書
- path: research/experiments/k3endpt-even-0330z-20261226/scripts/k3endpt_even.js
  role: computation
  note: 3 モード検証器（candidates: 8 形 × KEY+GMAX 全数・mecheck: 実在端点類への ME-A・全条件検証・census: K3328 回帰・決定的）
- path: research/experiments/k3endpt-even-0330z-20261226/outputs/candidates-1000000.json
  role: data
  note: 8 形すべて生存 0・ME 整数解 17 件の全明細
- path: research/experiments/k3endpt-even-0330z-20261226/outputs/mecheck-20000000-48.json
  role: data
  note: M ≤ 2e7・141,946 類・端点 88,086 類で meFail 0・condFail 0
- path: research/experiments/k3endpt-even-0330z-20261226/outputs/census-20000000-48.json
  role: data
  note: D ≥ 4・違反 10 類（K3326/K3328 と完全一致）・minD per q0
scope: EQ-LOW-ENDPT は全称定理（必要条件群と U1/U2/U3 閉形式は手証明、有界部 g ≤ 12 は決定的機械全数・ME 整数解 17 件の全数リスト付き）。mecheck/census は実装の独立数値確認で証明の代替ではない。EQ-LOW 自体は依然未証明の予想で、残り 5 kernel 形（4@q0=4 + 1@q0=6）の排除と同値。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: 手証明（S1/S2/S5/S8 の場合分け・U1/U2/U3 の閉形式と単調性・PAR/c の初等チェック）+ 決定的機械検証（candidates GMAX=1e6: 生存 0・別 cwd 再実行で byte-identical・mecheck M ≤ 2e7: 端点 88,086 類で必要条件違反 0・census: K3328 の 141,946 類・違反 10 類と厳密一致）+ 閉形式が予言する整数 d 解（S7 の 2 件）が機械表にちょうど現れる相互検証・決定的
---

# K3329: EQ-LOW の 8 端点形全称排除（ME-EVEN）

## 問い

K3328 は EQ-LOW（偶 q0 帯で D ≥ 4）を 13 形の open core に帰着させた。
そのうち 8 端点形（D_x = 0・全偶 q0）を ENDPT（K3325）の master
equation を偶 q0 に拡張してすべて排除し、コアを 5 kernel 形に純化する。

## ME-EVEN フレームワーク〔全称〕

D_x = 0 より p = x-max・q = x-min・r は中間点。g₁ = x_r−x_q・
g₂ = x_p−x_r・X = g₁+g₂・z = X−(y_p+y_q)・D_y = y_r−min(y_p,y_q) ≥ 1
（L-CONC）・d = |y_p−y_q|。Case B（y_q > y_p）は鏡映 x → −x で
Case A に帰着（g₁ ↔ g₂・鏡像類の中心は (q0−w0x)/q0）。必要条件:

- **LOW**: X−z = y_p+y_q ≥ 2
- **ME-A**: d·[X·D_y+g₁(X−z)] = X·[D_y(D_y+X−z)−g₁g₂]
  （K3325 と同一式の独立再導出・q0 偶奇不使用）
- **KEY**: (g₁−D_y)(g₂−D_y) ≤ K = D_y(2D_y−z)
- **C1**: D_y ≤ g₁・**C3**: D_y−d ≤ g₂
- **PAR**: d ≡ X−z (mod 2)・y_q ≥ 1・**CONC**: d·g₁ < D_y·X
- **CEN**: c = frac(X/2 + d(X−z)/(2X)) ∈ (0,1)・denom(c) = q0 偶 ≥ 4
- **EQ-GAP2**（K3328）: (q0/2) | g₁ かつ (q0/2) | g₂

## 手証明の骨子

- **S2 (2,0,1)・S5 (3,0,1)**: K = 0・−1。EQ-GAP2 で g₁,g₂ ≥ 2 なので
  両因子 ≥ 1 ⟹ 積 ≥ 1 > K。即死。
- **S1 (1,0,1)**: K = 1 ⟹ g₁ = g₂ = 2 ⟹ ME-A で d = 0 ⟹
  X−z = 3 奇と PAR 矛盾。
- **S8 (−1,0,1)**: KEY で g₁,g₂ ∈ {2,3,4} の 5 候補。全滅
  （非整数 d または PAR）。
- **S3/S4/S6/S7**: 非有界族 **U1**（g₁ = D_y）: d = (D_y+t)(2D_y−z)/(2t+2D_y−z)、
  **U2**（g₂ = D_y）: d = (s+D_y)·D_y(2D_y−z)/[(s+D_y)D_y+s(s+D_y−z)]、
  **U3**（D_y=3, g₂=2）: d = (s+2)(s+6)/(s²+2s+6)。各 t・s で
  非整数（単調性で d ∈ (0,1)・(1,2)・(3/2,2) などに閉じ込め）または
  整数でも y_q ∉ ℤ（S7 の d=2 は y_q = 1/2）。有界部（両因子 ≥ 1 なら
  g ≤ D_y+K ≤ 12）は機械全数。

## 機械検証（決定的）

- **candidates GMAX=10⁶**: 8 形すべて生存 0。ME 整数解は全体で
  ちょうど 17 件（S1:1・S3:3・S4:4・S6:2・S7:5・S8:2）で、全て
  PAR（12 件）・c = 0（1 件）・c = 1/2 で denom < 4（6 件）で死。
  別 cwd 再実行で byte-identical。クロスチェックで meInt カウンタの
  バグ（LOW 段階で死ぬペアを数える・S6 の (2,2) のみ）を発見・修正
  （手解析の閉形式が予言する S6 の解数 2 との不一致で発覚・修正後
  全形で手解析と厳密一致）。
- **mecheck M ≤ 2×10⁷**: 141,946 類中 端点 88,086 類で meFail 0・
  condFail 0（実在類がすべて必要条件を満たす実装検証・Case B の
  中心は鏡像類 (q0−w0x)/q0 と照合）。
- **census M ≤ 2×10⁷**: nclass = 141,946（K3328 と厳密一致）・
  D ≥ 4（違反 0）・D ≤ 5 は既知の 10 類のみ・minD per q0 一致
  （q0=4:4・6:4・8:4・10:5・12:7・14:8・16:9）。

## 主結果と鋭さ

> **EQ-LOW-ENDPT（全称）**: 偶 q0（≥4）の k=3 type d 類は 8 端点形を
> 実現しない。**系（K3328 と合わせて）**: EQ-LOW のオープンコアは
> 13 形 → **5 kernel 形**（(−2,2,0), (−1,2,0), (−1,2,1), (−3,2,0)@q0=4
> と (−3,3,0)@q0=6）。

境界の鋭さ（有限観測）: z=2 の実現最小端点形は D_y = 3（M=425・D=4）で
定理の排除帯（D_y ∈ {1,2}）の直上。z=1: D_y ≥ 10・z=3: D_y ≥ 6・
z=−1: D_y ≥ 34（M ≤ 2×10⁷）。

## エピステミック状態

EQ-LOW-ENDPT は全称定理: 必要条件群と U1/U2/U3 閉形式は手証明、
有界部は決定的機械全数（ME 整数解 17 件の全数リスト付き）。
mecheck/census は実装の独立数値確認で証明の代替ではない。
EQ-LOW 自体は依然未証明の予想で、残り 5 kernel 形の排除と同値。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。
