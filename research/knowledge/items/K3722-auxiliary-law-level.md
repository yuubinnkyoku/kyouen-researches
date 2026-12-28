---
id: K3722
title: "auxiliary の法則レベル確立と吸収補題の条件付き証明: Q LOSS ⇒ A 子 WIN は K3717 (証明済み A 法則) × K3721 (偶数行法則) × s' 一様パターン代数で導出 (formula-vs-formula 77,844 セル + formula-vs-engine 155,588 セル BAD=0)、j=0 基底は両側証明済み法則のみ (K3716×K3717、2,106 セル) で閉じる。帰納骨格の窓 claims は ρ≥1 で 77,194 点全成立。残る gap は ρ=0 境界族 T_s(m,j,s−2j−1)=0 (j=0 証明済み、j≥1 未証明、engine 825 テスト BAD=0) のみ。吸収補題 ⟹ 奇数行 collapse が K3721 条件付きで定理化"
kind: theorem
status: conditional
topics: [grundy, residual-games]
aliases: [auxiliary law-level derivation, absorption lemma conditional proof, rho=0 boundary family, leftmost diagonal base, odd-row collapse theorem conditional]
relations:
- type: derives-from
  target: K3717
  note: "Q 側公式 (t 偶数: 階段 ECHO(w,0) w=t−1−2⌊k/2⌋ / k=t−1 FIT@1 / k≥t 純パリティ) と j=0 基底の Q0=FIT@s'。証明済み"
- type: derives-from
  target: K3716
  note: "j=0 基底の P0=S_{s'}(m,z)=ECHO(s',0) (基底行 1≤m≤c、w=c−1+(m%2))。証明済み"
- type: derives-from
  target: K3721
  note: "A 側公式 (偶数行 waterfall 法則)。本項の条件 (empirical)"
- type: extends
  target: K3720
  note: "K3720 §5-§6 の吸収補題・auxiliary を法則レベルに昇格。残る gap (ρ=0 境界族) を特定し、collapse の定理化への道を確定"
artifacts:
- path: research/experiments/cm7-twovalue-2230z-20261228/NOTES-twovalue.md
  role: notes
  note: §10 に全体構造 (K3720 NOTES と共用)
- path: research/experiments/cm7-twovalue-2230z-20261228/verify_auxiliary.py
  role: verification
  note: 公式実装 (K3716/K3717/K3721) + formula-vs-formula + formula-vs-engine + 窓 claims の機械検証
- path: research/experiments/cm7-twovalue-2230z-20261228/output/verify_auxiliary.txt
  role: output
  note: 検証ログ (ALL PASS)
---

# auxiliary の法則レベル確立と吸収補題の条件付き証明

## 主張

