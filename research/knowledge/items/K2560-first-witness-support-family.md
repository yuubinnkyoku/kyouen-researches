---
id: K2560
title: "first 達成 witness の支持族定理: first(q0) を達成する任意の M は 2^s·m（s∈{0,1}・m の素因数はすべて ≡1 mod 4）の形 + 支配公式 ncut5min(p²M') = p·ncut5min(M')−(p−1) + first 探索の FIRSTHIT 族制限（K2544 INERT/TWO の first 側拡張）"
kind: theorem
status: proved
topics:
- first-appearance
- class-invariant
- number-theory
- circle-lattice-points
- search-pruning
aliases:
- theorem (universal, elementary): any M achieving first(q0) (i.e. ncut5min(M) = first(q0)) is of the form 2^s*m with s in {0,1} and every prime factor of m congruent to 1 mod 4
- domination formula: for p ≡ 3 mod 4 with gcd(p,q0)=1, classes of p^2*M' are p-scaled copies of classes of M' (reps(p^2M') = p·reps(M'), residue bijection, primitivity preserved), hence ncut5min(p^2*M') = p*ncut5min(M') - (p-1), strictly worse than M'
- for p ≡ 3 mod 4 with p | q0 and p^2 | M: all residue components are multiples of p, so every class is non-primitive (M contributes nothing); odd powers of any p ≡ 3 mod 4 give r2(M)=0
- for 4 | M: even q0 => all classes non-primitive; odd q0 => ncut5min(4M') = 2*ncut5min(M') - 1 (2-scaled domination)
- corollary (first-search pruning): the M-scan for first(q0) witnesses can be restricted to the FIRSTHIT family F = {2^s * prod p^e : p ≡ 1 mod 4, s in {0,1}} — the first-side analogue of K2544's FIRSTHIT for minq; the v2=1 sector is NOT dominated ((1+i) rotation does not preserve spans) and is exactly where the doubling dichotomy (K2557) operates; unlike minq (odd for odd q0), first witnesses may have v2=1 even for even q0 (q0=46 witness 791282 = 2*17^2*37^2)
relations:
- type: extends
  target: K2544
  note: INERT/TWO 補題（minq = 最小 M の族制限）を first 達成 witness に拡張。K2544 は「M works ⟺ M/p² works」による最小性の議論で、first 達成（ncut5min の全域最小）にはスパンスケーリングが必要で本項が埋める
- type: depends_on
  target: K2554
  note: first = ncut* 同一性定理（first は ncut5min の全 M 最小）により「first を達成する M」の概念が定まる
- type: related
  target: K2557
  note: 倍加二分法（first(2m) < first(m)・奇数 m）は v2=1 扇区で起こる。本定理は v2=1 が first witness に許される唯一の偶数成分であることを示し、二分法の舞台を特徴づける
- type: related
  target: K2559
  note: loophole 8 分母の minM・witness の素因数がすべて ≡1 mod 4（+単一の 2）という観察の全称的な説明
artifacts:
- path: research/experiments/loophole-support-0315z-20261217/README.md
  role: documentation
  note: 定理の証明全文・系・機械検証のまとめ
- path: research/experiments/loophole-support-0315z-20261217/scripts/verify_support.py
  role: verifier
  note: 支配公式 A 133/133・p|q0 非原始 B 12/12・4|M C 8/8+31/31・支持族 D（witness 76・minM 62・違反 0）・dichotomy E 62/62 を一括検証（3 回 byte-identical・sha256 729d42bb…）
- path: research/experiments/loophole-support-0315z-20261217/outputs/support-check.json
  role: data
  note: 全検証結果（E の 62 行 dichotomy 表つき）
- path: research/experiments/loophole-support-0315z-20261217/outputs/loophole-witnesses.json
  role: data
  note: loophole 8 分母の minM/witness 因子分解・類幾何・比・gcd
scope: 定理は全称（q0 ≥ 1・初等証明）。機械検証は有限（q0 ≤ 100 の witness 76 件・minM 62 件・支配公式 133 ケース）。11×11 空盤は UNKNOWN 不変・verdicts 不消費
evidence: elementary_proof_inert_prime_scaling_residue_bijection_primitivity_preservation_span_scaling_domination_formula_machine_verified_133_133_12_12_8_8_31_31_family_zero_violations_76_witnesses_62_minM
---

# first 達成 witness の支持族定理

## 定理

> **first(q0) を達成する任意の M（ncut5min(M) = first(q0)）は
> 2^s·m（s ∈ {0,1}・m の素因数はすべて ≡ 1 (mod 4)）の形である。**

## 証明（初等・全称）

M が原始 ≥5 点類を持ち ncut5min(M) = first(q0) ≥ 2 とする。

**(i) p ≡ 3 (mod 4) は M を割らない。** 奇数べきなら r₂(M) = 0
（x² + y² ≡ 0 mod p は −1 が mod p の非平方数のため p | x ∧ p | y を
強制し、p² | M と矛盾）で表現が存在しない。p² | M なら p | x ∧ p | y
より reps(M) = p·reps(M/p²)。
- **p | q0 のとき**: z = p·z' の残差の両成分は p の倍数（q0 = p·k
  のもとで p·a mod pk ∈ pZ）なので gcd(ρx, ρy, q0) ≥ p ≠ 1。
  すべての類が非原始で M は何も寄与しない。矛盾。
