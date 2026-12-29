---
id: K3729
title: "T_s (s 偶) 奇数行の collapse 帯 (sharp、経験法則): 奇数行 m∈[1,s−1] は j < j₀(m) = (s+1−m)/2 で証明済み oracle 行 A_{s+1}(j+1,z) (ρ≥0) または左帯 LB(ρ)=2[ρ奇]/0 (ρ<0) に完全 collapse し、境界 j₀ は sharp (奇数行 m∈[3,s−1]∪{s+1} はすべて j=j₀ で実際に oracle から逸脱、s=6..24 で機械確認)。s 奇 (K3727) では奇数行 collapse は全 j で成立したが、s 偶では鋭い吸収補題のパリティ条件 ρ≡z (2) が常に不成立 (ρ=2j+z+1−s≡z+1) となり、j₀ から異常窓が現れる。20,920 セル (s=6..18 core + 20,22,24 純ホールドアウト、z≤s+46、R≥1) BAD=0"
kind: empirical-law
status: holdout-verified
topics: [grundy, residual-games]
aliases: [even-s odd-row collapse band, sharp collapse boundary, anomaly window onset, parity obstruction of absorption]
relations:
- type: extends
  target: K3720
  note: "2 値族 T_s (K3720) の even-s 奇数行の帯法則。K3728 (偶数行) と合わせて even-s 左部の行分類の前半が完成"
- type: related
  target: K3727
  note: "s 奇の奇数行 collapse (全 j、吸収補題で機構説明) の even-s 対応版。s 偶ではパリティ障害で collapse が j₀ で切れ、窓が現れる"
- type: related
  target: K3728
  note: "同一セッションの偶数行完全 map。奇数行窓内の A 子 (m−1, j, z) は偶数行で K3728 により既知 — 窓の合同 R 帰納の部品"
- type: depends_on
  target: K3717
  note: "collapse 先の oracle 行 A_{s+1}(j+1,z) の値は K3717 (証明済み)。ρ<0 の左帯値 LB(ρ) は K3726 対応"
artifacts:
- path: research/experiments/cm7-twovalue-2230z-20261228/verify_oddrows_band.py
  role: verifier
  note: 帯法則の全グリッド検証 (20,920 セル BAD=0、s=6..18 core + 20,22,24 純ホールドアウト)
- path: research/experiments/cm7-twovalue-2230z-20261228/output/verify_oddrows_band.txt
  role: log
  note: 検証ログ (ALL PASS、engine pin 447f639d)
- path: research/experiments/cm7-twovalue-2230z-20261228/verify_band_sharp.py
  role: verifier
  note: 境界の sharpness 検証 (全奇数行が j=j₀ で逸脱、s=6..24)
- path: research/experiments/cm7-twovalue-2230z-20261228/output/verify_band_sharp.txt
  role: log
  note: sharpness ログ (ALL ROWS DEVIATE AT j0)
- path: research/experiments/cm7-twovalue-2230z-20261228/map_oddrows_evens.py
  role: probe
  note: 奇数行の (m,j) 逸脱数地図 (s=6..12) — 帯と窓の境界が j₀=(s+1−m)/2 であることの発見
- path: research/experiments/cm7-twovalue-2230z-20261228/output/map_oddrows_evens.txt
  role: output
  note: 逸脱数地図
- path: research/experiments/cm7-twovalue-2230z-20261228/probe_oddrows_z.py
  role: probe
  note: 逸脱 z 集合の抽出 (s=8, 12) — すべて初期区間 (z ≤ s−j+[j 奇] / 偶数 z ≤ s−1−j)
- path: research/experiments/cm7-twovalue-2230z-20261228/output/probe_oddrows_z.txt
  role: output
  note: 逸脱 z 集合
- path: research/experiments/cm7-twovalue-2230z-20261228/probe_oddrows_vals.py
  role: probe
  note: 逸脱セルの値の抽出 (s=10, 12) — 窓内の値形式 atlas (PURE(1)/ECHO(s−j,1)/ECHO(s−1−j,0)/FIT@(s−j)/FIT1(s+1−j) 族、次課題の資料)
- path: research/experiments/cm7-twovalue-2230z-20261228/output/probe_oddrows_vals.txt
  role: output
  note: 逸脱値 atlas
