# W86: W84 予測 P3（漸近定数）・P5（mod 8 非依存）の検証

- 日付: 2026-12-17
- 作業場所: full clone（カレントディレクトリ）
- 必読:
  - `research/log/2026-12-17-c2-mod4-mechanism-omp.md`（W84。キャリー境界
    `(2k+1)² ≥ 3p`（p≡3）/ `(2k+1)² ≥ p`（p≡1）、予測 P3/P5）
  - `research/log/2026-12-17-c2-mod4-restriction-omp.md`（W81。K1_contig 走査法）
  - `research/log/2026-12-06-c1-c2-window-conjectures-omp.md`（W57。テンプレート・K1_contig）
- 実験ディレクトリ:
  `research/experiments/w86-c2-prediction-test-omp-20261217/`
  - `measure_w86.py`: W57 互換パイプライン（`w57 lib` の CNF、Cadical195、
    `solve_limited`、`conf_budget(10)`、k=4 から連続 UNSAT を数える）
  - `forbidden_edges_fast.cpp`, `forbidden_edges_opt.cpp`: 禁止辺列挙器
    （`forbidden_edges_opt` は `fast` の高速化版で、論理的に同一:
    `i<j<k<l`、`i+j+k+l≡0 mod p`、整数 `det4==0`）
  - `edges/edges_{2609,2621,2659,2663,8009,8011}.txt`
  - `logs/`
- 領収書 JSON:
  `research/experiments/cross-prime-k-window-20261118/output/`
  - `w86_k1_scan_{2609,2621,2659,2663,8009,8011}_w57.json`（各素数の実測）
  - `w86_prediction_test_omp.json`（集約・判定）

数値の区別: **実測** = 本ラウンドで保存した領収書の値、
**推定** = 実測からの外挿、**予想** = 機構からの見込み。
予算走査の UNKNOWN は UNSAT とも SAT とも解釈しない。

## 0. 要旨（結論を先に）

1. **P5（mod 8 非依存）は支持された（実測、4 類すべて）。**
   mod 8 の 4 類 1,3,5,7 をそれぞれ 1 個以上の新規素数で実測した:
   - mod 8 = 1: p=2609, 8009（mod 4 = 1）
   - mod 8 = 5: p=2621（mod 4 = 1）
   - mod 8 = 3: p=2659, 8011（mod 4 = 3）
   - mod 8 = 7: p=2663（mod 4 = 3）
   `K1_contig/√p` は mod 4 で 0.49 前後（mod 4 = 1）と 0.85–0.86（mod 4 = 3）に
   分かれ、mod 8 内の差は整数丸め・有限サイズ補正の範囲に収まる。
   mod 8 で系統的に割れる徴候はない。
2. **P3（漸近定数）は 8000 帯の実測 2 点で支持された（実測）。**
   - p=8009（≡1 mod 4）: `K1_contig=44`、`K1_contig/√p=0.491658`
     （目標 1/2 = 0.5）。
   - p=8011（≡3 mod 4）: `K1_contig=77`、`K1_contig/√p=0.860295`
     （目標 √3/2 ≈ 0.866025）。
   両点とも境界式の予測 `k*=45`, `k*=78` と一致し、`K1_contig = k*−1`。
   ただし大きい p の点数は 2 点のみで、12000 帯は未測定（UNKNOWN）。
3. **SAT は 0 件。** 全 6 素数の走査で、最初の非 UNSAT はすべて
   `UNKNOWN`（10 conflict 予算切れ、conf=10–14）。SAT は出ていない。
4. **P4（整数境界式）も 8009/8011 で一致**: 8009 は `89²=7921 < 8009 ≤ 91²=8281`
   で k*=45、8011 は `155²=24025 < 3·8011=24033 ≤ 157²=24649` で k*=78。

## 1. 走査プロトコル（全素数共通、実測）

- 辺生成: `forbidden_edges`（`fast` または `opt`、論理同一）で
  `edges/edges_{p}.txt` を作成し、`LC_ALL=C sort` で整列。
- CNF: W57 `lib.base_clauses` と同一の前処理（t=0 と対 {d, p−d} を除き、
  高さ v=min(t,p−t) の符号リテラル集合へ変換、重複除去）を
  `measure_w86.py` の `base_from_file` でストリーミング構築。
  `cnf_for_d(base, d)` で `d=h−k` を消去。
