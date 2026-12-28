---
id: K3657
title: "定理 MW — mixed X の bound−2 層: z ≤ 2 混合窓の一般則 (N1・MW2・MW1・MW0)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [Theorem MW, mixed bound-2 layer, MW0/MW1/MW2, Lemma N1, mixed window stability, (3,1) spike]
relations:
- type: extends
  target: K3654
  note: (2,1^k) 例外値が R/S ラインと一致することを独立再確認。「その他の全 mixed X が安定」を全称化し、M ラインを (2,1^k) 以外の全 X (トークン ≥ 2 を含む) に拡張 (例外 2 セルのみ)
- type: related
  target: K3656
  note: GM は C 対角線 (d−z = n(X)−3) を支配し、MW は bound−2 対角線 (d−z = s−4, s−3) を支配する。mixed X (s−n ≥ 3) では細胞集合が交わらない相補レイヤー (唯一の交点 (2,1)@z=2,d=1 = TW T(1,1,2) で値一致)
- type: depends_on
  target: K3641
  note: 純ストック族 AO (all-ones 子の評価: A2 子の (1^{b+1}) と B 子の反対角)
- type: depends_on
  target: K3643
  note: ST (単一トークン閉形式、MW1 の (3,1) B 子 = (3)@z=2,d=1 ∈ P(2) の評価)
- type: depends_on
  target: K3644
  note: DS (MW2(i) の A2 子 o=0 安定域)
- type: depends_on
  target: K3646
  note: DST (MW2 の B 子 z=3 安定域) + D1/D2/D5/D7 (PROOF-DST 巻末の no-1s/mixed 補題)
artifacts:
- path: research/experiments/mixed-bound2-1700z-20261228/PROOF-MW.md
  role: proof
  note: 補題 N1 + MW2 (i)(ii) + MW1/MW0 の s に関する相互帰納による完全証明、有限エッジ 17 セル、C 対角線プログラムとの位置関係、bound−3 census 観測
- path: research/experiments/mixed-bound2-1700z-20261228/verify_mw.py
  role: verifier
  note: L0 (K3654 ライン再検証) + N1 358 + MW2 985 + MW1 358 + MW0 356 セル + KERNEL A–D オプションレベル検証 (492+492+358+356) + EDGES 17 で TOTAL BAD = 0
- path: research/experiments/mixed-bound2-1700z-20261228/engine.py
  role: code
  note: pin 447f639d (dstab・twos-chain・threes-chain・grand-maxtoken キットと同一 blob)
- path: research/experiments/mixed-bound2-1700z-20261228/output/output_verify_mw.txt
  role: output
  note: TOTAL BAD = 0, ALL PASS の実行記録
date: 2026-12-28
---

## 定理 MW (mixed X の bound−2 層)

X を mixed (トークン 1 と ≥2 を両方含む)、s = s(X)、σ = s mod 2、
d = R−s とする。

**補題 N1**: z = 1、d = s−3 ≥ 1 なら H ≠ 1⊕σ (全 mixed X)。

**定理 MW2**: z = 2、d ∈ {s−2, s−1} (d ≥ 1)、X がトークン ≥ 2 を
含むなら **H = σ**。例外は厳密に 2 セル: H(3,(2),2) = 2、
H(4,(3),2) = 0 (いずれも C 子が d=0 で既知法則の域外になる小 s セル)。

**定理 MW1**: z = 1、d = s−3 ≥ 1 なら **H = 2**
(X = (2,1^k), k ≥ 2 と X = (3,1) のみ)、**H = σ** (その他の全 mixed X)。

**定理 MW0**: z = 0、d = s−4 ≥ 1 なら **H = 1⊕σ**
(X = (2,1^k), k ≥ 3 のみ)、**H = σ** (その他の全 mixed X)。

### 証明の構造 (PROOF-MW.md・完全証明)

**(1) N1**: X ≠ (2,1^b) は A2 子が mixed で D5 (値 1⊕σ)、
X = (2,1^b) は B 子が M ライン (1⊕σ)。

**(2) MW2(i)** (d = s−1): A2 子は DS 安定域 (o=0)、B 子は DST (z=3)、
C 子は D5 (mixed) / D1 (no-1s)。O ⊆ {1⊕σ, 3} ∋ 1⊕σ で mex = σ。

**(3) MW2(ii)** (d = s−2): A2 子は MW2(i)、B 子は DST、C 子は N1/D7。
例外 (3) の A2 子が例外セル (2)@o=1、(2,1^b) の A2 子が all-ones
反対角 (値 2)。(3,1)@s=4 の有限エッジ処理。

**(4) MW1/MW0 相互帰納** (s に関する整礎): MW1 の C 子 = MW0 同一 s、
MW0 の B 子 = MW1(X∖1, s−1)。generic X はオプション {1⊕σ} で mex = σ。
(2,1^k) は A2 子 (AO 主域) と B/C 子が σ と 1⊕σ を供給し mex = 2
(MW1) / mex = 1⊕σ (MW0) — K3654 R/S ラインと一致。
(3,1) は A2/B 子が σ・C 子 (d=0 有限値 1) が 0 を供給し mex = 2
(off-C-対角線スパイク、新規)。

### 新規性

- 「その他の全 mixed X が安定」(任意トークンサイズ、s に非依存) の全称証明。
- (3,1)@z=1, d=s−3 → 2: C 対角線 (d−z = n−3 = −1) 外のスパイクで
  TW/T3/GM が覆盖しないセル。
- M ラインの全 X 拡張 (MW2、例外 2 セルのみ)。
- C 対角線プログラム (K3654–K3656) との位置関係の明確化: MW セルは
  d−z = s−4, s−3 対角線上にあり、s−n ≥ 3 の mixed X では C 対角線と
  交わらない (§6)。

### 観測 (有限 census、定理ではない)

bound−3 層 (z=2 o=3・z=1 o=4・z=0 o=5、s ≤ 13): 例外は (4,1) と
(2,2,1^k) (TW T(2,k,·) と一致)、(3,1^k)@(0,5) → 2 (GM 系 1 の
M=3 スパイクと一致)、(4,1,1)@(0,5) → 2 (off-diagonal、新規)。
次回課題: B(m) = (m,1) 対角線の全称証明、(4,1,1) 型スパイクの一般化、
bound−3 層の定理化。

### 備考

- 11×11 には関与しない。verdicts 不消費・全 row adoption-pending scratch・
  WIN/LOSS 判定は chain-owner 専権・check.py / build.py 未実行
  (PC 到達不可・scheduled task)。
