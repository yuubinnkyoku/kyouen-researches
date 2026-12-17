# loophole-minwitness-0430z-20261217 — 最小 witness M*(q0) の完全決定（q0=1..64）と loophole valley の carrier 希薄構造

2026-12-17 0430z 高速レーンセッション。0315z セッションの未実施次回課題①
「loophole 8 分母の最小 witness M* の決定（族 F 昇順走査で大域最小性つき）」
を実行した。

## 主結果

### R1: 8 loophole 分母の最小 witness — すべて出版 witness が既に大域最小

q0 ∈ {9, 21, 25, 41, 46, 47, 53, 63} の各々について、
[first(q0) を達成する最小の M] を決定した。**8/8 すべてで M* = 出版 witness**
（9: 32,045・21: 1,022,125・25: 1,769,377・41: 4,119,025・46: 791,282・
47: 7,193,425・53: 11,153,545・63: 51,642,565）。

大域最小性の根拠（すべて定理・完全列挙）:
1. first 達成 witness は族 F = {2^s·∏p^e : p≡1 (mod 4), s∈{0,1}} に属する
   （K2560 全称定理）。
2. M < minM(q0) は原始 ≥5 類を 1 つも持たない（K2544 minq 大域最小）。
3. F ∩ [minM, witnessM] を**昇順に全列挙**（隙間なく・prodEE 制限なし）し、
   ncut5min(M) = first(q0) を満たす最小の M を M* とした。
   走査した F メンバー総数 1,048,205（q0=63 の 717,370 が最大）。

q0=9 については手計算で候補に絞り込まれていた
{27,898, 28,250, 28,561, 28,730, 31,117, 31,450} は**すべて first(9)=34 を
達成しない**（そもそも原始 ≥5 類を持たない）ことも確定した。

### R2: loophole valley の carrier 希薄性と中間 carrier 4 件の発見

区間 [minM, witnessM] のうち原始 ≥5 類（=5 点円の担い手）を持つ F メンバー
（carrier）は各 q0 とも**わずか 2〜3 個**。minM と witness の間に中間 carrier
が存在したのは 4 分母で、計 4 件（いずれも新規）:

| q0 | 中間 carrier | 因数分解 | ncut5min | 比較 |
|----|-------------|----------|----------|------|
| 25 | 1,723,189 | 13·41·53·61 | 101 | = nfull*(25)=101 |
| 41 | 3,806,725 | 5²·13²·17·53 | 94 | = nfull*(41)=94 |
| 47 | 6,569,225 | 5²·13·17·29·41 | 108 | **> nfull*(47)=103** |
| 53 | 10,960,325 | 5²·17²·37·41 | 122 | **> nfull*(53)=108** |

q0=47・53 の中間 carrier は ncut5min が nfull* を**上回る**。すなわち
ncut5min は M について単調ではなく、minM の類が必ずしも「最もコンパクト」
ではない（ncut の M 非単調性・K2554 の q0=63 に続く別型の実例）。
q0=25・41 の中間 carrier は nfull* と同じ ncut5min を与え、valley の
ncut5min ランドスケープは nfull* を「平たん部」として複数回横切る。

### R3: q0=1..64 の完全最小 witness 表

- q0=1: M* = 5（r₂(5)=8・原始類 (0,0)・ncut5 = 5 = first(1)）
- q0=2: M* = 10（類 (1,1) size 8・ncut5 = 4 = first(2)）
- q0=3..64 のうち 54 分母（非 loophole）: **M* = minM**（dichotomy first 側・
  本セッションで 3 vantage から再確認）
- 8 loophole 分母: M* = 出版 witness（上記）

dichotomy（minM の原始類の ncut5 最小値は {first, nfull*} のいずれか
ちょうど）は 64/64（q0=1,2 込み）で再確認され、INTERMEDIATE は 0 件。
nfull* の再計算値は 8 loophole 分母すべてで出版値と一致。

### R4: OB' 走査フィルタの系（0315z 次回課題②の決着）

K2543 定理 OB'（q0 ≥ 3 で原始類の D₄ 軌道 ≥ 4 ⟹ r₂(M) ≥ 4m）と
r₂(M) = 4·∏(e+1)（M ∈ F）を組み合わせると、**q0 ≥ 3 のすべて（奇数・
偶数を問わず）で原始 ≥5 類の存在は ∏(e+1) ≥ 5 を要求する**。
0315z が計画した「偶数 q0 では ∏(e+1) ≥ 3」の弱いフィルタは不要で、
OB' から直接 ∏ ≥ 5 が出る。機械検証: 走査した全 F メンバーのうち
∏(e+1) ∈ {2,3,4} のものは**原始 ≥5 類を 1 つも持たない**（違反 0）、
遭遇した全原始 ≥5 類でユニット軌道は自由（4 類・同サイズ・すべて原始）・
r₂ ≥ 4m ≥ 20・違反 0。

