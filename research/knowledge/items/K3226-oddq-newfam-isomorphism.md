---
id: K3226
title: "新例外4ファミリー (q=593/809/881/929) の同型レベル同定 (proved・構成的有限検証): K_atom(809) ≅ cyclic [15,6,6] 定義集合 {C0,C1,C7} (K3220 の q=89 と同型類・明示同型+共役15-cycle)・K_atom(881) ≅ E_3×E_7 グリッド (CRT で cyclic [21,8])・K_atom(929) ≅ E_3×C グリッド (C = D|row ∩ E_31 は [31,10,10] で cyclic {1,3,7,15} 型と明示同型・CRT で cyclic [93,12,30]・積の E_n 因子は一般 cyclic 因子に置換可能)・K_atom(593) ≅ cyclic [33,12,10] (生成多項式 (x+1)·Φ33半片·Φ11・6候補中2つW一致は×5乗法子同値・明示同型+共役33-cycle・幾何アフィン作用には33-cycleなし=隠れたcyclic)。q≤1000 全52例外が同型確定かつすべて cyclic 同値"
kind: proposition
status: proved
topics: oddq, code, cyclic-code, product-code, grid, crt, isomorphism, multiplier-equivalence, individualization-refinement, hidden-symmetry, census, boundary
aliases: [new family isomorphism, q593 hidden cyclic, q809 melas even, q881 E3xE7, q929 E3xC product, cyclic factor product, 52 exceptions cyclic equivalent]
relations:
  - type: extends
    target: K3220
    note: "K_atom(809) は K3220 の q=89 と同じ cyclic [15,6,6] {C0,C1,C7} (Melas-even) と明示同型。[15,6,6] ファミリーの 2 例目"
  - type: extends
    target: K3222
    note: "929 の CRT 対角シフトは K3222 の証明ステップ 2 (対角シフト) の E_n 因子を一般 cyclic 因子 (ここでは [31,10,10]) に置き換えた実例。互いに素な長さの cyclic 符号の積は CRT relabel で cyclic"
  - type: extends
    target: K3223
    note: "881 は K3222/K3223 機構 (E_3×E_7 → CRT cyclic [21,8]) の直接インスタンス"
  - type: related
    target: K3216
    note: "593 は QR_17^⊥ (K3216) と同種の「隠れた cyclic」: cyclic 構造は K_atom に実在するが、幾何アフィン作用 P↦P+c の atom 誘導置換は位数 ≤2 で 33-cycle を持たない"
  - type: related
    target: K3221
    note: "E_n/(E_3)^k/(E_5)^3 系例外の同型確定 (K3221) と合わせ、q≤1000 の全 52 例外が同型レベルで確定し、すべて cyclic 同値であることが帰結"
  - type: related
    target: K3213
    note: "K_atom・atom 分割・全語列挙の規約は K3213/K3215 系の出版規約に準拠 (newfam_katom.py)"
artifacts:
  - path: research/experiments/oddq-newfam-isomorphism-0030z-20261225/scripts/newfam_verify.py
    role: verifier
    note: "16 項目の完全有限検証: 零集合分割グリッド復元・積符号構成的同型・cyclic 候補 W 一致・乗法子同値・個別化-精密化による明示同型・共役シフトの cycle 構造・CRT relabel の shift 不変・合成同型"
  - path: research/experiments/oddq-newfam-isomorphism-0030z-20261225/scripts/newfam_katom.py
    role: extractor
    note: "4 素数の K_atom 抽出 (kernel 基底 → atom 分割 → 全語列挙)"
  - path: research/experiments/oddq-newfam-isomorphism-0030z-20261225/outputs/newfam_verify.log
    role: data
    note: "実行ログ 16/16 PASS"
  - path: research/experiments/oddq-newfam-isomorphism-0030z-20261225/outputs/newfam_verify.json
    role: data
    note: "構造化結果 + 明示同型の座標置換 (809/929-C/593)"
date: 2026-12-25
---

# 新例外4ファミリー (q=593/809/881/929) の同型レベル同定

## 主張 (proved・構成的有限検証)

501-1000 センサス (2240z kit) で「other」に分類された 4 例外の
K_atom がすべて既知構造と**明示的同型**で確定した。すべて
「明示座標 relabel → 全語集合の一致」による完全有限証明
(ヒューリスティックなし・newfam_verify.py 16/16 PASS)。

| q | m | dim | 同型先 | 備考 |
|---|---|-----|--------|------|
| 809 | 15 | 6 | cyclic [15,6,6] {C0,C1,C7} | E_5×E_3 グリッド経由・K3220 (q=89) と同型類・共役シフト 15-cycle |
| 881 | 21 | 8 | E_3×E_7 → CRT cyclic [21,8,6] | K3222/K3223 機構の直接例 |
| 929 | 93 | 12 | E_3×C → CRT cyclic [93,12,30] | C は [31,10,10] で cyclic {1,3,7,15} 型と明示同型 |
| 593 | 33 | 12 | cyclic [33,12,10] | 生成多項式 (x+1)·f·Φ11 (f = Φ33 の deg-10 因子)・共役シフト 33-cycle |

## 各ケースの構成

### q=809: 零集合分割 → E_5×E_3 → cyclic [15,6,6]

