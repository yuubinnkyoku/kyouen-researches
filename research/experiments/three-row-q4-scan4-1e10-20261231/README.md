# three-row-q4-scan4-1e10-20261231

3 行 q=4 固定幅ゲーム (comp2) の **scan_4@1e10**: split 素数指数
maxf >= 4 を持つ span s <= 10^10 (mult <= 200, D-cap 401) の完全列挙。
fast lane 0930z (宣言: `research/log/2026-12-31-0930z-fast-lane-scan4-nonforced-declaration.md`,
commit abc4c0cb)。K item: K8284 (仮)。

## 手法 (不改変 engine の再利用)

engine は出版済み `research/experiments/three-row-q4-absence-ladder-20261231/scripts/ladder_scan.js`
を不改変で使用:

```
node ladder_scan.js selftest   # search11 dump 205 行: PASS
node ladder_scan.js pell60     # 246.5s, 出版表と MATCH-60/60
node ladder_scan.js cands 4 10000000000   # pbound=100000, 2384 split primes, 248015 candidates
node ladder_scan.js run 4 10000000000 7200  # 15.2s, DONE, 0 unresolved
node ladder_scan.js finish 4 10000000000    # engine gates ALL PASS
```

**被覆論証**: mult m の span は K_min(m) = min(maxprime(2m), maxprime(2m+1)) − 1
(補題、下記) 以上の split 指数を持つ。maxf >= 4 の span は split 素数 p
の p^4 | s^2+8 を持ち、p <= (10^20+8)^(1/4) = 100,000 = TRIAL_BOUND。
候補生成は p <= 1e5 の全 1-mod-8 素数 (2384 個) の Hensel 進行
(s = ±r mod p^4) で s <= 1e10 を稠密に列挙 (248,015 候補、重複除去済み)。
したがって scan_4@1e10 は「maxf >= 4 かつ mult <= 200 の span <= 1e10」
について完全である (0 unresolved、D-cap 401 は mult > 200 の除外のみ)。

S=1 側: S=1 span は s=1 と Pell member のみ (既証明、K8274/K8277)。
s <= 1e10 の Pell member は k <= 12 (s_12 = 2,173,358,880; k=13 は
1.27e10 > 1e10) で、すべて maxf = 2。よって hits の S=1 行は 0 である
ことが予測され、実際 28,592 行すべて S=0 だった。

## K_min 閉形式 (補題、本 kit で検証)

**K_min(m) = min(maxprime(2m), maxprime(2m+1)) − 1** (maxprime = 最大素因子)。

証明: S=0 パターンは D = 2m の因子分解 (各因子 = f_i+1 >= 2)、S=1 パターンは
D = 2m+1 の奇因子分解 (各因子 = 2g_i+1 >= 3)。任意の因子分解は素因数分解に
細分でき、因子 c = ab (a,b >= 2) は max(a,b) < c で置き換わるので、
max factor は素因数分解 (最細) で最小化される。よって各側の K_min は
maxprime(D) − 1。m = 1 の境界ケースも成立 (2m = 2 → K^S0 = 1)。
系: K_min は 3 や 5 を取らない (maxprime = 4, 6 は不可能)。
検証 (`scripts/kmin_check.js`, 出力 `output/kmin_check_output.txt`):
- `patternsOf` (K8270 kit のパターン完全列挙) と m <= 1000 で 0 mismatch。
- K8270 results_summary の forced 60 mult の K 値と 60/60 一致。
- isAchievableF5(m) ⟺ K_min(m) <= 4 が m <= 1000 で 0 mismatch
  (K8270 の achievability 分類の閉形式による言い換え)。

## 結果

1. **mult=80 初出 1,217,826,685** (新 mult class、census 1e9 の直上)。
   s^2+8 = 3^2 * 17^4 * 73 * 89 * 281 * 577 * 1873、D = 160、S = 0、
   パターン {4,1,1,1,1,1}。1e10 以下に 15 span、すべて同パターン・17^4 leg。
   構成的検証 PASS (combos=160, hits=80, selfConj=0、正準方程式全解チェック、
   `output/combo_verify_mult80.txt`)。mult 80 は K8281 census (1e9, maxMult 128)
   にも search6@1e13 (maxf >= 6) にも scan_10@1e17 (maxf >= 10) にも現れない
   (FO の maxf が 4 なので maxf >= 6/10 の走査では原理的に発見不能)。