- ソルバ: pysat 1.9.dev27 の `Cadical195`、`solve_limited()`、
  `s.conf_budget(10)`、Python 3.12.3。
- `K1_contig` の定義: k=4 から上の連続 UNSAT の最後の k。
  最初の非 UNSAT（`UNKNOWN` または `SAT`）で走査を停止。
- テンプレート照合: W84 `local_window.compare` により、予測 `k*−1` と `k*`
  で局所窓の節集合がテンプレート `F(k,⌊(k+4)/3⌋)` と一致するかを検査。

p=8009, 8011 の辺ファイルは同実験ディレクトリに前段の部分実行で生成済みのものを
使用した（ログ `logs/gen_8009_8011_opt.log`: 03:54–04:03 UTC、
sha256 は下表）。本ラウンドではその辺ファイルから CNF 構築と走査を行った。
p=2609, 2621, 2659, 2663 は `logs/measure_small.log` の実測をそのまま用いた。

## 2. P5: mod 8 各類の実測（実測）

| p | mod 4 | mod 8 | √p | 予測 k* | 実測 K1_contig | K1_contig/√p | 最初の非 UNSAT | 辺数 | base 節数 | 走査時間 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2609 | 1 | 1 | 51.0784 | 26 | 25 | 0.489444 | k=26 UNKNOWN (conf=10) | 874,203 | 24,647 | 8.69 s |
| 2621 | 1 | 5 | 51.1957 | 26 | 25 | 0.488322 | k=26 UNKNOWN (conf=11) | 882,525 | 25,130 | 8.51 s |
| 2659 | 3 | 3 | 51.5655 | 45 | 44 | 0.853284 | k=45 UNKNOWN (conf=10) | 920,486 | 38,030 | 21.89 s |
| 2663 | 3 | 7 | 51.6043 | 45 | 44 | 0.852643 | k=45 UNKNOWN (conf=12) | 924,508 | 39,393 | 11.62 s |
| 8009 | 1 | 1 | 89.4930 | 45 | 44 | 0.491658 | k=45 UNKNOWN (conf=14) | 8,149,427 | 135,421 | 103.6 s |
| 8011 | 3 | 3 | 89.5042 | 78 | 77 | 0.860295 | k=78 UNKNOWN (conf=10) | 8,213,889 | 195,879 | 120.5 s |

- 全 6 点で `K1_contig = 予測 k* − 1`（実測）、`k*−1` でテンプレート一致
  （`only_actual=0, only_model=0`）、`k*` で不一致（`only_actual=0, only_model=2` または 4）。
- 走査中の status 内訳:
  2609/2621/2659/2663 はそれぞれ最初の非 UNSAT まで（各 1 件 UNKNOWN、
  残りは UNSAT）。8009 は k=4..44 の 41 件 UNSAT + k=45 の UNKNOWN 1 件。8011 は
  k=4..77 の 74 件 UNSAT + k=78 の UNKNOWN 1 件。SAT は 0 件。
- mod 4 内での mod 8 による差:
  - mod 4 = 1（mod 8 = 1 対 5）: 2609（0.489444）対 2621（0.488322）、
    差 ≈0.0011。同率の別帯では 8009（0.491658）が mod 8 = 1 で、
    2621 との差 ≈0.0033 は √p の差（51.2 対 89.5）による有限サイズ補正
    `−1/(2√p)` の差（≈0.0042）と整合する。**系統的な mod 8 差は見えない。**
  - mod 4 = 3（mod 8 = 3 対 7）: 2659（0.853284, mod 8=3）対 2663
    （0.852643, mod 8=7）、差 ≈0.0006。8011（0.860295, mod 8=3）は
    より大きい p で 2659 より上げており、mod 8=7 との比較点はまだ小さい。
    少なくとも 2659/2663 の同規模比較で差は無視できる。
- 判定: **P5 は支持（反証なし）**。ただし各類の点数は 1–2 点で、
  統計的検定ではなく反例不在の確認である（[実測] の範囲）。
  mod 8 で割れるなら p≡1 対 p≡5、または p≡3 対 p≡7 の同規模対で
  0.01 以上の差が出るはずだが、観測差は最大 0.0011（同規模）にとどまる。

## 3. P3: 漸近定数の検証（実測）

W84 の境界式 `k*(p)=min{k:(2k+1)²≥f·p}`（f=3 if p≡3 mod 4, f=1 if p≡1 mod 4）から

