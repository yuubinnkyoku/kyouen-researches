# Maker–Breaker on the grid: exact outcomes for `n <= 5`

An `n x n` grid of points, forbidden quadruples = 4 points that are
**cocircular or collinear** (integer test `det[[x^2+y^2, x, y, 1]] == 0`),
Maker and Breaker alternating claims with bias `b`.  This experiment computes
the outcome `W(n,k,b)` for the whole small grid by **exhaustive retrograde
analysis** and cross-checks every small cell with an independently written
minimax.

## Rules (encoded exactly)

* Board: points `(x,y)`, `0 <= x,y < n`; index convention `(x,y) <-> x + n*y`.
* Forbidden quadruples: 4 points with `det[[x^2+y^2,x,y,1]] == 0`
  (4 cocircular or 4 collinear points; 3 collinear + 1 off the line is **not**
  forbidden).
* Maker moves first, claims **1** point per move; Breaker then claims **b**
  points (`b >= 1`), one at a time, from the unclaimed points.
* A Maker move is legal only if his set stays free of every forbidden
  quadruple.  Breaker's stones are pure blockers: they never enter a
  forbidden quadruple and carry no safety constraint.
* Maker wins immediately when `|Maker| = k`.  Maker loses when, at the start
  of his turn, no legal (safe, unclaimed) move exists.  The game is finite
  and draw-free: both masks grow every move, so the board fills.
* `W(n,k,b) in {maker, breaker}`; `k*(n,b)` = largest `k` with `W = maker`.

## Results

### Critical values `k*(n,b)`

| `n` | `b=1` | `b=2` | `b=3` |
|---:|---:|---:|---:|
| 3 | **5** (bounds `[5,5]`*) | **3** | **3** |
| 4 | **6** | **5** | **4** |
| 5 | `>= 4` (`k=5..9` hit the 40M state limit) | not attempted | not attempted |

\* `k*(3,1) = 5 = K_3`: `k = 1..5` are all Maker wins and any `k > K_n` is a
trivial Breaker win (see below), so the upper bound closes without running
`k = 6`.

### Outcome grid (cell = outcome, reachable states)

`n = 3` (14 forbidden quadruples, `K_3 = 5`)

| `k` \ `b` | 1 | 2 | 3 |
|---:|---|---|---|
| 1 | maker, 10 | maker, 10 | maker, 10 |
| 2 | maker, 334 | maker, 1090 | maker, 2098 |
| 3 | maker, 2350 | maker, 4870 | maker, 4450 |
| 4 | maker, 5150 | breaker, 5458 | breaker, 4450 |
| 5 | maker, 5766 | breaker, 5458 | breaker, 4450 |

`n = 4` (194 forbidden quadruples, `K_4 = 7`)

| `k` \ `b` | 1 | 2 | 3 |
|---:|---|---|---|
| 1 | maker, 17 | maker, 17 | maker, 17 |
| 2 | maker, 1937 | maker, 12857 | maker, 52897 |
| 3 | maker, 56537 | maker, 577057 | maker, 1734577 |
| 4 | maker, 574417 | maker, 3761161 | maker, 4174377 |
| 5 | maker, 2158087 | maker, 6243223 | breaker, 4302831 |
| 6 | maker, 3516535 | breaker, 6400047 | breaker, 4302831 |
| 7 | breaker, 3745351 | breaker, 6400047 | breaker, 4302831 |

`n = 5`, `b = 1` (826 forbidden quadruples)

| `k` | outcome | states | status |
|---:|---|---:|---|
| 4 | maker | 19882646 | ok |
| 5..9 | – | 40000001 | `limit` (40M state budget, exit 2) |

Edge counts, `first_moves_winning`, `status` and `brute_checked` per cell are
in `output/results.json`.  The largest completed cell is
`n=4, k=6, b=2`: 6,400,047 states / 36,051,920 edges.

Two structural readings of the grid:

* For `b >= 2` the board fills before Maker can take enough points
  (`k + b(k-1) > n^2`), which alone forces `breaker`; the interesting cells
  are the ones where blocking, not filling, decides (`n=4, k=7, b=1`:
  Maker could in principle take 7 of 16 points and a safe 7-set exists, and
  still loses).
