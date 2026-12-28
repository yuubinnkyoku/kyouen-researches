---
id: K3646
title: "定理 DST — z ≥ 3 での真の安定化一様境界 (3レンジ則) と定理 OV (深過剰在庫閉形式)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [Theorem DST, three-regime stabilization law, B(s,z)=max(1,s-2,z), Theorem OV, deep overstock closed form, z=2 tail law, W2'', T1n, M1']
relations:
- type: extends
  target: K3644
  note: 定理 DS の備考の未解決問題「z ≥ 3 での最適一様境界」を解決。DS 境界 max(1,s+z−2) は z ≤ 2 で最適のまま、z ≥ 3 では max(1,s−2,z) に改良される。DST の証明は DS を子の安定化に全面的に使用
- type: related
  target: K3640
  note: BND (H ≤ 2)・PBS/EV (R 偶は値 {0,1} かつ O が 0/1 を両方含まない) は証明全体で自由に使用
- type: related
  target: K3641
  note: 定理 AO の all-ones スパイク (z ≤ 1 は wrong-parity、z = 2 は値 2) は 3レンジの背景。z ≥ 3 では all-ones のスパイク位置 s+z−3 がレンジ境界の下に沈み、大レンジの支配族は (2^z,1^k) に交代
- type: related
  target: K3643
  note: 定理 ST の P(z) コーナー (z ≥ 3 では P(z) = {d ≤ z−1: d+z 奇}、z ≤ 14 で確認) が中間レンジのタイトネス証人 (単一トークン m ∈ [z,z+2] は d = z−1 で不安定)
- type: related
  target: K3645
  note: 定理 DT は z=2 tail law (W2″) の s=5 エッジと D7 の s=5 基底で使用
- type: extended-by
  target: K3654
  note: 大レンジのタイトネス証人 X = (2^z, 1^k) の一般 (z, k) 不安定性が定理 TW (C 対角線閉形式) で全称証明され、B(s,z) = max(1, s−2, z) の s−2 はすべての z ≥ 3 で無条件に最適と確定
artifacts:
- path: research/experiments/dstab-tight-z3-1545z-20261228/PROOF-DST.md
  role: proof
  note: OV の R 下降帰納、基礎補題 D1–D8 (z=0/1 近傍の値=σ法則・z=2 tail law W2″)、z=3/z ≥ 4 パッケージ (P0/W3a/P2z/P2/W1/P1) の辞書式帰納による完全証明
- path: research/experiments/dstab-tight-z3-1545z-20261228/verify_final.py
  role: verifier
  note: 14 チェック (D1–D8・P2z・OV・DST 安定域・タイトネス証人・P(z) パターン) s ≤ 18 全多重集合・z ≤ 12 で TOTAL BAD = 0
- path: research/experiments/dstab-tight-z3-1545z-20261228/engine.py
  role: code
  note: pin 447f639d (dstab-thm-1640z と同一 blob)
- path: research/experiments/dstab-tight-z3-1545z-20261228/output/output_verify_final.txt
  role: output
  note: ALL LEMMAS VERIFIED の実行記録
date: 2026-12-28
---

## 定理 DST (z ≥ 3 の 3レンジ安定化則) と定理 OV

**定理 OV (深過剰在庫閉形式)**: 1 ≤ R ≤ s(X)、z ≥ R なら
**H(R, X, z) = 2·(R mod 2)**。R 下降帰納で証明 (A/B 子は条件保存で
値 2·((R−1) mod 2)、C 子は 1⊕w、mex({w, 1⊕w}) = 2·(R mod 2))。
ST/DT の過剰在庫域の一般化。

**定理 DST (3レンジ則)**: z ≥ 3 に対し、すべての X (s = s(X)) で

$$B(s,z) = \max(1,\ s-2,\ z)$$

すなわち d ≥ B(s,z) ⟹ H(s+d, X, z) = s mod 2 であり、3 レンジ
- s ≤ z−1: 安定は d ≥ 1
- z ≤ s ≤ z+2: 安定は d ≥ z
- s ≥ z+3: 安定は d ≥ s−2

が成り立つ。z ≤ 2 では DS 境界 max(1, s+z−2) が引き続き最適
(all-ones が Dtrue = s+z−2 を強制)。z ≥ 3 では大レンジの支配族が
(2^z, 1^k) に交代し、境界は z 飽和して s−2 になる。

