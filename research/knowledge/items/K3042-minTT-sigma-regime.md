---
id: K3042
title: "minTTのσレジーム定理 [PROVED]（クリーンドメイン t≥11・k≥230・n*=round(s)∈[0,6]・σ=dist(s,ℤ)∈(0,1/2)）: 辞書内2最小|x|は3レジームで完全決定 — σ∈(0,1/4): r1=half−n* (a_x=2σφ)・r2=k−2n* (a_x=4σφ)・minTT=2N^k sin(4σφ)〔0652z Lemma B は n*=n・δ=s* の特殊ケース〕/ σ∈(1/4,1/3): r1=half−n*・r2=k−2n*−sign(δ) (a_x=2(1−2σ)φ)・minTT=2N^k sin(2(1−2σ)φ) / σ∈(1/3,1/2): r1=k−2n*−sign(δ)・r2=half−n* (a_x=2σφ)・minTT=2N^k sin(2σφ)（σ=1/4・1/3は同点、minTT公式は連続・minTTはsの対称鏡像σのみに依存）+ 証明は a_x(r)=dist(2rφ,πℤ)=φ·min_m|2r−mρ| への修正（|x|=N^k sin a_x・|h|=N^k cos a_x が常に成立・ρφ=π/2厳密）と4ブロック場合分けのみ（[1,20]: c=a_x/φ≥2・[half±20]: m=2が 2|s+i|、他m≥55.5・[k−40,k]: m=4が|4s−2j|、他m≥33.5・c_m族: ≥π/(4φ)−6≥2.66・floor c=2(rung 1)と比較してレジーム第2値<2）でヒューリスティックなし + 0853zパート1の[CONJECTURE]「minTT=2N^k sin(4σφ) for σ≤1/4」をクリーンドメインで[PROVED]に格上げし s<0レイ（σ=|s|）・s*≥3/4レイ（σ=1−s*）を包括 + 0652zレジューム(b) σ∈(1/4,1/2]レジームを1/3副遷移つきでクローズ（第二最小|x|は k−2n*→k−2n*−sign(δ) へ移動、σ=1/3でr1/r2入れ替わり）+ [COMPUTED] 60桁精密s*で区分公式604/604（レジーム1: 583件rf floorまで max dev 2.052e-13・レジーム2/3: 21件bit-exact）・tt_pair予測604/604完全一致・σ>1/4 21件は独立bigint二進累乗で21/21（2最小rung・minTT bit-exact・k−2n*のtop-2除外）・クリーンドメイン584/604件被覆（残り20件は小k族を計算検証で被覆）+ [ERRATUM note] 0652z (I3)引用の厳密化: (I3)の a(r)=dist(2rφ,(π/2)ℤ) は{|sin|,|cos|}={sin a,cos a}を満たすが 2rφが奇数π/2倍数近傍のrungでは|x|=N^k cos(a(r)) となり「|x|=N^k sin(a(r))」は不成立（正しくは a_x=dist(2rφ,πℤ)）。0652z Lemma Bの列挙boundはa_x型なので結論不変（604/604再検証済み）・書き上げレベルのerratumとして記録"
kind: proposition
status: proved
topics:
- k-ladder
- resonance-rays
- theorem-tt
- eps1
- minTT
aliases: []
relations:
- type: extends
  target: K3039
  note: 0652z Lemma B（minTT = 2N^k sin(4s*φ)、s*∈(0,1/4)、n∈[0,6]）を σ=dist(s,ℤ) 記法で一般化し、明示的クリーンドメイン（t≥11・k≥230・n*∈[0,6]）で証明。レジューム(b)「s*∈[1/4,1)の理論拡張」を1/3副遷移つきでクローズ。(I3)引用の書き上げerratumを記録（結論不変）。
- type: extends
  target: K3041
  note: 0853zパート1で[CONJECTURE]としたσ対称minTT（σ≤1/4）を[PROVED]に格上げ。パート1の21 FAILレコード（σ∈(1/4,1/2]）はすべてレジーム2/3でbit-exactに説明され、FAILは理論のレジーム変化であったことが確定。
artifacts:
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/notes/sigma-regime-proof.md
  role: proof
  note: 定理・証明（a_x修正・4ブロック場合分け・ランキング）・検証・エピステミック状態。
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/scripts/sigma_regime_verify.py
  role: verifier
  note: 60桁精密s*による区分公式・tt_pair検証（604/604）。
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/scripts/regime_direct_check.py
  role: verifier
  note: σ>1/4 21件の独立bigint直接検証（21/21）。
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/outputs/sigma-regime-verify.txt
  role: certificate
  note: レジーム別pass表・tt_pair一致・クリーンドメイン被覆。
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/outputs/regime-direct-check.txt
  role: certificate
  note: 21/21直接bigint表（2最小rung・minTT bit-exact）。
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/outputs/MANIFEST-sha256.txt
  role: manifest
  note: キット全ファイルsha256（パート1含む23ファイル）。
