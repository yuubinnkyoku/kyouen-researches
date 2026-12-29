---
id: K3764
title: "d=3ホールの正体は mod 4 構造: 全組成 s≤19 の厳密センサス (窓認証 y≤2s+1) で d(X) ∈ {0,1,2,4,5,6,8,9} のみ (d≢3 mod 4)、C = {t<0 ∧ τ₂<0} 内では Row_3 = P(t+2) (t∈{−1,−2}) / all-σ (t≤−3) が t のみで決まり、t≤−3 ⟹ Row_4 all-σ (d=3 不可能の機構)、タワー族 (n,1^j) は閉形式 d = min(2(j−⌊n/2⌋)⁺, 4⌊n/4⌋+1) (172セル・s≤26 で反例ゼロ)"
kind: proposition
status: computed
date: 2026-12-29
topics:
  - grundy
  - stabilization
  - diagonal-coordinates
  - all-compositions
  - closed-form
aliases:
  - d=3 hole
  - d mod 4 law
  - tower d-map closed form
  - leading all-sigma rows
relations:
  - type: extends
    target: K3763
    note: K3763 が残した未解決「d=3 ホール」(s≤12 で d 分布 {0,1,2,4,5}) を厳密有限検証で前進させた。d∈{0,1,2} は K3762/K3763 で (t,τ₂) 符号により全称閉鎖済みなので、ホールは正確に Row_3/Row_4 の対の問題であり、本項はその C クラス内法則 (R2/R3) と mod 4 構造を確定した
  - type: depends_on
    target: K3759
    note: 決定手続きの根拠。K3759 の証明済み境界 Y(X,c) ≤ max(Y(子),1)+2 (Y(空)=0) の帰納により Y ≤ 2s+1 が従い、「行が all-σ でないなら非σ値は y ≤ 2s+1 に現れる」。よって all-σ 判定・P 形分類・d(X) は有限窓 y∈[0,2s+1] で厳密に決定できる
  - type: related
    target: K3754
    note: タワー d 法則の飽和値 4⌊n/4⌋+1 と階段 (偶数) の組が d≢3 (mod 4) を生む。K3754 の参照行タワー例外数が周期4の準多項式だったことと同じ 4 周期性が d 側にも現れる
  - type: related
    target: K3762
    note: C クラスの定義と Row_3 の P 形は角行 (c=1) の t パラメータをそのまま使う (τ₃ := t+2)。d≥1 ⟺ t<0 (K3762) と d≥2 ⟺ t<0∧τ₂<0 (K3763) に続き、C 内では d≥3 ⟺ t≤−3 が有限検証で確定
  - type: related
    target: K3765
    note: s≤19 センサス拡張・R2/R3 の s≤19 延伸検証は K3765 の実験キット (neartower-0840z-20261229) で実施した。R4 タワー閉形式は K3765 R5 (準タワー (n,m,1^j) の d-law) に厳密一般化され、s≥18 で初出現した非タワー d=8/9 witness は同項で説明される
artifacts:
  - path: research/experiments/dhole-mod4-0900z-20261229/verify_dhole.py
    role: verifier
    note: レイヤ X0-X5 (pin・rowengine vs 生engine 10,842セル・dセンサス s≤16・C法則 s≤17・タワー172セル・TAMPER 3種)
  - path: research/experiments/dhole-mod4-0900z-20261229/NOTES.md
    role: notes
    note: 全結果・機構の観察・予想 U1-U3 の宣言
  - path: research/experiments/dhole-mod4-0900z-20261229/output/verify_dhole.txt
    role: output
  - path: research/experiments/dhole-mod4-0900z-20261229/engine.py
    role: engine
  - path: research/experiments/dhole-mod4-0900z-20261229/rowengine.py
    role: engine
  - path: research/experiments/dhole-mod4-0900z-20261229/MANIFEST-sha256
    role: manifest
  - path: research/experiments/neartower-0840z-20261229/census_ext.py
    role: verifier
    note: s≤19 拡張の一次証拠。d センサス s=17,18,19 (1,172組成、2プロセス byte-identical、cmax=16 cap 到達ゼロ)
  - path: research/experiments/neartower-0840z-20261229/output/census_ext.txt
    role: output
