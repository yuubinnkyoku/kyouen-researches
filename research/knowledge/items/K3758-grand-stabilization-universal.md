---
id: K3758
title: 全組成の安定化の全称定理 — 任意の組成 X (総石数 s・部数 k) の全セルで w ≥ s+k−1 ⟹ H = s mod 2。R 帰納 (全組成一様・飽和なし) で証明。K3757 (塔) は本定理のスライス (境界も値も完全一致)、ライン族 (m,b,1^j) の b≥2 と一般組成の large-w 帯を初確定。シャープネス・センサス (diff = w0−(s+k−1) 分布と sharp 24 組成) を経験則として記録
kind: theorem
status: proved
date: 2026-12-29
topics:
  - grundy
  - stabilization
  - diagonal-coordinates
  - line-family-reference-rows
  - all-compositions
aliases:
  - grand stabilization theorem
  - universal all-composition stabilization
  - s+k-1 boundary
  - value s mod 2
  - line family b>=2 stabilization
relations:
  - type: extends
    target: K3757
    note: 塔スライス (n,1^{j+1}) で境界 s+k−1 = n+2j+2・値 s%2 = [n≡j(2)] が完全一致。K3757 は本定理の b=1 制限
  - type: related
    target: K3658
    note: 定理 GU の C 対角線 (z=w) の w>w* 側の値 σ=s mod 2 と一致。GU は対角線の低 w 側を、本項は w≥s+k−1 の半平面全体を支配 (重複なし・整合)
  - type: related
    target: K3719
    note: ライン族 c=j−t の 0045z 修正プログラム (t≥1 奇数の経験則 LAW-D/LAW-F) に対し、本項は t≤−1 の全領域を全称証明で確定。PURE 値 (m+b+j)%2 = s%2 と一致
  - type: related
    target: K3641
    note: 定理 AO (オールワン閉形式) の w≥2k−1 帯は本定理の (1^k) スライスと整合
  - type: related
    target: K3728
    note: b=1 の死亡指数・床則の参照帯 (REF_JM/REF_F) の向かい側 (t≤−1) を本項が証明で埋める
artifacts:
  - research/experiments/gs1-grand-stab-universal-0520z-20261229/engine.py
  - research/experiments/gs1-grand-stab-universal-0520z-20261229/indep_engine.py
  - research/experiments/gs1-grand-stab-universal-0520z-20261229/verify_grand_stab.py
  - research/experiments/gs1-grand-stab-universal-0520z-20261229/NOTES.md
  - research/experiments/gs1-grand-stab-universal-0520z-20261229/output/verify_grand_stab.txt
  - research/experiments/gs1-grand-stab-universal-0520z-20261229/MANIFEST-sha256
experiment: research/experiments/gs1-grand-stab-universal-0520z-20261229/
---

# K3758: 全組成の安定化の全称定理

**スコープ**: pinned engine model 447f639d (git blob
447f639ded0c0a9e3857518bf643b5657862094d) のセマンティクス内の全称命題。
量化は**全組成** (空組成含む・形状・部数・石数に有限上界なし)。
11×11 空盤は管轄外 (UNKNOWN 不変)。

## 定理 (全組成の安定化・全称)

空組成を含む任意の組成 X = (a1 ≥ a2 ≥ … ≥ ak) に対し、
s = ΣX (総石数)、k = 部数とおくと、**全ての y ≥ 0 と全ての
w ≥ s+k−1** で

$$H(y+w,\ X,\ y) \;=\; s \bmod 2$$

が成立する (対角座標 w = R−z, y = z)。

スライスの読み替え (いずれも境界・値が既知の結果と一致):
- 単一パイル (n): w ≥ n で値 [n 奇] (K3757 j=−1)。
- 塔 (n,1^{j+1}): w ≥ n+2j+2 で値 [n≡j (2)] (**K3757 と完全一致**)。
- ライン族 (m,b,1^j): w ≥ m+b+2j+1 で値 (m+b+j) mod 2
  (b=1 が塔。**b≥2 は本項で初確定**)。
- オールワン (1^k): w ≥ 2k−1 で値 [k 奇]。
- 空組成 (): 値 0 (空局面補題の w≥−1 部分を内包)。

## 証明 (完全証明・NOTES.md に全文)

