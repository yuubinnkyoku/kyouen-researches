---
id: K3318
title: "k=3（6 点）鏡映類の ncut5 閉形式と nd の 1 次元還元（K3-EXH・K3-ND・K3-NCUT・K3-RED）: ちょうど 3 つの鏡映ペアからなる type c/d 類では全 5 点部分集合が 2 フルペア+1 単点型（組合せ論的必然）で、ndiagMin が u 端点のみの 1 次元最小化と厳密一致し、ncut5 が中心 range と上位 2 半幅の閉形式で書ける（全称・初等証明）。系として Lemma CD の k=3 制限は 3 区間端点の有限次元不等式 min_m max(range(A_m∪{a_m}), range(A_m∪{b_m})) ≤ 2·max(X, Y+y_(2)) − 6 と同値（不等式は K3-RED-FINAL として決着: q0 奇で全称成立（K3325+K3327）・q0 偶で否認（K3326）・k=3 は c/d 類の約 28%）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- symmetry
aliases:
- K3-EXH (proved, universal): if a type c or d mirror class C (6 points) is partitioned by its reflection into exactly 3 pairs P_i = {p_i, sigma p_i} (no fixed points), then every 5-subset of C consists of 2 full pairs plus 1 singleton of the third pair (5 = 2+2+1 is the only composition of 5 into 3 parts each <= 2).
- K3-ND (proved, universal): hence for k=3 classes ndiagMin(C) = min over m of max(range(A_m union {a_m}), range(A_m union {b_m})) with A_m = E(P_i) union E(P_j), {i,j} = complement of m, {a_m, b_m} = E(P_m) — the LEM-3PAIR formula is exhaustive over ALL 5-subsets. Machine-checked exact equality on all 112,176 k=3 c/d classes of both bands (0 failures).
- K3-NCUT (proved, universal): ncut5 closed form. Type d (pairs (x_i, +-y_i)): ncut5 = 1 + max(X, Y + y2) where X = range(x_1,x_2,x_3) (center range), Y = max half-width, y2 = second-largest half-width; the minimum is attained by removing a point of the widest pair. Type c (pairs (+-x_i, y_i)): ncut5 = 1 + max(X+ + x2, Yr) where X+ = max x, x2 = second-largest x, Yr = range(y_1,y_2,y_3). Machine-checked against census ncut5 on all 112,176 classes (0 failures).
- K3-RED (proved, universal): for k=3 classes minTriple = U_full (only one orbit triple) and Lemma CD is EQUIVALENT to the finite-dimensional endpoint inequality min_m max(range(A_m union {a_m}), range(A_m union {b_m})) <= 2*max(X, Y+y2) - 6 (type d; type c is the mirror). The inequality itself is now SETTLED as the K3-RED-FINAL dichotomy (K3327): D >= 6 holds universally for q0 odd (odd band by the K3325 chain, M-even band by K3327 L-ODDGAP + EVEN-REDUCE) and fails for q0 even (K3326 counterexamples, D in {4,5}); machine-verified 0 violations on 112,176 classes (all q0 odd). In-band observation: no k=3 class appears among the 3-pair route violators (1,984/1,236) or hard classes (1,796/1,124), so U_full = minTriple <= 2n-8 holds for every k=3 c/d class in both bands and all H2 violators (c/d side) have k >= 4. Tightness (addendum 2): the stronger-looking H2-k3 form U_full <= 2*max(X, Y+y2) - 6 holds with EQUALITY at M=325 (q0=3, 4 classes, upper arc {(-5,2),(1,6),(4,5)}, center (2/3,0)): the constant -6 is optimal and any proof must be exact there. Even band minimum h2slack is 4. All slacks/h2slacks are even (uniform parity: every point of every class satisfies u = M - w0x - w0y mod 2, the even-M extension of K2563 L1 via the same circle-mod-2 argument).
relations:
- type: depends_on
  target: K3317
  note: K3-ND は LEM-3PAIR の公式を全 5 点部分集合にわたって適用する（exhaustiveness は K3-EXH）
