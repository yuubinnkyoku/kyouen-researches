# W62: C2 の未テスト素数 p=2371, 3001, 4001 の K1 実測

- 日付: 2026-12-17
- 作業場所: full clone（カレントディレクトリ）
- 必読資料:
  - `research/log/2026-12-06-c1-c2-window-conjectures-omp.md`（W57。K1_contig の定義、既存6素数の K1/√p=0.842–0.855、§6-4 の未テスト素数）
  - `research/log/2026-11-18-cross-prime-conjectures-omp.md`（W47 §8。C2 の定義と反証手順 (c)）
- 本作業の実装・出力:
  - `research/experiments/w62-untested-primes-omp-20261206/`（生成器・測定スクリプト・境界求解）
  - `research/experiments/cross-prime-k-window-20261118/output/w62_k1_scan_{2003,2371,3001,4001}_w57.json`
  - `research/experiments/cross-prime-k-window-20261118/output/w62_c2_untested_final.json`（本稿の集約領収書）
  - 既存の `w62_k1_receipt.json` は `s.conf_budget = 10` の属性代入で予算が実際には適用されておらず、p=2371 の K1_contig=43 を記録している。本稿の強制予算版とは定義が異なるため、本稿では用いない（下記 §2 の注記）。

## 0. 要旨（結論を先に）

1. **手順の再現**: 既存素数 p=2003 を同じ生成器・同じ CNF・10-conflict 予算で再測定し、
   `K1_contig=38`, `K1_contig/√p=0.8491` を得た。W57 §4.2 の 38 / 0.849 と一致する。
2. **p=2371（≡3 mod 4）**: `K1_contig=41`, `41/√2371=0.8420`。
   0.80√p=38.95、0.90√p=43.82 なので **C2 の範囲内**。
   なお k=42, 43 は予算外（13, 12 conflicts）の完全求解で UNSAT、k=44 は SAT（証人検証済み）。
   予算・テンプレート基準の窓上端は 41、予算外の full-UNSAT 上端は 43（43/√2371=0.8831）。
   どちらも C2 の範囲内であり、p=2371 は C2 の支持例になる。
3. **p=3001（≡1 mod 4）**: `K1_contig=26`, `26/√3001=0.4746`。
   0.80√p=43.83 を大きく下回り、**C2 の範囲外**。
   k=27 は Cadical195 と Kissat404 の独立完全求解で SAT、証人検証 `witness_ok=True`。
   したがって p=3001 の窓上端は UNKNOWN ではなく、実測で確定した 26 である。
4. **p=4001（≡1 mod 4）**: 10-conflict 予算内の連続安価 UNSAT は k=4..31。
   `K1_contig=31`, `31/√4001=0.4901` で **C2 の範囲外**（0.80√p=50.60）。
   k=32 は予算外の完全求解でも 240 秒で UNKNOWN、かつテンプレートの最初の不一致点でもある。
   予算・テンプレート基準の窓上端は 31 で確定するが、**予算外の full-CNF 上端（k≥32）は UNKNOWN** であり、推定で埋めない。
5. **C2 の判定**: W47 §8 C2(c) の反証手順は「K1/√p が [0.78, 0.92] の外に出る素数が 2 個以上なら反証」である。
   新規3素数のうち p=3001（0.4746）と p=4001（0.4901）の 2 個が外に出た。
   したがって **p≥2000 と無条件に主張した C2 は反証された**。
   ただし 2 個の反例はいずれも p≡1 mod 4 であり、既存6素数と p=2371 はすべて p≡3 mod 4 で範囲内である。
   「p≡3 mod 4 に限る」という暗黙の制限を置けば、今回の p=3 mod 4 の追加データ（p=2371）は C2 を支持する。
   この mod 4 依存性は観測事実であり、機構の証明ではない（§5 の限界）。

## 1. データ・手順（既存素数と一致していることの確認）

### 1.1 生成器と edge データ

