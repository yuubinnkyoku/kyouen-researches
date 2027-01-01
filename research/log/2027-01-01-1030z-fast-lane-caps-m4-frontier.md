# 2027-01-01 0930z fast lane (cont) — caps m=4 row: Census FRONTIER-CENSUS (K8439)

## セッション概要

- 0930z fast lane セッションの続き (第4出版)。第1〜3成果
  (T11-EXACT K8431・T12-EXACT K8433・T13-EXACT K8437、いずれも
  2027-01-01) の後、K8437 出版時に発見した BANDWIDTH 観測を
  方向を変えて完全マップ化した FRONTIER-CENSUS を実行した。
- T13-EXACT 出版時に使った push_files (6ファイル1コミット) +
  tools.file_system.read_file 転写ゼロ + 純JS sha256 照合の
  パイプラインを再利用。MANIFEST 再生成手順 (verify は実行の
  たびに json を書き戻すため、出版直前に実バイトで再生成) も
  踏襲。

## 成果1 (前半): Theorem T13-EXACT 出版 (K8437)

- commit 86aa8b71 (10:15Z 頃)。fetch-back 6/6 byte-exact。
  8ゲート ALL PASS 84,198チェック ~10.7秒・決定論的 md5
  b55df27fb6a502db94424bcc871c9f79・tamper 10/10 fail-closed。
  詳細は K8437 アイテム・caps-m4row-t13exact-20270101 キット参照。
- 技術メモ: verify_t13exact.py は実行のたびに json を書き戻す
  (seconds フィールド依存) ので、最終 verify 実行後に
  MANIFEST.sha256 を実バイトで再生成してから出版した
  (t12 と同じ手順)。出版後の verify 再実行は禁止。

## 成果2: Census FRONTIER-CENSUS (K8439・有限観測)

近対角符号フロンティアの完全マップ。対角オフセット j = a−k を
固定して k を走らせ、d_k(0)|(k+j,v) < 0 となる最初の k
(フロンティア値) を全セル確定した。

- **プローブ**: k ∈ [10,80]、j ∈ [1,24]、v ∈ [1,8]。
  13,632 セル完全走査 (整数演算・15秒・決定論的)。
- **フロンティアテーブル**:
  - v=1: 18エントリ (j=1,2→10 … j=18→79)、傾き ~4.4、
    間隔 4,5,4,5,4,4,5,4,4,5,4,4,5,4,4。
  - v=2: 11エントリ (j=1→10 … j=11→78)、傾き ~6.8、
    間隔ほぼ7 (2箇所だけ6)。
  - v=3: 3エントリ (31, 48, 64)、傾き ~16.5。
  - v=4..8: 負セルなし (j=1 でも)。
- **単調性観測**: 一度負になった (j,v) は k ≤ 80 で二度と
  正に戻らない (違反0・符号列は単一遷移)。
- **例外行 v 拡大の発見**: 「例外行の負は v∈{1,2} のみ」は
  k に対して安定でない。a=k+1 行の v=3 は k ≥ 31、a=k+2 行の
  v=3 は k ≥ 48、a=k+3 行の v=3 は k ≥ 64 で負になる。
  T31..T47 型の定理は例外行 v∈{1,2,3} を扱う必要がある。
  傾きは v とともに急増し、v=4 は k=80 でも出現しない。
- **帯幅 w(k) の拡張確定** (K8437 の k≤45・v∈{1,2} プローブを
  k≤80・v≤8 に拡張): w=2 [10,13] … 18 at 79。拡大点 16個・
  間隔平均 ~4.31/行。**w(k) の拡大は v=1 フロンティア (行追加)
  のみが駆動**。
- **帯内ゼロ整合**: 111 個のゼロセルはすべて
  v ≤ ⌊(j−1)/k⌋ の帯内構造ゼロ、帯外ゼロ 0 個。T_k-EXACT
  ゼロ集合記述と機械検証レベルで整合。
- **T14-EXACT 予報の支持**: k=14 は例外3行
  (a=15{1,2}, 16{1}, 17{1})・v=3 不要 (14 < 31)。

## キット caps-m4row-frontier-20270101

- scripts/probe_frontier.py: 決定論的プローブ (13,632セル、
  出力 json 生成)。
- scripts/verify_frontier.py: fail-closed 検証器。7ゲート
  (G1-RANGE, G2-GRID + 帯内ゼロ強制, G3-FRONT, G4-MONO,
  G5-BAND, G6-ROWS, G7-ZERO) 298チェック ~15秒 ALL PASS。
  tamper 10/10 exit 1 (frontier31, frontier13v3, rowsets31,
  band45, negcount, cellcount, rangekhi, zerocount, monoviol,
  theorem)。
- output/frontier_results.json: フロンティアテーブル・w(k)・
  per-k 負 v 集合・計数。

## エピステミック規約

本成果は**有限センサスであり全称定理ではない**。単調性・傾き・
v 拡大閾値はすべて k ≤ 80 の観測。証明済み言明は T_k-EXACT
系列 (k ≤ 13) のまま。K番号は仮番号・衝突時は再採番。

## 次課題

- (a) フロンティア傾きの漸近解析 (v=1 の ~4.4 が 13/3 か。
  j ≤ 18 では 4.31–4.5 に収束中。より大きな j・k のプローブ)。
- (b) v 拡大閾値の一般則 (31, 48, 64 の間隔 17, 16 の線形性)。
- (c) 単調性の全称化。
- (d) **T14-EXACT** (a₀(14)=38、例外3行 a=15{1,2}/16{1}/17{1}、
  23スライス、t13キットをテンプレートに。フロンティア観測が
  例外行構造を予報)。

check.py/build.py not run (PC unreachable, scheduled task).
11x11 empty board UNKNOWN. Verdicts NOT consumed.