* Winning first moves are listed per Maker cell.  The sharpest case is
  `n=3, k=5, b=1`, where **only the centre (index 4) wins** — the three
  point orbits of the 3x3 grid (centre / edge-centre / corner) are not
  interchangeable here.

## Proof versus computation

| statement | kind |
|---|---|
| `k > K_n` never wins for Maker | **proof**: Maker's set is always safe, so `|Maker| <= K_n < k`; the game is finite and draw-free, so Maker eventually has no move |
| `k <= 3` is a Maker win on `n=3`, `b<=3` | **proof**: any 3 points are safe (a forbidden set has 4 points), and `k + b(k-1) <= 9`, so Maker always reaches `k` moves before the board fills |
| `K_3 = 5`, `K_4 = 7` (safe-set census by size) | exhaustive computation over all `2^9` / `2^16` masks |
| every cell of the grids above | exhaustive computation (finite game, no sampling) |
| `n=5, k=5..9` | **not computed**: state budget exhausted, recorded as `limit` |

Nothing in this directory is a theorem about general `n`; the numbers are
exact for the printed cells only.

## Method

**Go solver (`solver/main.go`, retrograde).**  State =
`(makerMask, breakerMask, sideToMove, breakerClaimsLeft)` packed into one
`uint64` (`2*n^2+5 <= 55` bits for `n <= 5`); the turn is encoded explicitly
even though `breakerClaimsLeft` is recoverable from the two popcounts outside
the board-fill corner cases.  The graph is enumerated breadth-first from the
empty board (dense key array doubles as the work list, open-addressing table
maps key -> id), terminals are labelled on sight
(`|Maker| = k` -> Maker win; Maker to move with no legal claim, or Breaker to
move with an empty board -> Breaker win), then a single queue propagates
labels through **regenerated predecessors** (a Maker-to-move state comes from
Breaker's last claim of the round; a Breaker state with `claimsLeft == b`
comes from a Maker move, otherwise from the previous claim of the same turn),
so no edge list is stored.  Out-degrees are counted during enumeration and
reused as the "pending successors" counters of the propagation.  Illegal
Maker moves are detected through per-point masks of the other three points of
each quadruple containing that point.  The quadruple test is a **Bareiss
fraction-free integer elimination**.

**Python brute (`brute.py`).**  Plain memoized minimax over the same rules,
written from the rules rather than ported: recursion with an early-exit-free
full-graph visit (so its state and edge counts are comparable), Breaker's
claims taken one point at a time, and a **Laplace expansion along the first
row with Sarrus 3x3 minors** for the determinant.  No code, no constant and
no helper is shared with the Go solver.

**Driver (`run_all.py`).**  Builds the Go binary into `%TEMP%\mb_solver.exe`
(never into the repo), runs each cell with `--maxstates 40000000` and a
300 s wall-clock kill, cross-checks where required, and writes
`output/results.json` after **every** cell.

## Verification

* **Go vs Python brute: 27 cells** (`n=3` all `k=1..5`, `b=1..3`; `n=4`
  `k<=4` all `b`) — outcome **and** reachable state count **and** edge count
  asserted equal, 0 mismatches.  Because both engines enumerate the same
  graph, equal counts are a much stronger check than equal outcomes alone.
* **Two independent determinants**: the sorted quadruple lists for `n = 3, 4,
  5` (14 / 194 / 826 quadruples) hash to the same SHA-256 from Bareiss and
  from Laplace/Sarrus.
* **Closed-form state count**: `run_all.py` derives the reachable state count
  combinatorially (Maker-to-move states satisfy `|B| = b*|Maker|` exactly;
  Breaker-to-move states have `|B| = b*|Maker| - claimsLeft`,
  `1 <= claimsLeft <= b`; the board-full corner cases are terminals on the
  side to move) from the safe-set census and asserts it against the solver on
  **all 36 completed `n=3,4` cells** — 0 mismatches.
* **Monotonicity in `k`**: checked for every `(n,b)` among completed cells,
  0 violations (no `maker` cell above a `breaker` cell).