- type: depends_on
  target: K2563
  note: 類・ncut5・ndiagMin・鏡映型の定義は K2563 の枠組みを使用
- type: related
  target: K2569
  note: Lemma CD 残枝の k=3 制限が 3 区間端点の有限次元不等式に還元（c/d 類の約 28% を占める族）。還元先の不等式は K3-RED-FINAL（K3327）として決着（q0 奇で全称成立・q0 偶で K3326 が否認）
- type: related
  target: K3317
  note: k=3 では 3 ペア経路（minTriple）= H2（U_full）と一致し、K3317 の H2 棄却の違反類はすべて k >= 4 であることと整合
- type: related
  target: K3327
  note: K3-RED 不等式を K3-RED-FINAL（D ≥ 6 ⟺ q0 奇）として決着。奇数帯は K3325 チェーン・M 偶帯は L-ODDGAP + EVEN-REDUCE・q0 偶は K3326 の反例
artifacts:
- path: research/experiments/cd-structural-2235z-20261225/README.md
  role: experiment-report
  note: 主成果 3（addendum）として閉形式の証明方針と機械確認を記載
- path: research/experiments/cd-structural-2235z-20261225/scripts/analyze_k3.js
  role: computation
  note: 全 k=3 c/d 類での E1/E2/Lemma CD 検証（census 関数逐語移植・決定的）
- path: research/experiments/cd-structural-2235z-20261225/outputs/k3-summary-odd.json
  role: data
  note: 奇数帯 k=3 検証集計（55,676 類・0 失敗）
- path: research/experiments/cd-structural-2235z-20261225/outputs/k3-summary-even.json
  role: data
  note: 偶数帯 k=3 検証集計（56,500 類・0 失敗）
- path: research/experiments/cd-structural-2235z-20261225/scripts/k3slack.js
  role: computation
  note: k=3 slack・h2slack 分布の両帯完全測定（addendum 2）
- path: research/experiments/cd-structural-2235z-20261225/outputs/k3slack-odd.json
  role: data
  note: 奇数帯 k=3 slack 分布（min 4・h2min 0・tight 類明細）
- path: research/experiments/cd-structural-2235z-20261225/outputs/k3slack-even.json
  role: data
  note: 偶数帯 k=3 slack 分布（min 8・h2min 4）
scope: K3-EXH/ND/NCUT/RED は全称（k=3 c/d 類・任意のレベル・任意の半径・座標は実数でよい）。機械確認は M <= 4e6・q0 = 3..49（奇数帯 55,676 類・偶数帯 56,500 類）
evidence: 証明本文（初等・組合せ論 + LEM-3PAIR）+ census 逐語移植による全類検証（E1: ndiagMin == ndPair・E2: 閉形式 == ncut5・Lemma CD 違反 0・奇数 49 秒・偶数 35 秒・決定的・構造例外 0）
---

# K3318: k=3（6 点）鏡映類の閉形式と 1 次元還元

## 設定

C を鏡映類（K2563 の枠組み・レベル q0・原始・格子点座標）、σ を
その鏡映とする。C が型 c（σ(x,y) = (−x,y)）または型 d
（σ(x,y) = (x,−y)）であって、σ が C（6 点）をちょうど 3 つの
ペア P_i = {p_i, σp_i}（i = 1,2,3・不動点なし）に分けるとき、
C を **k=3 類**と呼ぶ。u = x−y・v = x+y・
nd(T) = max(range_T u, range_T v)・
ncut5(C) = 1 + min_{|T|=5} span(T)（span = max(range x, range y)）。

## K3-EXH（部分集合の型分類）〔証明〕

