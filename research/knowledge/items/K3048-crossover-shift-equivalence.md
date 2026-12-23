---
id: K3048
title: "交差シフト法則の独立導出・K3046との同値監査・構造補題 [PROVED]: 1020z単一band形式 β_m=(k mod 8)/8−n/4−(1,−3,5,−7)_m·s*/4 はK3046パリティフリー形式 dev_m=|frac_bar(A_m−(2m+1)u+1/2)|（A_m=frac((2m+1)w/4)、w=((k mod 8)/2−n) mod 4、u=s*/4）と項別合同（A_m≡w/4 (m偶)・≡−w/4 (m奇)、(k mod 8)/8−n/4≡w/4、奇数mの符号反転はσ_m=(1,−3,5,−7)が吸収）＝同値補題 + 幾何arbiter監査（477レコード、w偶384+w奇93、両形式0失敗、max dev 5.33e-13/9.67e-14）+ 16016点グリッド（kmod8×n×1001点s*）で不一致0 + したがって非還元単一band形式はw奇数でも正当（K3046 erratumのw偶数限定はκ′=k/2系の還元草案変形にのみ適用、具体反例 k≡6 mod 8・n=0 でも1020z形式は一致）+ 交差シフト1次法則 d1=√2μ_k/σ′_k はK3046のd_iμと128ケース全てで厳密に0差、2次法則 d2=[√2(2μ′d1−2μ²−1/6)+σ_k(σ_k²/3+c_k²)]/(2σ′_k) はK3046のδ₂と代数的に同一（max rel 1.16e-15）＝並走2セッションの独立導出が同一法則に到達した相互検証 + Theorem F: 族窓 W=2sin(σφ)cos(cφ) はφ²-clean（O(φ)項が恒等的になし、e=−(σ²/6+c²/2)、P2: 72チェック max 1.67e-8）+ Theorem U: μ≥0より sign(d1)=sign(σ′) が常に成立し族のargmin領域は名目定数を √2μ_kφ/|σ′_k| だけ超えて拡張（K3046 d-table符号 b0:+,c1:−,c2:+,c3:−,c4:+,c5:−,c6:+,c7:− と8/8一致）+ 勝者写像のargmin语义の明確化（勝者=argmin(W_shadow,W_diag)＝判定に関与する最善窓、max-W比較は別問いで勝者写像ではない）+ b_0行は公刊K3039 c(κ)/C₂(κ,n)表と16/16直接一致（max rel 1.78e-15、記号計算で分子を8で割ると公刊C₂と項別同一）+ 312近傍レコード位相ガード分類（leading 8ミス→1次4→2次0、漸近サブセット300件: 6→2→0）+ K3044観測シフト5件（c_2@t=1012・c_4@t=27・c_5@t=125・c_6@t=668）は1次で解決、c_1@t=31の2件は2次で解決（2/7ブレークポイント近傍の境界域）+ PN: 128ケース（8族×4κ×4n）適応フィット+Richardson抽出で d1 max rel 2.8e-8・d2 2.7e-5（正規化3.6e-6、K3046の86厳密解+60桁再solveとは方法独立で全(kmod8,n)グリッドを被覆）+ P1: 定理A′ 477/477 @1.17e-15（hiレンジ含む）"
kind: proposition
status: proved
topics:
- k-ladder
- resonance-rays
- theorem-tt
- diag-window
- crossover-constants
- eps1
aliases: []
relations:
- type: related
  target: K3046
  note: 並走1015zセッションのパリティフリー定理A′・交差シフト1〜5次法則に対する独立導出の同値監査。d1はd_iμと128ケースで0差、d2/δ₂は代数的同一（1.16e-15）、μ形式は項別合同（同値補題）。erratum範囲の限定: 1020z非還元形式（(k mod 8)/8）はw奇数93レコード含む477/477で幾何arbiterに一致するため、K3046 erratumの「単一band形式はw偶数のみ」はκ′=k/2系定数の還元草案変形に限って適用される（具体反例 k≡6 mod 8・n=0 でも非還元形式は一致）。
- type: extends
  target: K3045
  note: 勝者写像[PROVED-1]の一階限界を2次まで厳密化（Theorem W）。勝者写像のargmin语义を明確化（勝者=argmin(W_shadow,W_diag)）。Theorem Uで族領域の拡張方向を統一記述。
