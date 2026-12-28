---
id: K3663
title: "定理 B5 — 域内バンド z = R−5 の R 普遍閉形式 (TL ラダーの第 5 段)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [Theorem B5, band-5 law, in-domain band 5, H(R,X,R-5), (2,2,1^r) band-5 family, (3,1^r) band-5 family, (2,2,1) single-point exception, 2^c2 zero class]
relations:
- type: builds-on
  target: K3662
  note: 外部入力は B3/B4 (K3662) とその基底 OV (K3646)・TL (K3660) のみ。band-5 の A 子 = band 4 (B4)、B 子 = band 3 (B3)、C 子 = band 5 @ R−1 (帰納)
- type: extends
  target: K3660
  note: TL ラダー (band 1 → 2/3/4 → 5) の第 5 段。K3660 NEXT「z ≤ R−2 の帯」プログラムの継続
- type: related
  target: K3662
  note: SIG 補題の k=5 インスタンス (sig_5 = (min(r1,2), c_2, c_3, ε_4)) と整合 (s ≤ 12 で 738 グループ 0 不一致)。band-4 例外族 (2,1^r) は band-5 では値 1 側 (C10) に回り、新例外族 (2,2,1^r)/(3,1^r) が 2p 側に出現
- type: related
  target: K3636
  note: in-domain top line 法則化 (K3633 NEXT 3) への前進: R = s, s−1 の top line セルが X 分類付きで決定
artifacts:
- path: research/experiments/band5-ladder-1627z-20261228/PROOF-B5.md
  role: proof
  note: 縁 R ≤ 4 の直接計算 + 基底 R = 5 + 帰納段 R ≥ 6 の 3 段構成。11 クラス (C1..C11) の全ケース解析。C 子が X を保存するため単一 R 帰納で閉じる
- path: research/experiments/band5-ladder-1627z-20261228/verify_b5.py
  role: verifier
  note: fail-closed。census s ≤ 16 (12,185 セル bad=0) + 縁 R ≤ 4 の明示チェック (3,646 セル) + SIG(5) 整合性 (s ≤ 12, 2,646 セル 738 グループ 0 不一致) + クラスプローブ 7 組 + TAMPER 9/9 検出
- path: research/experiments/band5-ladder-1627z-20261228/engine.py
  role: code
  note: pin 952fcdae (band234-ladder キットと同一 blob)
- path: research/experiments/band5-ladder-1627z-20261228/xcheck_b5.py
  role: verifier
  note: 独立実装 (dict メモ・昇順生成器・独立法則転写): s ≤ 20 で 46,014 セル bad=0
- path: research/experiments/band5-ladder-1627z-20261228/xcheck_b5.js
  role: verifier
  note: js エンジン (865b2f71 系 empty-fiber) + 独立法則ポート: s ≤ 20 で 46,014 セル bad=0
- path: research/experiments/band5-ladder-1627z-20261228/output/output_verify_b5.txt
  role: output
  note: ALL PASS の実行記録
date: 2026-12-28
---

## 定理 B5 (域内バンド 5 の R 普遍閉形式)

座標: H(R, X, z)、X = 空でない組成、s = s(X)、域内 = 1 ≤ R ≤ s、
バンド 5 セル := z = R−5。r1 = #1、p = R mod 2。

すべての X、1 ≤ R ≤ s に対し:

- **R = 1 → 1、R = 2 → 0、R = 3 → 1** (X 非依存)
- **R = 4 → 1 (all-ones) / 0 (それ以外)**
- **R ≥ 5**、11 クラス:

| クラス | 条件 | 値 |
|--------|------|----|
| C1 | all-ones | 1 |
| C2 | r1 = 0, 全パート ≥ 3 | 1 |
| C3 | r1 = 0, X = 2^{c2} (c2 ≥ 3) | 0 |
| C4 | r1 = 0, 2 を含み ≥3 を含む | 2p |
| C5 | r1 = 1, 2 を含まない | 0 |
| C6 | r1 = 1, X = (2,2,1) | 0 |
| C7 | r1 = 1, 2 を含み ≠ (2,2,1) | 2p |
| C8 | r1 ≥ 2, X = (2,2,1^r) | 2p |
| C9 | r1 ≥ 2, X = (3,1^r) | 2p |
| C10 | r1 ≥ 2, X = (2,1^r) | 1 |
| C11 | r1 ≥ 2, その他 | 1 |