6 点は 3 ペアの非交和。5 点部分集合 T は C から 1 点を除いた
もので、除いた点のペアは 1 点を残し（**単点**）、残る 2 ペアは
そのまま含まれる（**フルペア**）。各ペアの T への寄与は高々
2 点なので、5 = 2+2+1 以外の分割は存在しない。ゆえ
**k=3 類の全 5 点部分集合は「2 フルペア+1 単点」型**。∎

## K3-ND（nd の 1 次元一致）〔証明〕

LEM-3PAIR（K3317）により「2 フルペア+1 単点」型の 5 点部分集合
T = P_i ∪ P_j ∪ {p_m} の nd は

> nd(T) = max( range(A∪{a}), range(A∪{b}) )

（A = E(P_i) ∪ E(P_j)・{a,b} = E(P_m)・E(P) = ペアの u 端点対・
単点をどちら側に取るかに依存しない）。K3-EXH により k=3 類では
この型の部分集合が全 5 点部分集合にちょうど一致するので

> **ndiagMin(C) = min_{m∈{1,2,3}} max(range(A_m∪{a_m}), range(A_m∪{b_m}))**

（A_m = E(P_i) ∪ E(P_j)・{i,j} = {1,2,3}\{m}）。**nd の探索は
3 つの m についての u 端点のみの 1 次元最小化に厳密に一致する**。∎

## K3-NCUT（ncut5 の閉形式・主結果）〔証明〕

**type d**（P_i = {(x_i, y_i), (x_i, −y_i)}・y_i > 0）:
T = P_i ∪ P_j ∪ {(x_m, s y_m)}（s = ±1）とすると

- x 値は {x_i, x_j, x_m}: x-range(T) =: X（中心の range・s 非依存）
- y 値は {±y_i, ±y_j, s y_m}: max = max(y_i, y_j, [s=+]y_m)・
  min = −max(y_i, y_j, [s=−]y_m)。いずれの s でも
  **y-range(T) = max(y_i, y_j) + max(y_i, y_j, y_m)**

ゆえ span(T) = max(X, M2_m + Y)（M2_m = max(y_i, y_j)・
Y = max(y_1, y_2, y_3)）。m = argmax y では M2_m = y_(2)
（第 2 最大半幅）、他の m では M2_m = Y ≥ y_(2) なので最小は
argmax で達成され

> **ncut5(C) = 1 + max( X, Y + y_(2) )**

**type c**（P_i = {(x_i, y_i), (−x_i, y_i)}・x_i > 0）は鏡像で、
x-range(T) = max(x_i, x_j) + max(x_i, x_j, x_m)（s 非依存）・
y-range(T) = range(y_1, y_2, y_3) =: Yr なので

> **ncut5(C) = 1 + max( X_+ + x_(2), Yr )**

（X_+ = max(x_1, x_2, x_3)・x_(2) = 第 2 最大）。∎

両方の型で 3 ペア構造をもつ類では両閉形式が同じ値を与える
（機械確認 0 失敗）。

## K3-RED（Lemma CD の有限次元不等式への同値還元）〔証明〕

k=3 では A_m ∪ {a_m, b_m} = 全 6 つの u 端点なので
range(A_m∪{a_m,b_m}) = U_full（m 非依存）・**minTriple = U_full**
（軌道三つ組は {1,2,3} のみ）。K3-ND と K3-NCUT により、k=3 類では

> **Lemma CD ⟺ min_m max(range(A_m∪{a_m}), range(A_m∪{b_m}))
> ≤ 2·max(X, Y + y_(2)) − 6**

（type d 表記・type c は鏡像）。右辺は K3-NCUT の閉形式・左辺は
K3-ND の 1 次元最小化なので、この同値は証明済み部品の合成。
**Lemma CD の k=3 制限は、3 つの閉区間 [x_i−y_i, x_i+y_i] の
端点だけの有限次元不等式**に帰着し、幾何（円制約
(q0x−w0x)² + (q0y−w0y)² = M・上側弧の単峰性）を通じてのみ
入力を受ける。∎

