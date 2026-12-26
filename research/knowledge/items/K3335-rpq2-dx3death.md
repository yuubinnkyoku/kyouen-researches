---
id: K3335
title: "R-PQ2-DX3-DEATH（全称）: R型 p·q²（p, q ≡ 1 mod 12 素数）の q0=6 k=3 クラスは D_x = 3 を取らない。gap-18 ペアの 6 形式のうち ABd は陽性死（s ∈ {1,3,9} すべてで ms+nr が大きすぎる）、ACs は完全列挙死（全整数解の q ∈ {5,41} ≡ 5 mod 12）、BCd は s=1 で Re w_B ≡ 3 (mod 6) の w_B 点不存在死・s=9 で mod 3 矛盾死・s=3 のみ生存。s=3 生存族（q = r²+9・6|n・m = nr/3 ∓ 1）の閉形式形状解析で q 点は常に A 点、Dx = 0（r=2・q=13）または Dx = X = 2nr or 2nr+3 ≥ 96（r ≥ 8・p=q=A）。K3332 K63-FORM と K3333 K63-P56-DEATH と合わせて R型 k=3・D_x=3 は M 形式レベルで全滅し、(−3,3,0)@q0=6 の排除は I型のみに純化"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
- goodness
- kernel-shape
aliases:
- R-PQ2-DX3-DEATH (proved, universal): at q0=6 (w0x in {1,5}), any k=3 class of R-type M = p*q^2 (p, q = 1 mod 12 primes, p linear, q squared) with D_x = 3 would need an endpoint A-gap of q0*h = 18 (K3330 INERT-FREE frame). Normalize by unit conjugation (class point set invariant): m odd, n even, r even, s odd, all positive. Each rep gives at most one point (A-candidates are +-Re only since Im is even and kx in {1,5} is odd), and sigma is uniform across reps (all Re = m mod 6). The 6 pair A-diff forms: (ABd) -2s(ms+nr) [v2=1], (ABs) 2r(mr-ns) [v2>=3], (ACd) -4nrs [v2>=4], (ACs) 2m(r^2-s^2) [v2=1], (BCd) 2s(nr-ms) [v2=1], (BCs) 2r(mr+ns) [v2>=3]; |A-diff| = 18 (v2=1) forces the form to be ABd/ACs/BCd. ABd dies by positivity: s(ms+nr) = 9 with s in {1,3,9}, but the pair contains w_B so its point exists forcing 6|n (n>=6), and the R-type residues force r = 0 mod 6 (s=1, q=r^2+1) resp r = +-2 mod 6 (s=3, q=r^2+9), giving ms+nr >= 36 resp 3m+nr >= 15, both > the required 9/s; s=9 needs 9m+nr = 1. ACs dies by complete Diophantine enumeration: m in {1,3,9}, r^2-s^2 in {+-1,+-3,+-9}, all factor-pair solutions have q in {5,41} = 5 mod 12 (never R-type). BCd with s=1 dies because m = nr-+9 = 3 mod 6 gives Re w_B = qm = 3 mod 6 which cannot equal kx in {1,5}, so the w_B point cannot exist; s=9 dies mod 3 (6|n => 3|nr but nr-9m = +-1); s=3 is the only live family: q = r^2+9 (r = +-2 mod 6), 6|n, m = nr/3 -+ 1. Closed-form shape analysis (sigma=+1 WLOG by mirror invariance of (z,Dx,Dy)): consecutive x-gaps {3, 2nr-3} (eps=+1) resp {3, 2nr} (eps=-1), gap-3 pair always (B,C); the q-point (argmin u) is always the A-point since U_B-U_A = 2n((r+3)^2-18) - 6eps(r+3) > 0 and U_C-U_A = 2n((r+3)^2-18) > 0 for r >= 2; the p-point (argmax v) is C (eps=+1) resp B (eps=-1) for r=2 (q=13) giving x_p - x_q = X hence Dx = 0, does not exist for r=4 (q=25 not prime), and is A = q for r >= 8 giving Dx = X = 2nr (+3 if eps=-1) >= 96. Hence Dx in {0} union [96, inf), never 3. Machine: forms 280,908 checks PASS; f3dead complete enumeration 0 R-type solutions (16 integer solutions all q in {5,41}); s1dead 64 signed solutions all m=3 mod 6 and Re w_B=3 mod 6; s9dead 1,300 (r,q,n) combos 0 hits; s3closed 33,525 classes x 2 w0x = 67,050 instances all match the closed forms with dx3=0, kernel=0; fam s3 independent code path 33,525 classes all gap-3, dx3=0; fam s9 0 classes over 78 primes q=r^2+81; verify general scan p<=50000 x q<=5000: all 58 gap-3 classes lie in the s=3 family (0 outside), Dx distribution {0:26} union {120,387,480,576,...} matches the closed forms; scan 2000x500 k in {0,3} uniform (K63-UNIFORM), dx3=0; positive control M=12325 (I-type) reproduces (27,28,3,0,-4) at both w0x.
- R-K63-DX3-COROLLARY (proved, all-R): combined with K3332 K63-FORM (R-type k=3 => M in {p^5, p^6, p*q^2}) and K3333 K63-P56-DEATH (p^5/p^6 dead), an all-R k=3 class with D_x = 3 is impossible at any M. The (−3,3,0)@q0=6 kernel kill reduces to the I-type side only (M = 12325 = 5^2*17*29 all I-type already realizes D_x=3 with z = −4; 5*17*37^2 = 116365 realizes I-type k=3; the simultaneous z=−3, Dy=0 remains open).
relations:
- type: depends_on
  target: K3333
  note: K63-P56-DEATH で p⁵/p⁶ を排除済み・本項目が pq² 側を閉じて R型 k=3・D_x=3 を M 形式レベルで全滅。A-gap = q0·h = 18 の INERT-FREE 枠組みと 24 方程式手法（因数対完全列挙）を継承