* **`test_brute.py`**: 24 tests — determinant identities and hand geometry
  (unit square, rectangle, 4 collinear, 3+1 not forbidden), quadruple
  membership per board, hand-checked tiny outcomes
  (`n=2, k=4` breaker because the full board *is* a forbidden square;
  `n=2, k=3, b=1` breaker because the board fills with Maker at 2), and two
  hand-counted graphs (`n=3, k=1`: 10 states / 9 edges;
  `n=2, k=3, b=1`: 35 states / 52 edges).

## Reproduce

```sh
python run_all.py                 # builds the solver, runs the grid, writes output/results.json
python -m unittest test_brute     # 24 tests
```

Requirements: Python 3.11+ (standard library only) and Go (path hardcoded as
`C:\Program Files\Go\bin\go.exe` in `run_all.py`).  Full run: **330-375 s**
wall clock on this machine; the slowest cells are `n=4, k=6/7, b=2` (7-8 s)
and the five `n=5` limit cells (~30 s each).  Every per-cell runtime is
printed to stdout.

`output/results.json` contains **no timing field at all**: it is
byte-stable.  Two consecutive full runs produced the same digest.

## Pinned hashes (first 16 hex, as stored)

| file | sha256 (first 16) |
|---|---|
| `solver/main.go` | `fb83d89386de05de` |
| `solver/go.mod` | `eaaf7bc4765d58a6` |
| `brute.py` | `4658855318e2dc92` |
| `run_all.py` | `eaf239560963e882` |
| `test_brute.py` | `db5762913d59b726` |
| `output/results.json` | `a8c6bf221d669ff76dc293cfe9e76751142fffd331198018da9b2a5deb46a32d` |

`sha256(output/results.json)` =
`a8c6bf221d669ff76dc293cfe9e76751142fffd331198018da9b2a5deb46a32d`

## Notes

* `n=5` cells `k=5..9` all stop at exactly 40,000,001 states /
  151,924,229 edges: the enumeration prefix is identical for those `k`
  (divergence only starts at `|Maker| = 5`), so the honest record is
  `status = limit`, not a guessed outcome.  `k*(5,1)` is therefore only
  bounded below by 4 in `results.json`.
* `first_moves_winning = []` on a `limit` cell means "not computed", not
  "no winning move".
* The `n=5` attempt was gated on the `n=4` cells being faster than 60 s each
  (they were: max 7.7 s); `results.json` records that gate plus the largest
  `n=4` state count as evidence.
* Build hygiene: the binary is written to `%TEMP%\mb_solver.exe`;
  `run_all.py` fails if any `.exe` exists inside the experiment directory.
  `__pycache__/` is gitignored.

## n=5 試行 2: DFS + 置換表 (`solver2/`, `run_n5.py`)

retrograde（上記）が 40,000,001 状態の予算で止まった `n=5, b=1` を、
**深さ優先 minimax + 置換表（transposition table, TT）** で再攻めした。
結果: **`k=5,6,7` は Maker 勝、`k=9` は Breaker 勝を厳密に解決**、
`k=8` は TT 予算到達で誠実に `limit`。よって **`k*(5,1) ∈ [7, 8]`**。

### 方法（`solver2/main.go`、新規モジュール `solver2/`）

* ルール・終端判定・合法手判定（4点組 through-point mask）・Bareiss 4x4
  行列式は `solver/main.go` と**同一の意味**で再実装（コード共有なし）。
* 状態キーは retrograde と同じ `uint64` パッキング
  （`makerMask | breakerMask<<n² | side<<2n² | claimsLeft<<2n²+1`、
  `n=5` で 55 bit）。
* DFS minimax。ゲームは有限・非巡回なので、**完全に評価済みノードの値のみ**
  TT に保存（部分的な結果は決してキャッシュしない）。限界に達したら即停止し
  `outcome=limit` を報告。
* move ordering（速度のみに影響し、値は常に exact）:
  Maker = `quaddeg`（その点を通る禁止四角形の数の降順）、
  Breaker = `quaddeg`（Maker に取られると都合の良い点を先に潰す）。
  他に `flex`（取得後の合法手数）・`center` も実装し、`k=5..9` で比較。