- p≡1: `k*/√p ≈ 1/2`、`K1_contig/√p = (k*−1)/√p ≈ 1/2 − 1/(2√p)`
- p≡3: `k*/√p ≈ √3/2 ≈ 0.866025`、`K1_contig/√p ≈ √3/2 − 1/(2√p)`

| p | mod 4 | 実測 K1_contig | 実測 K1/√p | 目標定数 | 有限サイズ補正込みの予測 `(k*−1)/√p` | 差（実測−補正予測） |
|---|---|---|---|---|---|---|
| 8009 | 1 | 44 | 0.491658 | 0.5 | 44/√8009 = 0.491658 | 0 |
| 8011 | 3 | 77 | 0.860295 | 0.866025 | 77/√8011 = 0.860295 | 0 |

- 実測値は `K1_contig = k*−1` の整数式と厳密に一致する（[実測]）。
  目標定数との差（p=8009: −0.0083、p=8011: −0.0057）は主に
  `−1/√p`（p≈8000 で ≈0.011）の補正項で説明でき、p とともに縮む。
- 既存の W84/W81 の 2000–4000 帯と合わせた推移:
  - p≡1: p=2017 (k*=22, 0.475–0.49 帯)、2609 (0.4894)、2621 (0.4883)、
    3037 (0.4899)、4001/3001 (0.475–0.490)、8009 (0.4917)。
    0.5 には戻らず、補正予測の線上で単調に近づく。
  - p≡3: p=2659 (0.8533)、2663 (0.8526)、3011 (0.8565)、3163 (0.8535)、
    3371 (0.8440)、8011 (0.8603)。√3/2 へ近づく。
- 判定: **P3 は方向・値とも支持（実測 2 点、うち 8000 帯 2 点）**。
  ただし「→ 1/2」「→ √3/2」の極限そのものは有限 p の実測では証明できず、
  ここで示せたのは 8009/8011 が境界式の予測値とずれないこと（[実測]）と、
  10000 帯以上が未測定（UNKNOWN）であること。

## 4. テンプレート照合の詳細（実測）

| p | 予測 k* | k*−1 の一致 | k* の不一致内容 |
|---|---|---|---|
| 2609 | 26 | ✓ (`n_actual=n_model=134`) | `n_actual=186, n_model=190, only_model=4` |
| 2621 | 26 | ✓ (`134=134`) | `186` 対 `190`, `only_model=4` |
| 2659 | 45 | ✓ (`824=824`) | `820` 対 `822`, `only_model=2` |
| 2663 | 45 | ✓ (`824=824`) | `820` 対 `822`, `only_model=2` |
| 8009 | 45 | ✓ (`824=824`) | `820` 対 `822`, `only_model=2` |
| 8011 | 78 | ✓ (`4126=4126`) | `4122` 対 `4124`, `only_model=2` |

すべて `only_actual=0`（実 CNF 側に余分な節はない）。W84 の向きと同一。

## 5. 領収書（コマンド・出力・ハッシュ）

- 辺生成ログ（p=8009, 8011、前段部分実行）:
  `logs/gen_8009_8011_opt.log`:
  ```
  == p=8009 start 03:54:58
  8149427 edges/edges_8009.txt
  f506cd0525ccbe89ce4bccf9e968611a28615e8cf14e46994bfda146c8617fd4  edges/edges_8009.txt
  == p=8009 done 03:58:48
  == p=8011 start 03:58:48
  8213889 edges/edges_8011.txt
  5822e1fe6f8f9818b4a96bdc7d6ca2eacbdbecb3bf87faa93fe3c650456dc65d  edges/edges_8011.txt
  == p=8011 done 04:03:36
  ```
- 走査（本ラウンド）:
  ```sh
  .venv/bin/python research/experiments/w86-c2-prediction-test-omp-20261217/measure_w86.py 8009,8011 \
    > research/experiments/w86-c2-prediction-test-omp-20261217/logs/measure_ours.log
  ```
  出力:
  ```
  p=8009 mod4=1 mod8=1 K1_contig=44 ratio=0.491658 break=45(UNKNOWN,conf=14) tpl_match_prev=True tpl_match_at=False base=159.11s scan=103.6s
  p=8011 mod4=3 mod8=3 K1_contig=77 ratio=0.860295 break=78(UNKNOWN,conf=10) tpl_match_prev=True tpl_match_at=False base=98.87s scan=120.5s
  ```
  `w86_k1_scan_8009_w57.json`: start 04:07:46 UTC / end 04:12:13 UTC（合計 262.71 s）、
  `w86_k1_scan_8011_w57.json`: start 04:12:13 UTC / end 04:15:58 UTC（合計 219.37 s）。