---

## 概要

0853zセッション後半（パート2）。パート1で[CONJECTURE]としたσ対称minTTを、
明示的なクリーンドメイン（t≥11, k≥230, n*∈[0,6]）で[PROVED]に格上げし、
さらにσ∈(1/4,1/2]の全構造（1/3副遷移つき）を決定した。
0652z Lemma Bはレジーム1の特殊ケース、パート1の21 FAILレコードは
レジーム2/3に属しすべてbit-exactに説明される。

## 主結果

1. **[PROVED] σレジーム定理**: 証明は
   (a) x座標の正しい折り返し角 a_x(r) = dist(2rφ, πℤ) = φ·min_m|2r−mρ|
   （|x| = N^k sin a_x・|h| = N^k cos a_x が常に成立。ρφ = π/2厳密）、
   (b) キーフォールド（a_x(half−n*)=2σφ・a_x(k−2n*)=4σφ・
   a_x(k−2n*−sign)=2(1−2σ)φ など5値、すべて辞書内）、
   (c) 4ブロックbound（[1,20]: c≥2・[half±20]: {2σ, 2(1−σ)}∪[3,∞)・
   [k−40,k]: {4σ, 2(1−2σ), 2(1+2σ)}∪[4(1−σ),∞)・c_m族: ≥2.66）、
   (d) ランキング（辞書のc=a_x/φ値は {2σ, 4σ, 2(1−2σ), 2(1+2σ),
   2(1−σ)}∪[2,∞) で、2(1+2σ)>2・2(1−σ)は候補レジーム値より常に大、
   よってtop-2は{2σ, 4σ, 2(1−2σ)}の2最小で確定）のみ。
   ヒューリスティックなし。
2. **帰結**: minTTはsの対称鏡像σ = dist(s, ℤ)のみに依存。
   0652z Lemma B（n∈[0,6], s*∈(0,1/4)）= レジーム1（n*=n, δ=s*）。
   s<0レイ（σ=|s|）・s*≥3/4レイ（σ=1−s*）もレジーム1に包括。
3. **σ∈(1/4,1/2]のクローズ（0652zレジューム(b)）**: 第二最小|x|は
   σ=1/4で k−2n* から k−2n*−sign(δ) へ移動し、σ=1/3で r1/r2が
   入れ替わる。minTT公式は区分連続:
   sin(4σφ) → sin(2(1−2σ)φ) → sin(2σφ)。
4. **[COMPUTED] 検証**: 区分公式604/604（レジーム1: 583件はrf floor
   まで、max dev 2.052e-13。レジーム2/3: 21件bit-exact）。
   tt_pair 604/604。σ>1/4 21件の独立bigint直接検証21/21
   （2最小rung・minTT bit-exact・k−2n*のtop-2除外）。
   クリーンドメイン584/604件、残り20件（小k族）は計算検証で被覆。
5. **[ERRATUM note]（書き上げレベル・結論不変）**: 0652z Lemma Bの
   「|x(r)| = N^k sin(a(r)) by (I2)/(I3)」の (I3) a(r) は
   2rφが奇数π/2倍数近傍のrungで不成立（|x| = N^k cos(a(r)) になる）。
   正しくは a_x = dist(2rφ, πℤ)。0652zの列挙boundはa_x型なので
   Lemma Bの結論は不変（604/604再検証済み）。

## エピステミック状態

- 定理はクリーンドメイン（t≥11, k≥230, n*∈[0,6]）で[PROVED]。
  クリーンドメイン外（小k族20レコード）は[COMPUTED]で被覆。
- K3039/K3041の[PROVED]群・[COMPUTED]結果は不変・不消費。
- 11×11空盤UNKNOWN不変・verdicts不消費・adoption-pending scratch不変。
  定理はper-ray O(1)構造で11×11枝刈り3窓構造に変更なし。

## 次の候補

- Wdiag 1.555e-15残差の正体（定理A値公式の高次項か、a_x型修正で解消するか）。
- σ=1/2近傍（s半整数）の境界構造・h側の対称定理（|h|最小値のレジーム）。
- b_n = √2/8 全称 [CONJECTURE]（K3031由来）は本定理では触れず不変。