- path: research/experiments/cm7-twovalue-2230z-20261228/NOTES-twovalue.md
  role: notes
  note: §15 (collapse 帯・sharpness・窓 atlas・パリティ障害)
---

# T_s (s 偶) 奇数行の collapse 帯

## 主張 (s 偶 ≥ 6、奇数 m ∈ [1, s−1])

T_s(m,j,z) := H(m+2j+z−s, (m,1^j), z)、R = m+2j+z−s ≥ 1、
ρ = 2j+z+1−s。j₀(m) := (s+1−m)/2 とおく。

**帯法則**: j < j₀(m) のとき
- ρ ≥ 0: T_s(m,j,z) = **A_{s+1}(j+1,z)** = H(ρ, 1^{j+1}, z)
  (K3717 で証明済みの oracle 行)
- ρ < 0: T_s(m,j,z) = **LB(ρ) = 2[ρ 奇]/0** (左帯)

**sharpness**: 境界は sharp — 奇数行 m∈[3,s−1] の行は j = j₀ で
必ず oracle/LB から逸脱する (s=6..24 の全行で機械確認)。
top 行 m=s+1 (j₀=0) は帯を持たず全 j が窓。

## 検証 (engine pin 447f639d)

verify_oddrows_band.py: s=6..18 (core) + 20, 22, 24 (純ホールドアウト)、
奇数 m∈[1,s−1]、j∈[0,j₀(m))、z∈[0,s+46]、R≥1。計 **20,920 セル
BAD=0**。verify_band_sharp.py: s=6..24 の全奇数行が j=j₀ で逸脱
(ALL ROWS DEVIATE AT j0)。

## 構造的な注記

- **パリティ障害**: 鋭い吸収補題 (K3720) の条件 ρ ≡ z (mod 2) は
  s 偶では ρ = 2j+z+1−s ≡ z+1 (mod 2) となり**常に不成立**。
  s 奇 (K3727) の全 j collapse はこの補題で機構説明されるが、
  s 偶の帯内 collapse がなぜ成立するかは別機構の問題 (未解決)。
  collapse の破れる位置 j₀ = (s+1−m)/2 は m+2j₀ = s+1、すなわち
  位置のサイズ m+2j が s+1 に達する点。
- **窓の atlas** (probe_oddrows_z / probe_oddrows_vals、s=8..12):
  逸脱 z 集合はすべて初期区間 (z ≤ s−j+[j 奇] または
  偶数 z ≤ s−1−j)。窓内の値は PURE(1) (m=s+1, j 偶) /
  ECHO(s−j, 1) (j 偶, m≡3 (4)) / ECHO(s−1−j, 0) (j 奇の一部) /
  FIT@(s−j) (j 偶, m≡1 (4), m<s+1) / FIT1(s+1−j) (j 奇の一部) の
  族で、m mod 4・j パリティ・s mod 4 に依存 (完全な law map は
  次課題)。
- **帰納の見通し**: 窓内の奇数行の子は A 子 (偶数行、K3728 で既知)・
  C 子 (j−1: 帯内なら oracle、窓内なら窓の行)・z 手 (自分の z−1)。
  onset 列 j₀ から C 鎖で順に決まり、K3727 と同じ合同 R 帰納の
  even-s 版が組める。

## エピステミック状態

- **経験法則 (有限検証)**。全称定理ではない。検証窓は s≤24、
  j<j₀(m)、z≤s+46。pinned engine model 447f639d 内。
  11×11 等の個別局面主張は含まない。
- sharpness は有限検証 (s≤24 の全奇数行)。
- 窓内の law map は未完成 (値形式族の特定まで)。完成すれば
  K3727 型の合同 R 帰納で even-s 全行が閉じ、K3721 相互帰納の
  相手側が完成する。

## 次課題

- 窓内の値形式族の完全法則化 (m mod 4 × j パリティ × s mod 4)。
- 帯内 collapse の機構 (パリティ障害下でなぜ成立するか)。
- even-s 全行 map 完成後、合同 R 帰納 (K3727 型) で閉じる。

## 追記: 拡張検証 (同セッション)

extend_checks.py で帯法則を z ≤ 300 まで拡張検証
(s=8,12,16,20 の全帯セル): 35,890 セル BAD=0。
出版時の検証窓 (z≤s+46) を大きく超えて成立。
