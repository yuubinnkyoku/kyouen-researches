---
id: K3726
title: "左帯奇数法則と ρ=0 境界族の閉鎖: T_s 左帯 (ρ=2j+z+1−s<0) の odd 行は H = 2[ρ奇]/0[ρ偶] (m・j・s 非依存、s=3..29 で 7,280 セル + ホールドアウト s=31,33 で 4,960 セル BAD=0、帰納ステップ全点チェーン機械検証)。A 子の claims (C1)/(C2) (ρ偶→≠0、ρ奇→≠2) は K3721 公式の s 一様ケース解析から導出 + engine 直接検証 12,920 セル BAD=0、K3721 公式は左帯 (R≥1) へ窓拡張 (formula-vs-engine 12,240 セル BAD=0)。ρ=0 境界族 T_s(m,j,s−2j−1)=0 (1,632 セル BAD=0) は吸収補題の ρ=0 case そのもの → K3722 の最後の gap が閉鎖し、吸収補題⟹奇数行 collapse は K3721 のみを条件とする条件付き定理化"
kind: theorem
status: conditional
topics: [grundy, residual-games]
aliases: [left band odd law, rho=0 boundary family, absorption lemma K3721-conditional, odd-row collapse conditional theorem, K3721 window extension to left band]
relations:
- type: extends
  target: K3722
  note: "K3722 が残していた gap (ρ=0 境界族 T_s(m,j,s−2j−1)=0) を導出・閉鎖。吸収補題の条件が K3721 のみに一本化"
- type: depends_on
  target: K3721
  note: "A 子の値: 左帯 (ρ<0, R_A≥1) は本項で formula-vs-engine により窓拡張検証、ρ=0 は K3722 グリッド被覆。本項の全称主張の唯一の経験的条件"
- type: depends_on
  target: K3716
  note: "j=1 の C 子は c = m+(z+1)−(R−1) = s に正確に一致する証明済み基底行 S_s(m,z+1)=ECHO(s,0)"
- type: extends
  target: K3720
  note: "K3720 §5 の sharp 吸収補題・§4 の奇数行 collapse の条件付き定理化を完了"
artifacts:
- path: research/experiments/cm7-twovalue-2230z-20261228/verify_leftband.py
  role: verifier
  note: 左帯法則・claims (C1)/(C2)・窓拡張・境界族・チェーンシミュレーションの機械検証
- path: research/experiments/cm7-twovalue-2230z-20261228/output/verify_leftband.txt
  role: log
  note: 検証ログ (ALL PASS、engine pin 447f639d)
- path: research/experiments/cm7-twovalue-2230z-20261228/NOTES-twovalue.md
  role: notes
  note: §11 (K3720 NOTES と共用)
---

# 左帯奇数法則と ρ=0 境界族の閉鎖

## 主張

**左帯奇数法則 (LEFT BAND ODD LAW)**: s 奇、m 奇 ≤ s、j ≥ 1、z ≥ 0、
ρ = 2j+z+1−s < 0、R = ρ+m−1 ≥ 0 のとき

**T_s(m,j,z) = 2 [ρ 奇] / 0 [ρ 偶]**。

m・j・s に非依存 (ρ のパリティのみ。s 奇なので ρ ≡ z (mod 2))。
ρ<0 と R≥0 は m ≥ 3 を強制するので m 子は常に存在する。

**ρ=0 境界族**: T_s(m, j, s−2j−1) = 0 (m 奇 ≤ s、1 ≤ j ≤ (s−1)/2)。

**系 (条件付き)**: 吸収補題 (K3720 §5) は **K3721 のみ**を条件として
R 帰納により全称成立する (K3722 の ρ≥1 部 + 本項の ρ=0 部)。
よって**奇数行 collapse** (T_s の odd m ≤ s 行 = 証明済み A_{s+1}
oracle 行、全 s 奇) が K3721 条件付き定理となり、K3718/K3719 の
b=1 行の値が確定する。

## 導出 (すべて s 一様、機械検証済み)

- **帰納 (R について)**: P = H(R,(m,1^j),z) の子は
  A 子 = T_s(m−1,j,z) (偶数行、同じ ρ)、
  C 子 = T_s(m,j−1,z+1) (ρ−1、j≥2)、
  z 手 = 1^T_s(m,j,z−1) (ρ−1、z≥1)。
  j=1 の C 子は c = m+(z+1)−(R−1) = s に正確に一致し、証明済み
  K3716 基底行 S_s(m,z+1) = ECHO(s,0)。