重量 12 語の零集合 5 個 (T_i・各 3 点) と重量 10 語の零集合 3 個
(Q_j・各 5 点) が 15 atom を分割し |T_i∩Q_j|=1。atom を (i,j) に
relabel すると K_atom = grid(E_5, E_3) (64 語・集合一致)。
さらに個別化-精密化で cyclic [15,6,6] {C0,C1,C7} (Melas 型
[15,7] の偶重量部分符号・W = {0:1, 6:25, 8:30, 10:3, 12:5}) への
明示同型を構成。共役シフト π = ψ⁻¹∘shift∘ψ は 15-cycle で
K_atom(809) を保存 → **cyclic 同値**。[15,6,6] ファミリー
(q=89, K3220) の 2 例目。

### q=881: E_3×E_7 → CRT cyclic [21,8]

重量 14 語の零集合 3 個 (各 7 点) × 重量 18 語の零集合 7 個
(各 3 点) → 3×7 グリッド。K_atom = grid(E_3, E_7) (256 語)。
CRT 対角 relabel (r,c) ↦ t (t≡r mod 3, t≡c mod 7) で
cyclic [21,8] (shift t↦t+1 不変・W 一致)。

### q=929: E_3×C・C は cyclic [31,10,10] → CRT cyclic [93,12]

重量 62 語の零集合 3 個 (各 31 点) が 93 atom を 3 行に分割。
行制限 D|row0 は [31,11]、C = D|row0 ∩ E_31 は **[31,10,10]**
(W = {0:1, 10:31, 12:155, 14:310, 16:217, 18:155, 20:155})。
重量 30 語 (31 個) のシグネチャマッチングで列全単射を復元し、
K_atom = grid(E_3, C) (4096 語・構成的)。

C は 15 個の cyclic [31,10] 候補のうち W 一致 3 個
({1,3,7,15}, {1,5,11,15}, {3,5,7,11}) のいずれとも同型で、
3 候補は乗法子同値 (t↦at) で 1 同値類。代表 {1,3,7,15}
(生成多項式 (x+1)m1m3m7m15) との明示同型を個別化-精密化で構成
(1024 語)。

**CRT 対角 relabel で grid(E_3, C) は cyclic [93,12] (dmin 30)**
(shift 不変・4096 語)。K_atom → grid(E_3, cyclic C) の合成同型も
明示検証。これは K3222 の証明ステップ 2 (対角シフト) が
**E_n 因子に限らず任意の cyclic 因子** (互いに素な長さ) で
成立することの実例である (一般系は「互いに素な長さの cyclic
符号の積は CRT relabel で cyclic」・証明は対角シフト議論の
逐語的一般化)。

### q=593: 「隠れた」cyclic [33,12,10]

x^33+1 = (x+1)(x²+x+1)·f1·f2·f3 (f3 = Φ11・f1f2 = Φ33 の
deg-10 既約因子 2 個)。6 候補 (x+1)f_if_j のうち W(K_atom(593))
と一致するのはちょうど 2 個 ((x+1)f1f3, (x+1)f2f3) で、乗法子
t↦5t が一方を他方に写し (t↦2t は各々を固定)、1 乗法子同値類。

**K_atom(593) ≅ cyclic [33,12,10]** (明示同型・4096 語)。
共役シフトは 33-cycle で K_atom を保存。E_3×E_11 グリッド
((x+1)Φ3Φ11 系・dmin 6) の「いとこ」: 定義集合の単位元 coset
1 個を order-33 coset に置き換えた形。

**幾何的には隠れている**: 幾何アフィン作用 P ↦ P+c (mod q+1) の
atom への誘導置換は +33k 翻訳のみが符号を保存し位数 ≤2
(33-cycle なし)。cyclic 構造は K_atom の符号として実在するが
幾何座標の対称性には現れない (K3216 の QR_17^⊥ と同種)。
atom 空間は ⟨+66⟩ の軌道 (各 9 点)・atom P 値は
Z_66/(i~21−i) 型の部分軌道構造。

## 帰結 (computed・q ≤ 1000 の集約)

- q ≤ 1000 の全 52 例外 (≤550 の 31 + 501-1000 の 22 − 重複 1)
  が同型レベルで確定: E_3/E_5/E_7/E_9 = K3221・(E_3)² = K3221・
  (E_5)³ = K3221 系 (等ブロック直和 → cyclic)・グリッド積 =
  K3222/K3223・QR_17^⊥ = K3216・[15,6,6] = K3220 (89) +
  本項 (809)・881 = K3222/K3223 機構・593/929 = 本項。
- **全 52 例外が cyclic 同値** (各系の出版済み定理と本項の
  明示的同型の組合せで確定・computed な集約)。
- 注記 (2240z kit データに基づく観察): q=953 は (q+1)/18 = 53
  が素数でも E_3 (E_9 でない)。2300z の「q = 18t−1, t 素 ⇒
  E_9 候補」予想の反例。971 は t=54 (合成) で E_9。
  E_9 出現条件は単純な素数性では記述できない。

## 検証

newfam_verify.py 16/16 PASS (零集合分割・積同型・W 一致・乗法子
同値・明示同型・共役シフト cycle・CRT shift 不変・合成同型)。
すべて標準ライブラリのみの決定的計算。11×11 空盤は UNKNOWN
不変・verdicts 不消費。
