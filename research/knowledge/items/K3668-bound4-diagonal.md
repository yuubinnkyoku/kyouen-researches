---
id: K3668
title: "補題 L3・定理 MW4 — bound−4 対角線 (d−z = s−6) の一般則: E3/T32 族 (GM C 対角線切片)・(5,1)/(5,1,1) (BMK m=5 スライス)・(4,2) 新規スパイクと generic 安定層"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [Theorem MW4, Lemma L3, bound-4 diagonal, mixed window layer 4, E3 family, T32 family, (4,2) spike, d-z=s-6, GM C-diagonal slice]
relations:
- type: extends
  target: K3659
  note: 定理 MW3 (bound−3 対角線 d−z = s−5) の A 子層として帰納の土台。MW4 の A 子 (s(Y) = s−1) は bound−3 対角線 (MW3/L2) または D4/D7 (no-1s) に落ちる
- type: depends_on
  target: K3646
  note: DST (z=3 A 子 s(Y) ≥ 5・z+1=4 B 子 s′ ≥ 6) と D4/D7 (no-1s A 子の bound−3 評価)
- type: depends_on
  target: K3641
  note: all-ones A 子 (X = (2,1^k)) の評価に AO 閉形式 (SL1: bound−4 切片では例外条件が全て不成立で値 = 1⊕σ)
- type: depends_on
  target: K3643
  note: single-token B 子 (X = (m,1)) の評価に ST 閉形式 (SL2: m ≥ 6 では d ∉ P(z′) で値 = m mod 2 = 1⊕σ)
- type: related
  target: K3661
  note: (5,1)@z∈{1,2,3}・(5,1,1)@z∈{0,1} のスパイク対は BMK の m=5 スライス (対角線 d−z = k−1 = s−6 の m=5 切片) そのもの。X1 で機械照合 (ALL MATCH)
- type: related
  target: K3656
  note: Σ′ = s−n = 3 の組成では bound−4 対角線 = GM の C 対角線 (d−z = n−3)。E3(k)=(2,2,2,1^k) は M=2・w*=3、T32(k)=(3,2,1^k) は M=3・w*=1、(4,1^j) は M=4・w*=−1 (全 σ) で、MW4/L3 の例外族の値は GM 閉形式と全レベル一致 (本稿は GM に依存しない独立証明)
- type: related
  target: K3654
  note: E3(k)・(2,2,2) の値は TW T(3,k,w) (M=2 の C 対角線閉形式) と一致
- type: related
  target: K3659
  note: (4,2)@z=1 → 2 (L3 例外) は s−n = 4 で C 対角線外・BMK 族外・TW/T3/GM 族外の新規スパイク。generic X のうち A/B 子が MW3(0)/L3(1)/MW4(1) 例外セルに当たる (4,2,1)・(4,1^j j≥3)・(5,1,1,1) は mex = σ を保持 (生存ケース)
artifacts:
- path: research/experiments/mw4-bound4-1623z-20261228/PROOF-MW4.md
  role: proof
  note: 外側 s 強帰納 + 内側 z ∈ {0,1,2,3} (L3(z) → MW4(z)) による完全証明。SL1 (AO bound−4 切片)・SL2 (ST bound−4 切片)・SL3 (W の C 子) 補助事実、generic case の例外セル当たりの全列挙と生存検証、E3/T32/F51/F511 族の per-z オプション表、有限エッジ 30 セル (全て s ≤ 6、s ≥ 7 でステップはエッジ不触)、s ≤ 6 基底帯の有限完全列挙
- path: research/experiments/mw4-bound4-1623z-20261228/verify_mw4.py
  role: verifier
  note: L0 MW3 1,066 + L0b L2/D4/D7 856 + L0c DST 985 + L0d EDGES 30 + MW4 statement 3,568 + L3 statement 1,112 + KERNEL 960 (オプションレベル全子予測照合) + X1 BMK m=5 スライス一致 + X2 既出版セル一致で TOTAL BAD = 0
- path: research/experiments/mw4-bound4-1623z-20261228/engine.py
  role: code
  note: pin 447f639d (他の全キットと同一 blob)
- path: research/experiments/mw4-bound4-1623z-20261228/output/output_verify_mw4.txt
  role: output
  note: TOTAL BAD = 0, ALL PASS の実行記録
date: 2026-12-28
---