* 予算フラグ: `--maxnodes` / `--maxtt`（既定 30M エントリ ≒ 576 MB の
  open-addressing テーブル）/ `--maxsec`。出力は 1 行 JSON
  （`outcome, nodes, tt_hits, tt_entries, seconds`）、exit 0/2。
* 構造上 retrograde が不可能なことの根拠（安全集合 census からの閉形式、
  `run_n5.py` が計算し `k=4` の retrograde 実測と一致を assert）:

  | `k` | 到達グラフ全体の状態数（formula） |
  |---:|---:|
  | 4 | 19,882,646（= retrograde 実測、一致確認済み） |
  | 5 | 271,232,126 |
  | 6 | 1,537,381,790 |
  | 7 | 3,796,980,446 |
  | 8 | 5,018,024,894 |
  | 9 | 5,145,043,214 |

  `n=5` の安全集合: 最大サイズ **9**（100 個）、8点組 5,172、7点組 35,208。
  DFS は根からの証明に必要な部分グラフだけを訪れるので、`k=5` は
  54,703 ノード（全体の 0.02%）で証明できた。

### 結果（`n=5, b=1`、order `quaddeg`/`quaddeg`、`maxtt=30M`, `maxsec=1150`）

| `k` | outcome | nodes | tt_entries | first moves winning | seconds |
|---:|---|---:|---:|---|---:|
| 5 | **maker** | 54,703 | 25,300 | 全 25 点 | 0.8 |
| 6 | **maker** | 261,155 | 106,909 | 全 25 点 | 2.2 |
| 7 | **maker** | 1,643,260 | 782,874 | 全 25 点 | 22.4 |
| 8 | `limit` | 54,877,569 | 30,000,000 | –（未計算） | 37.0 |
| 9 | **breaker** | 2,183,359 | 1,657,241 | `[]` | 2.0 |

`k=8` の追加 probe（driver 外の補足）: Maker order `flex`/`center`/`quaddeg` ×
Breaker order `flex`/`quaddeg`/`center` すべて 30M TT で limit、さらに
`--maxtt 50M`（92,076,650 / 94,843,758 nodes）・`--maxtt 80M`
（148,548,143 nodes / 80M entries / 99 s）でも limit。
**`W(5,8,1)` は未解決のまま**（`k*(5,1)` は 7 か 8 のどちらか）。

### 検証（`run_n5.py` が全項目を assert、0 mismatch）

* **36 セル完全一致**: `results.json` の完成済み全セル
  （`n=3`: k=1..5 × b=1..3 の 15、`n=4`: k=1..7 × b=1..3 の 21）で
  solver2 の `outcome` と `first_moves_winning`（先手勝ち手の完全なリスト）が
  retrograde の記録と**逐語一致**。特に `n=3,k=5,b=1` は中心点 4 のみ、
  `n=4,k=7,b=1` は Breaker 勝という既知の鋭い結果を再現。
* **禁止4点組 digest**: solver2（Bareiss）の `n=3,4,5` の SHA-256 が
  `results.json` の pinned 値と一致（14 / 194 / 826 点組）。
* **閉形式クロスチェック**: `n=5` 安全集合 census → `expected_states(5,4,1)`
  = 19,882,646 が retrograde 実測と一致。
* **単調性**: `k=5..7` maker の上に breaker がないこと（`k=9` breaker）を
  driver が assert。
* `output/n5_results.json` は timing フィールドを一切含まず（秒は stdout のみ）、
  **2 連続実行で同一 digest**: `6a118ca9daa203cb175de2890c8aa6ab8bce33b4a799a6369b4abbdf4091d831`

### Reproduce

```sh
python run_n5.py    # solver2 を %TEMP% に build → 36セル検証 → n=5 実行 → output/n5_results.json
```

所要 ~85 s（検証 36 セル + census ~13 s + n=5 5 セル）。
Go バイナリは `%TEMP%\mb_solver2.exe` のみ、リポジトリ内にバイナリなし。

### 新規ファイルの hash（sha256、先頭 16 hex）