W57/W47 と同じ生成器 `forbidden_edges.cpp` を用いた。整数演算で `det4 == 0` を厳密に判定し、
`sum(t) == 0` の四重対を列挙する（`t` は modular parabola `y=i² mod p` のパラメータ）。

- コンパイル: `g++ -O2 -std=c++17 forbidden_edges.cpp -o forbidden_edges`
- 生成: `./forbidden_edges <p> > edges/edges_<p>.txt`
- バイナリ md5: `853ce6fce956ece17ca52e383d930e93`

新規3素数の edge ファイルは、別プロセスで再生成したファイルと md5/sha256 が一致した。

| p | lines | md5 | sha256（先頭/末尾） | 生成 wall |
|---|---|---|---|---|
| 2371 | 730286 | `b5cc7fc4031ac79b68c21df21bf5ba7e` | `215afc04…422c915` | 175 s |
| 3001 | 1153354 | `43bb3852789c73c4b06e458256b14559` | `2f7a4ef9…866b2559` | 234 s |
| 4001 | 2043430 | `375d4654c67a4153f8feb62311506509` | `e2b83167…42523be` | 555 s |

wall は再生成ログ `edges/verify/fresh_{2371,3001,4001}_omp.log` の値（負荷状況で変動する）。
再生成ファイルは `edges/regen2/` に残っており、上記 canonical ファイルとハッシュ一致する。
また、同じ生成器で p=2003 と p=2207 を作り直すと、W57 が実際に使った入力ファイルと
バイト単位（sha256/md5）で一致した。したがって「既存素数と同じ生成器・同じ手順」である。

### 1.2 CNF と求解条件

- CNF: W57 の `lib.base_clauses` + `lib.cnf_for_d`、`d = h - k`、`h = (p-1)/2`。
- これは `parabola_half_bound.clauses_for_pair(p, edges, d)` と同一の節集合である
  （`w62_clause_equivalence.json`, `w62_fast_clause_equivalence.json` でハッシュ一致を確認済み）。
- solver: pysat 1.9.dev27 `Cadical195`、`solve_limited()`、`s.conf_budget(10)`（メソッド呼び出しで実際に予算を設定）。
- 走査範囲: `k=0..min(120, h-1)`。
- 実行コマンド:
  ```sh
  .venv/bin/python research/experiments/w62-untested-primes-omp-20261206/w62_measure_w57.py 2003,2371,3001,4001
  ```
- 定義:
  - `K1_max`: 10-conflict 予算内で UNSAT になった k の最大値（UNKNOWN は数えない）。
  - `K1_contig`: k=4 から連続して予算内 UNSAT である最後の k。最初の非 UNSAT（UNKNOWN または SAT）で止める。
  - `K1_templ`: 実 CNF の上端窓が p 非依存テンプレート `F(k, floor((k+4)/3))` と一致する最後の k（k≥20 で検査）。
  - W57 §4.1 の `K1_contig` は「k=4 から連続する UNSAT の上端」で、W57 は実装上、テンプレート不一致や
    予算外の点で止めている（例: 2207 の k=41 は full CNF では UNSAT だが conf=67 で K1 に含めない）。
    本稿も同じ運用で、`K1_contig = min(first non-UNSAT - 1, K1_templ)` としている。

## 2. 手順の再現（既存素数 p=2003）

| p | K1_max（予算走査） | K1_contig | K1_templ | 連続/√p | 最初の非 UNSAT | テンプレート不一致 | 走査 wall |
|---|---|---|---|---|---|---|---|
| 2003 | 40（注） | **38** | 38 | **0.8491** | k=39 UNKNOWN (conf=11) | k=39 | 20.61 s |