experiment: research/experiments/dhole-mod4-0900z-20261229/
---

# K3764: d=3 ホールの正体 = mod 4 構造 (厳密有限検証 + C クラス法則 + タワー閉形式)

**スコープ**: pinned engine model 447f639d セマンティクス内。
d(X) = 先頭から連続する all-σ 行の本数 (Row_c(X,y) = H(y+B(X)−c, X, y), σ = s mod 2)。
空組成は退化ケース (全行 all-0, d=∞) として除外。11×11 空盤は管轄外 (UNKNOWN 不変)。

## 決定手続き (厳密)

K3759 の証明済み境界 Y(X,c) ≤ max(Y(Xs,c), Y(Xr,c), 1) + 2 (Y(空)=0) から帰納で
Y(X,c) ≤ 2s+1。行が all-σ でなければ非σ値はある y < Y ≤ 2s+1 に現れるので、
**all-σ 判定は有限窓 y ∈ [0, 2s+1] で厳密に決定できる**。以下の全数値は窓認証済みの
正確値 (標本ではない)。

## 主結果 (すべて output/verify_dhole.txt で機械検証)

### R1 (有限定理): 1 ≤ s ≤ 19 の全 2,387 組成で d(X) ≢ 3 (mod 4)

d 分布 (s≤16, 1,215 組成): {0: 168, 1: 610, 2: 38, 4: 37, 5: 58, 6: 2, 8: 1}。
拡張 (K3765 キット census_ext.py、2プロセス byte-identical):
s=17 (297組成): {0: 38, 1: 208, 2: 11, 4: 15, 5: 21, 6: 2, 8: 1, 9: 1}、
s=18 (385組成): {0: 46, 1: 274, 2: 13, 4: 20, 5: 25, 6: 3, 8: 2, 9: 2}、
s=19 (490組成): {0: 54, 1: 352, 2: 17, 4: 25, 5: 29, 6: 6, 8: 3, 9: 4}。
d=3 も d=7 も現れない (両方 ≡ 3 mod 4)。d≥10 は s≤19 で不出现。
d=6 witness: (8,1^7), (9,1^7)、d=8 witness: (8,1^8)。
s≥18 で非タワーの深 d witness が初出現: d=8: (9,2,1^7), (8,2,2,1^6),
(10,2,1^7), (9,2,2,1^6)、d=9: (9,2,1^8), (8,2,2,1^7) (いずれも K3765 R5/R6 で
族法則の下で説明される)。d≥4 の witness はすべて unique max ≥ 4 かつ k≥5。
cmax 到達組成はゼロ (全 d 値が厳密; s≤16 は cmax=12、s=17..19 は cmax=16)。

### R2 (C クラス内 Row_3 法則): Row_3 は t のみの関数

C = {t<0 ∧ τ₂<0} (d≥2 クラス, K3763) の全 336 組成 (s≤19; 初出は s≤17・187組成、
K3765 キットで s≤19 に延伸、反例ゼロ) で:

- t ∈ {−1, −2}: Row_3 = P(t+2) (すなわち P(1) / P(0))
- t ≤ −3: Row_3 = all-σ

C 内では **d ≥ 3 ⟺ t ≤ −3** であり、Row_3 は C 内で OTHER 形にも
P(τ≥2) にもならない。

### R3 (ホール機構): C 内で t ≤ −3 ⟹ Row_4 = all-σ

