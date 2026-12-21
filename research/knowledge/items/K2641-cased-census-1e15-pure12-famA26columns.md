---
id: K2641
title: "case D チャネルの完全センサス m ≤ 10¹⁵（族B 3440 クラス・w2 2781 すべて gap ≥ 8・脅威 0・族B 新純実現 12 クラス（計 18・すべて多項式族）・族A 141 クラス 46 列（新規 26 列）・脅威は既知 3 のみ・gap=0 は 5 クラス）"
kind: computation
status: computed
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- eps1
aliases:
- Complete census of the case-D channel up to m = 10^15 (machine, decisive, finite), extending K2635's m <= 10^12 census 1000x with the same completeness reduction (family A: m > 8k^2 gives k <= 11180339; family B: m > w^2/2 gives w <= 44721359). Deltas vs the 1e12 edition: trial-division prime table extended to 4.5e7 (exact for N <= 1.6e15; the 2e6 table was mandatory to fix), sieve marks as a sorted packed flat array with a monotone cursor, and a staged resumable driver (scanB/scanA/analyzeB/analyzeA)
- Family B census (w <= 44721359, complete): 3440 classes (m unique), 2781 w2 classes ALL with gap >= 8 (minimum 8 only at m = 425 and 1105, both k = 19; next 854 at m = 19825), 0 threats (gap <= 6), 0 gap <= 2 violations, 18 pure realizations (W = 8k, D = W+4, gap = 4, W = 0 mod 4): the 6 known plus 12 NEW (m = 10823582990225 w=2157, 11862597167525 w=2207, 14410350492785 w=2317, 19500034357505 w=2499, 21041956522865 w=2547, 54220819150745 w=3227, 73078385944745 w=3477, 199796921577245 w=4471, 241295885912405 w=4687, 290837116975925 w=4911, 594043692365045 w=5871, 716667519563165 w=6153; k = w(w^2+3)/4 in every case). All 18 pure classes verified constructively (5-point config on the circle by BigInt, span = 8k, span_rot = 8k+4, nestedBest consistent)
- Family A census (k <= 11180339, complete): 141 classes in 46 k-columns = 20 known + 26 NEW columns (10745, 12691, 14859, 17261, 19909, 22815, 25991, 29449, 33201, 37259, 41635, 46341, 51389, 56791, 62559, 68705, 75241, 82179, 89531, 97309, 105525, 114191, 123319, 132921, 686105, 1970299). w2 threats are ONLY the 3 known counterexamples (m = 7125677, 114432865, 14074311985, all gap = 4); K2633's 4th counterexample m ~ 2.6e16 is outside this bound, consistent. The complete k-scan proves no family-A class with m <= 10^15 exists outside these 46 columns
- Exact-WD (gap = 0, W = D) family-B classes: exactly 5 (m = 85, 114481145, 789576443045, 883667468165, 630468811135085), the latter 4 with k = w(w^2+3)/4. Max n: family B 21870 (m = 480236272697285, w = 5567), family A 13122 (m = 403835666879905, k = 97309)
- Verification: deterministic fresh-tree rerun byte-identical (famB/famA jsonl); independent Python verify15.py re-derives all 3581 records (MR + Pollard-rho factoring, Cornacchia two-squares, Gaussian-product reps, rungs, n, configExists, nestedBest, m^2 = (4k^2+1)(w^2+4), s*a^2*b2^2 parametrization; brute circle x-scan double-check for m <= 10^6) 3581/3581 PASS; W/D recomputed by an independent implementation on 292 classes (all famA + pure 18 + gap0 5 + w2 gap <= 10000 + top-20 n + random 100) 292/292 PASS; Pell solution lists (JS vs independent Python continued fractions) identical for all 3336 famB + 39 famA s values, s = 5/13 also against the unit-group closed form (ymax = 1e8) and brute scans; sieve end-to-end re-derivation of 4001 columns (all census + 600 random) 0 fail; pure constructive check 18/18; bidirectional cross-check vs K2633's famA-extend (15 columns): 104 records with m <= 10^15 match exactly both ways, 37 census records outside K2633's 15 columns legitimately absent, CONSISTENT
relations:
- type: extends
  target: K2635
  note: "same channel and method (squarefree sieve, Pell CF scan, WD integer-range binary search), bound extended from m <= 1e12 to m <= 1e15; prime table 2e6 -> 4.5e7 is a mandatory fix for N > 4e12"
- type: verifies
  target: K2633
  note: "bidirectional cross-check against the independent Python famA-extend census: all 104 extend records with m <= 1e15 appear in this census and all 104 census records within K2633's 15 columns appear in the extend file, 0 diffs either way"
- type: supports
  target: K2631
  note: "revised conjecture (w2 => gap >= 4): 0 violations in all 3581 case-D classes at m <= 1e15 (famB w2 min gap 8, famA w2 min gap 4 at the 3 known CEs only)"
- type: related
  target: K2634
  note: "finite observation base for (h) extended to 2781 w2 famB classes all gap >= 8; within the polynomial family (K2642) the w2 minimum gap is 1796 (m = 25877, w = 15), and the gap-8 classes (m = 425, 1105) are non-family cross-pairings (k = 19, w = 1), narrowing (h)'s effective target to the 26 non-family w2 classes at m <= 1e15"
- type: related
  target: K2642
  note: "97.2% (3344/3440) of famB classes, 42/46 famA columns, all 18 pure classes, 4/5 gap-0 classes and both max-n classes are members of the polynomial family proved in K2642"
