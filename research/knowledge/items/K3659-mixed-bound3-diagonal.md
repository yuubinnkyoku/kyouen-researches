---
id: K3659
title: "補題 L2・定理 MW3 — mixed X の bound−3 対角線 (d−z = s−5) の一般則: (4,1)/(4,1,1) スパイク対と E2/T31 族の安定層"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [Theorem MW3, bound-3 diagonal, Lemma L2, mixed window layer 3, (4,1) spike pair, F41/F411, off-diagonal spike, d-z=s-5]
relations:
- type: extends
  target: K3657
  note: 定理 MW (bound−2 対角線 d−z = s−4, s−3) を bound−3 対角線 (d−z = s−5) に拡張。A 子が MW0/MW1/MW2(ii) 層に落ちる閉包構造が帰納の土台
- type: related
  target: K3658
  note: GU は C 対角線 (z=w) を全組成で決め、MW3 はその外の bound−3 対角線 (z ∈ {0,1,2}) を決める。K3658 備考の「近傍層がほぼ覆われた」を bound−3 まで前進
- type: related
  target: K3654
  note: E2 = (2,2,1^k) 族の 3 レベルの値 (2 / 1⊕σ / 1⊕σ) は TW T(2,k,w) と全レベル一致 (独立再確認、k ≤ 25)。L2 例外セル (2,2)@z=2,d=1 も TW スパイク T(2,0,2)
- type: related
  target: K3656
  note: (3,1^k) k≥3 @(z=0, d=s−5) → 2 は GM 系 1 の M=3 スパイク (d* = s−5) と同一セル (s−n=2 で bound−3 対角線 = C 対角線)。本稿は GM に依存せず独立証明
- type: depends_on
  target: K3641
  note: all-ones A 子の評価 (AO 閉形式、z ∈ {0,1,2})
- type: depends_on
  target: K3646
  note: MW3(2) の B 子 (z=3, s ≥ 6) の DST 安定域 + C 子評価の D7 (no-1s z=1)
- type: depends_on
  target: K3643
  note: L2 例外セル (4)@z=2,d=1 = 1 (ST、d=1 ∈ P(2))
artifacts:
- path: research/experiments/mixed-bound3-1745z-20261228/PROOF-MW3.md
  role: proof
  note: L2 + MW3 の完全証明 (s 外側帰納 × z 内側順序 0→1→2、層の閉包、有限エッジ 17 セル、TW/GM との一致)
- path: research/experiments/mixed-bound3-1745z-20261228/verify_mw3.py
  role: verifier
  note: L0 AO 1,368 + L0b TW 交叉 + L2 228+132 + MW3 1,993+1,066 + EDGES 17 + GM cross-check で TOTAL BAD = 0
- path: research/experiments/mixed-bound3-1745z-20261228/engine.py
  role: code
  note: pin 447f639d (他の全キットと同一 blob)
- path: research/experiments/mixed-bound3-1745z-20261228/output/output_verify_mw3.txt
  role: output
  note: TOTAL BAD = 0, ALL PASS の実行記録
date: 2026-12-28
---

## 補題 L2 (no-1s 補助則)

z = 2、X が 1 を含まず、d = s−3 ≥ 1 なら **H = σ**。例外は厳密に 2 セル:
H(5,(2,2),2) = 2 (TW T(2,0,2) スパイク)、H(5,(4),2) = 1 (ST、d=1 ∈ P(2))。
証明: A 子 → MW2(ii) (1⊕σ)、C 子 → D7 (s ≥ 5、1⊕σ)、s=4 の 2 セルは
TW/ST に帰着。

## 定理 MW3 (mixed X の bound−3 対角線)

mixed X、d = s−5+z ≥ 1 (z ∈ {0,1,2}) に対し:

- **MW3(2)** (z=2, d = s−3): H = 2 — X = (2,2,1^k) k≥1 または (4,1) のみ。
  他は H = σ。
- **MW3(1)** (z=1, d = s−4): H = 1⊕σ — X = (2,2,1^k) k≥1 または (4,1) のみ。
  他は σ。