- type: depends_on
  target: K3332
  note: K63-GOODNESS（ペア goodness・各 good ペアちょうど 1 点）と K63-UNIFORM（R型は k ∈ {0,3} 一様）・K63-FORM（R型 k=3 ⟹ M ∈ {p⁵,p⁶,pq²}）を継承。scan の k ∈ {0,3} 一様と整合
- type: depends_on
  target: K3330
  note: INERT-FREE（D_x = h ⟹ A-gap = q0·h・q0=6 は M 奇・3∤M・素因数 ≡ 1 mod 4）と kernel 形 (−3,3,0)@q0=6 の定義を継承
- type: depends_on
  target: K3328
  note: クラス点・ペア・(z, D_x, D_y) の定義と鏡映不変性を継承（σ=+1 WLOG の根拠）
- type: depends_on
  target: K3320
  note: D・z・D_x・D_y の定義を継承
artifacts:
- path: research/experiments/k63pq2-0545z-20261226/README.md
  role: experiment-report
  note: R-PQ2-DX3-DEATH の証明（6 形式還元・3 死因・s=3 族閉形式形状解析）と検証体制の全文書
- path: research/experiments/k63pq2-0545z-20261226/scripts/k63pq2.js
  role: computation
  note: scan/dump/gap/control 4 モード（一般掃引・k=3 形詳細・gap 集計・M=12325 陽性対照）
- path: research/experiments/k63pq2-0545z-20261226/scripts/k63pq2fam.js
  role: computation
  note: s3/s9/verify 族モード（族スキャン・一般掃引交差検証・canonical パラメータ族判定）
- path: research/experiments/k63pq2-0545z-20261226/scripts/k63pq2kill.js
  role: computation
  note: forms/f3dead/s1dead/s9dead/s3closed 5 モード（6 形式検証・F3 完全列挙・s=±1/±9 死因・s=3 族閉形式検証）
- path: research/experiments/k63pq2-0545z-20261226/outputs/k63pq2kill-forms-60.json
  role: data
  note: 6 形式の因数分解・v₂ 分類 280,908 検査全一致
- path: research/experiments/k63pq2-0545z-20261226/outputs/k63pq2kill-f3dead-40.json
  role: data
  note: F3 完全列挙・R型解 0・全 16 整数解の q ∈ {5,41}
- path: research/experiments/k63pq2-0545z-20261226/outputs/k63pq2kill-s1dead-60.json
  role: data
  note: s=±1 形式解 64 個すべて m ≡ 3・Re w_B ≡ 3 (mod 6)
- path: research/experiments/k63pq2-0545z-20261226/outputs/k63pq2kill-s9dead-100.json
  role: data
  note: s=±9 で 1,300 組すべて 9 ∤ nr∓1（mod 3 矛盾）
- path: research/experiments/k63pq2-0545z-20261226/outputs/k63pq2kill-s3closed-3000-1000.json
  role: data
  note: s=3 族 33,525 クラス×2 w0x の閉形式全一致・dx3=0・kernel=0
- path: research/experiments/k63pq2-0545z-20261226/outputs/k63pq2fam-verify-50000-5000.json
  role: data
  note: 一般掃引 p ≤ 50000×q ≤ 5000 の gap-3 クラス 58 件全て s=3 族（族外 0）
- path: research/experiments/k63pq2-0545z-20261226/outputs/k63pq2fam-s3-3000-1000.json
  role: data
  note: 族スキャン独立経路・33,525 クラス全 gap-3・dx3=0（カバレッジバグ修正後）
- path: research/experiments/k63pq2-0545z-20261226/outputs/k63pq2-control-20000-2000.json
  role: data
  note: 陽性対照 M=12325 が両 w0x で (27,28,3,0,−4) を正確再現・PASS