artifacts:
- path: research/experiments/cased-census-1e15-2150z-20261218/proof.md
  role: proof
  note: "完全性帰着・squarefree 篩の 10¹⁵ 版差分（素数表 4.5e7・平坦配列マーク）・Pell 完全性・WD・センサス結果表・純実現 18 クラスの構成検証・検証プロトコル・§8 多項式族補題の全文"
- path: research/experiments/cased-census-1e15-2150z-20261218/scripts/census15.js
  role: source
  note: "本体（squarefree 篩・pellM1/pellM4・famB/famA スキャン・段階ドライバ・WD 整数範囲二分探索・analyzeClasses）"
- path: research/experiments/cased-census-1e15-2150z-20261218/verify/verify15.py
  role: verifier
  note: "独立 Python 検証器（MR+Pollard-rho 因数分解・Cornacchia 二平方和・ガウス積 reps・m ≤ 1e6 円 brute x-scan 二重検査・W/D 別実装再計算）"
- path: research/experiments/cased-census-1e15-2150z-20261218/verify/pellcheck.py
  role: verifier
  note: "Pell 相互検証（独立連分数・s=5/13 単数群閉形式・brute・JS とのブリッジ）"
- path: research/experiments/cased-census-1e15-2150z-20261218/verify/sievecheck.py
  role: verifier
  note: "篩エンドツーエンド再導入（4001 列・0 fail）"
- path: research/experiments/cased-census-1e15-2150z-20261218/verify/purecheck15.js
  role: verifier
  note: "純実現 18 クラスの case D 構成実在検査（入れ子 rung・BigInt 円上・span/span_rot 達成）"
- path: research/experiments/cased-census-1e15-2150z-20261218/outputs/famB-1e15.jsonl
  role: data
  note: "族B 3440 クラスの完全レコード"
- path: research/experiments/cased-census-1e15-2150z-20261218/outputs/famA-1e15.jsonl
  role: data
  note: "族A 141 クラスの完全レコード"
- path: research/experiments/cased-census-1e15-2150z-20261218/outputs/famB-1e15-classes.jsonl
  role: data
  note: "族B パラメータ化 3440 クラス（c, H, b, sx, span を含む・1 クラス 1 行）"
- path: research/experiments/cased-census-1e15-2150z-20261218/outputs/famA-1e15-classes.jsonl
  role: data
  note: "族A パラメータ化 141 クラス"
- path: research/experiments/cased-census-1e15-2150z-20261218/outputs/determinism-log.txt
  role: data
  note: "新規ツリー再実行バイト一致ログ"
- path: research/experiments/cased-census-1e15-2150z-20261218/outputs/verify15-structural-log.txt
  role: data
  note: "独立 Python 構造検証 3581/3581 PASS ログ"
- path: research/experiments/cased-census-1e15-2150z-20261218/outputs/verify15-wd-log.txt
  role: data
  note: "W/D 独立再計算 292/292 PASS ログ"
- path: research/experiments/cased-census-1e15-2150z-20261218/outputs/pellcheck-log.txt
  role: data
  note: "Pell 相互検証ログ"
- path: research/experiments/cased-census-1e15-2150z-20261218/outputs/sievecheck-log.txt
  role: data
  note: "篩エンドツーエンド 4001 列 0 fail ログ"
- path: research/experiments/cased-census-1e15-2150z-20261218/outputs/purecheck15-log.txt
  role: data
  note: "純実現 18 クラス構成検証ログ"
- path: research/experiments/cased-census-1e15-2150z-20261218/outputs/crosscheck-k2633.txt
  role: data
  note: "K2633 famA-extend との双方向交差検査（104=104・CONSISTENT）"
- path: research/log/2026-12-18-coset-t1-gap-mechanism-1530z.md
  role: log
  note: "追補 9（2150z）: 成果 12-13・検証・open 更新"
---

## 命題

case D チャネル（族A: w > 4k・族B: w < 4k の case D 構成クラス）の
$m \le 10^{15}$ 完全センサス。主張はすべて「明示された有限範囲の完了計算」
（kind: computation / status: computed）であり、全称定理を含まない
（多項式族の全称部分は K2642 に分離）。

## 対象範囲

- 族B: 奇数 $w \le 44721359$（$m > w^2/2$ 帰結）の全 $(k, w)$。
- 族A: 奇数 $k \le 11180339$（$m > 8k^2$ 帰結）の全 $(k, w)$。
- 完全性帰着は K2632（1815z proof §7.1）と同一・初等。

## 現在の根拠

- 本体: `cased-census-1e15-2150z-20261218/scripts/census15.js`
  （squarefree 篩・Pell 連分数走査・WD 整数範囲二分探索・段階ドライバ）。
- 決定性: 新規ツリーでのフル再実行が famB/famA jsonl とバイト一致。
- 独立 Python 検証: 構造 3581/3581・W/D 292/292・Pell 全 s 値一致・
  篩 4001 列 0 fail・純実現構成 18/18（ログ同梱）。
- K2633 独立実装との双方向交差検査: 104 = 104・0 差異。

## 限界

- $m > 10^{15}$ は未走査（次段階 $m \le 10^{18}$ は篩素数表
  $6.3 \times 10^8$ まで必要・メモリ要工夫）。
- (h)「族B は w2 で決して脅威にならない」は全称としては未証明。
  観測基盤は本項で w2 2781 クラス（すべて gap $\ge 8$）に拡大。
  族内（K2642）の w2 最小 gap は 1796 で、gap = 8 の 2 クラスは族外。
- 修正予想（w2 ⟹ gap $\ge 4$）は全称としては未証明（K2634 の定理 T・
  系 T'・補題 D・系 (f'') が帰着を与える）。本項は有限観測として支持。
- check.py/build.py 未実施（repo checkout なし・慣例開示）。