2. **19 個の K_min=4 open mult の不在境界を 1e9 → 1e10 に更新**:
   {25, 37, 45, 50, 60, 62, 67, 75, 90, 100, 112, 120, 125, 135, 150, 160,
   180, 187, 200} (詳細 `output/targets_4_1e10.txt`)。mult 112 は
   search6@1e13 の maxf >= 6 ヒストグラム (175 span <= 1e13) と合わせて
   FO ∈ (1e10, 1e13] に確定。20 target はいずれも pell60 (k <= 60,
   s <= 1.21e46) の mult 集合に含まれないため、S=1 実現は 1.21e46 以下に存在しない
   (初出は必ず S=0 側)。
3. **maxf >= 4 span の 1e10 以下の完全なヒストグラム**
   (`output/hits_4_10000000000.txt`, 28,592 行、`output/analysis_4_1e10.txt`):
   mult 5:11834, 6:744, 7:51, 8:4, 10:11175, 12:646, 14:38, 15:47, 16:2,
   18:2, 20:3408, 24:166, 28:6, 30:39, 36:2, 40:392, 48:20, 56:1, 80:15。
   maxf 分布: 4:26910, 5:1580, 6:96, 7:6。
4. **系 (有限だが全域): 1e10 以下のすべての span の split 指数の最大値は
  ちょうど 7** (maxf=7 は 17^7 leg の 6 span が達成、maxf=8,9 は hits に不在、
   maxf >= 10 は出版済み scan_10@1e17 (9,480 行) の s <= 1e10 行が 0 行
   であることから不在、本セッションで firsthand 再確認済み)。

## 検証 (独立経路を含む)

- **engine selftest**: search11 dump 205 行 (104 span + 101 reject) 完全再現、
  D-cap/v2/mult17-bigint チェック PASS。
- **engine finish ゲート**: G1 (search11 再現、s <= 1e10 では need=0)、
  G2 (既知初出、s <= 1e10 では vacuous)、G3 (maxf=6 負の control 8 span 不出現)、
  G4 (Pell member、need=0: k <= 12 は全て maxf=2)。ALL PASS。
- **外部ゲート** (`scripts/gates_4.js`, `output/gates_4_output.txt`):
  - G5 census 交叉: K8281 census (独立 engine census_v3.js = root-sieve) の
    29 個の first-occurrence span を本 engine で再因数分解し、
    「hits に在る ⟺ maxf >= 4」が 29/29、mult 完全一致。
  - G5b 量的検証: K_min=4 の census mult {5,7,10,15,20,30} の
    s <= 1e9 に限った hits 数が census の multCounts
    {1410, 3, 1177, 8, 331, 2} と**完全一致** (独立 engine との全数一致)。
  - G3neg: hits の maxf は最大 7 (>= 10 なし)、Pell k <= 12 の 12 span と
    s=1 は hits に不出現、hits は s 昇順。
- **再現性**: 新規ディレクトリでの再実行 (cands + run) が cands・hits とも
  byte-identical (`output/repro_check.txt`)。
- **構成的検証**: mult=80 初出 span について combo_verify (K8270 kit、不改変)
  PASS。

## 限界

- 有限計算であり、10^10 を超える範囲 (および mult > 200) には主張しない。
- 1e11 以上への拡張には TRIAL_BOUND (= 1e5) を超える split 素数表が必要で、
  engine 改変を要する (pbound(4, 1e11) = 316,228)。
- 11x11 空盤の値とは独立 (本計算は 3 行固定幅の数論的構造のみ)。
- WIN/LOSS のゲーム論的意味は mult 閉形式 (K8269) に依存し、本 kit は
  数論的計算の範囲に限る。verdicts 不消費・生成領域不編集 (本セッション慣例)。

## ファイル

- `scripts/kmin_check.js` — K_min 閉形式検証 + K_min=4 ターゲット導出。
- `scripts/gates_4.js` — 外部ゲート (G5/G5b/G3neg/G6)。
- `output/hits_4_10000000000.txt` — 28,592 行の完全 hits (s, mult, D, S, 因子分解)。
- `output/report_4_10000000000.txt` — engine finish レポート (ゲート結果込み)。
- `output/targets_4_1e10.txt` — 20 ターゲットの結果表。
- `output/analysis_4_1e10.txt` — 派生統計 (maxf 分布、per-mult 計数、mult=80 全 15 span)。
- `output/kmin_check_output.txt`, `output/gates_4_output.txt`,
  `output/combo_verify_mult80.txt`, `output/pell60_regen.txt`,
  `output/repro_check.txt`, `output/cand_4_10000000000.meta.json`。
