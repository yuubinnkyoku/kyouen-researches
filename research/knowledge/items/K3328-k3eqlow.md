---
id: K3328
title: "偶 q0 帯の真の下界プログラム（L-ABSID・EQ-GAP2・EQ-CONF・EQ-LEQ5・EQ-LOW-SPACE）: 新恒等式 D = |X − (Y₁+Y₂)| + D_x + D_y（U_full = v_p − u_q の端点分解・全称・任意 q0）により D_x, D_y ≤ D。Q3-C の q0 | 2g の偶 q0 版 (q0/2) | g から a, b ≥ q0/2 ≥ 2・X ≥ q0 ≥ 4（EQ-GAP2）で、x_p − x_q ∈ {X, a, b, 0, −a, −b, −X} の組合せにより **D_x = 1 は不可能・D_x = 2 ⟹ q0 = 4・D_x = 3 ⟹ q0 = 6（EQ-CONF・全称）**、さらに D ≤ 5 & D_x > 0 ⟹ q0 ≤ 10（EQ-LEQ5・違反の q0 ∈ {4,6,8,10} 集中の kernel 側を全称説明）。L-ABSID + L-AUTO + L-CONC + EQ-CONF により **D ≤ 3 の形状空間は 26 → 20 → 13 形に純化**（EQ-LOW-SPACE）: 8 端点形（全偶 q0）+ 4 形@q0=4（gap-2）+ 1 形@q0=6（gap-3）。**EQ-LOW（偶 q0 帯で D ≥ 4）⟺ 13 形の排除**（8 端点形は K3329 で排除済み・残り 5 kernel 形）。D=1 は端点形 (1,0,1) の 1 形のみ、D=2 は 3 形のみに純化。census M ≤ 2e7: 偶 q0 帯 141,946 類すべて D ≥ 4・D ∈ {4,5} は既知の 10 類のみ（1e7 超に新規なし）・奇 q0 帯 143,810 類すべて D ≥ 6（K3-RED-FINAL 相関の 2e7 拡張）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
- parity
aliases:
- L-ABSID (proved, universal, any q0): for k=3 type d classes, U_full = v_p - u_q (the type d mirrors have smaller v and larger u, so both extrema lie on the upper arc) = (x_p - x_q) + (y_p + y_q) = (X - D_x) + (T - D_y) with T = Y1+Y2, hence D = 2*max(X,T) - U_full = |X - T| + D_x + D_y. Equivalent to K3320's D = 2*max(D_y, D_x+z) - z (both machine-checked, 0 failures on all 285,756 classes at M <= 2e7, q0 in 2..48). Consequences: D_x <= D, D_y <= D; D <= 3 forces D_x, D_y <= 3.
- EQ-GAP2 (proved, universal): Q3-C (K3320) forces q0 | 2g for every pair of upper-arc points at x-distance g; on even q0 >= 4 this is (q0/2) | g, so the sorted x-gaps satisfy a, b >= q0/2 >= 2 and X = a+b >= q0 >= 4 (q0 = 2 has no k=3 class by K3326 EQ-2). On odd q0 this recovers XGAP (q0 | g, K3322). Machine-checked: 0 failures on all 285,756 classes of both parities.
- EQ-CONF (proved, universal): the three upper-arc x-coordinates are distinct (equal x on the upper arc means the same point), so x_p - x_q in {X, a, b, 0, -a, -b, -X} and D_x = X - (x_p - x_q) in {0, b, a, X, X+a, X+b, 2X}. On even q0: D_x = 1 is IMPOSSIBLE (X-1 = a forces b = 1 < q0/2, etc., all cases contradict EQ-GAP2); D_x = 2 forces a gap-2 pair, hence q0 | 4, hence q0 = 4; D_x = 3 forces a gap-3 pair, hence q0 | 6, hence q0 = 6. Machine-checked on ALL 141,946 even-q0 classes (not only small D): 0 failures.
- EQ-LEQ5 (proved, universal): D_x <= 5 forces D_x in {0, a, b, X} (the other candidates are >= X+2 >= 6); D_x in {a,b} gives q0/2 <= D_x <= 5, and D_x = X (i.e. p = q) gives q0 <= X = D_x <= 5 hence q0 = 4. So D <= 5 with D_x > 0 forces q0 <= 10. This universally explains why the K3326 violators' kernel shapes concentrate at q0 in {4,6,8,10} and why every even q0 >= 12 is clean on the kernel side (census minD 7 at q0=12); endpoint shapes (D_x = 0) at q0 >= 12 remain a finite observation.
- EQ-LOW-SPACE (proved, universal): enumerating (z, D_x, D_y) with D <= 3 via L-ABSID (D_x, D_y <= 3) + L-AUTO (|z| <= 5) + the K3320 identity gives exactly 26 shapes; L-CONC ((D_x,D_y) != (0,0), strict concavity) removes 6; EQ-CONF removes the 7 shapes with D_x = 1; the remaining 13 shapes are the complete open core of EQ-LOW on the even-q0 band: 8 endpoint shapes (z,D_x,D_y) = (1,0,1)[D=1], (2,0,1)[D=2], (2,0,2)[D=2], (1,0,2)[D=3], (3,0,1)[D=3], (3,0,2)[D=3], (3,0,3)[D=3], (-1,0,1)[D=3] (any even q0); 4 shapes at q0 = 4 (gap-2 pair): (-2,2,0)[D=2], (-1,2,0)[D=3], (-1,2,1)[D=3], (-3,2,0)[D=3]; 1 shape at q0 = 6 (gap-3 pair): (-3,3,0)[D=3]. Hence EQ-LOW (D >= 4 on even q0) is EQUIVALENT to excluding these 13 shapes; D = 1 reduces to the single endpoint shape (1,0,1) and D = 2 to (2,0,1), (2,0,2) (endpoint, any even q0) plus (-2,2,0) (q0 = 4). Machine-checked: the shape-mode enumeration matches the expected sets exactly at each stage (26 raw / 20 post-L-CONC / 13 open). UPDATE (K3329): the 8 endpoint shapes are now PROVED unrealizable (EQ-LOW-ENDPT), so the open core is the 5 kernel shapes. UPDATE (K3330): the kernel shape (-1,2,1) is now PROVED unrealizable (K42c-DEATH, K3330), so the open core is the 4 kernel shapes (-2,2,0), (-1,2,0), (-3,2,0) at q0 = 4 and (-3,3,0) at q0 = 6. UPDATE (K3341/K3344/K3393): the remaining kernel shapes are now all excluded - (-3,3,0)@q0=6 by K3341+K3344, and (-2,2,0), (-1,2,0), (-3,2,0)@q0=4 by K3331 (p^5/p^6 dead) + K3393 (PQ2-FORM forces the family, FAM-KILL gives z <= -11, D_y = 0). EQ-LOW (D >= 4 on even q0) is PROVED.
- E-EQ-LOW (finite census, deterministic, M <= 2e7, q0 2..48): 285,756 k=3 type d classes (141,946 even q0 + 143,810 odd q0; the odd-q0 population extends K3326's 70,954 at 1e7). Both identities 0 failures; xgap2 0 failures; confinement 0 failures. Even-q0 band: D >= 4 (0 violations) and D in {4,5} exactly the 10 known K3326 violators (no new ones in 1e7 < M <= 2e7). Odd-q0 band: D >= 6 (0 violations), extending the K3-RED-FINAL correlation to 2e7. Structure of the 10 violators: 8 are kernel shapes (D_y = 0, z = -D) with MINIMAL x-gap g = q0/2 - (-4,3,0)@q0=6, (-4,4,0)@q0=8, (-5,5,0)@q0=10, (-5,4,0)@q0=8 - and 2 are the q0=4 B2 endpoint shape (2,0,3) at M=425.
relations:
- type: depends_on
  target: K3326
  note: 偶 q0 帯の存在・EQ-0/EQ-2（レジーム構造）・10 反例・q0 ≥ 12 clean の観測を継承。EQ-LEQ5 が kernel 側の q0 ≤ 10 集中を全称説明
- type: depends_on
  target: K3320
  note: D・z・D_x・D_y・U_full・L-CONC・L-AUTO・恒等式・Q3-C（q0 | 2g）の定義と補題を継承。L-ABSID は恒等式の新形
- type: related
  target: K3327
  note: K3-RED-FINAL（D ≥ 6 ⟺ q0 奇）でプログラム決着後の次の問い「偶 q0 帯の真の下界」を開始。奇 q0 帯の D ≥ 6 相関を 2e7 に拡張
- type: related
  target: K3322
  note: EQ-GAP2 は XGAP（q0 | g）の偶 q0 版（(q0/2) | g）。XGAP は q0 | 2g の奇 q0 特殊化として統一される
- type: related
  target: K3325
  note: 残る 13 形のうち 8 端点形は ENDPT の偶 q0 版（ME の q0 | 2X 化）が自然な次手法。q0=4 の 4 形は EQ-4 構造（k = ペア数）で攻め得る
- type: related
  target: K3329
  note: 13 形オープンコアのうち 8 端点形を ME-EVEN（EQ-LOW-ENDPT）で全称排除。残りのオープンコアは 5 kernel 形（4 形@q0=4 + 1 形@q0=6）
- type: related
  target: K3330
  note: 5 kernel 形のうち (−1,2,1) を K42c-DEATH で全称排除し、残る 4 形に INERT-FREE・FORM-REDUCTION（M ∈ {p⁵, p⁶, p·q²}）・pq² 族分類の構造理論を確立。オープンコアは 4 kernel 形
- type: related
  target: K3393
  note: 残る 3 kernel 形@q0=4 を K3331 との合成で排除し、EQ-LOW（偶 q0 帯で D ≥ 4）が合成証明確定。13 形オープンコア空
artifacts:
- path: research/experiments/k3eqlow-0240z-20261226/README.md
  role: experiment-report
  note: L-ABSID・EQ-GAP2・EQ-CONF・EQ-LEQ5・EQ-LOW-SPACE・E-EQ-LOW の全文書
- path: research/experiments/k3eqlow-0240z-20261226/scripts/k3eqlow.js
  role: computation
  note: 2 モード検証器（shape: D ≤ 3 形状表の 26→20→13 純化を純粋整数演算で検証・census: M ≡ 1 (mod 4) 全 q0 で両恒等式・xgap2・confinement・D ≥ 4 を検査）
- path: research/experiments/k3eqlow-0240z-20261226/outputs/k3eqlow-shape.json
  role: data
  note: 形状表検証集計（26 raw・L-CONC 6 除外・20 post・期待集合と厳密一致）
- path: research/experiments/k3eqlow-0240z-20261226/outputs/k3eqlow-census.json
  role: data
  note: census 集計（M ≤ 2e7・285,756 類・全検査 0 失敗・違反 10 類の全明細）
scope: L-ABSID・EQ-GAP2・EQ-CONF・EQ-LEQ5・EQ-LOW-SPACE は全称・初等証明（決定的機械確認付き）。EQ-LOW（D ≥ 4）は合成証明確定: 8 端点形は K3329（EQ-LOW-ENDPT・全称）で、(−1,2,1) は K3330（K42c-DEATH・全称）で、(−3,3,0)@q0=6 は K3341+K3344 で、残る 3 kernel 形 (−2,2,0), (−1,2,0), (−3,2,0)@q0=4 は K3331（P56-DEATH）+ K3393（PQ2-FORM・FAM-KILL）で排除済み。13 形オープンコアは空。E-EQ-LOW は有限観測（M ≤ 2e7・決定的全数）で証明の代替ではない
evidence: 手証明（L-ABSID・EQ-GAP2・EQ-CONF・EQ-LEQ5・場合分け表）+ 決定的機械検証（shape モード: 期待集合と厳密一致・census: 285,756 類で両恒等式・xgap2・confinement 0 失敗・再実行で出力逐次一致）+ K3326 反例 10 類との完全一致・決定的
---

# K3328: 偶 q0 帯の真の下界プログラム

## 問い

K3327 の K3-RED-FINAL（D ≥ 6 ⟺ q0 奇）で K3-RED プログラムは決着した。
偶 q0 帯では不等式は偽（K3326・10 反例・D ∈ {4,5}）だが、**真の下界**は
いくつか? census 観測は minD = 4（M=425・q0=4・B2 端点形 (2,0,3)）。
本項目は EQ-LOW 予想（偶 q0 帯で D ≥ 4）を有限形状空間に帰着させる。

## L-ABSID（新恒等式）〔証明〕

type d 類の鏡映点 (x_i, −y_i) は v = x+y が上弧点より小さく u = x−y が
大きいので、v の最大・u の最小はともに上弧の 3 点で達成される。
p = argmax v・q = argmin u とすると

> U_full = v_p − u_q = (x_p − x_q) + (y_p + y_q) = (X − D_x) + (T − D_y)

（T = Y₁+Y₂・D_x = X − (x_p−x_q)・D_y = T − (y_p+y_q)）。ゆえに

> **D = 2max(X, T) − U_full = |X − T| + D_x + D_y**。∎

K3320 の恒等式 D = 2max(D_y, D_x+z) − z と等価（両方とも全 285,756 類
で 0 失敗）。**系: D_x ≤ D・D_y ≤ D**。D ≤ 3 ⟹ D_x, D_y ≤ 3。

## EQ-GAP2・EQ-CONF〔証明〕

Q3-C（K3320・全称）: 上弧の 2 整数点（x 距離 g）は弦方程式
c = [2g·x_p − y_p² + y_r² + g²]/(2g) から **q0 | 2g** を強制。
q0 偶 ≥ 4 では (q0/2) | g なので、ソート済み gap a, b について

> **a, b ≥ q0/2 ≥ 2・X = a+b ≥ q0 ≥ 4**（q0=2 は EQ-2 で k=3 不可能）

上弧の 3 点の x は相異なる（同 x なら同点）ので
x_p − x_q ∈ {X, a, b, 0, −a, −b, −X} であり、

> **D_x = X − (x_p−x_q) ∈ {0, b, a, X, X+a, X+b, 2X}**

- **D_x = 1**: X−1 = a ⟹ b = 1 < 2、X−1 = b ⟹ a = 1、X−1 = 0 ⟹ X = 1、
  X−1 = −a ⟹ X+a = 1、X−1 = −X ⟹ X = 1/2、いずれも矛盾。**不可能**。
- **D_x = 2**: X−2 ∈ {a, b} ⟹ 他方の gap = 2 ⟹ q0 | 4 ⟹ **q0 = 4**。
- **D_x = 3**: gap 3 ⟹ q0 | 6 ⟹ **q0 = 6**。∎

機械確認: 全 141,946 偶 q0 類（D によらず）で 0 失敗。

**EQ-LEQ5**: D_x ≤ 5 ⟹ D_x ∈ {0, a, b, X}（X+a, X+b, 2X ≥ 6）。
D_x ∈ {a,b} ⟹ q0/2 ≤ 5。D_x = X（⟺ p = q）⟹ q0 ≤ X = D_x ≤ 5 ⟹ q0 = 4。
よって **D ≤ 5 & D_x > 0 ⟹ q0 ≤ 10**。K3326 違反の kernel 形が
q0 ∈ {4,6,8,10} に集中し q0 ≥ 12 が clean なことの kernel 側は
これで全称説明される（端点形 D_x=0 の q0 ≥ 12 は有限観測）。∎

## EQ-LOW-SPACE（D ≤ 3 の形状空間）〔証明〕

L-ABSID（D_x, D_y ≤ 3）+ L-AUTO（|z| ≤ 5）で K3320 恒等式により
D ≤ 3 の (z, D_x, D_y) を全列挙すると **26 形**（z ∈ {±1,±2,±3}・
D_x, D_y ∈ [0,3]）。ここから:

1. **L-CONC**（D_x=0 ⟹ D_y ≥ 1・厳密凹性）で (0,0) の 6 形を除外 → 20 形
2. **EQ-CONF** で D_x = 1 の 7 形を除外 → **13 形**

| # | 形 (z, D_x, D_y) | D | 制約 |
|---|---|---|---|
| 1 | (1,0,1) | 1 | 端点・全偶 q0・**K3329 で排除済み** |
| 2 | (2,0,1) | 2 | 端点・全偶 q0・**K3329 で排除済み** |
| 3 | (2,0,2) | 2 | 端点・全偶 q0・**K3329 で排除済み** |
| 4 | (1,0,2) | 3 | 端点・全偶 q0・**K3329 で排除済み** |
| 5 | (3,0,1) | 3 | 端点・全偶 q0・**K3329 で排除済み** |
| 6 | (3,0,2) | 3 | 端点・全偶 q0・**K3329 で排除済み** |
| 7 | (3,0,3) | 3 | 端点・全偶 q0・**K3329 で排除済み** |
| 8 | (−1,0,1) | 3 | 端点・全偶 q0・**K3329 で排除済み** |
| 9 | (−2,2,0) | 2 | **q0 = 4**（gap-2） |
| 10 | (−1,2,0) | 3 | **q0 = 4** |
| 11 | (−1,2,1) | 3 | **q0 = 4**・**K3330 で排除済み** |
| 12 | (−3,2,0) | 3 | **q0 = 4** |
| 13 | (−3,3,0) | 3 | **q0 = 6**（gap-3） |

> **EQ-LOW（偶 q0 帯で D ≥ 4）⟺ この 13 形の排除**
> （8 端点形は K3329 で・(−1,2,1) は K3330 で排除済み ⟹ 残り 4 kernel 形）。
> D=1 は (1,0,1) のみ、D=2 は (2,0,1), (2,0,2), (−2,2,0) のみ。∎

奇 q0 帯では z 偶（L-PAR）なので 26 形のうち z ∈ {2,−2} のみが
そもそも候補で、(2,0,1), (2,0,2) は ENDPT（K3325）で、(−2,2,0) は
XGAP（K3322・D_x=2 は q0 | 4 不可）で排除済み。K3-RED-FINAL と整合。

## E-EQ-LOW（census・M ≤ 2×10⁷）

M ≡ 1 (mod 4)（EQ-0 で偶 q0 を素通しなくカバー）・q0 = 2..48・決定的
12 秒:

- **285,756 類**（偶 q0 141,946・奇 q0 143,810）。
- idfail 0・**absidfail 0**（L-ABSID・全類）・xgap2Fail 0・dxConfFail 0。
- **偶 q0 帯: D ≥ 4**（evenLowViol = 0）・D ∈ {4,5} は既知 10 類のみ
  （1e7 < M ≤ 2e7 に新規なし・K3326 と完全一致）。
- 奇 q0 帯: D ≥ 6（oddViol = 0）— K3-RED-FINAL 相関の 2e7 拡張。
- 違反 10 類の構造: 8 類は kernel 形（D_y = 0・z = −D）で**最小 gap
  g = q0/2**（(−4,3,0)@6・(−4,4,0)@8・(−5,5,0)@10・(−5,4,0)@8）、
  2 類は q0=4 の B2 端点形 (2,0,3)@M=425。

## 次の一手

- ~~8 端点形: ENDPT（K3325）の master equation ME を q0 | 2X（奇 q0 版
  q0 | X の緩和）へ拡張するのが自然な攻め口。~~ → **K3329 で解決**
  （ME-EVEN・EQ-LOW-ENDPT・全称排除）。
- q0=4 の 4 形: EQ-4 構造（k = 非軸ペア数・各ペアちょうど 1 点寄与・
  x = (±o + w0x)/4・y = e/4）で直接計算可能な見込み。
  → **K3330 が構造理論を開始**（INERT-FREE・FORM-REDUCTION で
  M ∈ {p⁵, p⁶, p·q²} に帰着・pq² 族分類・(−1,2,1) は K42c-DEATH
  で排除済み）。
- q0=6 の 1 形 (−3,3,0): 弦方程式 w0x = 6x_p − y_p² + y_r² + 9 の
  mod 論証で閉じる可能性。
- ~~残る 4 形が落ちれば EQ-LOW（偶 q0 帯で D ≥ 4）が全称定理になる。~~
  → **EQ-LOW 確定**（(−3,3,0) は K3341+K3344・pq² 3 形は K3331+K3393）。
  次は D ∈ {4,5} 実現形の完全分類と D ≥ 4 の sharpness。

## エピステミック状態

L-ABSID・EQ-GAP2・EQ-CONF・EQ-LEQ5・EQ-LOW-SPACE は全称・初等証明
（決定的機械確認付き）。EQ-LOW は合成証明確定: 13 形は K3329（8 端点形）・
K3330（(−1,2,1)）・K3341+K3344（(−3,3,0)@q0=6）・K3331+K3393（3 形@q0=4）
で全滅（census は M ≤ 2e7 の有限観測で証明の代替ではない）。11×11 空盤は UNKNOWN 不変・verdicts 不消費・
check.py/build.py 未実施（repo checkout なし・慣例開示）。