- type: related
  target: K3044
  note: 観測されたO(φ)シフト5件の1次解決・c_1@t=31境界2件の2次解決・312近傍レコード位相ガード分類。μの区分線形ブレークポイント=共鳴有理点（分母1,3,5,7）、c_1/c_3/c_4/c_6の最近接は2/7,3/7,4/7,5/7。
- type: related
  target: K3039
  note: b_0行（c=4n・σ=4s*）のd1/d2が公刊c(κ)/C₂(κ,n)表と16/16直接一致（P6、1.78e-15、記号計算で項別同一）。定理A′のhiレンジ拡張を477/477で再確認。
artifacts:
- path: research/experiments/ktpi-crossover-shift-1020z-20261223/notes/crossover-shift-proof.md
  role: proof
  note: 証明ノート（§0-8、英語、[PROVED]/[COMPUTED]区分）。argmin语义、同値補題、Theorem F、Theorem W（K3046法則との同一性含む）、b_0行の公刊表subsumption、Theorem U、μ_k構造、検証要約、限界。
- path: research/experiments/ktpi-crossover-shift-1020z-20261223/scripts/crossover_shift_verify.py
  role: verifier
  note: 検証ドライバP0-P6+PN（幾何μ・定理A′・Theorem F・312近傍分類・flip bracket・公刊表一致・Richardson抽出。stdlibのみ）。
- path: research/experiments/ktpi-crossover-shift-1020z-20261223/scripts/form_equivalence_audit.py
  role: verifier
  note: 同値監査A-D（両μ形式vs幾何arbiterのw偶奇クロス集計、16016点グリッド、w奇数レコードセンサス、K3046シフト法則との公式同一性チェック）。
- path: research/experiments/ktpi-crossover-shift-1020z-20261223/outputs/crossover-shift-verification.txt
  role: certificate
  note: P0-P6+PN検証出力（P1 477/477 @1.17e-15、P6 16/16 @1.78e-15、PN 128/128、312分類）。
- path: research/experiments/ktpi-crossover-shift-1020z-20261223/outputs/form-equivalence-audit.txt
  role: certificate
  note: 監査A-D出力（477/477両形式、0/16016、93 w奇数、d1 0差・d2 1.16e-15）。
- path: research/experiments/ktpi-crossover-shift-1020z-20261223/outputs/MANIFEST-sha256.txt
  role: manifest
  note: 収録6ファイルのsha256（MANIFEST自体を除く）。
---

# 交差シフト法則の独立導出・K3046との同値監査・構造補題（1020z 2026-12-23）

## 概要

1020zセッションで、勝者写像の交差点のO(φ)シフトを独立に閉形式化
（Theorem W: d1=√2μ_k/σ′_k、d2閉形式）し、族窓のφ²-clean性
（Theorem F）と族領域拡張の統一方向（Theorem U）を証明した。
push準備中に並走1015zセッションがK3046（パリティフリー定理A′＋
シフト1〜5次法則）を出版したことが判明したため、本項目は
(a) K3046の1次・2次法則への独立導出による到達の相互検証、
(b) 1020z単一band形式とK3046パリティフリー形式の項別同値補題、
(c) K3046 erratumの適用範囲の限定（非還元形式はw奇数でも正当）、
(d) 新規構造補題（Theorem F・U）とargmin语义の明確化、
(e) b_0行の公刊c(κ)/C₂(κ,n)表との直接一致、
を主張する。検証は全て1020zキットの検証器とK3044/K3045キットの
corpus（sha256照合済み）で実施。

## 主結果

1. **[PROVED] 同値補題**: 1020z形式
   β_m=(k mod 8)/8−n/4−(1,−3,5,−7)_m·s*/4 と K3046形式
   dev_m=|frac_bar(A_m−(2m+1)u+1/2)|（A_m=frac((2m+1)w/4)、
   w=((k mod 8)/2−n) mod 4、u=s*/4）は項別に mod 1 で合同。
   A_m≡w/4（m偶、差=m·w/2が整数）・≡−w/4（m奇、差=(m+1)w/2が
   整数）、(k mod 8)/8−n/4=((k mod 8)/2−n)/4≡w/4、奇数mの符号
   反転はσ_m=(−1)^m(2m+1)が吸収。
