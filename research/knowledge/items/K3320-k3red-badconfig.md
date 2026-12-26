---
id: K3320
title: "K3-RED 不等式の bad-config 還元と (3,0) カーネルの整数論（RED-BAD・Q3-C・AO・TRIPLE-NEG・FACT）: k=3 type d 類で D := 2·max(X, Y₁+Y₂) − U_full < 6 ⟺ 恒等式 D = 2·max(D_y, D_x+z) − z と補題（z 偶数・z≠0・凹性・|z|≥6 自動）により bad config B1–B4 の有限 4 形に還元され、B3/B4 の (3,0) 形は弦方程式から q0=3・c ∈ {1/3, 2/3} が強制、q0=3 類のサイズは表現ペア数 P(M) と一致（k=3 ⟺ M=p²q/p⁵ 型）。「ちょうど 3」条件を外すと D=4 のトリプルが 14 件実在し、M=p²q 型の gap 方程式は (α±β)·|a(α±β)±b(α∓β)| = ±9 に因数分解される（全称・初等証明、不等式自体は B1–B4 排除が残り未証明）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
aliases:
- RED-BAD (proved; the identity is universal, the B1-B4 reduction requires q0 odd - for even q0 see K3326): for k=3 type d classes the deficit identity D = 2*max(D_y, D_x + z) - z holds (z = u_p - v_q for p = argmax v, q = argmin u; D_x, D_y >= 0 are the x/y endpoint deficits), and D < 6 iff one of four bad configs occurs: B1 (z=4, D_x=0, D_y in 1..4), B2 (z=2, D_x in 0..1, D_y in 0..3), B3 (z=-2, D_x in 0..3, D_y in 0..1), B4 (z=-4, D_x in 1..4, D_y=0); (0,0) excluded by strict concavity. Hence the universal proof of the K3-RED inequality reduces to excluding B1-B4 (for q0 odd; for even q0, L-PAR fails - odd-z classes exist - and the D < 6 shape space extends beyond B1-B4: K3326). Identity machine-checked on all k=3 classes (142,258) and 4.59M compatible triples (0 failures).
- Q3-C (proved, universal): if two integer points at x-distance g = 2..3 lie on a level-q0 upper arc with center c = w0x/q0 in lowest terms, the chord equation c = [2g*x_p - y_p^2 + y_r^2 + g^2]/(2g) forces q0 | 2g (q0 odd => q0 | g). In particular g = 3 forces c in (0,1) with odd denominator 3 only, i.e. c = 1/3 or 2/3 and q0 = 3. This is why every observed D<6 triple has q0 = 3, and pairs B1's symmetric-branch contradiction (c in Z) with a positive forcing statement.
- AO (proved, universal): for M odd, 3∤M, M ≡ 1 (mod 3), M a sum of two squares, each representation pair {A,B} of M has exactly one member ≡ 0 mod 3, and each pair contributes exactly one point to each of the two q0=3 classes; hence class size = P(M) (number of representation pairs) and k=3 (class size 3) iff P(M) = 3 iff M = p^2*q or p^5. Machine-checked on 89,772 such M ≤ 2e6 (0 failures). The 14 TRIPLE-NEG examples have P(M) in {4,6,8} > 3, confirming (3,0)-shape triples cannot occur with exactly 3.
- TRIPLE-NEG (counterexample, finite): dropping the exactly-3 condition, the inequality is FALSE at triple level: exactly 14 compatible triples (odd band only, M ≤ 1e7, q0 ≤ 149) have D = 4 < 6, all of shape (z, D_x, D_y) = (-2 or -4, 3, 0) with q0 = 3, upperCount in {4,6,8}, P(M) in {4,6,8}; representative M = 3145 = 5*17*37, c = 2/3, class points (-18,1), (-9,16), (15,12), (18,7), triple = class minus its R-minimal point. The exactly-3 hypothesis is essential; the identity itself still holds on all 4.59M triples (0 idfail).
- FACT (proved, universal): for M = p^2*q with pi_p = alpha + beta*i, pi_q = a + b*i, the three representation pairs z_1 = conj(pi_p)^2*conj(pi_q), z_2 = p*conj(pi_q), z_3 = pi_p^2*conj(pi_q) have pairwise differences with all-even components; over F_9 = Z[i]/(3) the class condition is z ≡ ±1, and odd R-gap 9 occurs only for mixed real/imag types, where the gap equation factors as (alpha ± beta)*|a(alpha ± beta) ± b(alpha ∓ beta)| = ±9, forcing |alpha ± beta| in {1,3,9}. Machine-checked on all 104 gap-9 P(M)=3 classes (0 exceptions); the (3,0)-shape subset escapes by z <= -50 in observation.
relations:
- type: depends_on
  target: K3318
  note: K3-RED 不等式・D・X・Y₁+Y₂・type d 記法と M=325 の緊達例は K3318 の定義・観測を直接受け継ぐ