**auxiliary** (K3720 §6): s' 奇 ≥ 3、e 偶 ∈ [2, s'−1]、j ≥ 1、
z ≥ max(0, s'−2j−1) に対し、Q = A_{s'+1}(j+1, z) が LOSS ならば
A = T_{s'}(e, j, z) は WIN。

これが **K3717 (証明済み) + K3721 (偶数行法則) + s' に一様な
パターン代数** から導出されることを機械検証した:

1. **ケース解析** (手導出、s' 非依存・パリティのみで分岐):
   - j 奇: Q-LOSS は z ≥ s'−j または (z ≤ s'−j−1 かつ z ≡ s'−j)。
     E/F 奇数列 ECHO(s'−j, 0) (σ=1)・misfire PURE(1)・例外列
     ECHO(s'−j, 0) はいずれもこれらの点で WIN。
   - j 偶: Q-LOSS は (z ≤ s'−j かつ z ≢ s'−j)。E/F 非例外
     FIT(s'−j+1, 0) は z ≤ s'−j+1 で WIN。例外列・misfire
     ECHO(s'−1−j, 0) (σ=0) は z = s'−j (頭の上) または
     z ≤ s'−1−j で paritry 一致で WIN。
   - j = s'−1 (偶): Q-LOSS は z=0 のみ。各パターンとも z=0 で WIN。
   - j ≥ s' 奇: Q は純パリティ LOSS、A は PURE(1) で WIN。
2. **機械検証**: 公式を s'=3..25 奇・全 e・j ≤ s'+6・窓内 z の
   グリッドで (a) formula-vs-formula (auxiliary 含む 77,844 セル)、
   (b) formula-vs-engine (Q 側 77,844 + A 側 77,844 セル)、
   すべて BAD=0。

## 吸収補題の条件付き証明 (R 帰納)

- **j=0 基底** (両側証明済み法則のみ): 窓 (ρ ≡ z、ρ ≤ z+1−m、
  ρ ≥ 0 ⟺ z ≥ s'−1) で P0 = S_{s'}(m, z) = ECHO(s', 0) (K3716) と
  Q0 = FIT@s' (K3717) が一致 (z = s'−1: 両方 0、z = s': 両方 2、
  z > s': 両方 1)。2,106 セル機械検証 BAD=0。
- **j ≥ 1 帰納段** (ρ ≥ 1): P の C 子・Z 子は定義域条件を保ち
  (77,194 点で機械検証、ρ ≥ 1 では全件成立)、補題自身により
  Q の C' 子・Z' 子と正確に一致。よって補題は auxiliary に帰着。
- **残る gap**: ρ = 0 境界 (650 グリッド点)。ここでは Q が終端
  (R < 0 への子は存在しない) で reduction が構成上適用不能。
  必要なのは左端対角線族 T_s(m, j, s−2j−1) = 0 (m 奇 ≤ s)。
  j=0 は K3716 で証明済み (ECHO(s, 0) の z = s−1 は 0)。
  j ≥ 1 は未証明 (engine 825 テスト BAD=0 で経験的に成立)。

**系 (条件付き)**: K3721 と ρ=0 境界族が成り立てば、吸収補題が
全称成立し、**奇数行 collapse (T_s の odd m ≤ s 行 = 証明済み
A_{s+1} oracle 行) が定理になる**。これが K3718/K3719 の b=1 行
の値を確定し、全ライン証明の背骨を閉じる。

## エピステミック状態

kind: theorem だが status: **conditional** — 条件は K3721 (empirical)
と ρ=0 境界族 (未証明)。導出自体 (パターン代数・窓 claims・基底) は
機械検証済み (engine pin 447f639d)。全称主張は条件の下でのみ有効。

## 次課題

- ρ=0 境界族 T_s(m, j, s−2j−1) = 0 の証明。子の構造は
  T_s(m, j−1, s−2j) (ρ=−1、窓の外) に渡るため、窓の外側
  (opposite-parity / even-s T 族の左部) の法則化が必要になる
  可能性が高い。
- K3721 自体の証明 (相互帰納の相手側: even-s T の左部行)。

## 追記 (K3726 による gap 閉鎖)

「次課題」の ρ=0 境界族 T_s(m,j,s−2j−1)=0 は K3726 で導出・検証された
(左帯奇数法則 + K3721 公式の mex 再構成、engine 1,632 セル BAD=0)。
これにより本項の条件付き証明の gap は閉じ、吸収補題は K3721 のみを
条件とする条件付き定理になった (K3726 参照)。

## 其後の展開 (K3727、2026-12-29)

ρ=0 境界族は K3726 で閉鎖済み。さらに K3727 により、吸収補題の
経験的条件 (K3721) を含む統一 2 法則 map が合同 R 帰納で閉包し、
必要な基底は証明済み K3717 oracle + R=0 (+ 空局面=0) のみになった
(pinned engine model 内、174,148 点で law-vs-engine・帰納ステップ
とも BAD=0、holdout s=31,33 含む)。本項の「K3721 条件付き」は
K3727 で解消。あわせて K3721 に j=0 例外列の corrigendum。
