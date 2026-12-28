---
id: K3655
title: "定理 T3 — (3^z, 2^j, 1^k) 族 C 対角線の閉形式 (最大トークン 3 の全域) と補題 BTT (TW beyond-top 全域化)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [Theorem T3, threes-chain closed form, T3(z,j,k,w), max-token-3 closed form, Lemma BTT, beyond-top universal, spike at d*=s-5, grand spike conjecture d*=s-(2M-1)]
relations:
- type: extends
  target: K3654
  note: 定理 TW を最大トークン 3 の全域族 (3^z,2^j,1^k) に一般化。z=0 層は TW そのもの。補題 BTT は K3654 系 2 の条件 (z ≥ 3, z+k ≥ 3) を除去して全称化
- type: depends_on
  target: K3654
  note: TW の鎖・top 閉形式・補題 Q (Q(m) = m mod 2)・補題 R (R(m) = 2)・例外 T(1,0,0) = 0 を z=1 層の A3 子評価で使用
- type: depends_on
  target: K3646
  note: 補題 BTT の主ケース (z+k ≥ 3, w ≥ 3) で DST を使用
- type: extended-by
  target: K3656
  note: 定理 GM が最大トークン M ≥ 2 の全族に一般化し、備考の「大予想 d* = s−(2M−1)」を全称証明 (T3 は M = 3 インスタンス、BTT は M = 2 の suffix 則として包含)
artifacts:
- path: research/experiments/threes-chain-tightness-20261228/PROOF-T3.md
  role: proof
  note: 補題 E/h/g (空ゲーム・1 トークン・2 トークン) + 補題 BTT (DST + 補題 Q + 3 小族の直接帰納) + 補題 M3 (子構造) + (z,j,k,w) 辞書式帰納による完全証明 (z=1 層・z ≥ 2 層)
- path: research/experiments/threes-chain-tightness-20261228/verify_t3.py
  role: verifier
  note: E/h/g 428 セル・BTT 704・T3 閉形式 9,459・z=0 層統合 770・系 1 (スパイク一意性)・TAMPER 4/4 で TOTAL BAD = 0
- path: research/experiments/threes-chain-tightness-20261228/engine.py
  role: code
  note: pin 447f639d (dstab・twos-chain キットと同一 blob)
- path: research/experiments/threes-chain-tightness-20261228/output/output_verify_t3.txt
  role: output
  note: ALL LEMMAS VERIFIED の実行記録
date: 2026-12-28
---

## 定理 T3 ((3^z, 2^j, 1^k) 族の C 対角線閉形式)

族セルを
T3(z, j, k, w) := H(4z+3j+2k+w−3, (3^z, 2^j, 1^k), w)
(z, j, k ≥ 0, z+j ≥ 1, w ≥ 0; s = 3z+2j+k, σ = s mod 2,
d = (z+j+k)+w−3) とおき、w* = j + 2·max(z−1, 0) とすると

$$T3(z,j,k,w) = \begin{cases} 1 \oplus \sigma & w < w^* \\\\ 2 & w = w^* \\\\ \sigma & w > w^* \end{cases}$$

唯一の例外は退化セル T3(0,1,0,0) = 0 (R = 0、TW 例外の継承) と
T3(1,0,0,0) = 1 (R = 1)。z = 0 層は TW (K3654) + 補題 BTT に帰着し、
本定理は最大トークン ≤ 3 のすべての多重集合の C 対角線を支配する。

### 証明の構造 (PROOF-T3.md・完全証明)

**(1) 補助法則**: 補題 E (H(R, (), z) = 0)、補題 h (単一 1 トークン:
R = 0 → 0、R = 1 ∧ z ≥ 1 → 2、それ以外 → 1)、補題 g (2 個の
1 トークン: R = 3, z = 2 でのみ値 2、R ≥ 4 で 0 など)。
いずれも R に関する帰納で第一原理から証明。

**(2) 補題 BTT (TW beyond-top の全称化)**: z ≥ 1, k ≥ 0, w ≥ z+1 で
T(z,k,w) = k mod 2。主ケース (z+k ≥ 3, w ≥ 3) は DST、z = 1, w = 2 は
補題 Q、小族 (1,0)・(1,1)・(2,0) は直接帰納 (A 子は h/g、B 子は
相互帰納)。K3654 系 2 の条件 (z ≥ 3, z+k ≥ 3) を除去。

**(3) 補題 M3 (子構造)**: R の係数はトークン値 t に対して t+1
(3→4, 2→3, 1→2) で、各着手で R が 1 減る: A3 子は (z−1, j+1, k, w)、
A2 子は (z, j−1, k+1, w)、B 子は (z, j, k−1, w+1)、C は 1 ⊕ T3(z,j,k,w−1)。
z = 1 の A3 子は TW セル T(j+1, k, w)。

**(4) z = 1 層** (w* = j、(j,k,w) 辞書式帰納): prefix はオプション
⊆ {σ, 2} (A3 子の鎖値が σ を供給) で mex = 1⊕σ。spike は
オプション = {σ, 1⊕σ} で mex = 2 (j = k = 0 のみ TW 例外 T(1,0,0) = 0
が入り T3(1,0,0,0) = 1 が例外)。suffix はオプション ⊆ {1⊕σ, 2, 3}
で mex = σ。特殊族 (1,0,0,·) は例外を織り込み w について直接帰納。

**(5) z ≥ 2 層** (w* = 2z+j−2、(z,j,k,w) 辞書式帰納): A3/A2 子の
w*_c = w*−1、B 子の w*_c = w*。prefix: オプション ⊆ {σ, 2} で
mex = 1⊕σ。spike: A3/A2/B 子はすべて suffix (値 1⊕σ)、C は σ で
mex = 2。suffix: オプション ⊆ {1⊕σ, 3} で mex = σ。

### 系 1 (スパイク位置の普遍性)

z ≥ 1 では C 対角線の値 2 のセル (スパイク) はちょうど 1 セルで、
その d 座標は d* = s−5 (構成 j, k に依存しない)。z = 0 (最大トークン 2)
では d* = s−3 (TW)。prefix は 1⊕σ、suffix は σ のサンドイッチ型。

### 系 2 (K3654 系 2 の強化)

補題 BTT により、K3654 系 2 の「w ≥ z+1 では値 k mod 2」の条件
(z ≥ 3, z+k ≥ 3) は不要 (すべての z ≥ 1, k ≥ 0 で成立)。

### 備考 (観測・予想、未証明)

- 最大トークン 4 の族 (4^z, 3^u, 2^j, 1^k) でも同一構造を観測
  (R = 5z+4u+3j+2k+w−3、w* = 3z+2u+j−4 (z ≥ 1)、スパイクは
  d* = s−7、3,564 セルの有限プローブで 0 違反)。
- **大予想**: 最大トークン M の族の C 対角線スパイクは
  d* = s−(2M−1) に位置し、prefix は 1⊕σ、suffix は σ。
  (追記: K3656 定理 GM により全称証明済み。本備考は歴史的記録。)
- 11×11 には関与しない。verdicts 不消費・WIN/LOSS 判定は
  chain-owner 専権・check.py / build.py 未実行 (PC 到達不可)。