### 証明の構造 (PROOF-B5.md・完全証明・外部入力は B3/B4/OV/TL のみ)

band-5 の子構造: **A 子 (x ≥ 2 のデクリメント) → band 4 @ R−1 (B4)、
B 子 (1 除去) → band 3 @ R−1 (B3)、C 子 → band 5 @ R−1 (値は 1 で反転)**。
域内は子でも保存されるため、B3/B4 (全域内で証明済み) がそのまま適用できる。

- **縁 R ≤ 4**: C 子不在 (z < 1)。A/B 子は B4/B3 の小 R 縁に落ち、
  直接計算で R = 1,2,3 → 1,0,1 (X 非依存)、R = 4 → all-ones のみ 1。
- **基底 R = 5** (z = 0、C 子不在): 11 クラスそれぞれで A 子 (B4 @ 4)
  と B 子 (B3 @ 4) の値の集合の mex が主張値と一致。
- **帰納段 R ≥ 6**: C 子 = 1 ⊕ f5(R−1, X)。C 子は X を保存するため
  各クラスは R 低下に対して閉じ、帰納仮定で値が確定。A 子の B4 値は
  クラス形 (R−1 ≥ 5 ≥ 4)、B 子の B3 値はクラス形 (≥ 3)。
  例外族の追跡が鍵: A 子 2→1 が (2,1^r) を生成するのは X ∈ {(2,1^r),
  (2,2,1^r)}、A 子 3→2 が (2,1^r) を生成するのは X = (3,1^r)。
  これにより C8/C9/C10 の例外構造と C11 の「すべて 2q」閉包が決まる。

### 検証 (verify_b5.py・fail-closed・ALL PASS)

- census s ≤ 16: 12,185 セル bad=0 (縁 R ≤ 4 を含む全域内 R)。
- 縁の明示チェック: 3,646 セル bad=0、R = 1,2,3 の X 非依存性も別途確認。
- SIG(5) 整合性: s ≤ 12、2,646 セル → 738 (R, sig_5) グループ 0 不一致。
- クラスプローブ 7 組: 同クラス族 5 組は全域一致、異クラス 2 組は分離。
- TAMPER 9 種 (法則摂動 8 + エンジン C-XOR 摂動 1) 全検出
  (bad = 20/1/35/36/36/9/268/187/788)。
- 独立検証: xcheck_b5.py (dict メモ・別生成器・独立転写) s ≤ 20 で
  46,014 セル bad=0、xcheck_b5.js (js エンジン 865b2f71 系) s ≤ 20 で
  46,014 セル bad=0。

### 観察 (構造の推移、法則ではない)

- band 4 の例外族 (2,1^r) (値 1) は band 5 では C10 として「1」側に
  安定し、代わりに (2,2,1^r) と (3,1^r) が「2p」側の新例外族として
  出現する (どちらも A 子が (2,1^r) を生成する構造)。
- r1 = 1 では (2,2,1) が単点例外 (C6、値 0)。r1 = 0 では 2^{c2} が
  「0」クラス (C3) として分離 (A 子が mixed r1=1 → B4 値 1 のみを生成)。
- クラス数はバンド番号とともに増える (band 4: 6 クラス → band 5:
  11 クラス) が、SIG 補題 (K3662) が X 側の有限性を保証する。

### 備考

- 有限検証は転写エラーの安全網であり、全称主張の根拠ではない。
  全称側は人的証明 (外部入力: B3/B4/OV/TL、いずれも証明済み定理)。
- 本項目の「バンド k」(z = R−k、域内) は K3636/K3637 の δ = d−z
  対角線「band L」(域外) とは別物。
- 11×11 には関与しない。verdicts 不消費・全 row adoption-pending
  scratch・WIN/LOSS 判定は chain owner 専権・check.py / build.py
  未実行 (PC 到達不可・scheduled task)。
