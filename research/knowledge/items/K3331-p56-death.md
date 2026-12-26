---
id: K3331
title: "P56-DEATH（全称）: p⁵/p⁶ の gap-8 ペア方程式 24 本（same-type 12 + cross-type 12）がすべて（1 次）×（4 次）= ±8 の約数束縛で初等完全解され、整数解は p=2 退化のみ。よって q0=4・k=3・D_x=2 は M = p·q² を強制（K3330 FORM-REDUCTION と合わせ EQ-LOW の q0=4 kernel 3 形は pq² 側に還元）。加えて GOODNESS-UNIFORMITY（全称）: M = p⁵ の k ∈ {0,3} で k=3 ⟺ p ≡ 1 (mod 8)、M = p⁶ は常に k=3（k=1,2 不存在・3 ペア一斉反転）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
- thue-equations
- goodness
aliases:
- P56-DEATH (proved, universal): all 24 gap-8 pair equations of p^5/p^6 classes at q0=4 - the 12 same-type (K3330 P56-PARTIAL) AND the 12 cross-type that K3330 left OPEN as "Thue-type" - factor as (integer linear)*(integer quartic) = +-8. The linear factor (or each small factor) must divide 8; fixing it turns the quartic into a univariate biquadratic a*u^4 + b*u^2 + c = 0 whose integer solutions satisfy u^2 | c (u^2(au^2+b) = -c), so the enumeration is complete and elementary - no Thue theory needed. All integer solutions across the 24 equations are (m,n) = (+-1,+-1) (p=2 degenerate) or zero-coordinate; primeCandidateSolutions = 0. Hence no p^5/p^6 class at q0=4 has any gap-8 pair, in particular D_x != 2. Machine: formulas 4,032 checks 0 mismatches; kill ALL-DEAD; brute B=60 0 hits; scan p <= 5000 dx2=0.
- GOODNESS-UNIFORMITY (proved, universal): for M = p^5 the three conjugate pairs flip goodness simultaneously, so k in {0,3} (never 1 or 2): rep (m odd, n even) is Re-flavor with all pair Im = n*(odd) mod 4, rep (m even, n odd) is Im-flavor with all rotated Re = m*(odd) mod 4; p = m^2+n^2 has a unique even coordinate, so k=3 iff p = 1 (mod 8) (even coordinate = 0 mod 4, both orderings good) and k=0 iff p = 5 (mod 8) (both orderings dead, both w0x, empty classes). Each good pair contributes exactly one point (between w and -w(conj), the odd coordinate hits kx exactly once). For M = p^6, pi-bar^2 = (m^2-n^2) - 2mn*i has odd Re and Im = 0 (mod 4) for BOTH parities (2mn = 0 mod 4 whenever one of m,n is even) and pi-bar^4, pi-bar^6, p-multiples inherit, so k=3 always. Coherence: class points force M = 1 or 9 (mod 16), and p^5 = 5 or 13 (mod 16) for p = 5 (mod 8), matching k=0. Machine: corrected scan p <= 5000: 3,920 classes with points all k=3 (badk=0) + 1,344 k=0 classes (all p^5 with p = 5 mod 8; counts match the lemma exactly: 161*8 + 329*8 = 3,920, 168*8 = 1,344).
- SCAN-BOOKKEEPING-CORRECTION (finite, p <= 5000): the 0358z form scan and this kit's first run silently skipped pts.length = 0 classes; the corrected scan counts k=0 separately. D_x=2 = 0 and badk = 0 are unchanged; the published 0358z claims remain true for classes with >= 1 point, and GOODNESS-UNIFORMITY now proves the deeper structural reason badk = 0 never fails.
relations:
- type: depends_on
  target: K3330
  note: P56-PARTIAL の 24 方程式枠組み（same-type 12・cross-type 12）と FORM-REDUCTION（q0=4・k=3・D_x=2 ⟹ M ∈ {p⁵,p⁶,pq²}）を継承。本項目で cross-type 12 本を閉じ、same-type 12 本を完全列挙で再キルし、p⁵/p⁶ を排除して M = pq² を強制
- type: depends_on
  target: K3328
  note: EQ-LOW-SPACE の 13 形オープンコア・EQ-CONF・KEY-EQ・クラス/ペア/goodness の定義を継承
- type: depends_on
  target: K3320
  note: D・z・D_x・D_y・クラス点の定義と L-ABSID 恒等式を継承
- type: related
  target: K3329
  note: EQ-LOW プログラムの第 3 段階（K3329 が端点形・K3330 が K42c と構造理論）。本項目で q0=4 kernel 3 形が pq² 側に還元され、オープンコアは pq² 非標準パターンと K63 (q0=6) に純化
