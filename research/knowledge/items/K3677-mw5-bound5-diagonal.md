---
id: K3677
title: "補題 L4・定理 MW5 — no-1s/mixed X の bound−5 対角線 (d−z = s−7) の一般則"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [Lemma L4, Theorem MW5, bound-5 diagonal, E4 family, A family, B family, Q family, TT observation]
relations:
- type: extends
  target: K3668
  note: MW4/L3 (bound−4, d−z = s−6) の直接の次 rung。同一パイプライン (外側 s 強帰納 + 内側 z 順序 + 有限エッジ表 + KERNEL) で bound−5 (z ∈ {0..4}) を全称化。A 子は bound−4 に落ちる
- type: related
  target: K3658
  note: E4/A/B/Q 族と L4 の (2,2,2,2)/(3,3)/(3,2,2) は Σ′ = s−n = 4 組成で bound−5 = GU の C 対角線と一致 (w* = 4/2/2/0)。X1 で 275 セル機械照合。本稿は GU に依存せず独立再証明
- type: related
  target: K3661
  note: (6,1^k) は BMK の m=6 スライス (スパイク z = 6−2k = 4/2/0)。X2 で照合。本稿は bound−5 側から独立再証明
- type: depends_on
  target: K3641
  note: AO (all-ones A 子・B 子の評価、SL1′ 切片)
- type: depends_on
  target: K3643
  note: ST (single-token B 子、SL2′ 切片)
- type: depends_on
  target: K3646
  note: DST (A 子 z=4・B 子 z+1=5 の安定域) + 有限エッジ
artifacts:
- path: research/experiments/mw5-bound5-1728z-20261228/PROOF-MW5.md
  role: proof
  note: L4 + MW5 の完全証明。層閉包 (s ≥ 8 はエッジ非接触)、generic (s ≥ 9 で O = {1⊕σ})、生存ケース (Q(0)/(5,2,1)/(4,1)/(5,1)/W(3..5) 等 s ≤ 8)、例外族 (E4/A/B/Q は k について一様、F61x/T521/スポラディックは有限セル)、GU/BMK 切片との一致、有限エッジ 57 セル
- path: research/experiments/mw5-bound5-1728z-20261228/verify_mw5.py
  role: verifier
  note: L0 (MW4/L3 4,680) + L0b (DST 1,463) + L0c (EDGES 57) + MW5 statement 4,443 + L4 statement 1,384 + KERNEL 1,177 (s ∈ [4,12] オプションレベル全照合) + X1 GU 275 + X2 BMK + X3 SL1'/SL2' 220 + X4 TT 観察 689 で TOTAL BAD = 0
- path: research/experiments/mw5-bound5-1728z-20261228/engine.py
  role: code
  note: pin 447f639d (mw4-bound4-1623z キットと同一 blob)
- path: research/experiments/mw5-bound5-1728z-20261228/output/output_verify_mw5.txt
  role: output
  note: TOTAL BAD = 0, ALL PASS の実行記録
- path: research/experiments/mw5-bound5-1728z-20261228/output/catalog.txt
  role: output
  note: s ∈ [4,17] の例外カタログ完全スキャン (141 非 σ セル、族パターン s ≥ 8 で安定)
date: 2026-12-28
---

## 補題 L4・定理 MW5 (bound−5 対角線)

X を multi-token、s = s(X)、σ = s mod 2、d = R−s、d = s−7+z ≥ 1、
z ∈ {0,1,2,3,4} とする。記法: E4(k) := (2,2,2,2,1^k) (k≥1)、
A(k) := (3,2,2,1^k)、B(k) := (3,3,1^k)、Q(k) := (4,2,1,1^k)。

**補題 L4** (no-1s・multi-token):
- z=4: H = 2 — X ∈ {(2,2,2,2), (2,2)} のみ。
- z=3: H = 1⊕σ — X = (2,2,2,2) のみ。
- z=2: H = 2 — X ∈ {(3,3), (3,2,2), (5,2)}、H = 1⊕σ — X = (2,2,2,2)。
- z=1: H = 1⊕σ — X ∈ {(2,2,2,2), (3,2,2), (5,2)}。
- z=0: H = 1⊕σ — X = (2,2,2,2) のみ。
- その他は全て σ。**no-1s 例外は s ≤ 8 の固定組成のみで、s ≥ 9 は例外なし。**

**定理 MW5** (mixed X):
- z=4: H = 2 — X ∈ {E4(k), (6,1), (3,1), (2,1,1)} のみ。
- z=3: H = 1⊕σ — X ∈ {E4(k), (6,1)} のみ。
- z=2: H = 2 — X ∈ {A(k), B(k), (6,1,1), (4,1,1), (2,1,1,1,1)}、
  H = 1⊕σ — X = E4(k)。
- z=1: H = 1⊕σ — X ∈ {E4(k), A(k), B(k), (6,1), (6,1,1)}。
- z=0: H = 1⊕σ — X ∈ {E4(k), A(k), B(k) (k≥2), (6,1,1)}、
  H = 2 — X ∈ {Q(k), (6,1,1,1), (5,2,1)}。
- その他は全て σ。

### 証明の構造 (PROOF-MW5.md・完全証明)

**(1) 層閉包**: A 子 → bound−4 (MW4/L3/DST/AO/ST)、B 子 → bound−5 z+1
(s−1: 外側帰納)、C 子 → bound−5 z−1 (同一 s: 内側)。有限エッジは
全て s ≤ 7 (57 セル) で s ≥ 8 は非接触。

**(2) generic**: s ≥ 9 の generic X は O = {1⊕σ} で mex = σ。例外の子を
持つ generic X (生存ケース) は全て s ≤ 8 で、Q(0) = (4,2,1)、
T521 = (5,2,1)@z≥1、(4,1)、(5,1)、(4,1,1,1)、(3,1,1)、W(3..5) の
有限ケースで、いずれも mex = σ を保持。

**(3) 例外族**: E4/A/B/Q は k について一様な帰納 (A 子は MW4 例外
E3/T32 に、B 子は族自身に落ちる)。F61/F611/F6111・T521・スポラディック
5 セル ((3,1)・(2,1,1)@z=4、(4,1,1)・W(4)@z=2) は有限セル直接計算。

### 新規性

- E4/A/B/Q 族の bound−5 全レベル値は GU (K3658) Σ′=4 切片 (w* = 4/2/2/0)
  と一致 (独立再証明、X1 照合)。(6,1^k) は BMK m=6 スライス (X2 照合)。
- **(5,2)・(5,2,1)** は GU (Σ′=5)・BMK・TW のいずれの族外の新スパイク。
  §7 に **TT 族観察** ((m,2,1^j) は自己対角線 c = j 上でサンドイッチ、
  スパイク z* = m−3−2j; X4 で 689 セル一致) を記録。TT の閉包は
  A(m−1) → TT(j,m−1)、A(2→1) → BMK(m,j+1)、B → TT(j−1,m)、
  C → 同線 z−1 で族内に留まり、残る基底は TT(j,2) = (2,2,1^j)@c=j
  (bound−2 の z ≥ 3 継続) と (2,2)@c=0。
- **s ≥ 9 の no-1s bound−5 例外皆無**・generic mixed 安定の全称証明。
- AO/ST の bound−5 切片 (SL1′/SL2′) の導出と逸脱リストの完全特定
  ((4,1)@z=3 の ST 値 2 のみ)。

### 備考

- 11×11 には関与しない。verdicts 不消費・全 row adoption-pending scratch・
  WIN/LOSS 判定は chain-owner 専権・check.py / build.py 未実行
  (PC 到達不可・scheduled task)。