| file | sha256 (first 16) |
|---|---|
| `solver2/main.go` | `879bd1e845cbe3ec` |
| `solver2/go.mod` | `cafee8a8d08d73b4` |
| `run_n5.py` | `eab273122b7011c3` |
| `output/n5_results.json` | `6a118ca9daa203cb` |

`sha256(output/n5_results.json)` =
`6a118ca9daa203cb175de2890c8aa6ab8bce33b4a799a6369b4abbdf4091d831`

### 残っている問題

* **`W(5,8,1)`（`n=5, b=1, k=8`）は未解決**: 30M（driver 予算）〜80M
  （probe）TT エントリでは証明に至らず `limit`。よって `k*(5,1)` は
  **`[7, 8]`**（従来の `[4, null]` から大幅に tighten）。
* retrograde による独立再検証は到達グラフが 271M〜5.1B 状態のため
  不可能（40M 予算の 7〜128 倍）。D4 項空間商も ~627M 状態と
  メモリ上限を超え、今回は不採用。
* `k=10` 以上は `K_5 = 9` の証明（safe-set census）で自明な Breaker 勝。
* 上の「Results」表の `n=5` 行は retrograde 試行の記録であり、本節が
  DFS 試行の現状（`k*(5,1) ∈ [7,8]`）を上書きする。

## n=5 試行3（D4正規化）: `W(5,8,1)` 解決 — `k*(5,1) = 7`

試行2で未解決だった `k=8` を、**D4（二面体群）正規化トランスポーション
テーブル**の solver3（`solver3/`、`run_n5_canonical.py`）で攻めた。
結果: **`W(5,8,1) = breaker`**。したがって **`k*(5,1) = 7` が厳密に確定**
（`k=1..7` は Maker 勝、`k=8,9` は Breaker 勝、`k>=10` は `K_5=9` の証明で
自明）— **`n=5, b=1` の列全体が閉じた**。

### 方法（`solver3/` = solver2 + D4 canonical key）

* solver2 の DFS minimax をそのまま踏襲（ルール・終端判定・Bareiss 4点組
  生成・move ordering `flex|quaddeg|center` 同一、コードは新規に
  書き直し、`solver/`・`solver2/` は不変）。
* **D4 群の構成と検証（起動時に assert）**: `rot90 ((x,y)→(n-1-y,x))` と
  `flip ((x,y)→(x,n-1-y))` を合成で閉じ、**8 個の相違する順列**であること
  （n=1 は 1 個）・単射性・**すべての順列が禁止4点族を写して4点族に
  保つ**（permuted quads が quads）を検証。4点族が不変なら合法手判定・
  終端判定（`|maker|>=k` は popcount、合法手なし/盤満は4点族から）・
  ゲームグラフ全体が D4 不変 = 正規化は exact。
* **canonical key**: ペア `(makerMask, breakerMask)` を
  `maker<<n² | breaker` に packし、8 個の軌道像の**最小値**（= `(maker,
  breaker)` での lexicographic 最小）をとる。`sideToMove`・`claimsLeft` は
  群不変なのでそのまま通す。TT は canonical key のみで lookup/store、
  展開は canonical 代表元から行い、後続は自分の `eval` が canonical 化。
* `first_moves_winning` は**元の座標**で報告（先手 p=0..24 の後続を
  canonicalize して評価；対称な先手は TT で一致するがリストは元の点名）。
* 予算フラグは solver2 と同じ `--maxnodes/--maxtt/--maxsec`、超過時は
  即 `outcome=limit`（部分結果は決してキャッシュしない）。

### 検証（`python run_n5_canonical.py`、0 mismatch）

* **36 セル完全一致**: `results.json` の完成済み全セル（n=3 全15 +
  n=4 全21）で `outcome` と `first_moves_winning` が逐語一致
  （`outcome_mismatches=0, first_moves_mismatches=0`）。canonical 化の
  バグはここで必ず露見するはずの設計。
* **4点組 digest**: n=3,4,5 の SHA-256 が pinned 値と一致、
  `d4_perms=8` を全 n で確認（`quad_digest_mismatches=0,
  d4_perm_mismatches=0`）。
