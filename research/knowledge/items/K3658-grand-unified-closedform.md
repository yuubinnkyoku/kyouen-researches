---
id: K3658
title: "定理 GU — C 対角線閉形式の大統一 (全組成 M ≥ 1、スパイク普遍法則 d* = s−(2M−1) の全称完成)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [Theorem GU, grand unified C-diagonal closed form, all-ones C-diagonal, w*=2, spike law completed, M=1 extension]
relations:
- type: extends
  target: K3656
  note: 定理 GM (M ≥ 2) に M = 1 (all-ones) を加え、空でない全組成の C 対角線を単一閉形式 w* = Σ_{t≥2}(t−1)a_t − 2(M−2) で支配。例外は T_{(2,)}(0)=0 と T_{(3,)}(0)=1 のみで M=1 には例外なし
- type: builds-on
  target: K3641
  note: M = 1 の帰結 T_{(1^k)}(w) = 1⊕σ (w<2) / 2 (w=2) / σ (w>2) は定理 AO の閉形式からの直接導出 (主域の反対角 d=k−z+1 と C 対角線の交点 w=2、過剰在庫域 k ≤ 3 の全ケース明示処理)
- type: related
  target: K3646
  note: 系 1 により DST タイトネスの構造的描像 (d = s−3 を不安定にできるのは M=2 のみ) が全組成に対して確定
- type: related
  target: K3657
  note: 定理 MW (mixed X bound-2 layer、z=0,1,2 行の近境界セル) と相補: GU が C 対角線 (z=w) を全組成で決め、MW がその周辺の低 z 行 (z=0: d=s−4、z=1: d=s−3、z=2: d∈{s−2,s−1}) を決める。両者で K3654–K3656 プログラムの近傍層がほぼ覆われた
artifacts:
- path: research/experiments/grand-unified-closedform-20261228/PROOF-GU.md
  role: proof
  note: 定理 GU-M1 (AO からの直接導出・w による場合分けで主域・過剰在庫域・R=0 セルを全処理) + 定理 GU の統合声明 + 系 3 つ (スパイク普遍法則の全称完成・prefix プラトー長・AO 系 2 との整合)
- path: research/experiments/grand-unified-closedform-20261228/verify_gu.py
  role: verifier
  note: CHECK A (M=1 C 対角線 2,459 セル)・B (AO 転写との交叉検証 2,458 セル)・C (統一法則 M=1..6 全組成 2,432 個・75,352 セル・スパイク一意性+d* 法則)・D (例外 2)・TAMPER 4/4 で TOTAL BAD = 0
- path: research/experiments/grand-unified-closedform-20261228/engine.py
  role: code
  note: pin 447f639d (dstab・twos-chain・threes-chain・grand-maxtoken キットと同一 blob)
- path: research/experiments/grand-unified-closedform-20261228/output/output_verify_gu.txt
  role: output
  note: ALL LEMMAS VERIFIED の実行記録
date: 2026-12-28
---

## 定理 GU (C 対角線閉形式の大統一)

空でない任意の組成 a (最大トークン M ≥ 1) に対し
s = Σ t·a_t、σ = s mod 2、w*(a) = Σ_{t=2}^{M}(t−1)a_t − 2(M−2)、
R(a,w) = Σ (t+1)a_t + w − 3 とおくと、C 対角線族セル
T_a(w) := H(R(a,w), X_a, w) (定義域 R ≥ 0) は

$$T_a(w) = \begin{cases} 1 \oplus \sigma & w < w^*(a) \\\\
2 & w = w^*(a) \\\\
\sigma & w > w^*(a) \end{cases}$$

唯一の例外は T_{(2,)}(0) = 0 と T_{(3,)}(0) = 1 (M = 2・3 の退化セル)。
**M = 1 (all-ones) には例外がない**。

### 証明の構造 (PROOF-GU.md・完全証明)

