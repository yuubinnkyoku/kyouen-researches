---
id: K2570
title: "TWO簡約の恒等式群（点ごと分解 C=(1+i)C₁+t・A ncut5(C)=ndiagMin(C₁)+1・B ndiagMin(C)=2(ncut5(C₁)−1)・正確な恒等式 ncut5(C₁)=ndiagMin(C)/2+1）と0530z TWO証明行のerratum — 出版行 ncut5(C₁) ≤ ndiagMin(C₁)/2+1 は反例 M=650（ncut5(C₁)=12 > 9）で偽・走査56,044+1,716ペア全違反・修正TWO ncut5(C₁) ≤ ndiagMin(C₁) = ncut5(C)−1 は全称初等証明（x=(u+v)/2 から max(range_x,range_y) ≤ ndiag）・I1 ndiagMin(S(X))=ncut5(X)−1 はL3の双対・first(2q0) ≤ first(q0)−3 は奇数q0=3..99で有限確定（2q0=106..198は新規上界）"
kind: proposition
status: proved
topics:
- first-appearance
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
aliases:
- erratum: the published TWO step (0530z kit README and K2563 item body, s=2k+1 case) claims "any 5-subset has max(range x1, range y1) <= ndiag/2, hence ncut5(C1) <= ndiagMin(C1)/2+1 = (ncut5(C)+1)/2 <= ncut5(C)". The pointwise claim and the resulting inequality are FALSE: counterexample q0=3, M=650=2*5^2*13, w0=(1,1): ncut5(C)=17, ndiagMin(C1)=16, ncut5(C1)=12 > 9 = ndiagMin(C1)/2+1. Machine: 0/56,044 full-scan pairs (q0=3..33 odd, M=2 mod 4, M<=1e6) and 0/1,716 witness pairs satisfy the published line. TWO's conclusion and K2563's main theorem are UNAFFECTED
- corrected TWO (universal, elementary): for ANY finite point set, x=(u+v)/2 and y=(v-u)/2 (u=x-y, v=x+y) give range(x) <= (range_u+range_v)/2 <= ndiag and likewise range(y), so every 5-subset has max(range x, range y) <= ndiag (NO /2). Minimizing: ncut5(C1) <= ndiagMin(C1) = ncut5(C)-1 < ncut5(C). This proves TWO's conclusion (optimal witness is odd M) without L4; with the corrected bound the assumption that an even-M class achieves first(q0) is directly contradicted (ncut*(q0) <= ncut5(C1) <= first-1), so for odd q0 every ncut5-minimal class has odd M
- exact identity: S(C) = rot90(C1) + S(t) pointwise, hence ncut5(C1) = ndiagMin(C)/2+1 EXACTLY (rotation/translation preserve ncut5; apply L3 to C). Consistent with B: ndiagMin(C)/2+1 = (2(ncut5(C1)-1))/2+1 = ncut5(C1)
- I2 (v2=1 pair C of 2M', C1 of M', M' odd, q0 odd): C = (1+i)C1 + t as POINT SETS (bijection reps(2M') <-> reps(M') via z=(1+i)w, residue sigma=(1+i)^-1 rho); A: ncut5(C) = ndiagMin(C1)+1 (axis spans of C = (u,v) spans of C1); B: ndiagMin(C) = 2*(ncut5(C1)-1) (u = -2y1+const, v = 2x1+const). A appears in K2563 aliases; B and the pointwise decomposition are new here
- I1 (dual of L3, universal): for any finite X with |X|>=5, ndiagMin(S(X)) = ncut5(X)-1. Proof: the diagonal coords of S(X) are u'=x'+y'=x and v'=x'-y'=-y, so ndiag of the image 5-subset = max(range x, range y) of the preimage. Minimizing gives the identity
- equivalence system (machine-checked on all 56,044+1,716 pairs): published TWO line <=> ndiagMin(C) <= ndiagMin(C1) <=> ndiagMin(C) = ncut5(C)-1. On the scanned corpus ndiagMin(C) > ndiagMin(C1) always (hence all pairs violate)
- finite: witness census (49 witnesses, all 392 classes >=5 pts, odd q0=3..99): slack >= 4 on every class (min 4 only at q0=3 M=325; others >= 10; independently agrees with K2567), L2 self-contained (doubling image D2=2S(z) from the UNTRANSLATED grid reps lands in a single residue mod 2q0, primitive, 392/392; residues must be computed from z, not from the w0-translated pts, since S does not commute with translation), and every optimal class (276) has ncut5(D) <= first(q0)-3. Hence first(2q0) <= first(q0)-3 is machine-established for ALL odd q0=3..99; for q0=53..99 (2q0=106..198, first(2q0) unpublished) these are NEW upper bounds, e.g. first(106) <= 88 (first(53)=107), first(198) <= 202 (first(99)=305). Values coincide with the published 0530z ncut5D_min (independent reconstruction). Universal -3 remains open (route: optimal => slack >= 4)
relations:
- type: related
  target: K2563
  note: 同項の証明鎖ステップ1（TWO）と 0530z キット README の該当行への erratum。結論「最適 witness は奇数 M」と主定理は無傷（修正議論は初等で L4 不要）。同項に Erratum 2 セクション追記済み
- type: related
  target: K2567
  note: witness 392 類の slack >= 4・最小 4 は q0=3 M=325 のみは同項が先出版。本項は独立実装で一致 + L2 原始性の自己完結チェック + min ncut5(D) の算出と −3 の q0=3..99 有限確定が独自部分
- type: related
  target: K2568
  note: 本項の slack 公式 slack(D) = ncut5(C)-5-slack(C) は同項の slack(C) = 2(ncut5(C)-ncut5(S(C))-1) と同値（独立導出・L3 の代入で相互変換）
artifacts:
- path: research/experiments/two-erratum-similarity-identities-0715z-20261217/README.md
  role: proof
  note: erratum の正確な引用と反例・恒等式群の証明・同値系・センサスと −3 系・機械検証の構成
- path: research/experiments/two-erratum-similarity-identities-0715z-20261217/scripts/verify_identities.py
  role: verifier
  note: 主検証器（Python・円直接走査構成 + 枝刈り DFS・≤16 点で combinations デュアル一致）: 49 witness 1,716 ペア
- path: research/experiments/two-erratum-similarity-identities-0715z-20261217/scripts/verify_identities.js
  role: verifier
  note: 独立実装（Node・剰余類分割構成 + ウィンドウ DFS）: フル走査 56,044 ペア + oddScan 1,124 類
- path: research/experiments/two-erratum-similarity-identities-0715z-20261217/scripts/compare_outputs.py
  role: verifier
  note: Python ↔ Node 交叉比較（全チェック PASS）
- path: research/experiments/two-erratum-similarity-identities-0715z-20261217/scripts/census_witness_slack.js
  role: verifier
  note: witness 392 類センサス（slack・L2 原始性・I1/I3・slack 公式・ncut5(D) ≤ first−3）
- path: research/experiments/two-erratum-similarity-identities-0715z-20261217/outputs/outputs-identities.json
  role: data
  note: 主検証出力（決定性 3 回 sha256 358b23e3…）
- path: research/experiments/two-erratum-similarity-identities-0715z-20261217/outputs/outputs-identities-node.json
  role: data
  note: 独立実装出力（決定性 3 回 sha256 896191fa…）
- path: research/experiments/two-erratum-similarity-identities-0715z-20261217/outputs/outputs-census-witness-slack.json
  role: data
  note: センサス出力（決定性 3 回 sha256 bfdb5b82…）
- path: research/experiments/two-erratum-similarity-identities-0715z-20261217/MANIFEST-sha256
  role: manifest
  note: 全ファイル SHA-256
scope: 恒等式・修正TWO・点ごと不等式は全称・初等証明（手証明）。出版 TWO 行の反証は有限機械反例で完結。witness センサス・−3 系（q0 ≤ 99）は有限機械検証で全称定理ではない。11×11 空盤は UNKNOWN 不変・verdicts 不消費
evidence: universal_elementary_proof_hand_verified_identities_machine_checked_two_implementations_python_direct_circle_and_node_residue_partition_full_scan_56044_pairs_zero_identity_fails_published_line_violated_100_percent_equivalence_system_checked_per_pair_counterexample_M650_cross_implementation_deep_equal_mutation_4_4_kill_determinism_3x_byte_identical_witness_census_392_classes_slack_ge4_l2_primitive_self_contained_minus3_finite_q0_le_99
---

# TWO 簡約の恒等式群と 0530z 証明記述の erratum

## erratum（出版 TWO 行は偽・結論は無傷）

出版 0530z キット README と K2563 本文の TWO ステップ（s = 2k+1 ケース）:

> ncut5(C) = ndiagMin(C₁) + 1 であり、任意の 5 点部分集合で
> max(range x₁, range y₁) ≤ ndiag/2 から
> ncut5(C₁) ≤ ndiagMin(C₁)/2 + 1 = (ncut5(C)+1)/2 ≤ ncut5(C)

点ごとの主張と不等式 **ncut5(C₁) ≤ ndiagMin(C₁)/2+1** は偽。

**反例**: q0 = 3・M = 650 = 2·5²·13・w0 = (1,1):
ncut5(C) = 17・ndiagMin(C₁) = 16・**ncut5(C₁) = 12 > 9**。
フル走査 56,044 ペア（q0 = 3..33 奇数・M ≡ 2 mod 4・M ≤ 1e6）と
witness 1,716 ペアで出版行に適合するペアは 0。

**修正（全称・初等）**: x = (u+v)/2・y = (v−u)/2 から
range(x) ≤ (range_u + range_v)/2 ≤ ndiag（y も同様）。よって任意の
5 点部分集合で max(range x, range y) ≤ ndiag（/2 なし）。最小化して
**ncut5(C₁) ≤ ndiagMin(C₁) = ncut5(C) − 1 < ncut5(C)**。
TWO の結論（最適 witness は奇数 M）はこの修正議論で成り立ち、
L4 も不要。さらに修正版は「偶数 M 類が first(q0) を達成する」という
仮定と直接矛盾する（ncut*(q0) ≤ ncut5(C₁) ≤ first−1）ので、
奇数 q0 では ncut5 最小類はすべて奇数 M を持つ。
K2563 の主定理・L1-L4・同項 aliases 行
「ncut5(C) = ndiagMin(C1)+1 >= ncut5(C1)」への影響はない。
副次修正: s = 2k+1 の記述「M = 2M'（M' 奇数）」は v2 = 1 のみを直接
扱う。v2 ≥ 3 は先の 2^k スケーリングで v2 = 1 に帰着（結論不変）。

## 恒等式群（手証明 + 2 実装機械検証）

- **I2（点ごと分解）**: v2(M) = 1 の類 C（円 2M'・M' 奇数）と簡約類
  C₁（円 M'・剰余 σ = (1+i)⁻¹ρ）について C = (1+i)C₁ + t が点集合と
  して厳密成立（reps(2M') ↔ reps(M') は z = (1+i)w 全単射）。
- **I2-A**: ncut5(C) = ndiagMin(C₁) + 1。
- **I2-B**: ndiagMin(C) = 2·(ncut5(C₁) − 1)。
- **正確な恒等式**: S(C) = rot90(C₁) + S(t)（点ごと）より
  **ncut5(C₁) = ndiagMin(C)/2 + 1**（等号。L3 を C に適用）。
- **I1（L3 の双対・全称）**: 任意の有限 X（|X| ≥ 5）で
  ndiagMin(S(X)) = ncut5(X) − 1（S(X) の対角座標は (x, −y)）。
- **同値系**（56,044 + 1,716 ペアで真偽一致を機械検証）:
  出版 TWO 行 ⟺ ndiagMin(C) ≤ ndiagMin(C₁) ⟺ ndiagMin(C) = ncut5(C)−1。
  走査域では常に ndiagMin(C) > ndiagMin(C₁)（全ペア違反）。
- **slack 公式**: slack(S(C)) = ncut5(C) − 5 − slack(C)
  （K2568 恒等式と同値・独立導出）。

## witness センサスと −3 系（有限）

49 witness 全 392 類（|C| ≥ 5）で: L1 一様パリティ・L2 自己完結
（倍加像 2S(z) は移動前の格子代表点から計算すると分母 2q0 の
単一原始剰余類に落ちる。移動後の pts から計算すると S が平行移動と
可換でないため誤剰余になる点が実装上の注意）・I1/I3/slack 公式・
slack ≥ 4（最小 4 は q0 = 3・M = 325 のみ・他 ≥ 10・K2567 と独立一致）
が 392/392 で成立。最適類 276 個すべてで ncut5(D) ≤ first(q0) − 3。

よって **first(2q0) ≤ first(q0) − 3 は奇数 q0 = 3..99 全部で有限確定**。
q0 ≤ 50 は出版 first(2q0) と整合（min ncut5(D) ≥ first(2q0) 全成立・
等号達成は 0530z 観測と同一）。q0 = 53..99（2q0 = 106..198）は
first(2q0) 未公刊なので新規上界（例: first(106) ≤ 88・
first(198) ≤ 202）。値は出版 0530z 出力の ncut5D_min と完全一致
（独立構成 + L2 原始性チェックつきの再導出）。
全称 −3 は未解決（経路: 「最適類 ⟹ slack ≥ 4」の全称証明）。

## 機械検証

2 実装（Python 円直接走査構成・Node 剰余類分割構成）で恒等式違反 0・
交叉比較全 PASS・変異テスト 4/4 KILL・決定性 3 回 byte-identical。
own-bug 3 件を開示・修正済み（Python 半整数スケールの range バグ・
Node の JS 負剰余バグ（877 → 1,436 ペアに復帰）・census の L2 剰余を
移動後 pts から計算する初期バグ）。詳細は kit README。


## Erratum（0945z・2026-12-17）— 修正TWO行のオフバイワン

本項の「修正TWO」行 ncut5(C₁) ≤ ndiagMin(C₁) = ncut5(C)−1 < ncut5(C) は
オフバイワンだった。点ごと不等式 max(range_x, range_y) ≤ ndiag（正しい）の
最小化で出るのは ncut5(X) ≤ ndiagMin(X) + 1 であり、ncut5 = minSpan + 1 の
+1 は消えない。強形は偽で、本項が走査したのと同一コーパス内に反例が存在する。

- クラス形式: failure（ncut5 = ndiagMin + 1）は 20 類
  （M = 42025・319225・900601・168100・672400 の w0 軌道 × 4・最小は
  q0 = 3・M = 42025 = 205²・size 9・n = 105・d = 104）。
- ペア形式: 8/56,044 v2=1 ペアが違反（C₁ = M 42025/319225 の類・
  すべて tie: ncut5(C₁) = ncut5(C)）。tie ⟺ failure(C₁) は全ペアで同値。
- 影響: 本項の恒等式群（I2-A/B・正確な恒等式・I1）・同値系・witness センサス・
  −3 系は無傷。TWO の結論は非増大 ncut5(C₁) ≤ ncut5(C)（I2-A から全称・
  56,044/56,044 機械検証）で復旧するため K2563 主定理も無傷。
- 撤回: 本項が修正TWOから導いた「奇数 q0 では ncut5 最小類はすべて奇数 M」は
  未証明に戻る（open・反例なし: 既知の全 failure 180 類は minimal-tied でない）。

詳細は K2572（erratum item）・K2573（failure 構造定理）とキット
strict-two-offbyone-0945z-20261217。

## エピステミック状態

恒等式・修正 TWO・点ごと不等式は全称・初等証明。出版 TWO 行の反証は
有限機械反例で厳密。センサス・−3 系は有限機械検証で全称主張ではない。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。