- type: related
  target: K3393
  note: 本項目が強制した M = pq² 側を K3393 が全称排除し、EQ-LOW が合成証明確定。本項目の p56 結論は K3393 キットの 48 方程式版（i-mix 明示列挙・フレーバー一様性非依存）で独立相互検証済み
artifacts:
- path: research/experiments/k3p56death-0500z-20261226/README.md
  role: experiment-report
  note: P56-DEATH の証明（約数束縛・双二次完全列挙）と GOODNESS-UNIFORMITY の証明（mod 4/8 解析・ペア一斉反転）の全文書・検証体制表
- path: research/experiments/k3p56death-0500z-20261226/scripts/p56death.js
  role: computation
  note: 4 モード検証器（formulas: 因数分解 4,032 検査・kill: 24 方程式の完全解列挙・brute: 直探索交差検証・scan: k0 訂正カウント付き形式掃引）
- path: research/experiments/k3p56death-0500z-20261226/outputs/p56death-formulas.json
  role: data
  note: 24 方程式テーブル（form/pair/flavor/type/因数分解）+ 4,032 検査 0 不一致
- path: research/experiments/k3p56death-0500z-20261226/outputs/p56death-kill.json
  role: data
  note: 24 方程式の解分類（すべて p=2 退化・primeCandidateSolutions = 0・ALL-DEAD）
- path: research/experiments/k3p56death-0500z-20261226/outputs/p56death-brute-60.json
  role: data
  note: B=60 直探索 0 hits（約数列挙の交差検証）
- path: research/experiments/k3p56death-0500z-20261226/outputs/p56death-scan-5000.json
  role: data
  note: p ≤ 5000・5,264 クラス（3,920 k=3 + 1,344 k=0）・D_x=2 は 0 件・k0 内訳は補題と厳密一致
scope: P56-DEATH・GOODNESS-UNIFORMITY は手証明（初等・全称・任意の p ≡ 1 (mod 4) 奇素数と任意 rep）。kill の列挙完全性は約数束縛（1 次因子 | 8・u² | c・(m−n)(m+n) = d の因数対全列挙）による。pq² 側の非標準点パターン・|s| ∈ {1,4} 族・(A,B)/(A,C) ペア型は K3393（PQ2-AC-DEATH・PQ2-FORM・FAM-KILL）で閉鎖済み。(−3,3,0)@q0=6 は K3341+K3344 で排除済み。よって EQ-LOW（偶 q0 帯で D ≥ 4）は K3393 により合成証明確定。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: 手証明（P56-DEATH: 24 方程式の（1 次）×（4 次）= ±8 分解と約数束縛による完全列挙・GOODNESS-UNIFORMITY: 3 ペアの Im/Re ≡ n·奇, m·奇 (mod 4) の一斉性と p mod 8 剰余类・p⁶ の π̄² 起点遺伝）+ 数値相互検証（formulas 4,032 検査 0 不一致・brute B=60 0 hits・scan 5,264 クラスの k3/k0 個数が 161/168/329 素数個数と厳密一致）+ 決定的機械検証（kill ALL-DEAD・primeCandidateSolutions = 0・scan dx2 = 0・badk = 0）・決定的・stdlib のみ
---

# K3331: P56-DEATH と GOODNESS-UNIFORMITY

## 問い

K3330 は EQ-LOW のオープンコア 4 形のうち q0=4 の 3 形に対し
FORM-REDUCTION で M ∈ {p⁵, p⁶, pq²} に帰着し、p⁵/p⁶ は same-type 12 公式
と (f1,f2) ペアをキルしたが、cross-type 12 本を「Thue 型方程式」として
OPEN に残した。本項目はこの 12 本を閉じ、p⁵/p⁶ を Dx=2 から完全に排除する。
あわせて形式 scan が「全クラス k=3・badk=0」を観測していた構造的理由を
goodness の一斉反転として証明する。

## P56-DEATH〔全称・初等〕

p⁵ クラス（reps π̄⁵, pπ̄³, p²π̄）と p⁶ クラス（π̄⁶, pπ̄⁴, p²π̄²）の
3 点はクラス内で同 flavor である（π̄^a p^b の Re/Im parity は a の奇偶で
一意に決まる）。したがってペア (i,j) の gap-8 条件は
|X_i ± X_j| = 8（X = Re または Im・± は共役向き）の 12 本/form、
両 form で計 24 本に尽きる。