- W57 の表では p=2003 は `K1_contig=38`, `38/√2003=0.849`。本再測定は同じ値で、手順は一致している。
- 注: 我々の予算走査では k=40 が 11 conflicts で UNSAT と出る（CaDiCaL が予算をわずかに超えて返すため）。
  W57 はこれを安価と数えず K1_max=38 としている。`K1_contig` は両者とも 38 で変わらない。
  W57 自身も「conf は最大 10 の予算でも 11–13 まで数えることがある」と注記しており、この差は定義の揺れの範囲である。
- 走査 JSON: `w62_k1_scan_2003_w57.json`。

## 3. 新規3素数の実測結果

| p | p mod 4 | √p | K1_max | K1_contig | K1_templ | K1_contig/√p | 0.80√p | 0.90√p | C2 範囲内？ |
|---|---|---|---|---|---|---|---|---|---|
| 2371 | 3 | 48.6929 | 41 | **41** | 41 | **0.8420** | 38.95 | 43.82 | **YES** |
| 3001 | 1 | 54.7814 | 26 | **26** | 26 | **0.4746** | 43.83 | 49.30 | **NO（小さい）** |
| 4001 | 1 | 63.2535 | 31 | **31** | 31 | **0.4901** | 50.60 | 56.93 | **NO（小さい）** |

各素数の詳細:

- **p=2371**（`w62_k1_scan_2371_w57.json`）
  - k=4..41 が予算内 UNSAT、k=42 が UNKNOWN（10 conflicts）で連続安価窓は 41 で止まる。
  - テンプレートは k=41 まで一致、k=42 で最初の不一致（actual 670 節 vs model 672 節、差 2）。
  - 予算外の完全求解では k=42 UNSAT（13 conflicts, 65 行）、k=43 UNSAT（12 conflicts, 63 行）、
    k=44 SAT（4931 conflicts, 証人 `witness_ok=True`）。
  - したがって W57 運用の `K1_contig` は **41 (0.8420)**。参考として予算外の full-UNSAT 上端は 43 (0.8831)。
    どちらも C2 の範囲内なので、C2 の判定は変わらない。
  - 走査 wall: scan 57.82 s、edges load 5.70 s、base 構築 7.58 s、template 10.19 s、合計 81.29 s。
- **p=3001**（`w62_k1_scan_3001_w57.json`）
  - k=4..26 が予算内 UNSAT（4–6 conflicts）、k=27 は予算内 UNKNOWN（16 conflicts、テンプレートも k=27 で不一致）。
  - 完全求解での k=27 は **SAT**:
    - Cadical195: 406048 conflicts、189.71 s、証人検証 `witness_ok=True`、節集合一致も確認
      （`runs/w62_3001_k27_complete_validation.json`）。
    - Kissat404: 192.7 s、証人検証 `witness_ok=True`（`w62_boundary_3001_k27_kissat_omp.json`）。
  - よって窓上端は UNKNOWN ではなく、**K1_contig=26 (0.4746)** で確定。C2 の範囲外。
  - 走査 wall: scan 43.02 s、edges load 10.31 s、base 11.68 s、template 2.21 s、合計 67.22 s。
- **p=4001**（`w62_k1_scan_4001_w57.json`）
  - k=4..31 が予算内 UNSAT（4–6 conflicts）、k=32 は UNKNOWN（11 conflicts）で窓は 31 で止まる。
  - テンプレートは k=31 まで一致、k=32 で最初の不一致（actual 332 節 vs model 336 節、差 4）。
  - 予算外の k=32 完全求解は 240 秒の wall timeout で **UNKNOWN**（`w62_boundary_timeouts_omp.json` に記録）。
    これは UNSAT の証拠ではなく、0.80√4001=50.60 に届く可能性の証拠でもない。
  - 予算・テンプレート基準の `K1_contig` は **31 (0.4901)**。ただし full-CNF の上端（k≥32）は UNKNOWN であり、
    その値は確定していない。本稿では推定で埋めない。
  - 走査 wall: scan 101.11 s、edges load 18.59 s、base 25.49 s、template 5.70 s、合計 150.89 s。

