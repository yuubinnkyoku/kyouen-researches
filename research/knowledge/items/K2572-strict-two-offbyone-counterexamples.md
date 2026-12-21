---
id: K2572
title: "修正TWO行のオフバイワン erratum — strict bound ncut5(X) ≤ ndiagMin(X) は機械反例で偽（20 類 ≤ 1e6・ペア形式 8/56,044・最小反例 q0=3 M=42025=205² は n=105=d+1）・正しい全称束縛は ncut5(X) ≤ ndiagMin(X)+1（Lemma 1 の最小化で +1 が残る）・非増大 ncut5(C₁) ≤ ncut5(C) は全称成立（56,044/56,044）で TWO 結論・K2563 主定理は無傷・K2570 強化主張「奇数 q0 の最小類はすべて奇数 M」は未証明に戻る（反例なし・全 failure は minimal-tied でない）"
kind: proposition
status: proved
topics:
- first-appearance
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
aliases:
- erratum-of-erratum: K2570's corrected TWO line "ncut5(C1) <= ndiagMin(C1) = ncut5(C)-1 < ncut5(C)" (claimed universal elementary) drops the +1 of ncut5 = minSpan+1. The pointwise inequality max(range_x,range_y) <= ndiag is TRUE, but minimizing gives ncut5(X) <= ndiagMin(X)+1, not <= ndiagMin(X). The strict form is FALSE: within the very corpus K2570 scanned (odd q0=3..33, M<=1e6) there are 20 failure classes with ncut5 = ndiagMin+1 (12 odd-M: M=42025,319225,900601 x4 w0-orbits; 8 even-M: M=168100,672400 = the 2i-images), and in pair form 8/56,044 v2=1 pairs violate (C1 = M 42025/319225 classes, where ncut5(C1) = ndiagMin(C1)+1 = ncut5(C), a tie). tie <=> failure(C1) on all 56,044 pairs (0 mismatches)
- universal bound (hand proof): Lemma 1 ndiag(Q) >= span(Q) for every 5-set (range(x+y)+range(x-y) >= 2range_x, 2range_y, so max >= half-sum >= span); minimizing: ncut5(X) = 1+minSpan(X) <= 1+ndiagMin(X). Tight: equality classes exist (the failures)
- non-increase (recovery of TWO): ncut5(C1) <= ndiagMin(C1)+1 = ncut5(C) by I2-A; machine 56,044/56,044. Hence iterating the (1+i)/2-reduction never increases ncut5 and reaches odd M: an odd-M class achieving first(q0) exists. K2563's main theorem first(2q0) <= first(q0)-1 is UNAFFECTED
- retraction: K2570's strengthened claim "for odd q0 every ncut5-minimal class has odd M" is NOT proven by the corrected-TWO argument (it needed the strict decrease). Status reverts to OPEN. No counterexample: all 180 known failure classes have n >> first(q0) (smallest n = 105 vs first(3)=12); none is minimal-tied
- U1 verified on 225,024 classes (0 violations); L1/L2/L3/K2568 identities re-verified 125,888/125,888 on the full odd corpus (L2 after fixing a mod-reduction bug in the checker: z_D = 2q0*P_D - w0'' needs the RAW w0'', primitivity uses the reduced form)
relations:
- type: related
  target: K2570
  note: 同項「修正TWO」証明行への erratum（erratum-of-erratum）。同項の恒等式群（I2-A/B・正確な恒等式・I1）と有限結果（witness センサス・−3 系）は無傷で、本項は同項の strict 不等式行のみを修正。同項に Erratum セクション追記
- type: depends_on
  target: K2570
  note: 復旧議論は I2-A（ncut5(C) = ndiagMin(C₁)+1・同項で証明・本項で 56,044/56,044 再検証）に依存
- type: verifies
  target: K2570
  note: フルコーパス 225,024 類での I2-A・I2-B・L1・L3・K2568 恒等式の独立再検証（全成立）と、同項が機械検査しなかった修正TWO行のペアごと検査（8 違反を発見）
- type: related
  target: K2563
  note: 主定理・証明鎖のその他ステップへの影響なし。同項に Erratum 3 セクション追記。TWO の結論は非増大性で復旧
- type: related
  target: K2568
  note: 倍化 slack 恒等式 slack = 2(ncut5−ncut5(S)−1) を 125,888 類で再検証（全成立）
artifacts:
- path: research/experiments/strict-two-offbyone-0945z-20261217/README.md
  role: proof
  note: erratum の正確な引用・反例表・復旧議論・検証構成・own-bug 開示
- path: research/experiments/strict-two-offbyone-0945z-20261217/scripts/strict_two_scan.js
  role: verifier
  note: 主走査（q0=3..33・M ≤ 1e6・全タイプ 225,024 類）: U1/S1・ペア検査・L1/L2/L3/K2568・failure 診断・アンカー
- path: research/experiments/strict-two-offbyone-0945z-20261217/scripts/strict_two_xcheck.py
  role: verifier
  note: 独立交叉検証（Python・全z走査構成 + C(size,5) 総当たり）: X1–X6 全 PASS
- path: research/experiments/strict-two-offbyone-0945z-20261217/outputs/outputs-scan-summary.json
  role: data
  note: 主走査サマリ（failure 12+8・ペア strictFails 8・tie 8・決定性 3 回 byte-identical）
- path: research/experiments/strict-two-offbyone-0945z-20261217/outputs/outputs-scan-odd.json
  role: data
  note: 奇数M failure 12 類の全診断（Lemma 2 構造・partner・minimal-tied=false）
