---
id: K2635
title: "case D チャネルの完全センサス m ≤ 10¹²（族B 655 クラス・w2 431 すべて gap ≥ 8・脅威 0）+ 族B 新純実現 2 クラス m=252512777225/818129629865（W = 8k・gap = 4・W ≡ 0・構成検証済み）+ 族A 79 クラス完全（脅威は既知 3 のみ）+ squarefree 篩（素因数分解不要・open (g) 解決）+ WD 整数範囲二分探索（メモリ O(n)・int32 ラップ注意）"
kind: computation
status: computed
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- eps1
aliases:
- Complete census of the case-D channel up to m = 10^12 (machine, decisive, finite), extending K2632's m <= 10^9 census 1000x. Completeness reduction unchanged (family A: m > 8k^2 gives k <= 353553; family B: m > 2kw > w^2/2 gives w <= 1414213), but the squarefree split w^2+4 = a2^2 s is now computed WITHOUT factoring w^2+4: a square divisor p^2 of w^2+4 forces p = 1 mod 4 and w = +-r mod p^2 with r^2 = -4 mod p^2 (Tonelli-Shanks + Hensel lift); a sieve over primes p = 1 mod 4 marks exactly the indices with nontrivial square divisors, unmarked indices are squarefree (a2 = 1), marked ones get exact a2 by repeated division. This removes K2632's open (g) factorization bottleneck
- Family B census (w <= 1414213, complete): 655 classes (m unique), 431 w2 classes ALL with gap >= 8 (minimum 8 only at m = 425 and 1105, both k = 19), 0 threats (gap <= 6), 0 gap <= 2 violations, 6 pure realizations (W = 8k, W = 0 mod 4): the 4 known (m = 5, 1325, 638084225, 753166265) plus 2 NEW: m = 252512777225 (k = 149769909, w = 843, s = 710653, W = 8k = 1198159272, D = W+4) and m = 818129629865 (k = 361683621, w = 1131, s = 1279165, W = 2893468968, D = W+4). Both new pure classes have the case-D 5-point config verified to exist (nested rung p = 252512737620 with h = 141426785 resp. p = 818129629692 with h = 16824769; all 5 points on the circle by BigInt; span = 8k and span_rot = 8k+4 exactly), addressing K2632's span8k caveat
- Family A census (k <= 353553, complete): 79 classes = published 75 (k <= 11180) + 4 new (k = 11691 x2, k = 109801 x2 — exactly the new columns independently found by K2633's orbit scan). w2 threats are ONLY the 3 known counterexamples (m = 7125677, 114432865, 14074311985, all gap = 4); K2633's 4th counterexample m ~ 2.6e16 is outside this bound, consistent. Next smallest w2 gap: 224 (m = 19805). The complete k-scan also proves no family-A class with m <= 10^12 exists outside the known columns
- Method (reusable): (i) squarefree sieve replaces factorization for the w^2+4 / 4k^2+1 split — the next stage m <= 10^15 needs only a prime table to 4.5e7 and sieve work linear in the range; (ii) WD's candidate-span set (O(n^2) memory, OOM at n = 7290) is replaced by an integer-range binary search — exists5(T) is monotone and W is an integer, so both searches return the same value with O(n) memory; CAUTION: (lo+hi)>>1 wraps to negative int32 when hi > 2^31 (D-axis spans exceed 2^31 already at m ~ 8e8, infinite loop observed at m = 790574825); the midpoint must use floor division. The published WDfast (index-based search) never had this issue
- Verification: 293-class calibration byte-identical to all published datasets (famB m <= 1e9 136, famB w <= 99 m <= 1e12 82, famA k <= 11180 m <= 1e12 75); famBscan 31/31 exact; sieve vs trial division 27951 exhaustive + 600 random, 0 mismatch; pellM4 s = 5/13 vs brute (y <= 2e6) equal; 2 deterministic reruns byte-identical; independent Python verify.py 18 classes PASS (brute x-scan rung cross-path for m <= 2e6, C(n,5) brute WD for n <= 50, candidate-set WD for n <= 2000); cross-check vs K2633's independent Python famA-extend-exact.jsonl: 69 overlapping classes, 0 field diffs
relations:
- type: extends
  target: K2632
  note: "same channel, bound extended from m <= 1e9 to m <= 1e12; open (g) resolved by the squarefree sieve"
- type: verifies
  target: K2633
  note: "independent complete k-scan agrees with K2633's orbit census on all 69 overlapping classes (0 diffs); confirms the 4 new famA classes are exactly K2633's new columns and no other columns exist at m <= 1e12"
- type: supports
  target: K2631
  note: "revised conjecture (w2 => gap >= 4): 0 violations in all 734 case-D classes at m <= 1e12 (famB w2 min gap 8, famA w2 min gap 4 at the 3 known CEs only)"
- type: related
  target: K2634
  note: "finite observation base for (h) extended to 431 w2 famB classes all gap >= 8; consistent with Lemma D / (f'') and with Theorem D3 (1900z addendum-1, universal W=2w case) which apply unconditionally"
artifacts:
- path: research/experiments/cased-census-1e12-1915z-20261218/proof.md
  role: proof
  note: "完全性帰着・squarefree 篩の正しさ（補題 S1-S3）・Pell 完全性・WD 整数範囲二分探索の同値性と int32 注意・センサス結果表・新純実現の構成検証・検証プロトコル"
- path: research/experiments/cased-census-1e12-1915z-20261218/scripts/census.js
  role: source
  note: "本体（squarefree 篩・pellM1/pellM4・famB/famA スキャン・WD 整数範囲二分探索・analyzeClasses）"
- path: research/experiments/cased-census-1e12-1915z-20261218/scripts/verify.py
  role: verifier
  note: "独立 Python 検証器（試割因数分解・brute 二平方和・ガウス積 reps・m ≤ 2e6 は円 brute x-scan 二重検査・WD は n ≤ 50 総当たり / n ≤ 2000 候補集合二分探索）"
- path: research/experiments/cased-census-1e12-1915z-20261218/scripts/purecheck.js
  role: verifier
  note: "新純実現 2 クラスの case D 構成実在検査（入れ子 rung・BigInt 円上・span/span_rot 達成）"
- path: research/experiments/cased-census-1e12-1915z-20261218/outputs/famB-1e12.jsonl
  role: data
  note: "族B 655 クラスの完全レコード（m, k, w, s, a2, n, W, D, gap, Wmod4, 脅威/違反/純フラグ, nestedBest）"
- path: research/experiments/cased-census-1e12-1915z-20261218/outputs/famA-1e12.jsonl
  role: data
  note: "族A 79 クラスの完全レコード"
- path: research/experiments/cased-census-1e12-1915z-20261218/outputs/famB-1e12-classes.jsonl
  role: data
  note: "族B パラメータ化（c, H, b, sx, span を含む）"
- path: research/experiments/cased-census-1e12-1915z-20261218/outputs/famA-1e12-classes.jsonl
  role: data
  note: "族A パラメータ化"
- path: research/experiments/cased-census-1e12-1915z-20261218/outputs/verify-log.txt
  role: data
  note: "独立 Python 検証 18 クラス PASS ログ"
- path: research/experiments/cased-census-1e12-1915z-20261218/outputs/purecheck-log.txt
  role: data
  note: "新純実現 2 クラスの構成検証ログ"
- path: research/experiments/cased-census-1e12-1915z-20261218/outputs/crosscheck-k2633.txt
  role: data
  note: "K2633 famA-extend-exact.jsonl との交差検証（69 重複 0 差異）"
- path: research/log/2026-12-18-coset-t1-gap-mechanism-1530z.md
  role: log
  note: "追補 8（1915z）: 成果 9-11・検証・open 更新"
---

## 命題

case D チャネル（族A: w > 4k・族B: w < 4k の case D 構成クラス）の
$m \le 10^{12}$ 完全センサス。主張はすべて「明示された有限範囲の完了計算」
（kind: computation / status: computed）であり、全称定理を含まない。

## 対象範囲

- 族B: 奇数 $w \le 1414213$（$m > w^2/2$ 帰結）の全 $(k, w)$。
- 族A: 奇数 $k \le 353553$（$m > 8k^2$ 帰結）の全 $(k, w)$。
- 完全性帰着は K2632（1815z proof §7.1）と同一・初等。

## 現在の根拠

- 本体: `cased-census-1e12-1915z-20261218/scripts/census.js`
  （squarefree 篩・Pell 連分数走査・WD 整数範囲二分探索）。
- squarefree 篩の正しさ: 補題 S1-S3（proof.md §2）+ 試割との全件照合
  （$w \le 44721$ 22361 件・$k \le 11180$ 5590 件・乱数 600 件・0 不一致）。
- Pell 完全性: $-1$ の全解は常に連分数近似分数（Legendre）。
  $s \in \{5,13\}$ の $-4$ は公開 seed+orbit 法（brute と一致確認）。
- 検証: キャリブレーション 293 クラス バイト一致・famBscan 31/31・
  決定性 2 回バイト一致・独立 Python 18 クラス PASS・
  K2633 独立実装と 69 重複 0 差異（相互検証）。
- 新純実現 2 クラス: 独立 Python W/D 再計算 + case D 構成実在
  （全点円上・span = 8k・span_rot = 8k+4 達成）。

## 限界

- $m > 10^{12}$ は未走査（次段階 $m \le 10^{15}$ は篩素数表 $4.5 \times 10^7$
  まで必要・所要は線形）。
- (h)「族B は w2 で決して脅威にならない」は全称としては未証明。
  観測基盤は本項で w2 431 クラス（すべて gap $\ge 8$）に拡大。
  なお並走（1900z addendum-1・定理D3）により $W = 2w$ の部分ケースは
  全称解決済み（本項の有限観測と整合）。
- 修正予想（w2 ⟹ gap $\ge 4$）は全称としては未証明（K2634 の定理 T・
  系 T'・補題 D・系 (f'') が帰着を与える）。本項は有限観測として支持。
- check.py/build.py 未実施（repo checkout なし・慣例開示）。
