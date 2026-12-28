---
id: K3660
title: "補題 INV (着手不変量 J = z−d+n とスライス分解) と定理 AB (反OV閉包: 帯 z = R−1 と楔 z ≥ R の全称決定、AZ セル H(s+1,X,s) = 2−σ の X 非依存性)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [Lemma INV, slice invariant, J-slice, Theorem AB, anti-OV closure, Theorem TL, Theorem GK, Theorem AZ, X-independent anti-diagonal, H(s+1,X,s)]
relations:
- type: builds-on
  target: K3646
  note: 外部入力は OV (域内・過剰在庫 z ≥ R で H = 2(R mod 2)) と E0lem のみ。TL は OV の帯 z = R−1 への拡張、GK は DST 安定境界 B = max(1,s−2,z) と相補的な楔条件 z ≥ s+d での安定化
- type: related
  target: K3635
  note: 補題 INV (J = z−d+n が全着手で保存) は K3635 の補題 CB の「スロット一致」論法の背後にある構造の同定。C 対角線プログラム (K3654–K3658) は J = 3 スライス
- type: related
  target: K3658
  note: GU が J = 3 スライス (C 対角線) を全組成で決め、本項目は残るスライスのうち深過剰在庫側 (z ≥ R−1) を全 X に対して決定。オフセット対角線センサス (軽量族は d=1 のみ漏れ) も記録
- type: related
  target: K3657
  note: MW (低 z 行の近境界セル) と本項目 (z ≥ R−1 の遠過剰在庫領域) は (z, d) 平面の相補る領域を支配。両者の間の有限窓 (s+d > z ≥ B(s,z)) が残る開放領域
artifacts:
- path: research/experiments/antiov-closure-1610z-20261228/PROOF-AB.md
  role: proof
  note: 補題 INV (直接計算) + 定理 TL (R 下降帰納・OV 子) + 定理 GK (s 強帰納・OV の C 子) + 定理 AZ (TL+GK) + 定理 AB (s 強帰納 × d 帰納、Φ_k バンド族) による反OV領域 z ≥ R−1 の完全決定
- path: research/experiments/antiov-closure-1610z-20261228/verify_ab.py
  role: verifier
  note: INV 4,000 状態 (15,033 子)・TL 12,185 セル・GK 24,843 セル・帯 7,312 セル・AZ X 非依存 1,596 組成・TAMPER 5/5 で TOTAL BAD = 0
- path: research/experiments/antiov-closure-1610z-20261228/engine.py
  role: code
  note: pin 447f639d (dstab・twos-chain・threes-chain・grand-maxtoken・grand-unified キットと同一 blob)
- path: research/experiments/antiov-closure-1610z-20261228/output/output_verify_ab.txt
  role: output
  note: ALL LEMMAS VERIFIED の実行記録
date: 2026-12-28
---

## 補題 INV (スライス不変量) と定理 AB (反OV閉包)

**補題 INV**: J(R, X, z) := z − (R − s(X)) + n(X) はすべての着手 (A/B/C) で不変。
よって状態空間は J = const のスライスに完全分解し、任意のセルのゲーム木は
自身のスライト外に出ない。族セル T_a(w) = H(R(a,w), X_a, w) は J = 3 を満たし、
**C 対角線プログラム (K3654–K3658) は J = 3 スライスそのものである**
(族が着手で閉じたことの構造的説明)。K3635 補題 CB のスロット一致も J 保存の帰結。

**定理 TL (域内反対角)**: すべての X、1 ≤ R ≤ s(X) に対し
H(R, X, R−1) = **1** (X 非依存の定数)。

**定理 GK (域外楔)**: すべての X、d ≥ 1、k ≥ 1 に対し
H(s+d, X, s+d−1+k) = σ(X) (z ≥ R ≥ s+1 の楔領域は即安定)。

**定理 AZ (帯の d = 1)**: すべての X (s ≥ 1) に対し
H(s+1, X, s) = **2 − σ**。値は X に依存せず s のみで決まる。
s 偶のとき値 2: **深過剰在庫域で値 2 が現れる唯一の普遍位置**。

