---
id: K3728
title: "T_s (s 偶) 左部偶数行の完全 map (経験法則): 偶数行 m∈[2,s] の値は q=⌊m/4⌋ のみに依存し、j < j₀ = s/2+1+2q では m 非依存の EVENROW = ECHO(s−1−2⌊j/2⌋, j%2)。s≡2 (4) では j≥j₀ の異常窓は FIT_{j%2}(s/2−2q) (j 偶は 1/2/0、j 奇は 0/2/1) で回復なし、s≡0 (4) では窓 j₀≤j<s は定数行 PURE(j%2) で j≥s で EVENROW に回復。top 行 m=s は統一式に含まれる (s≡0(4) は全 j EVENROW、s≡2(4) は j₀(s)=s で j≥s が FIT 窓、頭は常に 1)。107,558 セル (s=4..18 core + 20,22,24 純ホールドアウト、j≤s+4、z≤s+46、R≥1) BAD=0、z≤300 拡張スポットチェックも全一致。系としてペアリング T_s(4q,j,z)=T_s(4q+2,j,z) (33,745 セル BAD=0)"
kind: empirical-law
status: holdout-verified
topics: [grundy, residual-games]
aliases: [even-s even-row map, EVENROW band law, floor(m/4) collapse, 4q-pairing, anomaly window FIT, PURE window, recovery at j=s]
relations:
- type: extends
  target: K3720
  note: "2 値族 T_s 再パラメータ化 (K3720) の even-s 左部偶数行を完全法則化。K3720 で未着手だった even-s 左部 (m≤s+1) の偶数行半分"
- type: related
  target: K3721
  note: "s 奇の偶数行 waterfall (K3721) の対偶側。K3727 次課題 (b) (even-s T 左部行の法則化 = K3721 を独立に証明する相互帰納の相手側) の偶数行半分。残るは even-s 奇数行 (oracle collapse + 異常行 atlas)"
- type: related
  target: K3727
  note: "統一 2 法則 map (s 奇、K3727) の even-s 版の前半。even-s 奇数行が法則化できれば同じ合同 R 帰納で even-s 側も閉じる"
artifacts:
- path: research/experiments/cm7-twovalue-2230z-20261228/verify_evenmap.py
  role: verifier
  note: 統一 even-s 偶数行 map の全グリッド検証 (107,558 セル BAD=0 + z≤300 拡張スポットチェック)
- path: research/experiments/cm7-twovalue-2230z-20261228/output/verify_evenmap.txt
  role: log
  note: 検証ログ (ALL PASS、engine pin 447f639d)
- path: research/experiments/cm7-twovalue-2230z-20261228/verify_pairing.py
  role: verifier
  note: ペアリング T_s(4q)=T_s(4q+2) (33,745 セル BAD=0) と帯+回復+top の段階的検証 (54,533 セル BAD=0)
- path: research/experiments/cm7-twovalue-2230z-20261228/output/verify_pairing.txt
  role: log
  note: 検証ログ
- path: research/experiments/cm7-twovalue-2230z-20261228/classify_window.py
  role: probe
  note: 異常窓行の分類 (ECHO/FIT/PURE 候補との全 z 照合) — s≡2(4) は FIT_{j%2}(s/2−2q)、s≡0(4) は PURE(j%2) を特定
- path: research/experiments/cm7-twovalue-2230z-20261228/output/classify_window.txt
  role: output
  note: 分類表 (s=6..16)
- path: research/experiments/cm7-twovalue-2230z-20261228/map_evenrow_fails.py
  role: probe
  note: EVENROW からずれる (m,j) の失敗地図 — onset j₀(m)=s/2+1+2⌊m/4⌋、ペア同一性、j=s 回復、top 行二分の発見
- path: research/experiments/cm7-twovalue-2230z-20261228/output/map_evenrow_fails.txt
  role: output
  note: 失敗地図 (s=6..20)
- path: research/experiments/cm7-twovalue-2230z-20261228/verify_evenrows_evens.py
  role: verifier
  note: naive 全-j EVENROW 仮説の反例タリー (45,570 セル中 228 不一致、大 j に集中) — 帯境界の必要性を示す否定的結果
- path: research/experiments/cm7-twovalue-2230z-20261228/output/verify_evenrows_evens.txt
  role: output
  note: 反例タリー
- path: research/experiments/cm7-twovalue-2230z-20261228/probe_even_left2.py
  role: probe
  note: even-s 左部の行分類表 (偶数行の m 非依存性を最初に観測)。ただし formula_Q は t 偶版のため t 奇 oracle の死領域では ORACLE ラベルが PURE に化ける (既知の限界、本文参照)
- path: research/experiments/cm7-twovalue-2230z-20261228/output/probe_even_left2.txt
  role: output
  note: 行分類表 (s=6..14)。even-s 奇数行の異常行 atlas として次課題で使用
- path: research/experiments/cm7-twovalue-2230z-20261228/NOTES-twovalue.md
  role: notes
  note: §14 (even-s 左部偶数行の完全 map)
---

# T_s (s 偶) 左部偶数行の完全 map