**鍵**: cross-type も含め全 24 本が（整数 1 次因子）×（整数 4 次因子）= ±8
の形に分解される（例: (m+n)(m⁴−4m³n−6m²n²+4mn³+n⁴) = ±8）。よって:

1. 1 次因子（または小因子積の各因子）は 8 の約数 d ∈ {±1,±2,±4,±8}。
2. d を固定すると 4 次因子は一変数双二次 a·u⁴ + b·u² + c = 0 になり、
   整数解は u² | c より有限完全列挙できる。
3. p を含む 6 本（d12/s12 型）は p ≥ 5 > 4 で即死。

全 24 方程式の整数解は (m,n) = (±1,±1)（p = 2 退化）と零座標のみ。
p ≡ 1 (mod 4)・p ≥ 5 を与える解は存在しない。∎

**系**: M = p⁵/p⁶ の q0=4 クラスは gap-8 ペアを持たず、D_x ≠ 2。
K3330 FORM-REDUCTION と合わせて
**q0 = 4・k = 3・D_x = 2 ⟹ M = p·q²**。
EQ-LOW の q0=4 kernel 3 形 (−2,2,0), (−1,2,0), (−3,2,0) は
すべて pq² 側（PQ2-FAMILY は族内 z ≤ −11 で kernel 不可・
非標準パターンが OPEN）に還元された。

## GOODNESS-UNIFORMITY〔全称・初等〕

q0=4 のクラス点は N(w) = M・Im ≡ 0 (mod 4)・Re ≡ kx ∈ {1,3}・Im > 0。
各共役ペア {w, w̄} が点を高々 1 個持つことは、候補が w（Re = A）と
−w̄（Re = −A）の 2 つで A 奇 ⟹ ちょうど一方が kx に一致することによる。

- **p⁵・rep (m 奇, n 偶)（Re-flavor）**: 3 ペアの Im は
  −n(5m⁴−10m²n²+n⁴)・−pn(3m²−n²)・−p²n で、すべて n·(奇) (mod 4)。
  n ≡ 0 (mod 4) なら全 good・n ≡ 2 (mod 4) なら全 bad。
- **p⁵・rep (m 偶, n 奇)（Im-flavor）**: 点は ±i 回転で Im スロットに
  Re が入り、3 ペアとも m·(奇) (mod 4)。m ≡ 0 (mod 4) で全 good・
  m ≡ 2 (mod 4) で全 bad。
- p = m²+n² ≡ 1 (mod 4) の偶座標は一意。**k = 3 ⟺ p ≡ 1 (mod 8)**、
  **k = 0 ⟺ p ≡ 5 (mod 8)**（両順序・両 w0x で空クラス）。
  k = 1, 2 は存在しない。
- **p⁶**: π̄² = (m²−n²) − 2mn·i は両 parity で Re 奇・Im ≡ 0 (mod 4)
  （m,n の一方が偶なら 2mn ≡ 0 (mod 4) は常に成立）。π̄⁴・π̄⁶ と
  p 倍も同値を遺伝するので**常に k = 3**。
- **整合**: クラス点は A 奇・S ≡ 0 (mod 4) ⟹ M ≡ 1 or 9 (mod 16)。
  p ≡ 5 (mod 8) では p⁵ ≡ 5 or 13 (mod 16) で k = 0 が必然
  （FORM-REDUCTION の前提と一致）。

## 機器検証（決定的）

- formulas: 24 式 × 168 サンプル = 4,032 検査・直接ガウス算法と 0 不一致。
- kill: 24 方程式 ALL-DEAD・primeCandidateSolutions = 0
  （badVerification 3 件は意図的過剰追加のフィルタ動作）。
- brute B=60: 0 hits。scan p ≤ 5000: 点を持つ 3,920 クラスすべて k=3・
  k=0 クラス 1,344（すべて p⁵・p ≡ 5 mod 8）・D_x=2 は 0 件。
  個数は 161(p≡1 mod 8)×8 + 329×8 = 3,920・168×8 = 1,344 で補題と厳密一致。

## エピステミック状態

P56-DEATH・GOODNESS-UNIFORMITY は手証明（初等・全称）。0358z form scan の
「全クラス k=3・badk=0」は点を持つクラスに関する限り正しく、
GOODNESS-UNIFORMITY がその構造的理由（k=1,2 不存在）を与える。
pq² 非標準パターン・|s| ∈ {1,4} 族・(A,B)/(A,C) ペア型は K3393 で閉鎖済み。
(−3,3,0)@q0=6 は K3341+K3344 で排除済み。
EQ-LOW は K3393 により合成証明確定（13 形オープンコア空）。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。