- type: depends_on
  target: K2563
  note: 類・鏡映型・原始性・レベル q0 の定義は K2563 の枠組みを使用
- type: related
  target: K2569
  note: B1–B4 排除が q0 奇で完了（K3321–K3325 + K3327）し、Lemma CD の k=3 制限（= K3-RED 不等式）は q0 奇で全称成立（K3-RED-FINAL・q0 偶は K3326 で否認）。K2569 残枝の 28% 族のうち q0 奇側が閉じた
- type: related
  target: K3326
  note: L-PAR の q0 奇依存が実例化され、B1–B4 還元の適用範囲が q0 奇に限定された。恒等式は全称のまま（偶数 q0 を含む 141,318 類で 0 違反・K3326 の全数 census）
- type: related
  target: K3327
  note: B1–B4 還元（q0 奇）が M 偶帯でも適用され D ≥ 6 が全称成立。K3-RED-FINAL（D ≥ 6 ⟺ q0 奇）で K3-RED プログラム決着
- type: related
  target: K3317
  note: トリプルレベル反例は K3317 の 3 ペア経路・minTriple 解析の外挿先として「ちょうど 3」条件の役割を特定
artifacts:
- path: research/experiments/k3red-badconfig-0045z-20261226/README.md
  role: experiment-report
  note: 還元定理・Q3-C・AO・TRIPLE-NEG・FACT の理論全文書と機械確認の設計
- path: research/experiments/k3red-badconfig-0045z-20261226/scripts/k3d_analysis.js
  role: computation
  note: census 逐語移植・k=3 類と compatible-triples の 2 モード検証（恒等式・D 分布・境界集計）
- path: research/experiments/k3red-badconfig-0045z-20261226/scripts/k3q3_verify.js
  role: computation
  note: 因数分解ベースの独立実装（E-AO・E-FACT・E-KER）
- path: research/experiments/k3red-badconfig-0045z-20261226/outputs/k3d-odd.json
  role: data
  note: 奇数帯 k=3 類検証集計（70,954 類・idfail 0・minD 6・境界表つき）
- path: research/experiments/k3red-badconfig-0045z-20261226/outputs/k3d-even.json
  role: data
  note: 偶数帯 k=3 類検証集計（71,304 類・minD 10）
- path: research/experiments/k3red-badconfig-0045z-20261226/outputs/k3d-odd-triples.json
  role: data
  note: 奇数帯トリプル集計（2,630,388 件・D<6 は 14 件）
- path: research/experiments/k3red-badconfig-0045z-20261226/outputs/k3d-even-triples.json
  role: data
  note: 偶数帯トリプル集計（1,960,712 件・D<6 は 0 件）
- path: research/experiments/k3red-badconfig-0045z-20261226/outputs/k3d-viol-odd-triples.jsonl
  role: data
  note: 反例 14 件の全明細（M・q0・upperCount・D・トリプル点座標）
- path: research/experiments/k3red-badconfig-0045z-20261226/outputs/k3q3-verify-2m.json
  role: data
  note: E-AO（M ≤ 2e6・89,772 個・0 失敗）・E-FACT（104 クラス・0 例外）・E-KER（z ≤ −50 脱出）
scope: RED-BAD の恒等式・Q3-C・AO・FACT は全称・初等証明（任意のレベル・任意の半径）。RED-BAD の B1–B4 還元は L-PAR を経由するため q0 奇のみ（偶数 q0 では z 奇数の D<6 類が実在: K3326）。TRIPLE-NEG は有限反例の列挙（M ≤ 1e7・q0 ≤ 149）で全称定理ではない。K3-RED 不等式そのもの（D ≥ 6）は奇数帯で K3321/K3322/K3324/K3325 のチェーンにより全称成立・偶数 q0 帯で K3326 により否認・M 偶 & q0 奇帯は K3327 により全称成立（K3-RED-FINAL: D ≥ 6 ⟺ q0 奇でプログラム決着）
evidence: 証明本文（初等・代数 + 弦方程式 + ℤ[i] の mod-3 算術）+ census 逐語移植による全類・全トリプル機械確認（恒等式 0 失敗・D 分布・境界表）+ 因数分解ベース独立実装（E-AO/E-FACT/E-KER）・決定的
---