* **solver2 との cross-check（n=5）**: k=5,6,7,9 の outcome と
  first-moves リストが `n5_results.json` と一致（`crosscheck
  mismatches=0`）。ノード数は正規化により減少（例: k=7 が
  1,643,260 → 840,183 ノード、k=9 が 2,183,359 → 593,208）。
* **order 不変性（追加確認）**: `k=8` を `quaddeg`/`center`/`flex` の
  3 種の maker order で独立実行 → すべて `breaker`（ノード数は異なる）。
* `output/n5_canonical.json` は timing なし・**2 連続実行で同一 digest**:
  `b1bbf8f136a2bbde06be56a527a93eef3fccb5acdfa5b6be474025386623159c`

### k=8 の結果（`n=5, b=1, maxsec=1700`、driver 計画は 80M → 160M →
ordering 2種、非 limit で停止）

| order (maker) | maxtt | outcome | nodes | tt_entries | seconds |
|---|---:|---|---:|---:|---:|
| quaddeg（driver 実行） | 80M | **breaker** | 54,188,636 | 28,438,613 | 58.9 |
| center（追加確認） | 80M | **breaker** | 48,785,233 | 25,249,773 | 52.9 |
| flex（追加確認） | 80M | **breaker** | 18,923,301 | 10,251,289 | 35.5 |

最初の 1 本（quaddeg@80M）で証明が完了したため、160M・他 ordering の
driver 予定は順次スキップ（`k8_attempts` は 1 件）。試行2の
「30M/50M/80M plain key で limit」は、正規化で同一証明が **28.4M canonical
entries**（実質 8 倍圧縮）に収まったことを意味する。

### メモリ

* TT スロット = `uint64 key + uint8 val` = **9 bytes**、容量は
  `entries*10/7` 超の最小 2 冪（load 0.7 で grow）。
* 80M entries → 134,217,728 slots → **1.12 GiB steady / 1.69 GiB
  （rehash peak）**。実測の使用はこの範囲。
* 160M 予定分は capacity 268,435,456 slots → 2.25 GiB steady / 3.37 GiB
  peak で、本機（RAM 39.4 GiB、実行時 free ~15 GiB）なら安全な範囲。
  driver は `total>=8GiB && free>=4GiB` ガード付きで設計したが、
  80M で証明が完了したため **160M 実行は発生していない**。
* OOM リスクのある実行はしていない（最大は 80M の 1.69 GiB peak）。

### Reproduce

```sh
python run_n5_canonical.py   # solver3 を %TEMP% に build → 検証36セル → cross-check → k=8 → output/n5_canonical.json
```

所要 ~71 s。バイナリは `%TEMP%\mb_solver3.exe` のみ、リポジトリ内に
バイナリなし。

### 新規ファイルの hash（sha256、先頭 16 hex）

| file | sha256 (first 16) |
|---|---|
| `solver3/main.go` | `e13c31ef5a758314` |
| `solver3/go.mod` | `0eb2dc9e9a2eaac1` |
| `run_n5_canonical.py` | `d548c605fc1b6289` |
| `output/n5_canonical.json` | `b1bbf8f136a2bbde` |

`sha256(output/n5_canonical.json)` =
`b1bbf8f136a2bbde06be56a527a93eef3fccb5acdfa5b6be474025386623159c`

### 残っている問題（試行3時点）

* **`n=5, b=1` は完全解決**: `k*(5,1) = 7`（本節）。試行2の
  「`W(5,8,1)` 未解決」は本節で解消。
* `n=5` の `b=2,3` は未着手（retrograde でも DFS でも）。
  `b=3` では充填論法 `k + 3(k-1) > 25`（= `k >= 8`）が自明な Breaker
  （`K_5 = 9` による `k >= 10` も含む）だが、`k <= 7` の列は未計算。
* `n>=6` は未着手（`K_6` の census すら未実施）。

## n=5 試行4（b=2,3列）: `k*(5,2) = 6`・`k*(5,3) ∈ [5,6]`

試行3の D4 正規化 solver3 を**そのまま再利用**（`--b` は 15 まで対応済みのため
solver4 は不要）して、`n=5` の `b=2`・`b=3` 列を攻めた。新規は driver
`run_n5_b23.py` と `output/n5_b23_results.json` のみ。`solver/`・`solver2/`・
`solver3/`・既存 results は一切変更していない。