- **gcd(p, q0) = 1 のとき**: rho ↦ p·rho は残差類の全単射（p は
  mod q0 の単元）で、Bezout により gcd(pa, pb, q0) = gcd(a, b, q0)
  が成立し原始性を保存する。類の点は (z + w0)/q0（w0 は一様シフト）
  なのでスパンは恰好 p 倍:
  **ncut5min(p²M') = p·ncut5min(M') − (p−1)**。
  n := ncut5min(M') ≥ first ≥ 2 に対し p·n − (p−1) = n + (p−1)(n−1)
  > n ≥ first。ゆえに p²M' は first を達成しない。矛盾。

**(ii) 4 ∤ M。** 4 | M なら x² + y² ≡ 0 (mod 4) ⟹ x, y とも偶数で
reps(4M') = 2·reps(M')。
- **q0 偶数**: 残差は偶数で gcd ≥ 2、全類非原始。矛盾。
- **q0 奇数**: 2 は単元で (i) と同様に
  ncut5min(4M') = 2·ncut5min(M') − 1 > first。矛盾。∎

## 系（first 探索の枝刈り）

first(q0) の witness 探索（M 走査型）は族
**F = {2^s·∏p^e : p ≡ 1 (mod 4), s ∈ {0,1}}** に制限できる。
これは K2544 FIRSTHIT（minq 探索の族制限）の first 側対応物。
F は密度 0 の疎集合で、M 走査の探索空間を大幅に刈る。

**v₂ = 1 扇区は支配されない**: reps(2M') = (1+i)·reps(M') は
45° 回転を伴い L∞ スパンを保存しないため、2M' が M' を下回りうる。
倍加二分法（K2557・first(2m) < first(m) for odd m・25/25）は
まさにこの扇区で起こる。また minq とは異なり（K2544 TWO: 奇数 q0
では minq は奇数）、first witness は偶数 q0 でも v₂ = 1 をとれる
（q0=46 witness 791282 = 2·17²·37²・出版 witness 76 件中 13 件が
v₂ = 1）。

## 機械検証（有限・定理の整合確認）

- **A（支配公式）**: 133/133。p ∈ {3, 7, 11, 19, 23} × 奇数 q0
  （gcd(p, q0) = 1）で minM を M' とし ncut5min(p²M') を直接計算、
  公式と完全一致。
- **B（p | q0 非原始）**: 12/12（p ≡ 3 mod 4 のみ・p²M' の原始類
  計数 0）。
- **C（4 | M）**: 奇数 q0 支配 8/8・偶数 q0 非原始 31/31。
- **D（支持族）**: 出版 first witness 76 件（q0=1..100）・minM
  62 件（K2544 完全表）とも違反 0。witness v₂ 分布 {0: 63, 1: 13}。
- 決定性: verify_support.py 3 回 byte-identical（sha256 729d42bb…）。

## エピステミック状態

定理は全称・初等証明。機械検証はあくまで有限の整合確認で、
定理の成立は証明に依る。11×11 空盤は UNKNOWN 不変・
verdicts 不消費・check.py/build.py 未実施（repo checkout なし
環境の慣例開示）。

## 次課題

1. 族 F 内での first witness の効率的探索法（minM 候補生成との
   組み合わせ・loophole 分母の witness を族内で直接探す）。
2. v₂ = 1 扇区の幾何: (1+i) 回転下でのスパン変換の理論化
   （倍加二分法 K2557 次課題2 と合流）。
3. minM と witness の共通核構造（K2559 アドエンダムの観察:
   5/8 が大きな共通核を共有）の理論化。

## アドエンダム（0430z 追加・次課題1 完了と走査フィルタの系）

kit `loophole-minwitness-0430z-20261217`（K2561）が次課題1
「族 F 内での first witness の効率的探索（loophole 分母の witness を族内で
直接探す）」を実行した:

- F ∩ [minM, witnessM] の昇順全列挙で 8 loophole 分母すべての最小 witness
  を決定。**結果: すべて出版 witness が既に大域最小**（M\* = witnessM）。
  走査は ∏(e+1) 制限なしで実行し、∏ ∈ {2,3,4} のメンバーが原始 ≥5 類を
  持たないことを 1,048,205 件全数で確認（下記の系の実証）。
- **走査フィルタの系（K2543 OB' との組み合わせ）**: M ∈ F が原始 ≥5 類を
  持つなら ∏(e+1) ≥ 5（q0 ≥ 3・偶奇を問わず）。OB' の r₂ ≥ 4m ≥ 20 と
  r₂(M) = 4∏(e+1) を合わせるだけ。遭遇した全 160 原始 ≥5 類でユニット
  軌道自由・違反 0。
- loophole witness の v₂ = 1 は q0=46 の 791,282 = 2·17²·37² のみ
  （8 分母中）で、v₂ = 1 扇区の幾何（次課題2）は q0=46 が最小の実例。
