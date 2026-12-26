---
id: K3398
title: "DX4-NOGAP2（全称）: q0=4・k=3 で D_x=4 ⟹ x-gap は (4,4) または (4,b≥4)（最小 x-gap = 4・gap-2 x ペアなし ⟹ gap-8 A ペアなし）。対偶で gap-8 A ペアを持つ q0=4・k=3 クラスは D_x ≠ 4。鍵は INERT-FREE-PAIR（K3330 INERT-FREE のペア一般化: 不活性部分 c = ∏q^{h_q} は任意の 2 クラス点の A-gap を割り切る）で、D_x = h の仮定なしに gap-8 ペアから M ∈ {p⁵,p⁶,pq²} が従い、P56-DEATH + PQ2-FORM で族に強制、族は X = 2max(|tn+1|,|tn|) ≥ 8・ペア間 x 差 {2, 2(tn+1), 2tn} から D_x = 4 を持たない（4|tn で全候補矛盾）。q0=4 の D ∈ {4,5} kernel 側は D_x ∈ {2,4} に既に純化済みで、D_x=2 は FAM-KILL-D11 で D ≥ 11、D_x=4 は本項目で gap-16 領域 (4,4)/(4,b) に限定され、D ≤ 5 分類は端点形 + gap-16 方程式に帰着"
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
- DX4-NOGAP2 (proved, universal): at q0 = 4, k = 3, D_x = 4 forces the sorted x-gaps to be (4,4) or (4, b >= 4), i.e. the minimum x-gap is 4 and there is NO gap-2 x-pair (hence no gap-8 A-pair). Contrapositive: a q0 = 4 k = 3 class with a gap-8 A-pair has D_x != 4 (machine histogram over the pq^2 family: D_x in {0, 2} or > 10, dx4 = 0 in 452,999 classes). Proof: (1) EQ-GAP2 (K3328) gives even x-gaps a <= b with a, b >= 2; EQ-CONF gives x_p - x_q in {X, a, b, 0, -a, -b, -X}; solving D_x = X - (x_p - x_q) = 4, i.e. x_p - x_q = a + b - 4, leaves exactly (a,b) = (2,4) (diff = a = 2, p,q on the gap-2 pair), (2,2) (diff = 0, p = q, X = 4, both gaps are 2), (4,4) and (4, b >= 6) (diff = a resp. b, min gap 4); the mixed cases 2a+b = 4, a+2b = 4, 2(a+b) = 4 die on even gaps. (2) (2,4)/(2,2) carry a gap-2 x-pair, i.e. some two class points at A-gap q0*2 = 8. (3) INERT-FREE-PAIR (pair-generalized form of K3330's INERT-FREE, proved here): each inert prime q | M with v_q(M) = 2h_q satisfies q^h_q | z for EVERY class point z (q | N(z) forces q | z for inert q, and v_q(N(z)) = 2 v_q(z)), so the odd inert part c = prod q^h_q divides the A-gap of ANY two class points; a gap-8 pair gives c | 8, c odd, so c = 1 and M is all-split. (4) FORM-REDUCTION (K3330): all-split plus class points A odd, S = 0 mod 4 (so M = 1 or 9 mod 16, every non-axis pair good) plus k = 3 gives prod (e_p + 1) in {6, 7}, i.e. M in {p^5, p^6, p*q^2}; the D_x = 2 hypothesis in K3330 was used only to produce the gap-8 pair, which we already have. (5) P56-DEATH (K3331) kills p^5/p^6. (6) PQ2-FORM + FAM-PARITY (K3395) force the family {|r|,|s|} = {2,t}, q = t^2+4, |2m +- tn| = 2 with 4 | n. (7) The family has no D_x = 4 class: pairwise x-diffs {2, 2(tn+1), 2tn}, X = 2 max(|tn+1|, |tn|) >= 8 (4 | tn, tn != 0); D_x = 4 means x_p - x_q = X - 4, but for tn > 0 the candidate 2tn - 2 is not in {0, +-2, +-2tn, +-2(tn+1)} (each equation forces tn in {0,1,2} or 4tn in {0,2}, contradicting 4 | tn), for tn < 0 (v = |tn| >= 4) the candidate 2v - 4 is not in {0, +-2, +-2(v-1), +-2v} (forces v in {1,2,3} or 4v in {4,6}), and p = q gives D_x = X = 4 < 8. Contradiction kills (2,4)/(2,2); the survivors (4,4)/(4,b) have min x-gap 4. Machine: dx4hist.js hist, 452,999 family k=3 classes (t <= 301 odd, |n| <= 6000, 4 | n), dx4Count = 0, histogram {0: 2999, 2: 3001, >10: 446999}; gaps mode over even gap pairs a <= b <= 60 and the 7 EQ-CONF candidate diffs: exactly 31 solutions, gap-2 cases exactly {(2,2), (2,4)}, all others a = 4.
- INERT-FREE-PAIR (proved, universal, pair generalization of K3330 INERT-FREE): for a class with representative points z_i (N(z_i) = M), every inert prime q | M with v_q(M) = 2h_q satisfies q^h_q | z_i for every class point (q | N(z) forces q | z in Z[i] for inert q = 3 mod 4, and v_q(N(z)) = 2 v_q(z) gives exactly h_q), hence the odd inert part c = prod q^h_q divides z_i - z_j and in particular the A-gap |A_i - A_j| of ANY two class points. Consequently ANY class (any q0, any k) with two class points at A-gap 8 has c | 8, i.e. c = 1, M all-split - the D_x = h hypothesis of K3330's INERT-FREE is not needed. Same argument applies to any even A-gap G: c | G.
- DLEQ5-Q4-REDUCTION (corollary, proved): at q0 = 4 the kernel side of D <= 5 reduces to D_x in {2, 4} (EQ-LEQ5: D_x in {0, a, b, X} with even gaps >= 2; D_x = X <= 5 with X = a + b >= 4 gives X = 4, the (2,2) case killed by DX4-NOGAP2); D_x = 2 is dead for D <= 10 by FAM-KILL-D11 (K3395 corollary, D = -z >= 11); D_x = 4 forces gaps (4,4)/(4, b >= 4) with X >= 8, |X - T| <= 1, D_y <= 1 (this item). So the D in {4,5} classification at q0 = 4 reduces to the endpoint side (D_x = 0; K3329 killed D <= 3, the census violator (2,0,3) at M = 425 is a B2 endpoint shape) and the gap-16 kernel region, where the same INERT-FREE-PAIR chain gives c | 16, c = 1, M in {p^5, p^6, p*q^2}, but the pq^2 gap-16 equations |s(ms+nr)| = 8 have the two families |s| in {2,4} and require a new analysis (next session).
relations:
- type: depends_on
  target: K3328
  note: EQ-GAP2（q0=4 で 2|g・a,b ≥ 2 偶）と EQ-CONF（7 候補差）と EQ-LEQ5（D ≤ 5 の kernel 側純化）を継承
- type: depends_on
  target: K3330
  note: INERT-FREE をペア一般化（INERT-FREE-PAIR: c は任意の 2 点の A-gap を割る・D_x = h 仮定不要）して FORM-REDUCTION を gap-8 ペア存在のみから発火
- type: depends_on
  target: K3331
  note: P56-DEATH（p⁵/p⁶ は gap-8 なし）で pq² に強制
- type: depends_on
  target: K3395
  note: PQ2-FORM（gap-8 ⟹ 族）・FAM-PARITY（4|n）・族の閉形式点（ペア間 x 差・X = 2max）を継承し、族の D_x = 4 非存在を導出。FAM-KILL-D11 と合わせて q0=4 の D ≤ 5 kernel 側を D_x = 4 の gap-16 領域に純化
artifacts:
- path: research/experiments/k3dx4nogap2-0755z-20261226/README.md
  role: experiment-report
  note: DX4-NOGAP2 の全文書（gap 場合分け表・INERT-FREE-PAIR の証明・族の D_x=4 非存在の 3 場合分け・D ≤ 5 分類への帰着・検証体制表）
- path: research/experiments/k3dx4nogap2-0755z-20261226/scripts/dx4hist.js
  role: computation
  note: 3 モード検証器（hist: 族の D_x ヒストグラム・gaps: D_x=4 の gap 場合分け全列挙・famdx4: dx4=0 の表明モード）
- path: research/experiments/k3dx4nogap2-0755z-20261226/outputs/dx4hist-301-6000.json
  role: data
  note: hist 結果（452,999 類・dx4Count = 0・ヒストグラム {0: 2999, 2: 3001, >10: 446999}）
- path: research/experiments/k3dx4nogap2-0755z-20261226/outputs/dx4gaps-60.json
  role: data
  note: gaps 結果（31 解・gap2 = {(2,2),(2,4)}・他は全て a=4）
scope: DX4-NOGAP2・INERT-FREE-PAIR は手証明（初等・全称）。DLEQ5-Q4-REDUCTION は既存結果（EQ-LEQ5・FAM-KILL-D11・本項目）の合成系。機械検証は決定的（hist/gaps とも別 cwd 再実行で byte-identical・stdlib のみ）。族の閉形式点は K3395 キット famshape.js と同一ロジック。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: 手証明（gap 場合分け: a+b−4 の 7 候照合・INERT-FREE-PAIR: 不活性 q の Z[i] における整除と付値・族の D_x=4 非存在: 4|tn のもと 3 場合分け）+ 決定的機械検証（hist: 452,999 類 dx4Count = 0・gaps: 31 解の完全分類・famdx4: exit 0・決定性: 別 cwd 再実行 byte-identical）
---

# K3398: D_x = 4 は gap-8 ペアを運ばない（q0 = 4）

## 動機

EQ-LOW（K3328〜K3395 の合成で D ≥ 4 確定）の次の目標は D ∈ {4,5} の
実現形の完全分類。q0 = 4 の kernel 側は EQ-LEQ5 + EQ-GAP2 で
D_x ∈ {2, 4} に純化済みで、D_x = 2 は FAM-KILL-D11（K3395 系）で
D ≥ 11。残る D_x = 4 の構造を本項目で確定する。

## DX4-NOGAP2〔全称・初等〕

q0 = 4・k = 3 で **D_x = 4 ⟹ x-gap は (4,4) または (4, b ≥ 4)**
（最小 x-gap = 4・gap-2 x ペアなし ⟹ gap-8 A ペアなし）。

### ステップ 1: gap 場合分け

EQ-GAP2（K3328）より x-gap は偶で a, b ≥ 2。EQ-CONF より
x_p − x_q ∈ {X, a, b, 0, −a, −b, −X}（X = a + b）。
D_x = 4 ⟺ x_p − x_q = a + b − 4。7 候補と照合:

| 候補 | 条件 | gap |
|---|---|---|
| a | b = 4 | (a, 4), a ∈ {2, 4} |
| b | a = 4 | (4, b), b ≥ 4 |
| 0 | a + b = 4 | (2, 2)（p = q・X = 4） |
| X | 4 = 0 | 不可能 |
| −a | 2a + b = 4 | 偶 gap で死 |
| −b | a + 2b = 4 | 偶 gap で死 |
| −X | 2(a+b) = 4 | 偶 gap で死 |

(2,4) では p, q が gap-2 ペア（x_p − x_q = a = 2）、(2,2) では
p = q で 2 つの gap がともに 2。いずれも **gap-2 x ペア ⟹
A-gap = q0·2 = 8 の ペアが存在**。

### ステップ 2: INERT-FREE-PAIR（K3330 の一般化）

不活性素数 q ≡ 3 (mod 4) が v_q(M) = 2h_q を持てば、任意のクラス点 z
（N(z) = M）について q | N(z) ⟹ q | z（Z[i] で q は素のまま）で
v_q(N(z)) = 2v_q(z) ⟹ **v_q(z) = h_q**。よって奇の不活性部分
c = ∏q^{h_q} は全クラス点を割り、**任意の 2 点の差 z_i − z_j を割る**。
特に A-gap |A_i − A_j| も c で割り切れる。gap-8 ペアがあれば
c | 8 ⟹ c = 1 ⟹ **M 全 split**（D_x = h の仮定は不要）。

### ステップ 3: FORM-REDUCTION → P56-DEATH → 族

全 split + クラス点 A 奇・S ≡ 0 (mod 4) ⟹ M ≡ 1 or 9 (mod 16) ⟹
全非軸ペア good ⟹ k = [∏(e_p+1) − sq]/2 = 3 ⟹ ∏(e_p+1) ∈ {6,7} ⟹
M ∈ {p⁵, p⁶, pq²}（K3330 FORM-REDUCTION・D_x = 2 仮定の役割は
gap-8 ペアの生成のみ）。P56-DEATH（K3331）で p⁵/p⁶ は死、
PQ2-FORM（K3395）で pq² は族に強制され、FAM-PARITY で 4 | n。

### ステップ 4: 族は D_x = 4 を持たない

族のペア間 x 差は {2, 2(tn+1), 2tn}・X = 2max(|tn+1|, |tn|) ≥ 8
（4 | tn・tn ≠ 0）。D_x = 4 ⟺ x_p − x_q = X − 4:

- tn > 0: X − 4 = 2tn − 2。{0, ±2, ±2tn, ±2(tn+1)} の各候補は
  tn ∈ {0, 1, 2} または 4tn ∈ {0, 2} を要求 ⟹ 4 | tn と矛盾。
- tn < 0（v = |tn| ≥ 4）: X − 4 = 2v − 4。{0, ±2, ±2(v−1), ±2v} の
  各候補は v ∈ {1, 2, 3} または 4v ∈ {4, 6} を要求 ⟹ 矛盾。
- p = q: D_x = X = 4 < 8 ⟹ 矛盾。

よって (2,4)/(2,2) は矛盾し、**D_x = 4 ⟹ gap (4,4)/(4, b)**。∎

機械検証: 族 452,999 類（t ≤ 301・|n| ≤ 6000・4|n）で D_x = 4 は 0 件
（ヒストグラム {0: 2999, 2: 3001, >10: 446999}）。gap 場合分けは
偶 gap ≤ 60 の全列挙で 31 解・gap2 = {(2,2),(2,4)}・他は全て a = 4。

## 系: DLEQ5-Q4-REDUCTION

q0 = 4 の kernel 側 D ≤ 5 は D_x ∈ {2, 4} に純化済みで:

- D_x = 2: FAM-KILL-D11 ⟹ D = −z ≥ 11 ⟹ D ≤ 5 は不可。
- D_x = 4: 本項目 ⟹ gap (4,4)/(4, b)・X ≥ 8・|X − T| ≤ 1・D_y ≤ 1。

よって **q0 = 4 の D ∈ {4,5} 分類は端点形（D_x = 0）と gap-16 領域に帰着**。
gap-16 でも INERT-FREE-PAIR は c | 16 ⟹ c = 1 で同じチェーンが
使えるが、pq² の gap-16 方程式 |s(ms+nr)| = 8 は |s| ∈ {2, 4} の
2 族があり新規解析が必要（次セッション）。

## エピステミック状態

DX4-NOGAP2・INERT-FREE-PAIR は手証明（初等・全称）。DLEQ5-Q4-REDUCTION
は既存 proved 結果の合成系。機械検証は決定的（別 cwd 再実行で
byte-identical）。11×11 空盤は UNKNOWN 不変・verdicts 不消費・
check.py/build.py 未実施（repo checkout なし・慣例開示）。