- **M ≥ 2**: 定理 GM (K3656) がそのまま支配する。
- **M = 1 (定理 GU-M1)**: w* = Σ′ − 2(M−2) = 0 + 2 = **2**。
  C 対角線上 (k, d, z) = (k, k+w−3, w) を定理 AO (K3641) の閉形式に
  代入して場合分け:
  - w ≥ 3: d ≥ k ≥ 1 で主域。z 奇数は d ≤ k−1−z が w ≤ 1 で不成立、
    z 偶数 ≥ 4 は反対角 d = k−z+1 が w = 2 で不成立かつ d ≤ k−3−z が
    不成立。値 = σ (suffix)。
  - w = 2: k ≥ 2 は主域の反対角 d = k−z+1 = k−1 で値 2、
    k = 1 は過剰在庫域 n = 1 奇数・z ≥ n で値 2 (spike)。
  - w = 1: k ≥ 3 は主域 z 奇数で両条件が等号成立し 1⊕σ、
    k = 2 は n = 2 偶数 z ≡ 1 (mod 4) ∧ z ≤ 1 で 1、
    k = 1 は n = 0 偶数で条件不成立の 0。いずれも 1⊕σ (prefix)。
  - w = 0: k ≥ 4 は主域で両条件が等号成立し 1⊕σ、k = 3 は
    n = 3 奇数で 0、k = 2 は n = 1 奇数 z ≡ 0 (mod 4) で 1、
    k = 1 は R < 0 で定義域外。いずれも 1⊕σ (prefix)。
  - R = 0 セルは (k, w) = (1, 1) のみで H(0) = 0 = 1⊕σ (σ=1)。
    M = 1 で R ≤ 1 は (1,1) と (1,2) のみで、両方主張に適合
    (GM の例外に対応する細胞がない)。

### 系 1 (スパイク普遍法則の全称完成)

w* ≥ 0 かつ例外組成でないとき、C 対角線上の値 2 のセルは
ちょうど 1 つで d* = s − (2M−1) (M = 1: s−1、M = 2: s−3、
M = 3: s−5、…)。**M = 1 では w* = 2 が常に ≥ 0 なので、
all-ones の C 対角線は k によらず常に w = 2 にスパイクを持つ**
(d* = k−1 = s−1)。w* < 0 (M ≥ 3 の純・近純族 123 種を検証範囲で
確認) では値 2 のセルは存在しない。

### 系 2 (prefix プラトー長の一般則)

prefix の長さ = w* = Σ_{t≥2}(t−1)a_t − 2(M−2)。値 t のトークンは
1 個あたり (t−1) プラトーを伸ばし、最大トークンの存在は
2(M−2) プラトーを削る。M = 1 では常に 2 (組成非依存)、
M = 2 では a_2、M = 3 では a_2 + 2a_3 − 2。

### 系 3 (AO 系 2 との整合)

AO の「主域の値 2 は反対角 d = k−z+1 (z 偶数 ≥ 2) のみ」と
GU-M1 のスパイク w = 2 は一致する (C 対角線と反対角の交点は
k+w−3 = k−w+1 ⟺ w = 2 の 1 点)。

### 検証 (verify_gu.py, ALL LEMMAS VERIFIED, TOTAL BAD = 0)

- CHECK A: M=1 C 対角線 k ≤ 60・w ≤ 40、2,459 セル、スパイクは全 k で w=2 のみ
- CHECK B: AO 閉形式の独立転写 vs 生エンジン、2,458 セル (導出の転写ネット)
- CHECK C: 統一法則、max M = 1..6・全組成 2,432 個 (s ≤ {40,20,16,13,11,10})・
  75,352 セル、閉形式 + スパイク一意性 + d* = s−(2M−1)、w* < 0 の
  123 組成は値 2 なし
- CHECK D: 例外セル 2 個の値照合
- TAMPER: M=1 スパイク w=3・prefix 値 σ・w* 正則化項除去・d* = s−2M の
  4 改変主張をすべて検出

### 備考

- 主張は C 対角線セルに限る。並走レーンの定理 MW (K3657) が低 z 行
  (z=0: d=s−4、z=1: d=s−3、z=2: d∈{s−2,s−1}) の普遍則を証明済みで、
  C 対角線以外ではこの層が既に覆われている。残るは z ≥ 3 行と
  一般の (w, z) セル (スパイク窓 1 ≤ d < B(s,z) の深部構造)。
- 有限検証は M ≤ 6・s ≤ 40。全称側は人的証明 (GM + AO からの導出)。
- 11×11 には関与しない。verdicts 不消費・WIN/LOSS 判定は
  chain-owner 専権・check.py / build.py 未実行 (PC 到達不可)。
