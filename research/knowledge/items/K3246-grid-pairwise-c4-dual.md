---
id: K3246
title: "C4双対定理C4D: per-φでは (k, 不変因子cs_φ) ↔ ペア最小値多重集合P_φ = {min(v_{φ,r},v_{φ,s})} が構成的双射（逆写像: z = (k−1)−|cs_φ|個のゼロ埋めでD = {s_2..s_k}を復元しP_φ = {t_i: 多重度i}・K3239+K3244 L2から1行・前向きは三角形数T(j−1)累積の一意ブロック分解で独立再実装17708チェック）+ joint逆写像の非存在C4D-FAIL: ペアワイズgcd多項式多重集合P_jointは(k, K)から決定できない（明示反例: k=3・n=(12,12,12)・A: cof=((x+1)²ψ,(x+1)ψ,1) v=(2,1,0)/(1,1,0) と B: cof=((x+1)²ψ,(x+1),ψ) v=(2,1,0)/(1,0,1) はcs・H=(x+1)ψ・dimK=3すべて一致でK_A ≅ K_B だがP_A = {(x+1)ψ,1,1} ≠ P_B = {x+1,ψ,1}・K3244 C4の写像P_joint→Kは単射でない）+ 必要条件C4D-NEC: joint非決定性にはk≥3かつcs≠∅なφが2つ以上必要（k=2は単一ペア・cs=∅のφは全ペアmin=0で寄与しない・証明つき）。K3244 open「C4逆写像」を解決。5802ケース ALL PASS・決定的・proved"
kind: proposition
status: proved
topics: oddq, code, cyclic-code, product-code, grid, kernel, module-structure, invariant-factors, pairwise-gcd, multiset, inverse-map, bijection, triangular-number, counterexample, non-injectivity, joint-vs-per-phi, realizability, any-parity, k-factor
aliases: [C4 dual theorem, inverse of the pairwise gcd determination, constructive inverse from invariant factors, per-phi bijection between invariant factors and pairwise minima, zero padding reconstruction, joint pairwise gcd multiset not determined by the kernel, explicit counterexample to C4 inverse, non-injectivity of the C4 map, necessary condition for joint ambiguity, assignment of irreducibles to pairs is lost, s_1 never a minimum]
relations:
  - type: resolves-open
    target: K3244
    note: "K3244 open「C4の逆: Kの不変因子からペアワイズgcd多重集合を復元する構成的アルゴリズムの有無（再構成は示したが逆写像の構成的記述はしていない）」を解決。答えは二段構え: (1) per-φでは逆写像は存在して明示的（C4D-INVERSE: cs_φのゼロ埋めで{s_2..s_k}を復元しP_φ = {t_i: 多重度i}。K3239（cs = {s_2..s_k}の正部分）とK3244 L2（P_φ = {s_j: 多重度j−1}）の即係。s_1はどのペア最小値にも現れないのでP_φはs_1を含まず、(k, cs_φ) ↔ P_φは構成的双射）。(2) joint多項式多重集合P_joint = {gcd(cof_r,cof_s)}としては逆写像は存在しない（C4D-FAIL・明示反例でK3244 C4の写像が単射でないことを示す）。Kが保持するのはper-φ最小値分布までで、どのペアがどのφを共有するかの割り当て情報は失われる"
  - type: extends
    target: K3239
    note: "K3239の不変因子（{v_{φ,r}}からargmax 1個除去・ゼロ除去）の情報量をper-φで完全に特徴づけ: (k, cs_φ)はP_φと同値。逆写像でゼロの個数z = (k−1)−|cs_φ|が復元できるのは{s_2..s_k}の要素数がk−1だから"
  - type: extends
    target: K3245
    note: "K3245 kitの算術コア（factor_xn1・v_phi・divisor_list・同一ケース空間TUPLES/EXT_TUPLES）を継承。K3245 GEN/SPLの対象（Kの内部構造）に対し、本項はKの外部（ペアワイズgcd）との境界を確定: Kから復元できるのはper-φまで"
  - type: related
    target: K3243
    note: "K3243のペアワイズgcd構造（C1・C2）の逆方向の限界を確定。11×11枝刈りへの接続: PATによりann(K)はペアワイズgcdだけで決まるが、その逆にペアgcdをann(K)から復元することはできない（C4D-FAIL）ので、長さの組からKを予測する方向の枝刈りはper-φ情報までが上限"
artifacts:
  - research/experiments/grid-pairwise-c4-dual-0840z-20261225/README.md
  - research/experiments/grid-pairwise-c4-dual-0840z-20261225/scripts/grid_pairwise_c4_dual_verify.py
  - research/experiments/grid-pairwise-c4-dual-0840z-20261225/outputs/grid_pairwise_c4_dual_verify.json
  - research/experiments/grid-pairwise-c4-dual-0840z-20261225/outputs/grid_pairwise_c4_dual_verify.log