**定理 AB (帯の d ≥ 2)**: すべての X、d ≥ 2 に対し
H(s+d, X, s+d−1) = σ(X)。

### 証明の構造 (PROOF-AB.md・完全証明・外部入力は OV (K3646) と E0lem のみ)

- **INV**: A/B/C 各着手で J の各項を直接計算 (3 行の代数)。
- **TL**: X 固定・R 下降帰納。A/B 子は z ≥ 子 R で OV 値 2((R−1) mod 2)、
  C 子は帰納仮定 1 (オプション 0)。オプション {2(R−1 mod 2), 0} の mex = 1。
- **GK**: s 強帰納。A/B 子は (s−1, d, k+1)/(s−1, d, k+2) で外側帰納法から
  1⊕σ、C 子は域内 (s, X, s+k−1) で z ≥ R の OV 値 2σ (オプション 1⊕2σ)。
  オプション {1⊕σ, 1⊕2σ} の mex = σ。
- **AZ**: A/B 子は GK(1,1)(Y)・GK(1,2)(Y) = 1⊕σ、C 子は TL(X) = 1
  (オプション 0)。オプション {1⊕σ, 0} の mex = 2−σ。
- **AB**: Φ_k(X; d) := H(s+d, X, s+d−1+k) のバンド族。s 強帰納 × d 帰納
  (d = 1 基底 = AZ・GK)。帯 Φ_0 の C 子は Φ_0(X; d−1) (d = 2 で AZ = 2−σ)、
  Φ_k (k ≥ 1) の C 子は Φ_k(X; d−1) (d = 2 で GK(1, k) = σ)。
  いずれもオプションが {1⊕σ} または {1⊕σ, 1⊕(2−σ)} に単一化して mex = σ。

### 系 (反OV領域の完全決定)

z ≥ R−1 の全領域で H は X によらず決定される:

| 領域 | 条件 | 値 | 根拠 |
|---|---|---|---|
| 域内・楔 | R ≤ s, z ≥ R | 2(R mod 2) | OV (K3646) |
| 域内・帯 | R ≤ s, z = R−1 | 1 | TL (本項目) |
| 域外・楔 | R > s, z ≥ R | σ(X) | GK (本項目) |
| 域外・帯 d=1 | R = s+1, z = R−1 | 2 − σ | AZ (本項目) |
| 域外・帯 d≥2 | R ≥ s+2, z = R−1 | σ(X) | AB (本項目) |

### 観察 (主張ではない)

- オフセット対角線 (J ≠ 3) の広域センサス (s ≤ 12、36,764 セル):
  軽量族 (max ≤ 2) の非 σ セルは C 対角線 (TW/GU) の他はすべて d = 1 で
  値 2 (AZ セルを含む)。d ≥ 2 の非 σ は純 all-ones の J = 7 スライスのみ
  (AO 反対角 2w = 4−c と c ≡ 0 (mod 4) の交点)。重い族 (M ≥ 3) は
  d ≥ 2 にも漏れ ((3,) J=2、(3,1) J=2/J=5、(3,3,2) J=5 など)。
- DST の B = max(1, s−2, z) と GK の楔条件 z ≥ s+d は相補。
  残る開放: 有限窓 s+d > z ≥ B(s,z) の内部と z ≤ R−2 の一般構造。

### 検証 (verify_ab.py, ALL LEMMAS VERIFIED, TOTAL BAD = 0)

INV: 4,000 ランダム状態 (15,033 子チェック) / TL: 12,185 セル (s ≤ 16) /
GK: 24,843 セル (s ≤ 14, d ≤ 7, k ≤ 7) / 帯: 7,312 セル (s ≤ 16, d ≤ 8) /
AZ の X 非依存: 1,596 組成 (s ≤ 18) / TAMPER 5 種すべて DETECTED。

### 備考

- 有限検証は §検証 の範囲。全称側は人的証明 (外部入力: OV・E0lem)。
- 11×11 には関与しない。verdicts 不消費・WIN/LOSS 判定は
  chain-owner 専権・check.py / build.py 未実行 (PC 到達不可)。