2. **[COMPUTED] 幾何arbiter監査**: 477レコード（w偶384・w奇93）で
   両形式ともraw scan幾何μと一致（max dev 5.33e-13/9.67e-14、
   0失敗）。16016点グリッドで両閉形式の不一致0。よってK3046
   erratum（単一band形式はw偶数のみ正当）はκ′=k/2系定数の還元
   草案変形にのみ適用され、非還元単一band形式は全wパリティで
   正当。
3. **[PROVED] Theorem W（K3046 1次・2次法則と同一）**:
   s_x=c_k+d1φ+d2φ²+O(φ³)、d1=√2μ_k/σ′_k（K3046のd_iμと
   128ケースで0差）、d2=[√2(2μ′d1−2μ²−1/6)+σ_k(σ_k²/3+c_k²)]/(2σ′_k)
   （K3046のδ₂と代数的同一、max rel 1.16e-15）。導出はTheorem F
   のφ²-clean性と定理A′展開のφ³マッチングで独立に実施。
4. **[PROVED] Theorem F**: 族窓W=2sin(σφ)cos(cφ)の展開にO(φ)項は
   恒等的に存在しない（e=−(σ²/6+c²/2)）。P2: 72チェック1.67e-8。
5. **[PROVED] Theorem U**: μ≥0よりsign(d1)=sign(σ′)が常に成立。
   族のargmin領域は名目定数を√2μ_kφ/|σ′_k|だけ超えて拡張
   （σ′>0は上へ、σ′<0は下へ）。K3046のd-table符号と8/8一致。
6. **[PROVED] b_0行の公刊表subsumption**: d1=(√2/4)μ₀=公刊c(κ)、
   d2=(√2/8)(8n²−1/12−2μ₀²+(√2/2)μ₀μ₁)=公刊C₂(κ,n)。
   P6: 16/16、max rel 1.78e-15（公刊表との直接一致）。
7. **[COMPUTED] 分類・観測の解決**: 312近傍レコードの位相ガード
   分類は2次まで0ミス（leading 8→1次4→2次0、漸近300件: 6→2→0）。
   K3044観測シフト5件は1次で解決、c_1@t=31の2件は2次で解決。
   PN: 128ケースのRichardson抽出でd1 2.8e-8・d2 2.7e-5
   （正規化3.6e-6）。P1: 定理A′ 477/477 @1.17e-15（hiレンジ含む）。
8. **[NOTED] argmin语义**: 勝者写像の勝者=argmin(W_shadow,W_diag)
   （判定に関与する最善窓）。max-W比較（どの窓が最大か）は別の
   問いであり、勝者写像ではない。

## 現在の根拠

- 証明: notes/crossover-shift-proof.md（§0-8、英語）。
- 検証: outputs/crossover-shift-verification.txt（P0-P6+PN）、
  outputs/form-equivalence-audit.txt（監査A-D）。
- 依存データは再出版なし（K3045キットtscan slim 7ファイル・
  K3044キットhi-rays-slim.jsonlはsha256照合済み既刊）。
- K3046との対比は1015z出版物（diag_hi_verify.pyの実装原文）を
  取得して実施（監査スクリプト内に正確な転写を明記）。

## 限界

- O(φ³)以上は本項目では導出しない（K3046が5次まで拡張済み）。
  本項目の1次・2次法則の検証方法（Richardson・グリッド・公刊表
  直接一致）はK3046の86厳密解+60桁再solveと方法独立。
- 共鳴有理点{1/3,1/2,2/3}ではμのargminが縮退（連続性で延長）。
  交差分支の近傍は要注意。
- 2次分類は312近傍レコード（k≤8520）で検証。境界域
  （c_1@t=31級、2/7近傍）は残差1e-4級で2次で初めて分類成立。
- d2はd1と異符号になり得るため、Theorem UはO(φ)項についての
  主張。
- 同値補題の証明・監査はk偶ドメイン（kmod8∈{0,2,4,6}・n∈0..3）
  に限る。奇数kは両セッションの範囲外。
- 11×11接続: s_x=c_k+d1φ+d2φ²は枝刈り閾値として名目定数より
  厳密に使える（記録のみ。空盤UNKNOWN不変・verdicts不消費）。
