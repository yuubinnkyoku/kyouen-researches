# 2026-12-29 cm7 two-value family T_s (高速レーン 2230z セッション続き)

## やったこと

K3718/K3719 出版の直後、b=1 行の正体を追い、**2 値族 T_s への
再パラメータ化**を発見した。

1. probe_two_value.py: T_s の右部行法則 (s 奇、m≥s−1) と
   パリティ二分法 (s 偶 → m≥s+2 全 PURE) を probe・検証
   (s=5,7,9,11 / 6,8,10、全 BAD=0)。fast 移行 j_f=s が普遍で
   A_{s+1} oracle の死と一致することを確認。
2. 縮退チェックから**奇数行 collapse** を発見: s 奇のとき
   odd m∈[1,s] の行がすべて m=1 行 (= A_{s+1}、K3717 で証明済み)
   と完全同一 (s=5..15、14,065 セル BAD=0)。
3. collapse を一般化した **sharp 吸収補題**
   H(ρ+m−1,(m,1^j),z)=H(ρ,1^{j+1},z) (odd m、ρ≡z (mod 2)、
   ρ≤2j+z+1−m) を定式化・検証 (26,671 tests 無違反、j=0 基底
   含む)。一般 ρ では偽 (窓の外 1,211 反例) であり窓が sharp。
4. 帰納の骨格を確認: P の C 子・z 子は補題自身で Q の 2 子と
   正確に一致 → 補題は **auxiliary** (Q LOSS ⇒ A 子 WIN) に
   帰着。auxiliary は検証済み (BAD=0) だが、A 子 (偶数行) は
   1 族と一致しない (6 候補で最高 2,763/3,885) ため証明には
   偶数行の完全法則化が必要。
5. 偶数行の近似縮退を観察: E/F クラスは T_s(s−3)==T_s(s+1)
   完全同一、misfire クラスは m vs m+4 が j=1 のみ相違
   (s=9,11,13)。

## 結果

K3720 として出版 (NOTES-twovalue.md、probe_two_value.py、
verify_two_value.py、outputs、engine.py)。

## 次回

- auxiliary の証明: 偶数行 (misfire / E-F クラス、m=2 特殊行)
  の完全法則化が唯一の残りピース。これができれば吸収補題が
  R 帰納で証明され、odd 行全体 (K3718/K3719 の b=1 行) が確定。
- s 偶の左部 (m≤s+1) の法則化 (A_{s+1} alive 半直線の影響)。

## 追試 (同セッション続き)

K3720 出版後、法則を大きい未触測の s で純ホールドアウト検証
(holdout_two_value.py): s=13,15 右部法則 / s=12,14 二分法 /
s=17 collapse / s=15,17 偶数行縮退。全 BAD=0、縮退の相違列
(misfire j=1 / E-F j=2) も予測どおり。NOTES・K item に反映。

## 偶数行完全法則 (同セッション続き2)

K3720 の偶数行近似縮退を完全法則化した (K3721):
- ペア (m, m+4) の相違列はちょうど j*=(s−3−m)/2 (s=9..17 全検証)。
- 例外列の値は m 非依存の ECHO(s−1−j+[j 奇], 0)。
- verify_even_rows.py: s=9..17 in-sample + s=19,21 純ホールドアウト
  で計 1,008 セル BAD=0。
- これにより T_s (s 奇) の全行が経験法則として完結
  (odd collapse + 偶数 waterfall + FIT)。
- auxiliary (吸収補題の帰納に必要) の A 子は T_{s'} 偶数行そのもの
  なので、auxiliary は証明済み oracle 行とのパターン照合に帰着。
  残るは相互帰納の相手側 (even-s T の左部行) の法則化。