## 手法

- `scripts/minwitness_scan.js`（Node）: 1mod4 素数の DFS で F を列挙
  （訪問 4,005,092 件・v は min(minM)/2 まで——偶数メンバー 2v の v が
  minM 未満になりうるため）。Cornacchia（a^((p-1)/4)・QNR 探し）で
  rep 生成、剰余類分解、ncut5 は window 法（x-slab + y sliding window の
  厳密最小 5 点スパン・combinations 法と 200 ケースの self-test で一致）。
- `scripts/xcheck_minwitness.py`（Python・独立実装）: Tonelli-Shanks、
  combinations 法 ncut5、F 列挙は DFS + bad[] sieve（3mod4 素因数マーク）
  の二重化。全 8 走査 + mincheck を再実行し Node と 361 チェック完全一致。
- `scripts/brute_vantage.py`（第 3 vantage）: 出版 `class_check.py`
  （0130z kit・brute-force isqrt rep 列挙）の関数をそのまま使い、
  (a) 全 landscape 20 エントリの類集合一致、(b) q0=9・46 は
  **F 制限なしの全整数 M 走査**（K2560 に依存しない最小性証明・
  carrier は F 外も含め 2 件のみ・witness は 32045/791282 のみ）、
  (c) 各 q0 の landscape 外 F メンバー 102 件のサンプリングで
  原始 ≥5 類なしを確認。
- F 列挙の第 3 方法: bad[] sieve による F membership 計数が 8/8 で
  DFS 計数と完全一致（644 / 11,903 / 18,391 / 40,503 / 2,382 /
  170,168 / 87,844 / 717,370）。

## 検証電池（すべて PASS）

| 層 | 内容 | 結果 |
|----|------|------|
| V1 | Node 内部 assert（rep 数 = 4∏(e+1)・点の整除性・minM/witness 再認証・ncut5min < first の異常検知・minSpan5 self-test 200） | allPass |
| V2 | Python 独立実装との全比較（compare_vantages.py） | 361/361 |
| V3 | 出版 class_check.py brute-force（landscape 20 件・類単位） | 20/20 |
| V4 | 全整数 M 走査（q0=9・46・K2560 非依存）+ 102 サンプル | 一致・違反 0 |
| V5 | sieve F 計数 vs DFS 計数 | 8/8 |
| V6 | 決定性 3 回 | byte-identical |
| V7 | 変異 4 種（primitivity 反転・span off-by-one・5→4 部分集合・w0 符号） | 4/4 KILL |
| V8 | dichotomy・nfull* 再計算 | 64/64・8/8 出版値一致 |

own-bug 1 件（出版前修正・開示）: 初版 Node DFS の訪問下限を
global LO = min(minM) としていたため、q0=9 の範囲の偶数メンバー
（M = 2v, v ∈ [13,813, 16,022]）218 件を取りこぼしていた。
Python vantage の fCount 不一致（426 vs 644）が即座に捕捉。
結果（M*・landscape）への影響なし（218 件はすべて原始 ≥5 類なし）。
修正後 8/8 で vantage 間完全一致。

## エピステミック状態

- M* 表は有限決定だが、その大域最小性は定理（K2560・K2544・K2543 OB'）
  と隙間のない F 全列挙に基づく。q0=9・46 に限っては K2560 を使わない
  全整数走査でも最小性が確定している。
- carrier 希少性・中間 carrier の ncut5min 値は有限計算による確定事実
  （全称形は主張しない）。ncut5min > nfull* の実例 2 件は観察として記録。
- dichotomy は引き続き有限事実（64/64・全称形は予想のまま）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし環境の慣例開示）・PC 到達不可（scheduled task）。

## ファイル

- `inputs/`: first 表（q0=1..100・出版 2 表の merge）・minq 表（K2544・
  62 分母）・loophole witnesses（0315z kit）
- `scripts/`: minwitness_scan.js・xcheck_minwitness.py・brute_vantage.py・
  class_check_published.py（0130z 出版版の verbatim）・compare_vantages.py
- `outputs/`: minwitness-table.json（主表）・landscape-q*.json（8・
  類単位詳細つき）・xcheck-scan-q*.json（8）・xcheck-mincheck.json・
  brute-*.json（4）・sieve-counts.txt・mutation-results.md・
  determinism-sha256.txt