scope: R-PQ2-DX3-DEATH は手証明（初等・全称・R型 pq² 形式レベル・正規化 WLOG はクラス点集合の unit-conjugation 不変性に基づく）。残る OPEN: I型を含む k=3 の M 形式分類（116365 = 5·17·37² 型の族構造・M=12325 は I型で D_x=3・z=−4 を実現済み・z=−3 と Dy=0 の同時達成は未解決）。I型側が落ちれば (−3,3,0)@q0=6 が全称排除され、EQ-LOW コアは q0=4 の pq² 側 3 形のみになる。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: 手証明（6 形式への還元・ABd 陽性死・ACs 完全列挙死・BCd の s=1/s=9 死・s=3 族の u/v 閉形式比較による p/q 点決定）+ 機器検証（forms 280,908・f3dead 完全列挙・s1dead 64 解全死・s9dead 1,300 組・s3closed 67,050 インスタンス閉形式全一致・fam verify 一般掃引 58 gap-3 全て族内・scan/dump・M=12325 陽性対照）・決定的・stdlib のみ（Miller-Rabin は決定的底）
---

# K3335: R-PQ2-DX3-DEATH（R型 pq² の q0=6 全滅）

## 問い

K3333 で p⁵/p⁶ を落とし、R型 k=3・D_x=3 ⟹ M = p·q² まで純化した。
本項目は最後の R型ケース pq² を D_x=3 から排除し、
(−3,3,0)@q0=6 カーネルの R型側を完全に閉じる。

## 証明〔全称・初等〕

Dx=3 は端点対の A-gap = 18 を強制（K3330 INERT-FREE）。
正規化（m odd, n even, r even, s odd, 正・クラス点集合は
unit-conjugation 不変）の下、各 rep は高々 1 点（A-candidate は ±Re のみ・
σ 一様）。ペア A-diff の 6 形式のうち v₂=1 は
ABd = −2s(ms+nr)・ACs = 2m(r²−s²)・BCd = 2s(nr−ms) の 3 本で、
|A-diff| = 18 はこの 3 本のみから来る。

1. **ABd は陽性死**: s(ms+nr) = 9・s ∈ {1,3,9}。ペアに w_B があるので
   6|n。s=1: r ≡ 0 (mod 6) ⟹ nr ≥ 36 > 9。s=3: r ≡ ±2 (mod 6) ⟹
   3m+nr ≥ 15 > 3。s=9: 9m+nr = 1 不可能。
2. **ACs は完全列挙死**: m(r²−s²) = ±9 の全整数解は
   q ∈ {5, 41} ≡ 5 (mod 12) のみ（|r|,|s| ≤ 5 に強制・機械完全列挙）。
3. **BCd**: s=1 は m ≡ 3 (mod 6) ⟹ Re w_B ≡ 3 ≢ kx で w_B 点不存在。
   s=9 は 6|n ⟹ 3|nr ⟹ nr−9m ≡ 0 (mod 3) ≠ ±1。
   **s=3 のみ生存**: q = r²+9（r ≡ ±2 mod 6）・6|n・m = nr/3 ∓ 1。

s=3 族の閉形式（σ=+1 WLOG・鏡映で (z,Dx,Dy) 不変）:
x_B − x_A = 2nr−3ε・x_C − x_A = 2nr・gap-3 ペアは常に (B,C)。
q 点は常に A 点（U_B−U_A = 2n((r+3)²−18)−6ε(r+3) > 0・
U_C−U_A = 2n((r+3)²−18) > 0・r ≥ 2）。
p 点は r=2（q=13）で C（ε=+1）/B（ε=−1）⟹ **Dx=0**、
r=4 は q=25 非素数、r ≥ 8 で A=q ⟹ **Dx = 2nr (+3 if ε=−1) ≥ 96**。
族内 Dx ∈ {0} ∪ [96,∞) ⟹ **Dx ≠ 3**。∎

**系**: K3332 K63-FORM・K3333 K63-P56-DEATH と合わせ
**R型 k=3・D_x=3 は不可能**。(−3,3,0)@q0=6 は I型のみに残る。

## 機器検証（決定的）

- forms: 280,908 検査全一致（6 形式の因数分解と v₂ 分類）。
- f3dead: F3 完全列挙・R型解 0（全 16 解の q ∈ {5,41}）。
- s1dead: 64 解すべて m ≡ 3・Re w_B ≡ 3 (mod 6)。
- s9dead: 1,300 組すべて 9 ∤ nr∓1。
- s3closed: 33,525 クラス×2 w0x = 67,050 で gap・q点・Dx 閉形式全一致・
  dx3=0・kernel=0。
- fam s3/s9: 独立コード経路で 33,525 クラス全 gap-3・dx3=0／0 クラス。
- verify: 一般掃引 p ≤ 50000×q ≤ 5000 の gap-3 クラス 58 件全て s=3 族。
- scan/dump: k ∈ {0,3} 一様・dx3=0・gap-3 は 6 インスタンスで
  Dx ∈ {0, 120}（p=397·q=109 は canonical (19,6,10,3) で族入り）。
- control: M=12325 が両 w0x で (27,28,3,0,−4) を正確再現。

## エピステミック状態

R-PQ2-DX3-DEATH は手証明（初等・全称）。残る OPEN:
**I型を含む k=3 の M 形式分類**（116365 型の族構造・M=12325 は
I型で D_x=3・z=−4 を実現済み・z=−3 と Dy=0 の同時達成は未解決）。
I型側が落ちれば (−3,3,0)@q0=6 が全称排除され、
EQ-LOW コアは q0=4 の pq² 側 3 形のみになる。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。