### 結果の要約

* **`k*(5,2) = 6`（厳密に確定）**: k=5,6 が Maker、k=7,8 が Breaker。
  単調性（Maker 勝は k について下方閉、Breaker 勝は上方閉）で列全体が閉じる
  （k=1..6 Maker / k>=7 Breaker）。
* **`k*(5,3) ∈ [5,6]`**: k=4,5 が Maker、k=7 が Breaker、**k=6 は 4 本の
  予算全部で `limit`**（未解決）。列の残りはこの 1 セルのみ
  （k<=5 Maker・k>=7 Breaker は単調性で確定）。
* 試行3 で確定済みの `k*(5,1) = 7` と合わせ、`n=5` の `b=1,2` 列は完全解決、
  `b=3` 列は k=6 のみ未決。

### 充填論法の検証（driver 内でコード計算、`trivial_breaker_bounds`）

ラウンドは「Maker 1 点 + Breaker `min(b, free)` 点」を消費する（solver3 の
Breaker 再帰は claimsLeft を 0 まで 1 点ずつ詰め、盤が埋まれば
`terminal()` が Breaker 与）。消費が強制されるので 25 点上の最も長い生存を
貪欲にsimulateした上限が全手順に効く:

* `b=2` → Maker 最大 **9** 石 → `k >= 10` は自明 Breaker。
* `b=3` → Maker 最大 **7** 石 → **`k >= 8` は自明 Breaker**（指示の
  理由づけと一致。`k = 7` は「完全埋め」到達時のみ成立するため自明ではない
  が、実際 k=7 は 0.14 s で Breaker 証明された）。

### 検証（`python run_n5_b23.py`、全項目 0 mismatch、exit 0）

* **36 セル完全一致**: `results.json` の全完成セル（n=3 全15 + n=4 全21）で
  `outcome` と `first_moves_winning` が逐語一致
  （`outcome_mismatches=0, first_moves_mismatches=0`）。
* **4点組 digest + D4 群**: n=3,4,5 の SHA-256 が pinned 値と一致、
  `d4_perms=8`（`quad_digest_mismatches=0, d4_perm_mismatches=0`）。
* **b=1 の回帰 cross-check**: n=5 k=5,6,7,9 が `n5_results.json` と
  outcome・first-moves とも一致（mismatch 0）。
* **solver2（plain DFS）による独立 cross-check**: 解決済み 7 セル中 6 セルが
  一致（b=2 k=5,6,8 / b=3 k=4,5,7）。残る b=2 k=7 は solver2 側が 80M TT で
  `limit` のため **skip（`matches=null`、一致扱いにしていない）**。
  disagreement = 0。
* **決定性**: driver を 2 回連続で全実行 → `output/n5_b23_results.json` は
  バイト単位で同一（timing フィールドは JSON に存在せず、秒数は stdout のみ）。

### セル別結果（seconds は driver 測定の subprocess wall、`--first-moves` 含む）

| b | k | outcome | 予算の試行（order@maxtt → outcome） | nodes | tt_entries | seconds |
|---|---:|---|---|---:|---:|---:|
| 2 | 5 | maker | quaddeg@80M → maker | 3,698,647 | 978,301 | 24.1 |
| 2 | 6 | maker | quaddeg@80M → maker | 21,374,548 | 5,128,828 | 121.0 |
| 2 | 7 | **breaker** | quaddeg@80M → limit → **quaddeg@160M → breaker** | 253,647,461 / **465,879,886** | 80,000,000 / **141,239,659** | 234.2 / **424.6** |
| 2 | 8 | breaker | quaddeg@80M → breaker | 281,286 | 239,737 | 0.3 |
| 3 | 4 | maker | quaddeg@80M → maker | 6,724,473 | 1,405,880 | 46.0 |
| 3 | 5 | maker | quaddeg@80M → maker | 34,064,550 | 5,641,786 | 182.2 |
| 3 | 6 | **limit** | quaddeg@80M → limit / quaddeg@160M → limit / flex@80M → limit / center@80M → limit | 352,592,308 / 715,277,889 / 418,036,042 / 391,629,863 | 80M / 160M / 80M / 80M | 304.3 / 618.4 / 491.3 / 334.5 |
| 3 | 7 | breaker | quaddeg@80M → breaker | 90,793 | 77,769 | 0.1 |