## 4. 既存6素数と合わせた表

既存6素数の K1_contig は W57 §4.2 の実測値（本作業では p=2003 のみ再現確認）。

| p | p mod 4 | √p | K1_contig | K1_contig/√p | 0.80√p | 0.90√p | 判定 | 出典 |
|---|---|---|---|---|---|---|---|---|
| 2003 | 3 | 44.7549 | 38 | 0.8491 | 35.80 | 40.28 | 範囲内 | W57 + 本再現 |
| 2011 | 3 | 44.8442 | 38 | 0.8474 | 35.88 | 40.36 | 範囲内 | W57 |
| 2207 | 3 | 46.9787 | 40 | 0.8514 | 37.58 | 42.28 | 範囲内 | W57 |
| 2371 | 3 | 48.6929 | 41 | 0.8420 | 38.95 | 43.82 | **範囲内** | 本作業 |
| 2531 | 3 | 50.3090 | 43 | 0.8547 | 40.25 | 45.28 | 範囲内 | W57 |
| 2647 | 3 | 51.4490 | 44 | 0.8552 | 41.16 | 46.30 | 範囲内 | W57 |
| 3001 | 1 | 54.7814 | 26 | 0.4746 | 43.83 | 49.30 | **範囲外** | 本作業 |
| 3251 | 3 | 57.0175 | 48 | 0.8418 | 45.61 | 51.32 | 範囲内 | W57 |
| 4001 | 1 | 63.2535 | 31 | 0.4901 | 50.60 | 56.93 | **範囲外** | 本作業 |

W47 §8 C2(c) の反証バンド `[0.78, 0.92]` で見ても、p=3001（0.4746）と p=4001（0.4901）の 2 個が外れる。
したがって **C2 を p≥2000 の無条件命題として読むと反証**である。

## 5. 限界・解釈（実測 / 推定 / 予想の区別）

1. **実測**: 上記の K1_contig、K1_templ、境界の SAT/UNSAT、辺のハッシュ、wall 時間はすべて実行記録に基づく。
2. **UNKNOWN の扱い**: p=4001 の k=32 は完全求解でも UNKNOWN。UNSAT の証拠ではない。
   予算走査での k=32..120 の UNKNOWN も同様。予算 10 を超えたことは「高コスト」の観測であって UNSAT の証明ではない。
3. **p=2371 の 41 と 43**: 予算・テンプレート基準では 41、予算外の full-UNSAT 上端は 43。
   本稿の C2 判定は W57 の運用（テンプレート/予算で止める）に合わせて 41 を主値とし、43 を参考値として併記した。
   どちらも 0.80–0.90 の範囲内なので、C2 の支持/反証の結論には影響しない。
4. **p mod 4 の観測**: 範囲外の 2 素数はともに p≡1 mod 4。既存6素数と p=2371 はすべて p≡3 mod 4。
   これは「C2 が p≡3 mod 4 では成立し、p≡1 mod 4 では別の定数則になる」可能性を示すが、
   機構の証明ではない（[推定]）。今回のデータだけから p mod 4 が原因だと断定しない。
5. **テンプレートの限界**: テンプレート `F(k, floor((k+4)/3))` の一致は k≥20 で検査している。
   k<20 は小さい例外があり、K1_templ の判定には使っていない（K1_contig の連続 UNSAT 判定は k=4 から行う）。
6. **ソルバ差**: W57 の元スクリプトは `s.conf_budget = 10` の属性代入で予算が実質未適用だった。
   本稿はメソッド呼び出しで予算を強制した。p=2003 の K1_contig=38 が一致することで手順の等価性を確認したが、
   conflicts の絶対値はソルバ実装依存であり、素数間の絶対比較には使わない。

## 6. 領収書（コマンド・予算・wall）

