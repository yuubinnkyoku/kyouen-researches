---
id: K3720
title: "2 値族 T_s(m,j,z)=H(m+2j+z−s,(m,1^j),z) の再パラメータ化と統一法則: b=1 ライン行の正体。右部行法則 (s 奇: 非有界・一様頭法則 head(j)=m−2⌊(j+1)/2⌋ (j≤s) / m−2j+s−1 (j≥s)・行型 FIT/E-F/ECHO/misfire・j_max=⌊(m+s−1)/2⌋・j_f=s は A_{s+1} oracle 死と一致)、s 偶は有界 (m≥s+2 全 PURE)。主発見: 奇数行 collapse (odd m∈[1,s] はすべて m=1 行=証明済み A_{s+1} oracle と完全同一、s=5..15) と sharp 吸収補題 H(ρ+m−1,(m,1^j),z)=H(ρ,1^{j+1},z) (odd m、ρ≡z (mod 2)、ρ≤2j+z+1−m、26,671 tests 無違反)、帰納は auxiliary (Q LOSS ⇒ A 子 WIN) に帰着"
kind: empirical-law
status: verified
topics: [grundy, residual-games]
aliases: [two-value family T_s, b=1 line reframing, odd-row collapse, sharp absorption lemma, big-token absorption, inductive backbone of line proofs, uniform head law]
relations:
- type: related
  target: K3718
  note: "b=1 行の正体が T_{t+1} と判明。K3718 の行依存 j_f は T_s 座標では普遍 j_f=s。even-t 非有界は s 偶 (t+1 奇) の有界性とパリティ二分法を形成"
- type: related
  target: K3719
  note: "odd-t 有界 band は s 偶 (t+1) の m≥s+2 全 PURE として再解釈。機構は S_{s+1} oracle 交互法則 (K3716)"
- type: related
  target: K3716
  note: "T_s の j=0 列 = S_s (証明済み境界 1)。s 偶 → S_{s+1} dead が有界性を生む"
- type: related
  target: K3717
  note: "T_s の m=1 行 = A_{s+1} (証明済み境界 2)。奇数行 collapse により odd m∈[1,s] 全行がこの証明済み oracle と同一 (collapse 自体は経験的)。fast 移行 j_f=s は A_{s+1} の死 k≥s+1 と一致"
artifacts:
- path: research/experiments/cm7-twovalue-2230z-20261228/NOTES-twovalue.md
  role: notes
  note: 再パラメータ化・右部法則・二分法・collapse・吸収補題・auxiliary・偶数行近似縮退の全文
- path: research/experiments/cm7-twovalue-2230z-20261228/probe_two_value.py
  role: probe
  note: 右部法則・二分法の probe (s=5,7,9,11 奇 / 6,8,10 偶、各 ~800-975 セル BAD=0)
- path: research/experiments/cm7-twovalue-2230z-20261228/verify_two_value.py
  role: verification
  note: 奇数行 collapse (s=5..15、14,065 セル BAD=0)・sharp 吸収補題 (26,671 tests BAD=0)・auxiliary (BAD=0)・偶数行近似縮退 (s=9,11,13) の検証器
- path: research/experiments/cm7-twovalue-2230z-20261228/output/probe_two_value.txt
  role: output
  note: probe ログ (ALL PASS)
- path: research/experiments/cm7-twovalue-2230z-20261228/output/verify_two_value.txt
  role: output
  note: 検証ログ (ALL PASS)
- path: research/experiments/cm7-twovalue-2230z-20261228/holdout_two_value.py
  role: verification
  note: 純ホールドアウト拡張 (s=13,15 右部法則 / s=12,14 二分法 / s=17 collapse / s=15,17 偶数行縮退)。全 BAD=0、縮退の相違列予測 (j=1 / j=2) も的中
- path: research/experiments/cm7-twovalue-2230z-20261228/output/holdout_two_value.txt
  role: output
  note: ホールドアウトログ (ALL PASS)
---

# 2 値族 T_s の統一法則・奇数行 collapse・sharp 吸収補題

## 内容

1. **再パラメータ化**: ライン c=j−t の b=1 行は 2 値族
   T_s(m,j,z) = H(m+2j+z−s, (m,1^j), z) (s=t+1, j'=j+1)。
   T_s は証明済みの S_s (j=0 列、K3716) と A_{s+1} (m=1 行、K3717)
   に挟まれた**全ライン証明の帰納的背骨**。

2. **右部行法則 (s 奇、m≥s−1)**: 非有界。一様頭法則
   head(j)=m−2⌊(j+1)/2⌋ (j≤s) / m−2j+s−1 (j≥s)、行型
   m≥s+2 FIT / s+1 E-F 交互 / s ECHO ペア / s−1 misfire、
   j_max=⌊(m+s−1)/2⌋。fast 移行 j_f=s は A_{s+1} oracle の死
   (k=j+1≥s+1) と正確に一致。

3. **パリティ二分法**: s 偶 → 有界 (m≥s+2 全 PURE、s=6,8,10 で
   検証)。機構: S_{s+1} 交互法則 (K3716)。

4. **奇数行 collapse (主発見)**: s 奇のとき odd m∈[1,s] の行は
   すべて m=1 行 (= A_{s+1}、証明済み) と共通 z-定義域で完全同一
   (s=5..15、14,065 セル BAD=0)。

5. **sharp 吸収補題**: odd m≥3, j≥0, ρ≥0, ρ≡z (mod 2),
   ρ≤2j+z+1−m で H(ρ+m−1,(m,1^j),z) = H(ρ,1^{j+1},z)。
   26,671 tests 無違反 (j=0 基底含む)。一般 ρ では偽 (窓の外に
   1,211 反例) — 窓条件が sharp。collapse は ρ=2j+z−s+1 の特別
   ケース。**帰納の骨格**: P の C 子・z 子は定義域条件を保ち
   補題自身で Q=1^{j+1}@ρ の 2 子と正確に一致するため、補題は
   auxiliary「Q LOSS ⇒ A 子 (m−1,1^j)@(ρ+m−2,z) WIN」に帰着。
   auxiliary は検証済み (BAD=0) だが未証明 — 偶数行の完全法則化
   が残る唯一のピース。

## エピステミック状態

経験的・検証済み (有限域、engine pin 447f639d)。全称主張なし。
s ≤ 11/10 で固定した法則は s=13..17 の純ホールドアウトでも全件
PASS (右部法則・二分法・collapse・偶数行縮退)。吸収補題が証明
されれば odd 行全体 (= K3718/K3719 の b=1 行) が証明済み境界の
帰納で確定する。

## 次課題

- auxiliary の証明 (偶数行 misfire / E-F クラスの完全法則化)。
- s 偶の左部 (m≤s+1) の法則化。
- 偶数行の近似縮退 (T_s(s−3)==T_s(s+1)、m vs m+4 は j=1 のみ
  相違) の厳密化。