- 小素数 4 点の走査ログ: `logs/measure_small.log`
  ```
  p=2609 mod4=1 mod8=1 K1_contig=25 ratio=0.489444 break=26(UNKNOWN,conf=10) tpl_match_prev=True tpl_match_at=False base=16.11s scan=8.69s
  p=2621 mod4=1 mod8=5 K1_contig=25 ratio=0.488322 break=26(UNKNOWN,conf=11) tpl_match_prev=True tpl_match_at=False base=12.6s scan=8.51s
  p=2659 mod4=3 mod8=3 K1_contig=44 ratio=0.853284 break=45(UNKNOWN,conf=10) tpl_match_prev=True tpl_match_at=False base=16.6s scan=21.89s
  p=2663 mod4=3 mod8=7 K1_contig=44 ratio=0.852643 break=45(UNKNOWN,conf=12) tpl_match_prev=True tpl_match_at=False base=9.77s scan=11.62s
  ```
- 集約 JSON: `w86_prediction_test_omp.json`（`p5.measurements` に 6 点、
  `p3.measured` に 8009/8011、`sat_events: []`）。
- 環境: Python 3.12.3、pysat 1.9.dev27、Cadical195、整数 det4 は 64-bit。
  8009/8011 の CNF 構築は Python の base 集合構築に 100–160 s、
  走査に 100–120 s。並行実行中の他ジョブのため壁時計は CPU 時間より長い。

## 6. 限界・UNKNOWN

- **証明済み**: なし（本作業は計算検証のみ）。
- **実測**: §2 の 6 素数の `K1_contig`、最初の非 UNSAT の status/conflicts、
  テンプレート照合、k=4.. の UNSAT 連続数、辺ファイル数と sha256。
  SAT は 0 件。
- **推定**: 有限サイズ補正 `−1/(2√p)` による漸近推移の解釈。
- **予想**: P3 の極限定数 1/2・√3/2 と P5 の全称（mod 8 非依存）。
  本作業は 8000 帯の 2 点と 2600 帯の 4 点で反例なしを示しただけ。
- **UNKNOWN**:
  - 各走査の最初の非 UNSAT は 10-conflict 予算切れの UNKNOWN であり、
    UNSAT でも SAT でもない。
  - p=8009 k=45、p=8011 k=78、p=2609/2621 k=26、p=2659/2663 k=45 の
    真の status は UNKNOWN。
  - p=5003, 5009, 10007, 10009（12000 帯含む）は未測定（UNKNOWN）。
    予測のみ: 5003→K1=60 (0.848), 5009→34 (0.480), 10007→86 (0.860),
    10009→49 (0.490)。実測ではない。
  - 8009/8011 の辺ファイルは `forbidden_edges_opt` で生成された
    （`fast` との byte 一致検証は p=3011 のみで、8009/8011 では未実施。
    ただしロジックは同一の det4 判定）。

## 7. 結論

- **P5 判定: 支持（実測、4/4 の mod 8 類）**。mod 8 = 1,3,5,7 のすべてで
  `K1_contig/√p` を実測し、分裂は mod 4 に従い mod 8 には依らない。
  同規模比較での mod 8 差は 0.0011 以下（整数丸め・有限サイズ補正の範囲）。
  反例なし（点数は各類 1–2 点なので確定的証明ではない）。
- **P3 判定: 支持（実測、8000 帯 2 点）**。目標定数への接近を実測で確認:
  - p=8009（≡1 mod 4）: K1_contig/√p = 0.491658 → 1/2
  - p=8011（≡3 mod 4）: K1_contig/√p = 0.860295 → √3/2 ≈ 0.866025
  12000 帯および 10007/10009 は UNKNOWN。
- **SAT 件数: 0**（最初の非 UNSAT はすべて UNKNOWN）。
- **各素数の K1_contig（実測）**:
  - p=2609 → 25（mod 8=1）
  - p=2621 → 25（mod 8=5）
  - p=2659 → 44（mod 8=3）
  - p=2663 → 44（mod 8=7）
  - p=8009 → 44（mod 8=1）
  - p=8011 → 77（mod 8=3）
- 全 6 点で `K1_contig = k*(p) − 1`（P4 の整数境界式と一致）。

（完）