> **再採番注記 (2026-12-28, band234 レーン)**: 本項目は当初 K3662 として出版されたが、
> 3 分先着の K3662-band234-ladder (定理 B2/B3/B4 + SIG 補題) と番号衝突していたため、
> AGENTS.md の規約 (先着項目が番号を保持し、衝突する新規項目を次の空き番号に再採番)
> に従い K3668 に再採番した。内容の変更は id のみ (本文・relations は旧 K3662 を
> 参照していないため更新不要)。旧ファイル K3662-bound4-diagonal.md は削除済み。

## 補題 L3・定理 MW4 (bound−4 対角線 d−z = s−6 の一般則)

multi-token X、s = s(X)、σ = s mod 2、d = s−6+z ≥ 1 (s ≥ 6−z)、
z ∈ {0,1,2,3}。記法 E3(k) := (2,2,2,1^k) (k ≥ 1)、T32(k) := (3,2,1^k)
(k ≥ 1)、F51 := (5,1)、F511 := (5,1,1)。

**補題 L3** (X no-1s):

- z=3: H = 2 iff X = (2,2,2)、他は σ
- z=2: H = 1⊕σ iff X = (2,2,2)、他は σ
- z=1: H = 1⊕σ iff X = (2,2,2)、H = 2 iff X = (4,2)、他は σ
- z=0: 常に σ (例外なし)

**定理 MW4** (X mixed):

- z=3: H = 2 iff X ∈ {E3(k), F51}、他は σ
- z=2: H = 1⊕σ iff X ∈ {E3(k), F51}、他は σ
- z=1: H = 1⊕σ iff X ∈ {E3(k), F51}、H = 2 iff X ∈ {T32(k), F511}、
  他は σ
- z=0: H = 1⊕σ iff X ∈ {E3(k), T32(k), F511}、他は σ

### 証明の構造 (PROOF-MW4.md・完全証明)

外側 s 強帰納 + 内側 z 順序 (L3(0)/MW4(0) → … → L3(3)/MW4(3))。
子の写像: A 子 (Y, z, d) は bound−3 対角線 (s(Y) = s−1)、B 子
(X∖1, z+1, d) は bound−4 の z+1 (s−1、外側帰納)、C 子 (X, z−1, d−1)
は bound−4 の z−1 (同一 s、内側順序)、オプション = 1⊕子の値。
有限エッジ 30 セルは全て s ≤ 6 で、s ≥ 7 のステップは層の法則の
domain 内のみ (A 子 s(Y) ≥ 6 → DST、B 子 z+1=4 は s′ ≥ 6 → DST、
C 子 d−1 ≥ 1)。s ≤ 6 基底帯は有限完全列挙 (engine 直算)。

補助事実: **SL1** (X = (2,1^k) の all-ones A 子: AO 閉形式の例外条件が
bound−4 切片 d = k−4+z では全て不成立、値 = 1⊕σ)、**SL2**
(X = (m,1) の single-token B 子: ST の P(z′) 条件が d ≤ z を要求するが
m ≥ 6 では d > z、値 = 1⊕σ)。

generic X のうち層の例外セルに当たるのは (4,2,1)・(4,1^j j≥3)
(A 子 → MW3(0) 例外値 2) と (5,1,1,1) (B 子 → MW4(1) 例外値 2)
のみで、いずれも O = {2, 1⊕σ} で mex = σ を保持。

### 検証 (verify_mw4.py、TOTAL BAD = 0)

L0 MW3 分類器 1,066 + L0b L2/D4/D7 856 + L0c DST 985 + L0d EDGES 30 +
MW4 statement 3,568 (s ≤ 17) + L3 statement 1,112 + KERNEL 960
(s ≤ 12、オプションレベル) + X1 BMK m=5 スライス一致 + X2 既出版セル
一致。証明のケース分析のオプション集合は族ごとに engine と追加照合済み。

### 限界

- z ≥ 4 の bound−4 セルは B 子 (z+1=4) として DST 経由でのみ使用。
- 基底帯 s ≤ 6 は有限列挙、帰納ステップは s ≥ 7 で全称。
- 11×11 には関与しない。verdicts 不消費・全 row adoption-pending
  scratch・WIN/LOSS 判定は chain-owner 専権・check.py/build.py 未実行
  (PC 到達不可・scheduled task)。