## 機械確認（有限・決定的・analyze_k3.js）

- 対象: 両帯の全 k=3 c/d 類（奇数帯 55,676・偶数帯 56,500・
  M ≤ 4e6・q0 = 3..49・census 関数の逐語移植・奇数 49 秒・偶数 35 秒）:
  - **E1**（K3-ND の数値側）: ndiagMin == 1 次元最小化: **0 失敗**
  - **E2**（K3-NCUT の数値側）: 閉形式 == census ncut5: **0 失敗**
  - **Lemma CD**（nd ≤ 2n−8）: **違反 0**
  - 構造: 6 点 c/d 類はすべて少なくとも一方の型で 3 ペア構造
    （例外 0・両型成立類では両閉形式が一致）
- 3 ペア経路の違反類（奇数 1,984・偶数 1,236）にもハード類
  （1,796/1,124）にも k=3 は一件も含まれない: **k=3 c/d 類では
  U_full = minTriple ≤ 2n−8 が両帯で成立**し、H2 の c/d 側違反
  （33,604/25,052・K3317）はすべて k ≥ 4。

## 緊密度測定（addendum 2・k3slack.js・有限・決定的）

k=3 類の slack（= 2n−4−nd）と H2-k3 の隙間（h2slack = 2n−8−U_full）の
両帯完全分布:

| 帯 | slack 最小 | h2slack 最小 | slack ≤ 20 の分布 |
|---|---|---|---|
| 奇数 | 4（M=325・4 類） | **0（M=325・4 類で等号）** | 4:4・6:4・8:36・10:52・12:44・14:48・16:84・18:108・20:80 |
| 偶数 | 8 | 4 | 8:4・10:8・12:32・14:12・16:24・18:52・20:40 |

- **H2-k3（U_full ≤ 2·max(X, Y+y_(2)) − 6）は M=325（q0=3・4 類）で
  ちょうど等号**: type d の上側弧 {(−5,2), (1,6), (4,5)}（中心
  (2/3, 0)・半径² 325/9）で X = 9・Y = 6・y_(2) = 5・S = 11・
  U_full = 16 = 2S−6。**この不等式は改良不能**で、k=3 の Lemma CD
  証明はこの等号類で厳密でなければならない。
- slack・h2slack はすべて偶数。これは K2563 L1（一様パリティ）の
  M 偶数への同じ拡張から従う: 円の方程式
  (q0x−w0x)² + (q0y−w0y)² = M の mod 2 で**全類の全点が
  u ≡ M − w0x − w0y (mod 2)**（座標は r+w0 ≡ 0 mod q0 で常に整数）。
  よって U_full・V_full・nd(T)・ndiagMin は常に偶数で、−6 は自然な
  tight 定数（U_full ≤ 2S−5 と U_full ≤ 2S−6 は同値）。
- 偶数帯では h2slack ≥ 4（等号なし）: 偶数 M では幾何の余白が広い。

## エピステミック状態

K3-EXH・K3-ND・K3-NCUT・K3-RED は全称・初等証明（本文）。機械確認は
独立実装による数値確認で証明の代替ではない。K3-RED 右辺の不等式
（= Lemma CD の k=3 制限）は**K3-RED-FINAL（K3327）として決着**:
q0 奇で全称成立（奇数帯 K3325 チェーン + M 偶帯 K3327）・q0 偶で
K3326 の反例により否認（両帯 112,176 類はすべて q0 奇で違反 0・
H2-k3 形式は M=325 で等号なので定数 −6 は最適）。
k=3 類は c/d 類の約 28%（112,176/401,688）を占めるので、この族の
不等式証明は q0 奇で得られた（K3-RED-FINAL）ので Lemma CD は当該 28% の
q0 奇側で全称成立する（残りは k ≥ 4 の族と q0 偶側で、ハード類の片側弧経路が独立に必要）。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。