evidence: "検証キット ALL PASS: core 3728（K3243/K3244/K3245同一ケース空間）+ ext 2072 = 5802ケース・fail 0・exit 0・決定的（byte-identical再実行2回+キット内1回）・約0.2秒・純多項式演算（行列なし）。per-φラウンドトリップ: inv_phi 17708 + fwd_phi 17708（K3244の17704再構成チェックと同一空間+反例2ケース分）。反例A/B: cs一致・H一致・dimK一致（2ルート）・加群キー一致・P_joint不一致の6チェック全成立・反例2ケース自身も全チェック通過。センサス: 191モジュールクラス中6クラスがP_joint多重（すべて2種）・at-risk（k≥3かつ≥2φ）67クラス中6・at-risk外衝突0（C4D-NECと整合）"
open_questions: "at-riskクラス内での衝突発生の完全な特徴づけ（どの(cs, k)組なら割り当て替えが実現可能か・n_rの制約下での実現可能性理論）。P_jointの同値類（同じKに写るP_joint全体）の組合せ論的記述。衝突クラスでのTIGHT（K3244）の挙動: 同じKでもP_jointが違えばペアワイズwitness構造が違うはずで、ord(τ|_K)は同じでもG（lcm pairwise gcd of n_r）との比較が変わりうる。q点版・固定幅への拡張"
date: 2026-12-25
session: 2026-12-25 0840z fastlane
---

# C4双対定理: per-φ双射・joint逆写像の非存在・衝突の必要条件

## 主張 (proved・per-φ双射は全称・joint反例は明示・K3244 open「C4逆写像」の解決)

K3238/K3239/K3244設定（cof_r = (x^{n_r}+1)/g_r・cs_φ = K^φの正の不変因子
= {s_2..s_k}の正部分・P_φ = {min(v_{φ,r}, v_{φ,s})}_{r<s}・
P_joint = {gcd(cof_r, cof_s)}_{r<s}）で:

1. **C4D-INVERSE（per-φ構成的逆写像・新規）**:
   z := (k−1) − |cs_φ|、D := cs_φ ∪ {0}^z を降順ソートして t_1 ≥ … ≥ t_{k−1}
   （= {s_2..s_k}）とすると **P_φ = {t_i: 多重度 i}**。
   K3239（cs = {s_2..s_k}の正部分）とK3244 L2（P_φ = {s_j: 多重度 j−1}）の即係。
   s_1 はどのペア最小値にも現れない（最大値は min になれない）ので、
   **(k, cs_φ) ↔ P_φ は構成的双射**（前向き=K3244 C4の三角形数再構成の独立再実装）。
2. **C4D-FAIL（joint逆写像の非存在・明示反例・新規）**:
   k = 3・n = (12,12,12)・ψ = x²+x+1 に対し
   A: cof = ((x+1)²ψ, (x+1)ψ, 1)（v_{x+1} = (2,1,0)・v_ψ = (1,1,0)）と
   B: cof = ((x+1)²ψ, (x+1), ψ)（v_{x+1} = (2,1,0)・v_ψ = (1,0,1)）は
   cs・H = (x+1)ψ・dim K = 3 がすべて一致（K3239分類より K_A ≅ K_B）だが
   **P_A = {(x+1)ψ, 1, 1} ≠ P_B = {x+1, ψ, 1}**。
   K3244 C4の写像 P_joint → K同型類は単射でない。Kが保持するのはper-φ
   最小値分布までで、「どのペアがどのφを共有するか」の割り当ては失われる。
3. **C4D-NEC（衝突の必要条件・証明つき）**:
   joint非決定性には k ≥ 3 かつ cs ≠ ∅ なφが2つ以上必要。
   (a) k = 2: ペアは1つで gcd(cof_1, cof_2) = ∏ψ ψ^{min} はper-φ最小値だけで決まる。
   (b) cs_ψ = ∅ ⟹ #{r: v_{ψ,r} > 0} ≤ 1 ⟹ 全ペアでmin = 0（ψは全ペアgcdに寄与しない）。
   有効φが高々1つなら P_joint = {φ^m: m ∈ P_φ} で決まる。∎

## census anatomy（有限データ・core+ext 5802ケース）

191モジュールクラス（キー = (k, per-φ cs)）。うち6クラスがP_jointを2種もつ
（ヒストグラム {1: 185, 2: 6}）。at-risk（k ≥ 3 かつ ≥2φ）は67クラス、
そのうち衝突6・at-risk外衝突0（C4D-NECと整合）。衝突クラスはすべて
反例と同型の「φの割り当て替え」（ψの1を別座標へ移動）で生じている。

## 検証 (computed・有限ケース照合 + §主張の全称証明)

core 3728（K3243/K3244/K3245と同一ケース空間）+ ext 2072でALL PASS・
決定的（byte-identical再実行）・stdlibのみ・約0.2秒・exit 0。
per-φラウンドトリップ17708+17708（K3244の17704再構成と同一空間）。
反例A/Bは6チェック（cs・H・dim 2ルート・加群キー一致・P_joint不一致）全成立。
純多項式演算のみ（行列なし・K3245 kitの算術コア継承）。

## エピステミック状態

- K3244 C4（前向き）はK3244の定理。本項の新規はC4D-INVERSE（逆写像の明示式）、
  C4D-FAIL（単射でないことの反例）、C4D-NEC（必要条件の証明）。
- 反例の K_A ≅ K_B はK3239分類定理による（不変因子一致 ⟹ 同型）。
  本キットは不変因子・H・dimの一致を機械照合。
- センサス統計は有限データ。at-risk内衝突率（6/67）はケース空間依存。
- 11×11空盤UNKNOWN不変・verdicts不消費・check.py/build.py未実施
  （repo checkoutなし・慣例開示）。
- q点版・固定幅盤・r人対戦・d次元版には未到達（open_questionsに記録）。