- **mex 演算** (ρ ≡ z (mod 2)、左帯では j=1 の S_base(s,z+1) は
  z 偶→2 / z 奇→0、z+1 ≤ s−3 なので z>s 枝は不使用):
  ρ 偶 → opts = {v_A, 2, 3} → 親 0 ⟺ v_A ≠ 0 **(C1)**
  ρ 奇 → opts = {v_A, 0, 1} → 親 2 ⟺ v_A ≠ 2 **(C2)**
  R=0 基底は 0 (ρ = 1−m は偶で法則と整合)。
- **(C1)/(C2) は K3721 公式から導出**: 5 クラスの s 一様ケース解析
  (E/F 奇数 j ECHO → 2[z+j 奇]、E/F 偶数 j FIT → 1、
  misfire 奇数 j PURE → 1、misfire 偶数 j ECHO → 2[z+j 偶]、
  例外列 → 2[z+j 奇]/2[z+j 偶])。左帯では z は常に head 未満
  (h−z ≥ j+1) なので above-head 枝は不使用。
  ρ 偶 → v_A ∈ {1,2}、ρ 奇 → v_A ∈ {0,1}。
- **K3721 の窓拡張**: formula_A は左帯 (ρ<0, R_A≥1) でも engine と
  完全一致。R_A=0 は自明 0 (公式の対象外) で ρ 奇にのみ出現し
  mex の 0 を供給する。K3721 の検証窓が ρ≥0 から左帯へ拡張。
- **境界族のチェーン**: ρ=0、R=m−1 (m=1 → R=0 → 0)。opts =
  {formula_A (ρ=0、K3722 グリッド被覆、≠0)、
  2 (C 子: LB(−1) または S_base(s,s−2)=2)、
  3 (z 手: 1^LB(−1)=3、z≥1)} → mex = 0。
- **吸収補題の ρ=0 case は境界族そのもの**:
  H(m−1,(m,1^j),s−2j−1) = T_s(m,j,s−2j−1) = 0 = H(0,1^{j+1},z)。

## 検証 (engine pin 447f639d)

verify_leftband.py。コア s=3..29 奇 + 純ホールドアウト s=31,33:

- (1) 左帯法則 vs engine: 7,280 + 4,960 セル BAD=0。
- (2a) (C1)/(C2) vs engine (A 位置 R_A≥0 全域): 7,735 + 5,185 セル
  BAD=0。
- (2b) formula_A vs engine (R_A≥1、K3721 窓拡張): 7,280 + 4,960
  セル BAD=0。
- (2c) 公式レベル (C1)/(C2) 性質: BAD=0。
- (3) 境界族 vs engine: 1,120 + 512 セル BAD=0。
- (4) 左帯チェーンシミュレーション (親を子の法則値から再構成):
  7,280 + 4,960 セル BAD=0 (帰納ステップの全点機械検証)。
- (5) 境界族チェーン再構成: 1,120 + 512 セル BAD=0。

## エピステミック状態

kind: theorem だが status: **conditional** — 条件は K3721 (偶数行
waterfall 法則、empirical) のみ。K3722 が別に必要としていた ρ=0
境界族は本項で K3721 から導出されたため、条件は一本化された。
導出自体 (帰納骨格・mex 演算・ケース解析・チェーン) は機械検証済み。
K3721 が証明されれば、吸収補題・奇数行 collapse・K3718/K3719 の
b=1 行がすべて無条件に確定する。

## 次課題

- K3721 自身の証明 (残る唯一の柱): 相互帰納の相手側、even-s T の
  左部行 (m ≤ s+1) の法則化。
- s 偶の T_s 左部の法則化 (A_{s+1} alive 半直線の影響)。

## 其後の展開 (K3727、2026-12-29)

本項の左帯奇数法則・ρ=0 境界族は K3727 の統一 2 法則 map に統合され、
合同 R 帰納の閉包 (基底: 証明済み K3717 + R=0 + 空局面=0) の一部として
再検証された (174,148 点、holdout s=31,33 含む、(V)/(I) とも BAD=0)。
本項の「K3721 条件付き」は K3727 で解消 (engine model 内)。
