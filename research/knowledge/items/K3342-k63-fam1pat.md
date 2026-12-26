successfully downloaded text file (SHA: 76c9651efc7bfa4d5d731b2c248646902b088afa)---
id: K3342
title: "K63-FAM1-PAT（全称）: x²+9=y⁴ は正整数解なし（(y²−x)(y²+x)=9 の因子分解）・x²+9=p² ⟺ (p,x)=(5,4)・t 偶 3∤t ⟹ t²+9 ≡ 1 (mod 12)（I型素数の指数和は偶数）。これにより fam1 M=(t²+9)(b²+9) の k=3 パターンの (t,b) 分解構造が決定される: I4R1 (p⁴q, p≡5, q≡1 mod 12) ⟹ p=5, M=625q, {t²+9,b²+9}={25,25q}, {t,b}={4,s}, s²+9=25q, G∈{25,25q}・I1I5 (p⁵q 両≡5) ⟹ p=5, M=3125q, {t²+9,b²+9}={25,125q}, G∈{25,125q}・I1I1I2 (pqr² 全 I型) ⟹ G∈{r,25(r=5),pq,pr,qr,pr²,qr²}。系: Dx=3 クラスのパターンが I4R1/I1I5 なら 625|M（resp. 3125|M）が全称強制（25|M 観察の強化・I1I1I2 の r≠5 が v₅=0 反例の所在を説明）。機械検証 ≤10⁹: I4R1 104・I1I5 24・I1I1I2 1486 インスタンス違反 0・k=3 I4R1/I1I5 クラス 52/12 個すべて Dx=3 で canonical G（close pair のガウス gcd ノルム）はすべて 25"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
- kernel-shape
aliases:
- K63-NO4TH (proved, universal): x^2+9=y^4 has no positive integer solutions ((y^2-x)(y^2+x)=9 gives y^2=5 or x=0). Corollary NO4TH-P2: x^2+9=p^2 iff (p,x)=(5,4). K63-PARITY-12 (proved, universal): t even, 3!|t => G=t^2+9 = 1 (mod 12) (t^2 = 4 mod 12), hence the total exponent of I-type primes (5 mod 12) in G is even; same for m=b^2+9. FAM1-I4R1 (proved, universal): fam1 M with pattern I4R1 (M=p^4 q, p=5 mod 12, q=1 mod 12) => p=5, M=625q, {t^2+9,b^2+9}={25,25q}, {t,b}={4,s}, s^2+9=25q, G in {25,25q}: case analysis G=p^i q^j with i even (i=0: m=p^4 dead by NO4TH; i=2: NO4TH-P2 forces p=5; i=4: G=p^4 dead by NO4TH, G=p^4q gives m=1). FAM1-I1I5 (proved, universal): pattern I1I5 (M=p^5 q, both 5 mod 12) => p=5, M=3125q, {t^2+9,b^2+9}={25,125q}, G in {25,125q}. FAM1-I1I1I2 (proved, universal): pattern I1I1I2 (M=pqr^2, all 5 mod 12, r squared) => G in {r, 25 (iff r=5), pq, pr, qr, pr^2, qr^2}. Corollary: Dx=3 with pattern I4R1 (resp. I1I5) forces 625|M (resp. 3125|M) universally, strengthening the refuted 25|M observation; I1I1I2 with r!=5 (e.g. r=17, M=17^2*29*1289=10803109) explains the v5=0 counterexamples. Machine (deterministic, <=1e9, famscan.py engine + Gaussian gcd): 104 I4R1 / 24 I1I5 / 1486 I1I1I2 instances (both decompositions), 0 structural violations; all 52+12 k=3 I4R1/I1I5 classes have Dx=3 and canonical G (norm of the Gaussian gcd of the A-gap-18 close pair) = 25; deterministic reruns byte-identical.
relations:
- type: depends_on
  target: K3339
  note: fam1 形式（M=(t²+9)(b²+9)・close pair の g=gcd 構造・canonical G の定義）を継承
- type: depends_on
  target: K3353
  note: k=3 の 14 形式分類（I4R1・I1I5・I1I1I2 を含む）を継承し、そのうち Dx=3 発生 3 形式の (t,b) 分解を決定
- type: depends_on
  target: K3343
  note: close pair の構造（A-gap 18・canonical G）と「Dx=3 ⟹ G I 型」観察の本定理による局所化
