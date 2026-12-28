---
id: K3656
title: "定理 GM — 最大トークン M の族の C 対角線閉形式とスパイク位置の普遍法則 d* = s−(2M−1)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [Theorem GM, grand max-token closed form, spike position law, d*=s-(2M-1), composition lex induction, unified TW/T3]
relations:
- type: extends
  target: K3654
  note: 定理 TW (M=2) を全最大トークン M ≥ 2 に一般化。スパイク位置 d* = s−3 (M=2) は普遍則 d* = s−(2M−1) の最初のインスタンス
- type: extends
  target: K3655
  note: 定理 T3 (M=3) と補題 BTT を統合し、K3655 備考の M=4 観測と「大予想 d* = s−(2M−1)」を全称証明
- type: related
  target: K3646
  note: 系 3: DST 大レンジのタイトネスで d = s−3 を不安定にできるのは最大トークン 2 の族のみ (M ≥ 3 では d = s−3 は既に suffix σ) という構造的描像
- type: extended-by
  target: K3658
  note: 定理 GU が M = 1 (all-ones、AO からの導出で w* = 2・例外なし) を加え、全組成の C 対角線を単一閉形式に大統一。スパイク普遍法則 d* = s−(2M−1) が全称完成
artifacts:
- path: research/experiments/grand-maxtoken-closedform-20261228/PROOF-GM.md
  role: proof
  note: 補題 GM-M (子構造・w* の子座標則: A_M 子は a_M ≥ 2 で w*−1、a_M = 1 で (M−1) 族の w*+1、B 子は w*) + 外側 M 帰納 × 内側組成辞書式帰納による完全証明
- path: research/experiments/grand-maxtoken-closedform-20261228/verify_gm.py
  role: verifier
  note: M=2..6 組成グリッド 5,338 セル・系 1 (スパイク一意性・d* = s−(2M−1)) 1,059 セル・例外 2・TAMPER 4/4 で TOTAL BAD = 0
- path: research/experiments/grand-maxtoken-closedform-20261228/engine.py
  role: code
  note: pin 447f639d (dstab・twos-chain・threes-chain キットと同一 blob)
- path: research/experiments/grand-maxtoken-closedform-20261228/output/output_verify_gm.txt
  role: output
  note: ALL LEMMAS VERIFIED の実行記録
date: 2026-12-28
---

## 定理 GM (最大トークン M の族の C 対角線閉形式)

組成 a = (a_M, …, a_2, a_1) (最大トークン M ≥ 2) に対し
s = Σ t·a_t、σ = s mod 2、Σ′ = Σ_{t≥2} (t−1)a_t、
w*(a) = Σ′ − 2(M−2)、R(a,w) = Σ (t+1)a_t + w − 3 とおき、
族セル T_a(w) := H(R(a,w), X_a, w) (C 対角線) を定義する。このとき

$$T_a(w) = \begin{cases} 1 \oplus \sigma & w < w^*(a) \\\\ 2 & w = w^*(a) \\\\ \sigma & w > w^*(a) \end{cases}$$

唯一の例外は退化セル T_{(2,)}(0) = 0 (R = 0) と T_{(3,)}(0) = 1 (R = 1)。
M = 2 は TW (K3654) + BTT (K3655)、M = 3 は T3 (K3655) と一致し、
本定理はすべての最大トークン M ≥ 2 の族を一斉に支配する。

### 証明の構造 (PROOF-GM.md・完全証明)

**(1) 補題 GM-M (子構造)**: R の係数はトークン値 t に対して t+1。
A_t 手 (t ≥ 2) は (a_t−1, a_{t−1}+1)、B 手は (a_1−1, w+1)、
C 手は 1 ⊕ T_a(w−1)。すべての子で σ_c = 1⊕σ。
w* の子座標: A_t (t < M)・A_M (a_M ≥ 2) は w*−1、
A_M (a_M = 1) は (M−1) 族で w*+1、B は w*。

**(2) 二重帰納**: 外側は M (基底 M = 2 は TW + BTT)、内側は組成
(a_M, …, a_1) の辞書式 + w。A_M (a_M = 1) 子だけ (M−1) 族に落ち、
他はすべて真に小さい。

**(3) スライス a_M ≥ 2**: prefix はオプション ⊆ {σ, 2} ∋ σ (A_M 子)
で mex = 1⊕σ。spike は A_M/A_t/B 子がすべて suffix (1⊕σ) で
C が σ、mex = 2。suffix はオプション ⊆ {1⊕σ, 3} ∋ 1⊕σ で mex = σ。

**(4) スライス a_M = 1**: A_M 子は (M−1) 族 (w*_c = w*+1)。
prefix: A_M 子の prefix 値が σ を供給。spike: A_M 子は prefix (σ)、
A_t/B 子は suffix (1⊕σ) で mex = 2。suffix: w = w*+1 では A_M 子が
子の spike (2)、w ≥ w*+2 では子の suffix (1⊕σ)。

**(5) 純族 (M^1)**: w* = 3−M。M ≥ 4 は全セル suffix。
(3,) w=0 が例外 (mex{0} = 1)、(3,) w=1 と (4,) w=0 は例外値を
織り込んで主張どおり。M ≥ 5 は (M−1) mod 2 のみの子で mex = σ。

**(6) 例外の完全性**: 例外値の親は有限個 (A_3 親・C 親・A_4 親) で
すべて §3–§5 で明示処理。他のセルは例外子を参照しない。

### 系 1 (スパイク位置の普遍法則)

w* ≥ 0 のときスパイク (値 2) は C 対角線上ちょうど 1 セルで
d* = s − (2M−1) (M = 2: s−3、M = 3: s−5、M = 4: s−7、…)。
d* = (トークン数) + w* − 3 と s − (トークン数) = Σ′ から従う。
スパイクの d 座標は組成の細部に依存せず M のみで決まる。
w* < 0 (純 (M^1)、M ≥ 4) では C 対角線に値 2 のセルは存在しない。

### 系 2 (TW・T3 の統合)

K3654 (TW)・K3655 (T3 + BTT) は M = 2・3 のインスタンス。
K3655 備考の M=4 観測 (3,564 セル) と「大予想 d* = s−(2M−1)」は
本定理により全称確定。

### 系 3 (DST タイトネスへの接続)

DST 大レンジ (d ≥ s−2 安定) の直前セル d = s−3 を不安定 (値 ≠ σ)
にできるのは最大トークン 2 の族のみ: M = 2 はスパイク d* = s−3、
M ≥ 3 は d* ≤ s−5 で d = s−3 は suffix (σ)。タイトネス証人
(2^z, 1^k) (K3654 系 1) の本質性の構造的説明。

### 検証 (verify_gm.py, ALL LEMMAS VERIFIED, TOTAL BAD = 0)

M=2: 748・M=3: 2,266・M=4: 1,456・M=5: 678・M=6: 190 セル
(組成グリッド)・系 1: 1,059 セル・例外 2・TAMPER 4/4。

### 備考

- 主張は最大トークン ≥ 2 の族の C 対角線セルに限った (出版時点)。
  **K3658 (定理 GU) が M = 1 を統合し、全組成の C 対角線が同一閉形式
  に従うことを確定した** (all-ones では w* = 2・例外なし)。C 対角線以外の
  セル (一般 X のスパイク窓 1 ≤ d < B(s,z) の内部構造) は今後課題。
- 有限検証は M ≤ 6。全称側は人的証明による。
- 11×11 には関与しない。verdicts 不消費・WIN/LOSS 判定は
  chain-owner 専権・check.py / build.py 未実行 (PC 到達不可)。