### 証明の構造 (PROOF-DST.md・完全証明)

**(1) 基礎層 (z = 0/1/2)**: 5 つの直接補題
- D1: z=1 bound−1 は安全 (値 ≠ 1⊕σ)、D2: z=0 bound−1 は値 = σ
  (いずれも A 子の DS 安定化が 1⊕σ を供給)
- D3/D4: z=0 の bound−2/−3 (no-1s) は値 = σ (孫の安定化で全 A 子が
  1⊕σ に単一値化)
- D5: z=1 bound−1 mixed は値 = σ
- D6 (M1′): X = (2^j, 1) の z=1 bound−2 は 0 ∈ O (A 子が D5 で値 0)
- D7 (T1n): z=1 の [s−4, s−3] (no-1s) は値 = σ (s 下降帰納)
- **D8 (W2″ = z=2 tail law)**: s ≥ 5, d ∈ [s−3, s−1] (全 X) で
  値 ≠ 1⊕σ。1∈X は B 子が P1/P2(3) 安定で 1⊕σ を供給、no-1s は
  A 子解析 (値 ∈ {1⊕σ, 2}) + 全 A 子 = 2 の場合の C 子フォールバック
  (D7 で値 σ → オプション 1⊕σ → mex = σ)。z=2 行で DS 境界の
  直前 3 セルが wrong-parity を取らない、が帰納の要。

**(2) z = 3 パッケージ**: P0(3) (s ≤ 2)・W3a(3) (s = 3, d ≤ 2 は
不安定側)・P2z(3) (s = 3, d ≥ 3 安定)・P2(3) (s ∈ [4,5], d ≥ 3)・
W1(3) (s ≥ 6, d = s−3 は値 ≠ 1⊕σ)・P1(3) (s ≥ 6, d ≥ s−2 安定)。
P1(3) の C 子は z = 2 に降り、D8 で閉じる。ここが前回までの唯一の
ギャップで、D1–D8 の基礎層で解消。

**(3) z ≥ 4 パッケージ (辞書式帰納)**: P0 (s ≤ z−1)・W3a (s = z,
d ≤ z−1)・P2z (s = z, d ≥ z)・P2 (s ∈ [z+1, z+2], d ≥ z)・
W1 (s ≥ z+3, d = s−3)・P1 (s ≥ z+3, d ≥ s−2)。各子は (s−1, ·) か
(·, z−1) に位置し辞書式で真に小さい。C 子の d = 0 エッジは OV
(値 2σ、オプション 1⊕2σ ∈ {1,3} は無害) で処理。

**タイトネス (一様最適性)**:
- 中間レンジ: 単一トークン m ∈ [z, z+2] は d = z−1 で不安定
  (ST: z ≥ 3 で z−1 ∈ P(z))。z ≤ 12 で 30 証人セル検証。
- 大レンジ: X = (2^z, 1^{s−z}) は d = s−3 で不安定・d = s−2 で安定。
  一般 (z, k) の全称証明は定理 TW (K3654) で完了:
  H(2s−3, X, z) = 2 ≠ s mod 2 (全 z ≥ 3, k ≥ 1)。

### 検証 (verify_final.py, ALL LEMMAS VERIFIED)

D1: 1,577 / D2: 1,575 / D3: 380 / D4: 378 / D5: 1,194 / D6: 7 /
D7: 760 / D8: 4,755 / P2z(3): 15 / P2z(z≥4): 795 /
OV スポット: 52,706 / DST 安定域 (z=3..12, s ≤ 18): 31,920 /
タイトネス証人: 52 / ST P(z) パターン (z ≤ 14): 114 —
すべて 0 違反 (s ≤ 18 全多重集合・z ≤ 12)。

### 備考

- 安定化の全称側 (d ≥ B ⟹ H = σ) は人的証明あり (PROOF-DST.md)。
  機械検証は転写エラーの安全網。
- 残る開放: 一般 X の有限スパイク窓 1 ≤ d < B(s,z) の内部構造
  (z ≥ 3 では窓が広く、W2″ がその最後の 3 セルを支配)、
  z = 1/z = 0 の mixed 近傍の完全記述。
  ((2^z, 1^k) 族の一般 (z, k) 不安定性は K3654 で解決済み)
- check.py / build.py は PC 到達不可のため未実行 (本日の高速レーン
  出版物と同一の注意)。