## 法則 (s 偶 ≥ 4、偶数 m ∈ [2, s])

T_s(m,j,z) := H(m+2j+z−s, (m,1^j), z)、R = m+2j+z−s ≥ 1。
q := ⌊m/4⌋、j₀ := s/2 + 1 + 2q とおく。
ECHO(w,b): z>w → b、z≤w → 2[z≡w (mod 2)] (w<0 なら常に b)。

- **(E) 帯**: j < j₀、または (s ≡ 0 (mod 4) かつ j ≥ s) のとき
  **ECHO(s−1−2⌊j/2⌋, j%2)** (m 非依存 EVENROW)。
- **(W2) s≡2 (mod 4) の異常窓**: j ≥ j₀ (半直線、回復なし) で
  h := s/2 − 2q として j 偶は FIT1(h) (z<h:1, z=h:2, z>h:0)、
  j 奇は FIT0(h) (z<h:0, z=h:2, z>h:1)。
- **(W0) s≡0 (mod 4) の異常窓**: j₀ ≤ j < s で定数行
  **PURE(j%2)** (z≤300 でも定数、遠頭 FIT でない)。j ≥ s で
  (E) の EVENROW に回復。

**top 行 m=s は統一式に含まれる**: j₀(s) は s≡2 (4) でちょうど s、
s≡0 (4) で s+1。すなわち s≡0 (4) の top 行は全 j で EVENROW、
s≡2 (4) の top 行は j<s で EVENROW、j≥s で FIT1(1)/FIT0(1) 交互
(h = s/2−2⌊s/4⌋ = 1)。この mod 4 二分は K3717 oracle の
t≡1(4) 死 / t≡3(4) alive とパリティが一致する。

**系 (ペアリング)**: 法則値は m を q=⌊m/4⌋ のみ経由で含むので
T_s(4q, j, z) = T_s(4q+2, j, z) (4q+2 ≤ s)。独立検証 33,745 セル
BAD=0 (s=6..18 core + 20,22 holdout)。

## 導出経緯

1. probe_even_left2.py: even-s 左部の行分類表で偶数行 m≥4 が
   m 非依存に見えた (j が小さい範囲のみ)。
2. verify_evenrows_evens.py: 「全 j で EVENROW」は偽 — 45,570
   セル中 228 不一致 (大 j に集中)。m=2 も 225 dev。
3. map_evenrow_fails.py: 失敗地図から onset j₀(m) = s/2+1+2⌊m/4⌋、
   ペア {4q, 4q+2} の失敗列が完全一致、s≡0(4) で j=s の回復、
   top 行の mod 4 二分を抽出。
4. verify_pairing.py: ペアリング 33,745 セル BAD=0、帯+回復+top
   (s≡0(4)) 54,533 セル BAD=0。
5. classify_window.py: 窓の中身を分類 — s≡2(4) は FIT_{j%2}(s/2−2q)、
   s≡0(4) は PURE(j%2)。
6. verify_evenmap.py: 統一法則の全グリッド検証。

## 検証 (engine pin 447f639d)

verify_evenmap.py: s=4..18 (core) + 20, 22, 24 (純ホールドアウト)、
偶数 m∈[2,s]、j∈[0,s+4]、z∈[0,s+46]、R≥1。計 **107,558 セル
BAD=0**。加えて z≤300 の拡張スポットチェック (s≡0(4) の PURE 窓・
s≡2(4) の FIT 窓・s≡0(4) top 行の EVENROW) 全一致。

## エピステミック状態

- **経験法則 (有限検証)**。全称定理ではない。検証窓は s≤24、
  j≤s+4、z≤s+46 (拡張チェックは z≤300 のスポット)。
- pinned engine model 447f639d 内。11×11 等の個別局面主張は含まない。
- s≡0(4) の PURE 窓は z≤300 で定数 (z>300 の遠頭 FIT の可能性は
  未検証)。
- 偶数行の子は奇数行 (A 子) を含むため、単独の R 帰納証明には
  even-s 奇数行の法則化が前提 (K3727 の s 奇 map と同じ相互循環)。

## 次課題

- even-s 奇数行 (m 奇 ≤ s+1) の法則化: 多くの行は K3717 t 奇
  oracle (A_{s+1}) に collapse するが異常行 (FIT1 head 降下系列・
  Qeven 延伸・PURE) が残る (probe_even_left2.txt の行分類表が
  atlas)。
- even-s 全行 map が完成すれば、K3727 と同じ合同 R 帰納で
  even-s 側も閉じ、K3721 を独立に証明する相互帰納の相手側が
  完成する。

## 追記: 拡張検証 (同セッション)

extend_checks.py で出版時の検証窓を超えて再検証:
- j ≤ s+10 (s=8..16、z≤s+46): 42,070 セル BAD=0。
- 異常窓 z ≤ 300 × j ≤ s+10 (s=8,12,16,20): 116,788 セル BAD=0
  (s≡0(4) の PURE 窓・s≡2(4) の FIT 窓・j≥s 回復帯をすべて含む)。