- **MW3(0)** (z=0, d = s−5): H = 1⊕σ — X = (2,2,1^k) k≥2 のみ。
  H = 2 — X = (4,1,1) または (3,1^k) k≥3 のみ。他は σ。

### 証明の構造 (PROOF-MW3.md・完全証明)

**(1) 層の閉包**: A 子 (Y, z, d) は bound−2 層 (MW0/MW1/MW2(ii)、s(Y) = s−1)
または AO (all-ones 子)。B 子 (X∖1, z+1, d) は bound−3 の z+1 (s−1)。
C 子 (X, z−1, d−1) は bound−3 の z−1 (同一 s)。よって s 外側帰納 +
z 内側順序 0→1→2 で整礎。MW3(2) の B 子 (z=3) のみ層外 (DST s≥6 /
有限エッジ s∈{4,5})。

**(2) 例外クラスの A 子写像**: E2(k) → W(k+1)、T31(k) → W(k)、
F41 → (3,1)、F411 → (3,1,1)、W(b) → all-ones。MW0/MW1 の W 例外と
MW1 の (3,1) 例外が A 子経由で例外値を供給する。

**(3) MW3(0)**: generic は O = {1⊕σ} で mex = σ。E2(k≥2): A 子 = MW0
例外 W(k+1) (σ 供給)、B 子 = MW3(1) 例外 E2(k−1) (σ 供給) で mex = 1⊕σ。
T31(k≥3): A 子 = MW0 例外 W(k) (σ)、B 子 = MW3(1) generic T31(k−1)
(1⊕σ) で mex = 2。F411: A 子 = MW0 generic (3,1,1) (1⊕σ)、B 子 =
MW3(1) 例外 F41 (σ) で mex = 2。W(b≥4): AO + MW3(1) generic で mex = σ。

**(4) MW3(1)**: generic は O = {1⊕σ} (A: MW1/AO、B: MW3(2)/L2/D7、
C: 1⊕MW3(0)) で mex = σ。E2(k≥1): A 子 = MW1 例外 W(k+1) (2)、
B 子 = MW3(2) 例外 E2(k−1) または L2 例外 (2,2) (2)、C 子 = σ で
mex = 1⊕σ。F41: A 子 = MW1 例外 (3,1) (2)、B 子 = L2 例外 (4) (1)、
C 子 = d=0 エッジ (1) で mex = 0 = 1⊕σ。T31(k≥2) と F411 は
generic 扱いだが C 子が MW3(0) 例外 (2) を見てオプション 3。

**(5) MW3(2)**: generic は O = {1⊕σ} (A: MW2(ii)/AO、B: DST/エッジ、
C: 1⊕MW3(1)) で mex = σ。E2(k≥1): A 子 = MW2(ii) W(k+1) (1⊕σ)、
B 子 = DST/エッジ (1⊕σ)、C 子 = 1⊕MW3(1) 例外 (σ) で mex = 2。
F41: A 子 (3,1) (0)、B 子エッジ (4)@z=3 (1)、C 子 1⊕MW3(1)(F41) (1)
で mex = 2。

### 新規性

- **(4,1)/(4,1,1) スパイク対**: (4,1) は z=2 で 2・z=1 で 1⊕σ、
  (4,1,1) は z=0 で 2。C 対角線外 (s−n = 3, 4) で TW/T3/GM/GU の
  いずれの族にも属さないスパイクの初の全称化。
- **(3,1^k) k≥3 @z=0 → 2**: GM 系 1 の M=3 スパイクと同一セルの
  独立証明 (GM に依存しない経路)。
- 「その他の全 mixed X が σ」(任意トークンサイズ) の全称主張。
- L2: no-1s X の z=2・o=3 層 (MW3(1) の B 子評価に必要) の補助則。

### 備考

- 11×11 には関与しない。verdicts 不消費・全 row adoption-pending scratch・
  WIN/LOSS 判定は chain-owner 専権・check.py/build.py 未実行
  (PC 到達不可・scheduled task)。
