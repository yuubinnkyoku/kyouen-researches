---
id: K3661
title: "定理 BMK — (m,1^k) の B 対角線スパイク則: 対角線 d−z = k−1 上のサンドイッチ (prefix 1⊕σ / スパイク z = m−2k で 2 / suffix σ)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [Theorem BMK, B-diagonal spike law, (m,1^k) diagonal, sandwich law, spike at m-2k, d-z=k-1]
relations:
- type: depends_on
  target: K3641
  note: m=2 の A 子 (1^{k+1}) の評価に AO 閉形式 (主域 + 過剰在庫域 d≤0、k=1,z=0 セルを含む)
- type: depends_on
  target: K3643
  note: k=1 の B 子 (m)@(z+1, d=z) の評価に ST 閉形式 (主域 + 過剰在庫域、z=0 セルを含む)。k=0 スライス (X=(m), d−z=−1) は ST の対角線系 g (スパイク z=m) と完全一致
- type: extends
  target: K3657
  note: MW1 の (3,1) スパイク (z=1 = m−2k) は BMK の m=3,k=1 インスタンス。(2,1^k) は m−2k ≤ 0 で BMK は全 σ (k≥2)、(2,1)@z=0,d=0 → 2 は m=2,k=1 スパイク
- type: extends
  target: K3659
  note: MW3 の (4,1) (z=2 = m−2k) と (4,1,1) (m=4,k=2, z=0 = m−2k) のスパイク対は BMK の k=1/k=2 インスタンス。MW3(0) の (3,1^k) k≥3 → 2 は GM (K3656) 系で BMK 外 (m−2k = 3−2k ≠ 0 for k≥3)
- type: related
  target: K3654
  note: S/R/M ライン (m=2,3 の (2,1^k)/(3,1^k) 族の C 対角線・近傍) と BMK (B 対角線 d−z=k−1) は直交する対角線。bound−4 センサスの (5,1)@z=3 と (5,1,1)@z=1 も BMK スパイク (m−2k = 3, 1)
- type: related
  target: K3656
  note: (3,1^k)@z=0 スパイク (GM M=3, d* = s−5) と BMK の (3,1)@z=1 スパイクは (3,1^k) 対角線上の異なる現象として分割される
artifacts:
- path: research/experiments/bmk-diagonal-1607z-20261228/PROOF-BMK.md
  role: proof
  note: 三重辞書式帰納 (m,k,z) による完全証明 (A 子→BMK(m−1) または AO、B 子→BMK(m,k−1) または ST、C 子→BMK(m,k,z−1))、全ケース (prefix/spike/suffix × 有限エッジ) の組み立て
- path: research/experiments/bmk-diagonal-1607z-20261228/verify_bmk.py
  role: verifier
  note: L0 AO 2,744 + L0b ST 3,528 + BMK statement 1,352 + BMK KERNEL 594 (オプションレベル) + X1 k=0 観測 + X2 既出版一致で TOTAL BAD = 0
- path: research/experiments/bmk-diagonal-1607z-20261228/engine.py
  role: code
  note: pin 447f639d (他の全キットと同一 blob)
- path: research/experiments/bmk-diagonal-1607z-20261228/output/output_verify_bmk.txt
  role: output
  note: TOTAL BAD = 0, ALL PASS の実行記録
date: 2026-12-28
---

## 定理 BMK ((m,1^k) の B 対角線スパイク則)

m ≥ 2, k ≥ 1, z ≥ 0, X = (m, 1^k)、対角線 d−z = k−1
(d = z+k−1, R = m+2k+z−1, σ = (m+k) mod 2) 上で:

- **prefix** (z < m−2k): H = 1⊕σ
- **スパイク** (z = m−2k): H = 2 (m ≥ 2k のときのみ存在)
- **suffix** (z > m−2k): H = σ

スパイク位置はちょうど z = m−2k。m ≤ 2k−1 ではスパイクセルは z < 0 に
落ち、対角線全体 (z ≥ 0) が suffix で H = σ。k=0 スライス (X=(m),
d−z=−1) は ST (K3643) の対角線系 g と一致し、則は k ≥ 0 で一様
(スパイク z = m−2k)。定理は k ≥ 1 を証明 (k=0 は既知の ST 系)。

### 証明の構造 (PROOF-BMK.md・完全証明)

三重辞書式帰納 (m, k, z)。子の写像:

- **A 子** (m≥3): (m−1,1^k)@(z,d) — 同一対角線 → BMK(m−1,k,z)。
  m=2: (1^{k+1})@d=z+k−1 → AO (k≥2 は主域、k=1,z=0 は過剰在庫域)。
- **B 子** (k≥2): (m,1^{k−1})@(z+1,d) — 子対角線 d−(z+1) = k−2 →
  BMK(m,k−1,z+1)。k=1: (m)@(z+1,d=z) → ST (z≥1 主域、z=0 過剰在庫域)。
- **C 子** (z≥1): (m,1^k)@(z−1,d−1) — 同一対角線 → BMK(m,k,z−1)、
  オプション = 1⊕子。

鍵となるパリティ: σ(m−1,k) = 1⊕σ(m,k) = σ(m,k−1)。これにより
prefix/suffix の反転が子の間で正しく噛み合う。全ケース組み立て:

- **prefix** (目標 1⊕σ): z = m−2k−1 で A 子が子のスパイク (2) を見て
  O = {2, σ, σ}、mex = 1⊕σ。z < m−2k−1 は O = {σ}。z=0 エッジ
  (m ≥ 2k+1) も同型。
- **spike** (目標 2): A 子 = suffix (1⊕σ)、B 子 = 子 prefix (σ)、
  C 子オプション σ で O = {σ, 1⊕σ}、mex = 2。z=0 (m=2k) は C なしで
  同型。m=2,k=1 は AO 過剰在庫セル (1,1)@d=0,z=0 → 0 = 1⊕σ。
- **suffix** (目標 σ): z = m−2k+1 で B 子が子スパイク (2)、C 子オプション
  が親スパイク (3) を見て O = {1⊕σ, 2, 3}、mex = σ。z > m−2k+1 は
  O = {1⊕σ}。z=0 エッジ (m ≤ 2k−1, k≥2): m = 2k−1 で B 子が子スパイク
  (2)、O = {1⊕σ, 2}。

### 新規性

- (m,1^k) 族の B 対角線 (d−z = k−1) の完全閉形式。スパイク位置
  z = m−2k のサンドイッチ構造は、MW1 の (3,1)、MW3 の (4,1)/(4,1,1)、
  bound−4 センサスの (5,1)/(5,1,1) スパイクをすべて単一のパラメータ
  公式に統一。
- 「m ≤ 2k−1 なら対角線全体が σ」(スパイク消失) の全称化。
- (2,1)@z=0,d=0 → 2 (m=2,k=1 スパイク) は K3654 の S/R ラインの
  外側のセルで、BMK が初めて位置づけ。
- 帰納の閉包が AO/ST (m=2/k=1 基底) だけで完結する — TW/GM/GU/DST
  に依存しない独立の証明系。

### 備考

- 11×11 には関与しない。verdicts 不消費・全 row adoption-pending
  scratch・WIN/LOSS 判定は chain-owner 専権・check.py/build.py 未実行
  (PC 到達不可・scheduled task)。
