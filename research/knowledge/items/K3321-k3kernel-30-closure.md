---
id: K3321
title: "K3-RED bad-config B3/B4 の (3,0) カーネル全称閉包（K3-KERNEL・SPLIT-RED・TYPE-LEM・GRIND-30）: 奇数帯 k=3 type d 類に (D_x, D_y) = (3,0) 形の bad config は全称的に存在しない。分割還元（splits (1,2)/(2,1) は同 y ペア不可能・連続整数 x で排斥）で x 距離 3 ペア（R-gap 9）が強制され、Q3-C で q0=3、AO で M ∈ {p²q, p⁵}、型補題で p⁵ と p ≡ 1 (mod 3) が除外され M = p²q（p ≡ 2, q ≡ 1 mod 3）に純化、8 つの因数分解 gap 方程式と鏡映被覆のあと記号サブケース 9216 件（bounded 7680 + dependent 1536）を Cauchy bound ≤ 1,195,691 による有限閉包 grind で 0 サバイバー。E-KER 104 件との旧差分 14 件は qList 未ソートバグ（b ≥ 3 の q を早期 break がスキップ）と判明し修正、1e8 検出でも badCfg = 0（(3,0) 94 クラス・全 z ≤ −50）（全称・手証明チェーン + 記号サブケース有限閉包）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
aliases:
- K3-KERNEL (proved, universal): for odd-band k=3 type d classes, no bad config of shape (D_x, D_y) = (3, 0) with z in {-2, -4} (B3/B4) exists. Any (3,0)-shape config has z <= -6 or z >= 0, and in both cases D = 2*max(D_y, D_x + z) - z >= 6 automatically. This closes the (3,0) FACT-family kernel, the main remaining piece of K3320 identified for the K3-RED inequality.
- SPLIT-RED (proved, universal): D_x = (x_max - x_p) + (x_q - x_min) = 3 splits into (0,3),(1,2),(2,1),(3,0). Splits (1,2)/(2,1) are killed by L-DIST (p = q with D_y = 0 forces two points sharing y, i.e. x-mirror symmetry, i.e. 2c in Z, impossible for odd q0 >= 3 with c = w0x/q0 in lowest terms) and L-CONS (p != q forces three consecutive integer x's; the chord difference y1^2 - y3^2 = 4(x2 - c) in Z forces q0 | 4, contradicting odd q0 >= 3). So a bad (3,0) shape forces an x-distance-3 pair (R-gap 9), which by Q3-C forces q0 = 3 and c in {1/3, 2/3}.
- TYPE-LEM (proved, universal): for M = p^2 q the three pairs z_1 = conj(pi_p)^2*conj(pi_q), z_2 = p*conj(pi_q), z_3 = pi_p^2*conj(pi_q) all have components (Re ≡ a, Im ≡ b) (mod 2) where a, b are the components of pi_q (a ≠ b mod 2 since q is an odd prime); the parity of each class-point R is decided solely by whether R comes from the Re-family or the Im-family (which component is ≡ 0 mod 3 and becomes S), so an odd R-gap occurs iff the two points take R from different families (mixed type). (ii) p ≡ 2 (mod 3) iff alpha^2 ≡ beta^2 (mod 3) iff pi_p^2 is Im-family (mod 3), in which case z_1, z_3 (containing pi_p^2) and z_2 (not) take opposite families => mixed type possible; p ≡ 1 (mod 3) => pi_p^2 is Re-family => all pairs share the pi_q family => all R-gaps even. (iii) M = p^5: the three pairs pi^5, pi^3*p, pi*p^2 are all pi^odd * p^even, hence share pi's mod-3 family => unified => all R-gaps even => gap-9 impossible (numerically confirmed on all p^5 <= 1e9 classes, p in {13, 37, 61}). Hence a gap-9 k=3 class must have M = p^2 q with p ≡ 2 (mod 3), q ≡ 1 (mod 3), p ≠ q.
- GRIND-30 (proved, universal, machine closure): after the mirror covering (P-c <-> P-a, P-d <-> P-b via A0 -> 3 - A0, R -> -R, z invariant) and full sigma enumeration, the kernel reduces to 9216 symbolic sub-cases. Degree analysis: 0 dangerous, 1536 dependent (det == 0), 7680 bounded. Bounded: exact Cauchy bounds (max 1,195,691) exhaustively scanned for d = alpha - beta in {1, 3, 9} (and alpha + beta in {3, 9}) => 0 survivors; the only integral candidates are (alpha, beta) = (2, 1), type T2, gap pair (1,2), 4 combos (one with q = 169 non-prime, the other three rejected by shape conditions; M = 925 realizes z = -4 but in (0,3) shape with D = 10, not bad). Dependent: lambda(beta) in {±2/3, ±4/3} feasible only for integer beta in {1,2,3} (288 sub-cases; 160 with invalid (alpha, beta)); all 128 resulting lines are empty (canonical particular solution with |a_0| <= 270, |b_0| <= 279, thresholds <= 1e5, t scanned over ±150,000; the old k3line.js ±20,000 scan had a particular-solution bug making thresholds up to ~2.7e5, re-verified with the corrected version).
- E-KER-FIX (audit finding): the previous-session 90-vs-104 discrepancy against K3320's E-KER list was caused by an unsorted qList in k3kernel.js / early k3check.js: the `q > qcap` early break skipped all q with b >= 3, and all 7 (3,0) classes (M <= 2e6) have b >= 3 (90 + 14 = 104). After the sort fix, 104 = 104 with zero bidirectional difference.
- E-30-1E8 (finite observation, independent check): 4-pattern (3,0) detection over the full gap-9 family enumeration: M <= 1e8 gives 584 gap-9 instances (292 distinct M), of which 94 (3,0) classes (47 M × 2 A0, patterns P-a/P-c 47 each), all with z <= -50 (min z = -2534), badCfg = 0. Known 7 classes at 2e6: M = 45373 (z=-50), 61393 (-70), 80053 (-58), 97393 (-70), 461533 (-138), 953989 (-198), 1161421 (-276).
relations:
- type: depends_on
  target: K3320
  note: RED-BAD の bad config B1–B4 表・Q3-C・AO・FACT・E-KER を直接受け継ぎ、K3320 が残課題とした「(3,0) カーネルの FACT 族 grind」を閉じる
- type: depends_on
  target: K3318
  note: D・D_x・D_y・z・type d 記法は K3318 の定義を継承
- type: depends_on
  target: K2563
  note: 類・鏡映型・原始性・レベル q0 の定義と鏡映慣例（A0 ↔ 3−A0）は K2563 の枠組みを使用
- type: related
  target: K2569
  note: B1–B4 排除が完了すれば Lemma CD の k=3 制限（= K3-RED 不等式）が全称成立する点は K3320 と同じ。本項目で (3,0) 形が閉じ、残りは B1/B2・B3/B4 非 (3,0) 形・偶数帯
artifacts:
- path: research/experiments/k3kernel-30z-20261226/README.md
  role: experiment-report
  note: 証明チェーンの設計・grind の実行記録・再現コマンド・エピステミック状態
- path: research/experiments/k3kernel-30z-20261226/scripts/k3sym.js
  role: computation
  note: 32 個の distinct 3z 多項式の記号列挙（サブケース導出）
- path: research/experiments/k3kernel-30z-20261226/scripts/k3bound.js
  role: computation
  note: 全サブケースの det/num 次数解析（dangerous 0・dependent 1536・bounded 7680）
- path: research/experiments/k3kernel-30z-20261226/scripts/k3range.js
  role: computation
  note: bounded サブケースの正確な Cauchy bound 計算（最大 1,195,691）
- path: research/experiments/k3kernel-30z-20261226/scripts/k3grind.js
  role: computation
  note: 普遍 grind 本体（d=1/3/9 全範囲走査・SURVIVORS 0）
- path: research/experiments/k3kernel-30z-20261226/scripts/k3dep.js
  role: computation
  note: dependent サブケースの λ(β) 実行可能性（288 件・β ∈ {1,2,3}）
- path: research/experiments/k3kernel-30z-20261226/scripts/k3line2.js
  role: computation
  note: 修正版直線解析（128 直線すべて空・t ∈ ±150,000）
- path: research/experiments/k3kernel-30z-20261226/scripts/k3check.js
  role: computation
  note: 4 パターン (3,0) 検出 + E-KER クロスチェック（qList ソート修正済み・2e6 で 104/104・1e8 で badCfg 0）
- path: research/experiments/k3kernel-30z-20261226/scripts/k3p5check.js
  role: computation
  note: p⁵ クラス（p ∈ {13,37,61}）の統一型・gap-9 なし数値確認
- path: research/experiments/k3kernel-30z-20261226/outputs/gaplist.json
  role: data
  note: M ≤ 1e8 の全 gap-9 インスタンス 584 件（M,p,q,A0,z,Dx,Dy,D）
- path: research/experiments/k3kernel-30z-20261226/outputs/shape30-4pat.json
  role: data
  note: M ≤ 1e8 の (3,0) 4 パターン検出 94 件（全 z ≤ −50・badCfg 0）
- path: research/experiments/k3kernel-30z-20261226/outputs/ek-list-2m.json
  role: data
  note: K3320 E-KER 104 インスタンスリスト（クロスチェック参照用）
- path: research/experiments/k3kernel-30z-20261226/MANIFEST-sha256
  role: manifest
  note: キット全ファイルの SHA-256
scope: K3-KERNEL・SPLIT-RED・TYPE-LEM は全称・初等証明（弦方程式・ℤ[i] の mod 2/mod 3 算術）。GRIND-30 は全称だが機械閉包（記号サブケース分割の網羅 + 各サブケース Cauchy bound による有限確認）で、サブケース導出の正しさは k3sym.js/k3bound.js の記号処理に依存する。E-30-1E8・E-KER-FIX は有限観測・監査で全称定理ではない。スコープは奇数帯（q0 奇数）k=3 type d 類: 偶数帯（Q3-C は q0 ∈ {2,6} を許すが L-PAR/L-CONS の偶奇導出と AO は奇数帯用）・B1/B2（z > 0 形）・B3/B4 の非 (3,0) 形（(0,0),(1,0),(2,0),(4,0),(0,1),(1,1),(2,1),(3,1)）は本項目の対象外で未解決のまま。K3-RED 不等式（D ≥ 6）自体はまだ未証明
evidence: 手証明チェーン（分割還元・型補題・gap pair 排斥・8 因数分解方程式・鏡映被覆）+ 記号サブケース 9216 件の有限閉包 grind（0 サバイバー・決定的）+ 独立数値検出（2e6 で E-KER 104/104 双方向一致・1e8 で badCfg 0）・決定的
---

# K3321: B3/B4 (3,0) カーネルの全称閉包

## 設定

K3320 の記法を継承する: k=3 type d 類・p = argmax v・q = argmin u・
z = u_p − v_q・D_x = X − (x_p − x_q) ≥ 0・D_y = (Y₁+Y₂) − (y_p+y_q) ≥ 0・
恒等式 D = 2·max(D_y, D_x+z) − z。bad config B3 (z = −2, D_x ∈ 0..3,
D_y ∈ 0..1)・B4 (z = −4, D_x ∈ 1..4, D_y = 0)。本項目はそのうち
**(D_x, D_y) = (3, 0) 形**の全称排除を与える（K3320 が残課題とした
FACT 族 grind の本体）。

## SPLIT-RED（分割還元）〔証明〕

D_x = (x_max − x_p) + (x_q − x_min) = 3（両項は非負整数）の分割は
(0,3), (1,2), (2,1), (3,0)。

- **L-DIST**: 2 点が y を共有 ⟺ 2 点が x について鏡映対称 ⟺ 対称軸
  x = c が整数半分座標、すなわち 2c ∈ ℤ。c = w0x/q0 既約・q0 奇 ≥ 3
  より 2c ∉ ℤ。ゆえに**クラス内の 2 点は y を共有しない**。
- **L-CONS**: 3 点の x が連続整数 x₁, x₁+1, x₁+2 なら、点 1・3 の
  円方程式の差から y₁² − y₃² = 4(x₂ − c) ∈ ℤ ⟹ 4c ∈ ℤ ⟹ q0 | 4
  （既約性）⟹ 奇 q0 ≥ 3 で矛盾。ゆえに**クラス内の 3 点が連続整数 x
  を持つことはない**（任意の奇 q0 ≥ 3 で成立）。

分割 (1,2)/(2,1) の全割当てを調べると、p = q となる場合は D_y = 0 が
2y_p = Y₁+Y₂ を強制し 2 点の y 共有（L-DIST で不可能）、p ≠ q の場合は
3 点の x が連続整数（L-CONS で不可能）に帰着し、すべて排斥される。
よって **(3,0) 形 ⟹ split (3,0) または (0,3) ⟹ x 距離 3 の点対
（上位 2 点または下位 2 点）が存在**する。x = (R+A0)/3 なので x 距離 3
⟺ **R-gap 9**。∎

## Q3-C・AO の適用

R-gap 9 の点対に Q3-C（弦方程式 q0 | 2g、g = 3）を適用すると奇 q0 は
q0 = 3 に限り c ∈ {1/3, 2/3}。AO より k=3 ⟺ P(M) = 3 ⟺
M ∈ {p²q, p⁵} 型（正成分ペアのみで数える。ゼロ成分ペアを含む p⁴ 型は
実効ペア数が 1 減り、k=3 にならない）。

## TYPE-LEM（型補題・gap-9 クラスの純化）〔証明〕

**(i) R の偶奇は成分系のみで決まる。** M = p²q の 3 ペア
z₁ = π̄p²π̄q・z₂ = pπ̄q・z₃ = πp²π̄q の成分は mod 2 ですべて
(Re ≡ a, Im ≡ b)（πq = a + bi・a ≢ b (mod 2)、q 奇素数）。クラス点の
R/S 割当は「≡ 0 (mod 3) の成分が S」なので、各点の R の偶奇は
R が Re 系（πq ≡ ±1 mod 3）か Im 系（πq ≡ ±i mod 3）かだけで決まる。
**R-gap が奇数 ⟺ 2 点の R が異系（混合型）**。

**(ii) p ≡ 2 (mod 3) ⟺ 混合型。** p = α²+β² について
p ≡ 2 (mod 3) ⟺ α² ≡ β² (mod 3)（平方は 0,1 のみ）⟺ πp² =
(α²−β²) + 2αβi の Re ≡ 0 (mod 3)（Im 系）。z₁, z₃ は πp² を含み
z₂ は含まないので、πp² が Im 系のとき z₁, z₃ と z₂ は逆系になる
（πq ≡ ±1 なら z₁,z₃ が Im 系・z₂ が Re 系、πq ≡ ±i なら逆）。
p ≡ 1 (mod 3) なら πp² は Re 系で全ペアが πq と同系 ⟹ 全 R-gap 偶数
⟹ **gap-9 不可能**。

**(iii) M = p⁵ は統一型。** 3 ペアは π⁵・π³p・πp²（すべて
π^奇·p^偶）で、mod 3 で π と同系に統一 ⟹ 全 R-gap 偶数 ⟹
**gap-9 不可能**（M = p⁵ ≤ 1e9 の全 3 クラス p ∈ {13, 37, 61} で
数値確認・k3p5check.js）。

よって **gap-9 を持つ k=3 クラスは M = p²q・p ≡ 2 (mod 3)・
q ≡ 1 (mod 3)・p ≠ q に限る**（p 側が ≡ 2、q 側が ≡ 1 と決まる）。
∎

## GAP-FACT・MIRROR（方程式の因数分解と鏡映被覆）〔証明〕

K3320 FACT の因数分解 (α ± β)·|a(α ± β) ± b(α ∓ β)| = ±9 を
サブケース分解して精密化すると:

- gap pair は (z₁, z₂) または (z₂, z₃)（**(z₁, z₃) は不可能**:
  T1/T2 とも偶 = 奇の矛盾）。
- 各 gap 方程式（8 本）はいずれも (α ∓ β)·(a, b の線形) = ±9 に
  因数分解され、**α−β ∈ {1, 3, 9} または α+β ∈ {3, 9}** を強制。
- 鏡映 A0 → 3−A0（R → −R・z 不変）で P-c ↔ P-a・P-d ↔ P-b が
  対応するので、P-a/P-b の解析と全 σ 列挙で全パターンを被覆。∎

## GRIND-30（記号サブケースの有限閉包・主結果）〔機械証明〕

上記の純化のあと、サブケース空間は
（型 T ∈ {1,2}）×（gap pair）×（σ 列挙）×（絶対値解決）×
（shape 条件）×（z ∈ {−2, −4}）×（族 α = β + d）で
**9216 サブケース**（k3sym.js で 32 個の distinct 3z 多項式に圧縮）。
k3bound.js の次数解析（α = β + d の β 多項式として det・num を計算）で

- **dangerous 0 件**・**dependent 1536 件**（det ≡ 0）・
  **bounded 7680 件**。

**bounded**: k3range.js で各サブケースの正確な Cauchy bound を計算
（最大 **1,195,691**）。k3grind.js を d = 1（109 秒）・d = 3（218 秒）・
d = 9（60 + 154 秒、半分ずつ）に分けて全範囲走査。
**SURVIVORS: 0**。積分候補はすべて (α, β) = (2, 1)・T2・gap(1,2) の
4 組で、うち q = 169（非素数）1 組、残り 3 組は shape 条件で排斥。
M = 925 = 5²·37 は z = −4 を実現するが (0,3) 形で D = 10、bad ではない。

**dependent**: k3dep.js で解直線の存在条件 λ(β) ∈ {±2/3, ±4/3} は
整数 β ∈ {1, 2, 3} のみ 288 サブケースで実行可能。うち 160 は
(α, β) の定義域外。残る **128 直線すべて空**（k3line2.js: 正準特殊解
a₀ ∈ [0, |da|) で |a₀| ≤ 270・|b₀| ≤ 279・閾値 ≤ 1e5 を保証し
t ∈ ±150,000 を走査。旧 k3line.js の ±20,000 走査は特殊解の取り方で
閾値が ~2.7e5 になり得るバグがあったため修正版で再確認）。

以上で **奇数帯 k=3 type d 類に B3/B4 の (3,0) 形 bad config は存在
しない**（K3-KERNEL）。∎

## E-KER-FIX（クロスチェック差分の解明・監査）

前セッションの grind 前検出 90 件 vs K3320 E-KER 104 件の差分は、
k3kernel.js・初期 k3check.js の **qList が未ソート**で、`q > qcap` の
早期 break が b ≥ 3 の q をすべてスキップしていたため。(3,0) クラス
7 件（M ≤ 2e6）はすべて b ≥ 3 なので、ちょうどそれらが欠けていた
（90 + 14 = 104）。ソート修正後 **104 = 104・双方向差分ゼロ**。

## E-30-1E8（数値拡大・独立確認）

4 パターン検出（P-a..P-d）を M ≤ 1e8 に拡大: **584 gap-9 インスタンス**
（292 M）・うち **(3,0) 94 クラス**（47 M × 2 A0・P-a/P-c 各 47）・
**badCfg = 0**・全 (3,0) で **z ≤ −50**（min z = −2534）。K3320 の
E-KER 観測（z ≤ −50 脱出）を 50 倍の範囲で確認。

## エピステミック状態

K3-KERNEL・SPLIT-RED・TYPE-LEM は全称・初等証明。GRIND-30 は全称だが
機械閉包: サブケース分割（k3sym.js・k3bound.js の記号処理）の網羅性
と、各サブケースの Cauchy bound 有限確認（k3grind.js・k3dep.js・
k3line2.js）に依存する。数値検出（k3check.js）は独立実装による確認で
証明の代替ではない。**K3-RED 不等式（D ≥ 6）自体は未証明のまま**:
残るは B1/B2（z > 0 形・幾何レーン）・B3/B4 の非 (3,0) 形
（(0,0),(1,0),(2,0),(4,0),(0,1),(1,1),(2,1),(3,1)）・偶数帯
（minD 10 観測・L-PAR の偶奇導出が偶 q0 では未確立）。M = 625 = 5⁴ の
P(M) 境界（ゼロ成分ペアの扱い）は未確認だが、grind は a > b ≥ 1・
α > β ≥ 1 のスーパーセットをカバーするため定理への影響はない。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（checkout なし）。