R = y+w に関する強帰納で**全組成に一様** (飽和なし)。
σ = s mod 2、B(X) = s+k−1 とおく。安定点 (X,w,y) (w≥B) の子は:
1. 石子 (値 v≥2): X' は s−1 石・k 部、子セル (w−1,y)、
   B' = B−1 ≤ w−1 で安定、値 (s−1)%2 = 1−σ [S(R−1)]。
2. 1除去 (値 1): X' は s−1 石・k−1 部、子セル (w−2,y+1)、
   B' = B−2 ≤ w−2 で安定、値 1−σ [S(R−1)]。
3. z子 (y≥1): 子セル (w,y−1) は安定、値 σ、手の値 1⊕σ = 1−σ。

engine の手集合は (値で重複除去した) 1∪2 と 3 のみなので全子の値は
1−σ。X≠() なら opts は非空で opts ⊆ {1−σ} より mex{1−σ} = σ。
X=() は B=−1 で全セル安定: y≥1 なら opts={1}、y=0 なら opts={}、
いずれも mex = 0 = σ。基底 R=0 は X=() のみ (s+k≤1) で H(0,(),0)=0。
子セルは常に w'≥B'≥−1 に留まり主張域から出ない。∎

核となる構造は「**安定値 = 総石数のパリティ**」かつ「**全ての子は
石数をちょうど 1 減らす**」ことで、mex{1−σ}=σ が自己完結する点。
K3757 の j 一様帰納はこの全組成版の塔制限に相当する。

## 検証 (kit: research/experiments/gs1-grand-stab-universal-0520z-20261229/)

verify_grand_stab.py 全層 PASS (1.1s):
- X0 pin (engine.py byte-exact・git blob 447f639d)。
- X1 空局面補題 (R≤60, z≤20) BAD=0。
- X2 境界帯: **全組成 s≤12** (272 個)・w∈[B,B+3]・y≤14 の
  **16,320 セル BAD=0**。
- X2b 塔スライスで s%2 式と K3757 の [n≡j(2)] 式が数値一致
  (2,772 セル)。
- X3 深部 w (ライン族 m,b≤6・j≤6 + オールワン k≤10、w∈[B+4,B+8]):
  8,635 セル BAD=0。
- X4 独立実装 (反復・別コード経路) 交叉検証: 全組成 s≤7 の 540 セルで
  indep = engine = s%2。
- X5 帰納段センサス: 全組成 s≤8 の 924 安定点で子の値集合が
  **全て exactly {1−s%2}**。
- X6 シャープネス・センサス (**経験則・未証明と明示**): 真の閾値
  w0(X) の diff = w0−B 分布は s≤8 全組成で {−4:1, −2:2, −1:39, 0:24}。
  定理より w0≤B は全組成で成立。sharp (diff=0) は 24 組成
  (単一パイル全系・(n,1) n≥2・(n,2) n≥3・(4,3),(5,3)・(n,1,1) n≥4・
  (5,2,1) 等)。**塔インスタンスは K3757 X8 則 (sharp ⟺ n≥2j+2) と
  s≤8 全域で一致**。一般組成の sharp 特徴づけは未解決。
- TAMPER 4 (値反転・境界 B−1・値 (s+k)%2・空局面補題破壊) 全検出。

## 既存成果との関係

- **K3757**: 厳密な一般化 (塔スライスで境界・値が完全一致)。
- **K3658 (GU)**: z=w 対角線の w>w* 側の値 σ=s%2 と一致。GU が対角線
  の低 w 側を既に支配しており重複なし。
- **K3719 (と 0045z 修正キット cm7-linefamily)**: ライン c=j−t の
  経験則プログラムは t≥1 奇数側。本項は **t≤−1 側を全称証明**で確定し、
  彼らの PURE 値 (m+b+j)%2 = s%2 と一致。t=0・偶数 t は未確定のまま
  (次回候補)。
- **K3734..K3753 (パイルマップ階梯)**: 各マップの安定化系は塔スライス
  として包含 (K3757 経由で昇格済み)。

## エピステミック定型

pinned engine model 447f639d 内の全称命題。11×11 空盤は管轄外
(UNKNOWN 不変)。verdicts 不消費。全行 adoption-pending scratch。
WIN/LOSS 判定は chain-owner 専権。check.py / build.py 未実行
(PC 到達不可・scheduled task)。X6 センサスは有限グリッド上の
経験則であり未証明。