# K3320: K3-RED 不等式の bad-config 還元と (3,0) カーネルの整数論

## 設定

K3318 の記法を継承する: k=3 type d 類（上半円弧の 3 点・中心
c = w0x/q0・半径² M/q0²・原始）、u = x−y・v = x+y、
U_full = max v − min u、X = range(x)、Y₁ ≥ Y₂ 上位 2 つの y、
D := 2·max(X, Y₁+Y₂) − U_full（K3-RED 不等式は D ≥ 6）。
p = argmax v・q = argmin u・z = u_p − v_q・
D_x = X − (x_p − x_q) ≥ 0（0 ⟺ p,q が x 端点）・
D_y = (Y₁+Y₂) − (y_p+y_q) ≥ 0（0 ⟺ {y_p, y_q} が上位 2 y）。

## RED-BAD（bad-config 還元・主結果 1）〔証明〕

恒等式（端点の組替え・初等代数）:

> **D = 2·max(D_y, D_x + z) − z**

補題:

- **L-PAR（q0 奇が必要）**: type d の円方程式 (bx−a)² + (by)² = M を mod 2 で
  展開すると q0·(x+y) ≡ M + w0x (mod 2)。**q0 奇のときのみ**各点の x+y の
  パリティが固定され（u ≡ v (mod 2) より全端点同パリティ）⟹ **z 偶数**
  （D は偶数値のみ）。q0 偶のときは M ≡ w0x (mod 2) のみを強制し点の
  パリティは自由（K3326: 偶数 q0 帯では z 奇数の類が実在し、B1–B4 還元は
  偶数 q0 に拡張されない）。
- **L-Z0**: z = 0 ⟺ 中心角 Δ = π/2 ⟺ rep ベクトル直交
  (R_p, S_p) = ±(−S_q, R_q) ⟹ R_p ≡ ∓S_q ≡ 0 (mod q0) ⟹ ρx ≡ 0
  (mod q0) で原始性と矛盾 ⟹ **z ≠ 0**。
- **L-CONC**: 上半円弧 y(x) = √(ρ²−(x−c)²) は厳密凹。D_x = 0
  （p, q が x 端点）なら中点の y は両端の min より真に大きいので
  y_p + y_q < Y₁ + Y₂ ⟹ **(D_x, D_y) ≠ (0, 0)**。
- **L-AUTO**: z ≥ 6 なら D ≥ 2D_x + z ≥ 6・z ≤ −6 なら D ≥ −z ≥ 6
  （自動成立）。

ゆえに D < 6（⟺ D ≤ 4）は z ∈ {±2, ±4} に限られ、組み合わせると
**D < 6 ⟺ bad config B1–B4**:

| 名称 | z | D_x | D_y | 補足 |
|---|---|---|---|---|
| B1 | 4 | 0 | 1..4 | 対称枝 y_p = y_q は c ∈ ℤ 強制で閉包済み |
| B2 | 2 | 0..1 | 0..3 | (0,0) は L-CONC で除外 |
| B3 | −2 | 0..3 | 0..1 | (3,0) 形が本キットの主敵 |
| B4 | −4 | 1..4 | 0 | 同上 |

**K3-RED 不等式の全称証明 ⟺ B1–B4 の 4 形の排除**。
実測（M ≤ 1e7・q0 ≤ 149）の鋭い境界: z=2 で min D_y(D_x=0) = 4
（M=325 が緊達・D=6）・z=4 で 7・z=−2 で D_y=8 / D_x=7・
z=−4 で D_y=3 / D_x=7。∎

## Q3-C（弦方程式の分母強制）〔証明〕

同じ上弧の整数 2 点 (x_p, y_p), (x_r, y_r)（y > 0・g = x_r − x_p > 0）
に対し、両点の円方程式の差から弦方程式

> c = [2g·x_p − y_p² + y_r² + g²] / (2g)

（分子は整数）。c = w0x/q0 既約なので **q0 | 2g**、q0 奇なら
**q0 | g**。g = 3 のとき奇 q0 は q0 = 3 に限り、さらに 0 < c < 1
（type d 中心の既知の拘束）で奇分母 3 の既約分数は c = 1/3, 2/3 のみ:
**g = 3 ⟹ q0 = 3 かつ c ∈ {1/3, 2/3}**。B3/B4 の (3,0) 形
（x 上位 2 点の距離 3）はこの強制を受ける。∎

## AO（q0=3 クラスサイズ = 表現ペア数）〔証明〕