* 計画は試行3と同じ（quaddeg@80M → limit なら quaddeg@160M（RAM ガード付き）
  → limit なら flex@80M → center@80M、非 limit で停止、`maxsec=1700`）。
  160M は b=2 k=7 と b=3 k=6 の 2 セルで実際に実行（ガード通過）。
* b=3 k=6 のみ全予算で limit。160M でも 715M ノードまで進んだが TT が
  160M で満杯。次の手当ては 320M TT（steady 4.5 GiB / peak 6.8 GiB、
  本機 39.4 GiB なら可能）または D4 以上の対称性・別の手法。

### メモリ

* TT スロット 9 bytes、80M entries → 1.12 GiB steady / 1.69 GiB peak、
  160M entries → 2.25 GiB steady / **3.38 GiB peak**（実測はこの範囲）。
* RAM ガード（`total>=8GiB && free>=4GiB`）は 2 回とも通過。OOM リスク
  実行はなし（最大 3.38 GiB）。

### Reproduce

```sh
python run_n5_b23.py   # solver3/solver2 を %TEMP% に build → 検証36セル → b=1回帰 → 充填論法 → 8セル → solver2 cross-check → output/n5_b23_results.json
```

所要 ~48 分（検証 ~3 s + 8 セル ~27 min + solver2 cross-check ~2.5 min、
残りは k=7/k=6 の 160M 実行）。バイナリは
`%TEMP%\mb_solver3.exe`・`%TEMP%\mb_solver2.exe` のみ、リポジトリ内にバイナリなし。

### 新規ファイルの hash（sha256、先頭 16 hex）

| file | sha256 (first 16) |
|---|---|
| `run_n5_b23.py` | `e8def19df9e94313` |
| `output/n5_b23_results.json` | `30cae9799b113c9e` |

`sha256(output/n5_b23_results.json)` =
`30cae9799b113c9ea7fa8cd20546dc57636d52f28c05fed204356268132fc7f0`
（2 連続全実行で同一）

### 残っている問題（試行4時点）

* **`n=5, b=3, k=6` が唯一の未解決セル**: `k*(5,3) ∈ [5,6]`。4 予算
  （最大 160M TT / 715M ノード）で limit。
* `n=5` の `b=1,2` 列は完全解決（`k*(5,1)=7`, `k*(5,2)=6`）。
  試行3 の「b=2,3 未着手」は本節で解消（b=3 は k=6 のみ残存）。
* `n>=6` は未着手（`K_6` の census すら未実施）。

## n=5 試行5（320M再挑戦）: `W(5,6,3)` はなお未決

solver3（D4正規化DFS）のままで転置表を 320M エントリまで拡大して再挑戦した
（実行時空き RAM 約20GiB、320M TT のピーク約6.8GiBで安全圏）。

| 順序 | maxtt | 結果 | ノード | TT entries | 秒 |
|---|---|---|---:|---:|---:|
| quaddeg | 320M | limit | 1,512,151,191 | 320,000,000 | 1358.6 |
| flex | 320M | limit | 1,797,633,611 | 320,000,000 | 3591.3 |
| center | 320M | limit | 1,662,599,567 | 320,000,000 | 1510.7 |
| quaddeg | 640M | limit | 3,169,853,149 | 640,000,000 | 4506.6 |
| flex | 640M | **breaker** | 2,546,063,524 | 440,673,844 | 7827.2 |
| center | 640M | **breaker** | 2,970,089,499 | 564,490,681 | 2864.2 |

quaddeg@640M は上限に達したが、flex と center の両順序が上限未満
（440M／564Mエントリ）で完走して Breaker勝ちとなり、順序非依存に
`W(5,6,3) = Breaker` が確定した。よって **k\*(5,3) = 5** であり、
n=5 の b=1,2,3 列はすべて決着した（`output/mb640_record.json` 参照）。