- path: research/experiments/strict-two-offbyone-0945z-20261217/outputs/xcheck-log.txt
  role: data
  note: 交叉検証ログ（180 failure・156 アンカー・48 サイズ5・35 軌道 I2-A）
- path: research/experiments/strict-two-offbyone-0945z-20261217/MANIFEST-sha256
  role: manifest
  note: 全ファイル SHA-256
scope: 全称束縛 ncut5 ≤ ndiagMin+1・非増大・tie⟺failure は全称・初等証明（I2-A に依存）。strict bound の反証は有限機械反例で完結（M ≤ 2e6 全タイプ・m² ≤ 1e7 軸類）。強化主張「最小類はすべて奇数 M」は open に戻す（反例なし）。11×11 空盤は UNKNOWN 不変・verdicts 不消費
evidence: universal_elementary_proof_lemma1_minimization_non_increase_via_i2a_machine_full_corpus_225024_classes_zero_u1_violations_strict_bound_falsified_20_classes_within_1e6_plus_20_in_1e6_2e6_plus_140_square_axis_m2_le_1e7_pair_form_8_of_56044_violations_tie_iff_failure_zero_mismatch_l1_l2_l3_k2568_reverified_125888_independent_python_bruteforce_x1_x6_all_pass_mutation_4_4_kill_determinism_3x_byte_identical_own_bugs_disclosed
---

# 修正TWO行のオフバイワン: strict bound の反例と TWO の復旧

## 何が崩れたか

K2570 の修正TWO行（全称・初等と主張された）:

> ncut5(C₁) ≤ ndiagMin(C₁) = ncut5(C) − 1 < ncut5(C)

点ごと不等式 max(range_x, range_y) ≤ ndiag（正しい）の最小化で出るのは

**ncut5(X) = 1 + minSpan(X) ≤ 1 + ndiagMin(X)**

であり、ncut5 = minSpan + 1 の **+1 が消えない**。強形
ncut5 ≤ ndiagMin は偽で、K2570 が走査したのと同一コーパス内に反例が存在する。

## 反例（有限機械反例・全数）

- クラス形式: M ≤ 1e6（q0 = 3..33 奇数・全タイプ・225,024 類）で
  **failure（ncut5 = ndiagMin + 1）は 20 類**。最小は
  **q0 = 3・M = 42025 = 205²・w0 = (0,1) 軌道（4 類）: size 9・n = 105・d = 104**。
  他は M = 319225（q0=3・4類）・M = 900601 = 949²（q0=7・4類・サイズ5）・
  偶数M = 168100, 672400（4類ずつ・2i像）。
- ペア形式（v2=1 ペア 56,044）: **ncut5(C₁) > ndiagMin(C₁) は 8 ペア**
  （C₁ = M 42025・319225 の類）。これらでは ncut5(C₁) = ncut5(C)（tie）。
- **tie ⟺ failure(C₁)** は全ペアで同値（I2-A から自明・不一致 0）。
- 拡張: M ∈ (1e6, 2e6]（280,840 類）でさらに 20 類・
  平方M軸類 m² ≤ 1e7（q0 ≤ 99）で 140 類。すべて M = 完全平方・type c/d・偶数 d・奇数サイズ。

## 復旧（全称・初等）

- **U1**: ncut5(X) ≤ ndiagMin(X) + 1（Lemma 1: ndiag(Q) ≥ span(Q) の最小化）。
  225,024 類で違反 0。タイト（等号類 = failure が実在）。
- **非増大**: ncut5(C₁) ≤ ndiagMin(C₁)+1 = ncut5(C)（I2-A）。
  56,044/56,044 で機械検証。よって (1+i)/2 簡約鎖は ncut5 を増やさず奇数 M に到達し、
  **first(q0) を達成する奇数 M 類の存在**（TWO の結論）が復旧する。
  K2563 の主定理 first(2q0) ≤ first(q0) − 1 は無傷。

## 強化主張の撤回（open に戻す）

K2570 は修正TWOから「奇数 q0 では ncut5 最小類はすべて奇数 M」を導いたが、
この議論は強束縛 ncut5(C₁) < ncut5(C) を必要とするため**未証明に戻る**。
反例はない: 既知の全 failure（180 類）は n ≫ first(q0)
（最小 n = 105 vs first(3) = 12）で minimal-tied ではない。
主張は open として存続し、経路は「ncut5 最適類 ⟹ slack ≥ 4」等の
最適類構造論に接続する。

## 機械検証

- アンカー完全一致（奇数 125,888・偶数 99,136・ペア 56,044・slack 分布・
  type別最小slack・lowSlack 計数）。
- L1/L2/L3/K2568 恒等式: 125,888/125,888（L2 は検査器の mod 還元バグ修正後。
  z_D = 2q0·P_D − w0'' は raw w0'' で成立、原始性だけ mod 版 gcd）。
- 独立 Python 交叉検証（全z走査構成 + C(size,5) 総当たり）X1–X6 全 PASS:
  180 failure 再現・156 アンカー・first表最小類・Lemma 1 ランダム 20 万・
  failure 軌道 35 個の partner I2-A。
- 変異 4/4 KILL・決定性 3 回 byte-identical・own-bug 3 件開示（kit README）。

## エピステミック状態

U1・非増大・tie⟺failure は全称・初等証明。strict bound の反証は有限機械反例で
厳密。強化主張は open。11×11 空盤は UNKNOWN 不変・verdicts 不消費・
check.py/build.py 未実施（repo checkout なし・慣例開示）。