M 奇・3∤M・M ≡ 1 (mod 3)・M = A² + B² とする。mod 3 で
A² + B² ≡ 1 は (A mod 3, B mod 3) = (±1, 0), (0, ±1) 型に限られ、
**各表現ペア {A, B} はちょうど一方が ≡ 0 (mod 3)**。q0 = 3 の
2 クラス（w0x mod 3 で区別）への寄与を追うと、各ペアは
**両クラスにちょうど 1 点ずつ**寄与する（ペアの 2 点は
ℤ[i] での共役差でクラスをまたぐ）。よって **クラスサイズ = P(M)**
（表現ペア数）であり、**k=3 ⟺ P(M) = 3 ⟺ M = p²q / p⁵ 型**。
E-AO: M ≤ 2×10⁶ の該当 89,772 個で 0 失敗。∎

## TRIPLE-NEG（「ちょうど 3」は本質・発見）

k=3 条件を外した残差適合トリプル（上弧の任意 3 点・R ≡ ρx,
S ≡ 0 mod q0・gcd = 1）では恒等式はなお全称成立
（2,630,388 + 1,960,712 件・idfail 0）だが、**不等式は偽**:

- **D = 4 < 6 のトリプルが奇数帯にちょうど 14 件**（偶数帯 0・
  M ≤ 1e7・q0 ≤ 149）。
- すべて (z, D_x, D_y) = (−2 or −4, 3, 0)・q0 = 3・
  upperCount ∈ {4, 6, 8}・P(M) ∈ {4, 6, 8}。
- 代表: M = 3145 = 5·17·37・c = 2/3・クラス点 (−18,1), (−9,16),
  (15,12), (18,7)・トリプル = クラスから R 最小点を除いた 3 点。

AO と合わせると P(M) > 3 のときだけ (3,0) 形が実現し得る:
**「ちょうど 3」条件（k=3 ⟺ P(M)=3）が不等式の本質的仮説**と確定。
反例では除外点が x 範囲を広げて D を救っている構造
（トリプルレベルでは救いが消える）。

## FACT（M = p²q 型の gap 方程式の因数分解）〔証明〕

πp = α + βi（p = α² + β²）・πq = a + bi（q = a² + b²）とすると
3 ペアは z₁ = π̄p²π̄q・z₂ = pπ̄q・z₃ = πp²π̄q で、差は
z₂ − z₁ = 2βi·π̄pπ̄q 等すべて偶成分。𝔽₉ = ℤ[i]/(3) で q0=3 の
クラス条件は z ≡ ±1、real 型（β ≡ 0）と imag 型（α ≡ 0 mod 3）
の場合分けで、奇数 R-gap = 9 は混合型限定になり、gap 方程式は

> **(α ± β)·|a(α ± β) ± b(α ∓ β)| = ±9**

に因数分解される ⟹ **|α ± β| ∈ {1, 3, 9} 強制**。E-FACT:
gap-9 を持つ P(M)=3 クラス 104 件すべて 0 例外。E-KER:
(3,0) 形サブセットは実測で z ≤ −50 で脱出し、残る全称 grind は
「有限族（|α±β| ∈ {1,3,9}）× 線形方程式（S 差 ≥ 12・
argmax/argmin 割当・z ∈ {−2, −4}）」に純化される。∎

## エピステミック状態

RED-BAD（恒等式は全称・B1–B4 還元は q0 奇のみ）・Q3-C・AO・FACT は初等証明（本文）。TRIPLE-NEG は
有限列挙による反例の発見（全称主張ではない）。機械確認は独立実装
による数値確認で証明の代替ではない。**K3-RED 不等式（D ≥ 6）の状態（2026-12-26 更新）**: 奇数帯は
K3321/K3322/K3324/K3325 のチェーンで全称成立、偶数 q0 帯は K3326 で
否認、M 偶 & q0 奇帯は K3327 で全称成立（K3-RED-FINAL: D ≥ 6 ⟺ q0 奇）。以下は執筆時点の歴史的メモ
（奇数帯向け、当時は未証明）: 残るのは B1–B4 の全称排除、とくに (3,0) カーネルの
FACT 族 grind（強い脱出 z ≤ −50 が実測されているので到達可能見込み）・
B1 非対称枝の Diophantine 系 v(W−v) = e(2m+e)・B2 の (z=2, D_x=1)
未観測予想。B1/B2（z > 0 形）はトリプルレベルでも出現ゼロなので
幾何だけで落ちる可能性が高い。11×11 空盤は UNKNOWN 不変・
verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）。