s≤19・336組成で反例ゼロ。R2 と合わせると、C 内の最初の非 all-σ 行は
t∈{−1,−2} では Row_3 (d=2 で確定) であり、t≤−3 では all-σ 連鎖が必ず Row_4
まで及ぶ: **d は 2 から 4 以上へ飛ぶ (d=3 は検証範囲で不可能)**。K3763 が
予想した通り、ホールは (Row_3, Row_4) の対の現象。

副次法則: C 内で Row_4 が P 形なのは (t,τ₂) ∈ {(−2,−1),(−1,−2)} (どちらも k=4 を強制)
かつ 1 を 2個以上持つ 11 組成のみで、その値は P(τ₂+2)。他はすべて all-σ。

### R4 (タワー d-マップ閉形式): d(n,1^j) = min(2(j−⌊n/2⌋)⁺, 4⌊n/4⌋+1)

172 セル (n,j ≤ 11 全グリッド + n=12,13 の j=5..13, s≤26) で反例ゼロ。

- 階段: 1 の個数 j を増やすと d は 2 ずつ登り、j = ⌊n/2⌋+1 から開始。
- 飽和: j ≥ ⌊n/2⌋ + 2⌊n/4⌋ + 1 で d = 4⌊n/4⌋+1 に飽和 (d∞ = 1 (n≤3), 5 (4≤n≤7), 9 (8≤n≤11), 13 (n=12,13) を確認)。
- 階段は偶数、cap は 1 (mod 4)。よってタワー族は d ≡ 3 (mod 4) を決して
  生成しない (ホール 3, 7, 11 は構造的)。d=13 (n=12,13) も実現。
- **K3765 R5 が本法則を準タワー (n,m,1^j) 全族に厳密一般化** (m=1 で帰着)。

## 予想 (全称・未証明)

- **U1**: 全組成で d(X) ≢ 3 (mod 4)。(s≤19 で検証、タワー族は R4 で構造的に満たす)
- **U2**: R2/R3 は C 全体で成立 (s≤19 で検証)。
- **U3**: R4 は全 (n,j) で成立 (K3741-K3748 の j≤14 タワーマップとの相互検証が最有力の次課題)。

## 機構の観察 (証明ではない)

- all-σ の伝播: Row_c(X) が all-σ になるのは「全ての子の Row_c が all-(1−σ)」で
  十分。除去子は y+1 評価なので子の有害な y=0 セルが親の定義域から外れ、
  子の P 形の 2 は親 y = τ_child − 1 に落ちる (K3762/K3763 の δ 機構と同じ)。
  t≤−3 の子は Row_3/Row_4 が {all-σ, P(0), P(1)} だけのクラスに留まるため、
  この保護がもう 1 行下まで及ぶと観察される。U2 の証明はこの枠組の帰納で
  閉じる見込み (窓/尾分解は K3762/K3763 が鋳型)。
- なぜ mod 4 か: 階段 (偶数) + cap (1 mod 4)。K3754 の周期4準多項式と同型の
  4 周期性。階段の刻み 1 か cap の残りが変われば d=3 は実現するはずであり、
  この 2 つが揃うことがホールの本体と推定。

## 検証層 (すべて PASS)

X0 pin / X1 rowengine vs 生engine 10,842セル / X2 dセンサス s≤16 (cap なし) /
X3 C法則 187組成 (R2・R3・副次) / X4 タワー 172セル / X5 TAMPER 3種検出。
拡張 (K3765 キット): X2' センサス s=17..19 (2プロセス byte-identical) /
X1' rowengine vs 生engine 新 22,048セル / X3' C法則 s≤19 (336組成) 反例ゼロ。

## エピステミック状態

pinned engine model 447f639d セマンティクス内のみ。11×11 空盤は管轄外
(UNKNOWN 不変)。verdicts 不消費・n11 全行 adoption-pending scratch・
WIN/LOSS 判定は chain owner 専権。check.py/build.py 未実行 (PC 到達不可)。
R1 は証明済み決定窓による有限全称の機械証明、R2-R4 は正確な有限検証であり、
その全称拡張 U1-U3 は予想である。
