---
id: K3654
title: "定理 TW — (2^z, 1^k) 族 C 対角線の閉形式と DST タイトネスの全称化"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [Theorem TW, twos-chain closed form, T(z,k,w), C-diagonal closed form, DST tightness generalization, spike profile, QRS cluster]
relations:
- type: extends
  target: K3646
  note: DST 大レンジのタイトネスの未完部分「(2^z, 1^k) 族の一般 (z, k) 不安定性」を全称証明で解決。大レンジ境界 B(s,z) = max(1, s−2, z) の s−2 がすべての z ≥ 3 で無条件に最適と確定
- type: depends_on
  target: K3641
  note: 定理 AO の 3 インスタンス (AO0(m) = AO1(m) = m mod 2, AO2(m) = 2) を族 1 (QRS クラスタ) の A 子評価で使用
- type: related
  target: K3645
  note: 定理 DT と同様の「単純族の全域閉形式」路線。TW は (2^z, 1^k) の C 対角線セルに限り、一般 X のスパイク窓構造は扱わない
- type: extended-by
  target: K3655
  note: 定理 T3 が最大トークン 3 の全域族 (3^z,2^j,1^k) に一般化 (z=0 層は TW そのまま)。補題 BTT は系 2 の条件 (z ≥ 3, z+k ≥ 3) を除去して全称化
artifacts:
- path: research/experiments/twos-chain-tightness-20261228/PROOF-TW.md
  role: proof
  note: 補題 M (A/B/C 子構造) + (z,k,w) 辞書式帰納による完全証明 (族 1 = QRS クラスタ S/R/Q、族 2 = 補題 F2c/F2t、族 z ≥ 3 = 補題 Fc/Ft)
- path: research/experiments/twos-chain-tightness-20261228/verify_tw.py
  role: verifier
  note: 鎖閉形式 1,373 セル・QRS 63・AO インスタンス 62・直接セル 6・域外 DST 208・系 1 拡張 250・TAMPER 4/4 で TOTAL BAD = 0
- path: research/experiments/twos-chain-tightness-20261228/engine.py
  role: code
  note: pin 447f639d (dstab-tight-z3-1545z キットと同一 blob)
- path: research/experiments/twos-chain-tightness-20261228/output/output_verify_tw.txt
  role: output
  note: ALL LEMMAS VERIFIED の実行記録
date: 2026-12-28
---

## 定理 TW ((2^z, 1^k) 族の C 対角線閉形式)

族セルを
T(z, k, w) := H(3z+2k+w−3, (2^z, 1^k), w) (z ≥ 1, k ≥ 0, 0 ≤ w ≤ z)
とする (s = 2z+k、d = s−z+w−3、w = z のとき d = s−3)。このとき

$$T(z,k,w) = \begin{cases} 2 & w = z \\\\ 1 \oplus (k \bmod 2) & w < z \end{cases}$$

唯一の例外は T(1, 0, 0) = H(0, (2,), 0) = 0 (R = 0 の退化セル)。

### 証明の構造 (PROOF-TW.md・完全証明)

**(1) 補題 M (子構造)**: A 手 (2 を 1 に) の子は族セル T(z−1, k+1, w)、
B 手 (1 を除去しパラメータ +1) の子は T(z, k−1, w+1)、C 手はオプション
1 ⊕ T(z, k, w−1)。top w = z の A/B 子は域外セル (s−1, d = s−3,
パラメータ z / z+1) で DST 安定。

**(2) 族 1 (z = 1, QRS クラスタ)**: S(m) = H(2m, (2,1^m), 0) は
S(0) = 0・m ≥ 1 で 1 ⊕ (m mod 2)、R(m) = H(2m+1, ·, 1) = 2、
Q(m) = H(2m+2, ·, 2) = m mod 2。A 子は AO0/AO1/AO2 (K3641)、
B 子は m−1 側 (帰納)、Q の B 子は m ≥ 3 で DST 安定・m = 1, 2 は
直接セル H(3,(2,),3) = 0・H(5,(2,1),3) = 1。

**(3) 族 2 (z = 2)**: T(2,k,0) = T(2,k,1) = 1 ⊕ (k mod 2) (補題 F2c)、
T(2,k,2) = 2 (補題 F2t、B 子は k ≥ 2 で DST 安定・k = 1 は直接セル
H(6,(2,2),3) = 0)。

**(4) 族 z ≥ 3**: 補題 Fc (鎖 w ≤ z−1 は 1 ⊕ (k mod 2))・補題 Ft
(top w = z は 2)。A 子は族 z−1、B 子は k−1 側、top の A/B 子は
DST 安定の域外セル (値 1 ⊕ (k mod 2))、C 子は w−1。(z, k, w) の
辞書式帰納で閉じる。

### 系 1 (DST タイトネスの全称化)

z ≥ 3, k ≥ 1, X = (2^z, 1^k), s = 2z+k に対し

- H(2s−3, X, z) = 2 ≠ s mod 2 (d = s−3 は不安定・値は 2)
- H(2s−2, X, z) = s mod 2 (d = s−2 は DST 安定)

したがって DST 大レンジ境界 B(s,z) = max(1, s−2, z) の s−2 は
すべての z ≥ 3 で最適 (K3646 で観測に留まっていた (2^z, 1^k) 族の
一般 (z, k) 不安定性の全称証明)。

### 系 2 (C 対角線のスパイク・プロファイル)

固定 (z, k) に対し w ↦ H(3z+2k+w−3, (2^z,1^k), w) は
w ≤ z−1 で 1 ⊕ (k mod 2)、w = z で 2、w ≥ z+1 で k mod 2 (DST)
のサンドイッチ型。スパイク (値 2) はパラメータが 2 の個数 z に一致する
ちょうど 1 セル w = z に現れる。
(追記: w ≥ z+1 の値 k mod 2 の条件 z ≥ 3, z+k ≥ 3 は
K3655 の補題 BTT で除去され全称化された。)

### 検証 (verify_tw.py, ALL LEMMAS VERIFIED, TOTAL BAD = 0)

鎖閉形式 845 (z ≤ 10, k ≤ 12) + 528 (z ≤ 8, 13 ≤ k ≤ 24)・
QRS 63・AO インスタンス 62・直接セル 6/6・域外 DST 208・
系 1 の有限拡張 250 (z ≤ 12, k ≤ 25, s ≤ 49)・TAMPER 検出 4/4。

### 備考

- 全称側は人的証明 (PROOF-TW.md)。機械検証は転写エラーの安全網であり、
  有限検証は全称主張の根拠ではない。
- 主張は族 X = (2^z, 1^k) の C 対角線セルに限る。一般 X のスパイク窓
  1 ≤ d < B(s,z) の内部構造は今後課題 (K3646 備考参照)。
- 11×11 には関与しない。verdicts 不消費・WIN/LOSS 判定は chain-owner
  専権・check.py / build.py 未実行 (PC 到達不可)。