- type: related
  target: K3340
  note: 25|M 観察の強化: I4R1/I1I5 パターンでは 625|M・3125|M が全称強制。v₅=0 反例は I1I1I2 の r≠5（r=17 型）で説明される
- type: related
  target: K3338
  note: Dx=3 センサスの G 分布 {25,205,265,493,685,21913} は I1I1I2 の許容集合 G∈{25,pr,qr,...} にすべて適合
artifacts:
- path: research/experiments/fam1pat-0535z-20261226/README.md
  role: experiment-report
  note: 補題・定理の証明全文（NO4TH・PARITY-12・3 パターンの case 分析）と機械検証設計
- path: research/experiments/fam1pat-0535z-20261226/scripts/fam1pat.py
  role: verification
  note: 構造検証器（famscan.py エンジン verbatim + ガウス gcd + canonical-G センサス）
- path: research/experiments/fam1pat-0535z-20261226/outputs/fam1pat-100000000.json
  role: data
  note: @10⁸ 検証結果（44+10+488 インスタンス違反 0・canonical センサス 27）
- path: research/experiments/fam1pat-0535z-20261226/outputs/fam1pat-1000000000.json
  role: data
  note: @10⁹ 検証結果（104+24+1486 インスタンス違反 0・canonical センサス 64）
- path: research/experiments/fam1pat-0535z-20261226/MANIFEST-sha256
  role: manifest
  note: 上記ファイルの sha256
---

# K63-FAM1-PAT（K3342）

## 補題（全称・初等）

1. **K63-NO4TH**: x² + 9 = y⁴ に正整数解なし。
   (y²−x)(y²+x) = 9 ⟹ {1,9}: y² = 5 ✗・{3,3}: x = 0 ✗。
2. **NO4TH-P2**: x² + 9 = p² ⟺ (p, x) = (5, 4)。
3. **K63-PARITY-12**: t 偶・3∤t ⟹ t²+9 ≡ 1 (mod 12) ⟹
   G・m の I型素数（≡ 5 mod 12）の指数和は偶数。

## 定理（全称・手証明）

fam1 M = (t²+9)(b²+9)（t,b 偶 ≥ 2・3∤tb・INERT-FREE）:

- **FAM1-I4R1**: M = p⁴q（p≡5, q≡1 mod 12）⟹ **p = 5・
  M = 625q・{t²+9, b²+9} = {25, 25q}・{t,b} = {4,s}・
  s²+9 = 25q・G ∈ {25, 25q}**。
- **FAM1-I1I5**: M = p⁵q（両方 ≡5 mod 12）⟹ **p = 5・
  M = 3125q・{t²+9, b²+9} = {25, 125q}・G ∈ {25, 125q}**。
- **FAM1-I1I1I2**: M = pqr²（全 I型・r 二乗側）⟹
  **G ∈ {r, 25 (r=5), pq, pr, qr, pr², qr²}**。

証明はいずれも PARITY-12 による G の指数パリティ制約と
NO4TH/NO4TH-P2 の場合分け（kit README に全文）。

## 系

- Dx=3 クラスのパターンが I4R1（resp. I1I5）なら
  **625 | M**（resp. **3125 | M**）が全称強制。K3340 の
  「25|M は全称として偽」に対し、パターンを固定すると
  5⁴ | M・5⁵ | M という強形が証明になる。
- I1I1I2 では r = 5 のときのみ 25 | M で、r ≠ 5
  （例 r = 17・M = 10803109）が v₅ = 0 反例の所在。

## 機械検証（決定的・≤ 10⁹）

- I4R1 104・I1I5 24・I1I1I2 1486 インスタンス（両分解込み）で
  構造違反 0。I4R1/I1I5 の各 M は恰好 2 分解（104 = 52×2・
  24 = 12×2）で定理の予言と一致。
- k=3 の I4R1/I1I5 クラス（52/12 @10⁹・22/5 @10⁸）はすべて
  Dx=3 で、close pair のガウス gcd のノルム（canonical G）は
  **すべて 25**（mixed 側が canonical のケースは 0・証明は次課題）。

## 限界・次課題

- canonical G = 25（I 型側が常に canonical）の全称証明。
- I1I1I2 の G = r・pq・pr²・qr² の各ケースの Dx=3 における
  実現可能性の理論化（Dx=3 の G は {25, pr} 型のみが観測）。
- z の (t,b) 閉形式（K3339 から継続の未解決）。

11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は
repo checkout なしのため未実施（慣例開示）。