- edge 生成（同一生成器の再生成。p ごとに実行）
  ```sh
  g++ -O2 -std=c++17 forbidden_edges.cpp -o forbidden_edges
  ./forbidden_edges 2371 > edges/edges_2371.txt   # 175 s, 730286 lines
  ./forbidden_edges 3001 > edges/edges_3001.txt   # 234 s, 1153354 lines
  ./forbidden_edges 4001 > edges/edges_4001.txt   # 555 s, 2043430 lines
  ```
  再生成の詳細ログ: `w62-untested-primes-omp-20261206/edges/verify/fresh_{2371,3001,4001}_omp.log`。
- K1 走査（10-conflict 予算、k=0..120）
  ```sh
  .venv/bin/python research/experiments/w62-untested-primes-omp-20261206/w62_measure_w57.py 2003,2371,3001,4001
  ```
  | p | 走査 wall (s) | total wall (s) | 出力 |
  |---|---|---|---|
  | 2003 | 20.61 | 38.39 | `w62_k1_scan_2003_w57.json` |
  | 2371 | 57.82 | 81.29 | `w62_k1_scan_2371_w57.json` |
  | 3001 | 43.02 | 67.22 | `w62_k1_scan_3001_w57.json` |
  | 4001 | 101.11 | 150.89 | `w62_k1_scan_4001_w57.json` |
- 境界の完全求解（予算なし、wall timeout 付き）
  ```sh
  .venv/bin/python research/experiments/w62-untested-primes-omp-20261206/w62_boundary_fresh.py 2371 42 Cadical195 60 <out>
  .venv/bin/python research/experiments/w62-untested-primes-omp-20261206/w62_boundary_fresh.py 2371 43 Cadical195 60 <out>
  .venv/bin/python research/experiments/w62-untested-primes-omp-20261206/w62_boundary_fresh.py 2371 44 Cadical195 60 <out>
  ```
  - p=2371: k=42 UNSAT（13 conflicts, 65 行, 0.18 s）、k=43 UNSAT（12 conflicts, 63 行, 0.14 s）、
    k=44 SAT（4931 conflicts, 0.62 s, `witness_ok=True`）。
  - p=3001: k=27 SAT（Cadical195 189.71 s / 406048 conflicts、Kissat404 192.70 s、両方 `witness_ok=True`）。
  - p=4001: k=32 は 240 s で UNKNOWN（完走せず）。`w62_boundary_timeouts_omp.json` に記録。
- 集約領収書: `research/experiments/cross-prime-k-window-20261118/output/w62_c2_untested_final.json`。
- 節集合の等価性: `w62_clause_equivalence.json`、`w62_fast_clause_equivalence.json`（canonical CNF と一致）。
- 環境: python 3.12.3、pysat 1.9.dev27、Cadical195。マシンは同時に他の探索ジョブが走っており、
  edge 生成・走査の wall 時間は負荷の影響を受ける（同じコードで再実行すれば値は変わりうる）。

## 7. 結論

| p | K1_contig（実測） | K1_contig/√p | C2（0.80–0.90√p） |
|---|---|---|---|
| 2371 | **41** | **0.8420** | **範囲内** |
| 3001 | **26** | **0.4746** | **範囲外（下側）** |
| 4001 | **31** | **0.4901** | **範囲外（下側）** |

- p=2371 は C2 の範囲内。p=3001 と p=4001 は範囲外で、
  W47 C2(c) の反証条件（2 個以上が [0.78,0.92] の外）を満たす。
  よって **C2 の文字通りの p≥2000 全称命題は反証**。
- ただし p=3001, 4001 は p≡1 mod 4 であり、p≡3 mod 4 に制限した C2 は
  既存6素数 + p=2371 の 7 点で支持される（この制限の必然性は未証明、[推定]）。
- p=4001 の full-CNF 上端（k≥32）は UNKNOWN のままであり、UNSAT/予算の証拠と混同しない。
  予算・テンプレート基準の窓上端 31 は確定している。

（完）
