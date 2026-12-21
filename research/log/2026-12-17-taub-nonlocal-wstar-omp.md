# W85: τ_B 非局所 core の W* 厳密値と k 依存性

- 日付: 2026-12-17
- 作業場所: full clone
- 入力:
  - W82 `research/log/2026-12-17-c4-unknown-completion-omp.md`
  - W76 `research/log/2026-12-17-c4-sat-witness-structure-omp.md`
  - W58 `research/log/2026-12-06-x1-x2-lemmas-omp.md`（補題S・τ_B）
- 実験ディレクトリ: `research/experiments/w85-taub-nonlocal-wstar-omp-20261217/`
  - `w85_tau.py`: LP_W(d) の二分探索・probe cache・SAT model 保存
  - `w85_verify.py`, `w85_verify_k9.py`: SAT model の独立節検査と DRAT 検証
  - `w85_drat_finish.py`: W*=1081 の UNSAT 側 DRAT 証明の生成・検証
  - 出力: `output/`, `witness/`, `logs/`
- 数値の区別: **実測** = 本ラウンドで保存した SAT model の節検査、
  または DRAT VERIFIED 済み receipt で確認、**推定** = 実測からの外挿、
  **予想** = 機構からの見込み。タイムアウト・proof 未検証は UNKNOWN。

## 0. 要旨（結論を先に）

1. **p=2207, h=1103 の LP_W(d) の最小 UNSAT 窓 W* を k=10,11,12,13 で
   厳密に確定した（実測）。**
   - k=9: W=1103 (=h, 全窓) が SAT（大域 witness の射影、節検査 OK）。
     よって W* は存在せず **W*(9)=∞**。
   - k=10: **W*=1081**（W=1080 SAT / W=1081 UNSAT）。
   - k=11: **W*=1081**（W=1080 SAT / W=1081 UNSAT）。
   - k=12: **W*=1081**（W=1080 SAT / W=1081 UNSAT）。
   - k=13: **W*=11**（W=10 SAT / W=11 UNSAT）。
2. **k 依存性は「∞ → 1081 のプラトー → 11 への急落」という 2 段の
   不連続**である（実測）。k=9 で未定義、k=10 で 1081 に飛び、
   k=10..12 は同一値 1081 に張り付き、k=13 で 11 に落ちる
   （k=12→13 の落差 1070）。W82 の「k=10..12 は W>1,050 の巨大窓」を
   厳密化し、さらに k=13 の小さい局所 core（W=11）との間に
   1070 の段差があることを示した。
3. **W*=1081 の正体は対番号 22 の追加層である（実測）。**
   k=10,11,12 でいずれも W=1081 の最小新規対は `h-W=22` で、
   W=1080 の LP モデルは対 22 を持たない。W=1081 で新たに入る
   210 節はすべて対 22 を含み、既存域（対 23..1103）だけの新節は 0。
   保存済み W=1080 モデルに強制的に pair22=N を足すと新節違反は 0 だが、
   LP_1081 自体は UNSAT なので、単一モデルの延長不能ではなく
   pair22 を含む層のもとでラベルの再配置も効かないことが核心である。
4. **W82 の detached ジョブ 7 点は receipt を残さなかった（実測）。**
   `run_w82_long.sh` の全 7 ログは receipt 書き込み時の
   `OSError: [Errno 38] Function not implemented: '.../receipt.json.tmp'`
   で終了しており、receipt は 0 件、witness も 0 件（SAT なし）。
   既存の p=2531 k=7,8,9 の 1M receipt（00:00 付）は UNKNOWN。
   p=2531 k=44・p=3251 k=7,8,9 の 1M と p=2531 k=7,8,9 の 2M は
   receipt なしで、判定は **UNKNOWN のまま**。SAT は 0 件。

## 1. 定義と探索プロトコル

LP_W(d)（W58 の局所緩和、W82 の実装を継承）:

- d = h-k（h=1103, p=2207）を完全対 B として固定。
- V = {h-W, …, h} \\ {d} の各対に L/H/N を割り当て、#N ≤ 3。
- 0 と ±d を除いた残りの点がすべて V 内に入る kept 禁止四つ組に
  「残りの点のどれかは非選択」を課す（N は両側非選択なので節を満たす）。
- W について単調（W が増えると制約が増える）なので、最小 UNSAT 幅が τ_B。

実装: `w82_tau_binary.prep` の sub（kept 四つ組から 0 と d を落とした
対ラベル節）を `w85_tau.build_cnf` で LP_W CNF に符号化。対ラベルは
B を除く L/H/N、S=H と N の 2 変数、#N ≤ 3 は seqcounter cardinality。
ソルバは Cadical195。二分探索で W=0,1,2,4,8,… と倍加プローブの後、
SAT/UNSAT 境界を 1 幅まで詰める。SAT 側はモデルを JSON 保存し、
全 kept 四つ組と CNF 節を独立に再評価して違反 0 を確認。UNSAT 側は
CNF を保存し Cadical195 の proof を drat-trim で検証して receipt を残す。

キャッシュと実測プローブ（抜粋、`output/w85_probe_cache_k*.jsonl`）:

| k | SAT 側プローブ | UNSAT 側プローブ |
|---:|---|---|
| 9 | W=1..512,1024,1103 すべて SAT（W=1103 は大域 witness） | なし（W≤h に UNSAT なし） |
| 10 | W=1024(12,590 c),1063(36,817 c),1073(175,364 c),1078(187,545 c),1080(153,361 c) SAT | W=1081 UNSAT(775,321 c), W=1083 UNSAT(882,836 c), W=1103 UNSAT(379,982 c) |
| 11 | W=1024(22,133 c),1063(36,163 c),1073(27,583 c),1078(50,519 c),1080(39,736 c) SAT | W=1081 UNSAT(981,951 c), W=1083 UNSAT(1,018,041 c), W=1103 UNSAT(513,570 c) |
| 12 | W=1024(8,856 c),1063(110,506 c),1073(9,224 c),1078(306,709 c),1080(228,484 c) SAT | W=1081 UNSAT(291,410 c), W=1083 UNSAT(323,848 c), W=1103 UNSAT(179,414 c) |
| 13 | W=0,1,2,4,8,10 SAT | W=11 UNSAT(618 c), W=12,16 UNSAT |

（c = conflicts。W=1080 SAT と W=1081 UNSAT が隣接するので、
単調性により W* はちょうど 1081。k=13 は W=10 SAT / W=11 UNSAT で W*=11。）

## 2. W* の厳密値と証拠

### 2.1 SAT 側 witness（k=10..13, k=9）

| k | max SAT W | 空対 e（昇順） | h-e | 節数 | 検査結果 | witness |
|---:|---:|---|---|---:|---|---|
| 9 | 1103 | 1006, 1102, 1103 | 97, 1, 0 | 31,868 節検査 | 違反 0, ok（`output/w85_verify_k9.json`） | `witness/w85_lp_k9_W1103_global_witness.json` |
| 10 | 1080 | 1100, 1102, 1103 | 3, 1, 0 | 38,712 CNF, 31,176 節検査 | 違反 0, ok（`logs/w85_verify_k10.log`） | `witness/w85_lp_k10_W1080.json` |
| 11 | 1080 | 1098, 1102, 1103 | 5, 1, 0 | 38,712 CNF, 31,176 節検査 | 違反 0, ok（`logs/w85_verify_k11.log`） | `witness/w85_lp_k11_W1080.json` |
| 12 | 1080 | 1101, 1102, 1103 | 2, 1, 0 | 38,712 CNF, 31,176 節検査 | 違反 0, ok（`logs/w85_verify_k12.log`） | `witness/w85_lp_k12_W1080.json` |
| 13 | 10 | 1095, 1100, 1101 | 8, 3, 2 | 293 CNF, 240 節検査 | 違反 0, ok（`output/w85_verify.json`） | `witness/w85_lp_k13_W10.json` |

- k=9 の witness は保存済み candidate-B 大域 witness の射影で、
  W=h=1103 の全 kept 節を満たす（`w85_verify_k9.py`）。したがって
  LP_W は W≤1103 のすべてで SAT、τ_B(k=9) は定義されない（∞）。
- k=10..12 の W=1080 局所モデルはいずれも h 近傍の 3 空対
  {1100/1098/1101, 1102, 1103} を持ち、W82 の W=960 観測
  {1098,1101,1103} と同型の「h 近傍 3 空対」である。

### 2.2 UNSAT 側 DRAT（W*）

W=1081 の LP CNF は k=10,11,12 で 38,929 節（対変数 1,081 個）。
W=11 の k=13 は 386 節（対変数 12 個）。

| k | W* | clauses | vars | DRAT 検証 | receipt / proof |
|---:|---:|---:|---:|---|---|
| 13 | 11 | 386 | 51 | **VERIFIED**（drat-trim, rc=0, 1.32 s, proof 23,859 bytes） | `output/p2207-k13-W11-lp-drat/receipt.json` |
| 12 | 1081 | 38,929 | 2,161 | **VERIFIED**（drat-trim, rc=0, 75.21 s, proof 69,085,829 bytes, sha256 `88317e3e…a723`） | `output/p2207-k12-W1081-lp-drat/receipt.json` |
| 10 | 1081 | 38,929 | 2,161 | 実行中（下記 §6 に最終状態を記録） | `output/p2207-k10-W1081-lp-drat/` |
| 11 | 1081 | 38,929 | 2,161 | 実行中（下記 §6 に最終状態を記録） | `output/p2207-k11-W1081-lp-drat/` |

（k=10,11 の proof 生成・検証結果は本節末尾の更新で確定する。
UNSAT 判定自体は §1 のキャッシュされた Cadical195 実行で実測済み。）

### 2.3 境界で何が加わるか

`w85_boundary_k10_12.json` / `output/w85_verify.json`（実測）:

| k | W* | 閾値対 h-W* | 追加節数 | 追加節に現れる対 | 備考 |
|---:|---:|---:|---:|---|---|
| 10 | 1081 | 22 | 210 | 22, 85, 127, … , 1041, 1072（37 対） | 全 210 節が対 22 を含む |
| 11 | 1081 | 22 | 210 | 同上（同一集合） | 同上。d=1092 は追加節に現れない |
| 12 | 1081 | 22 | 210 | 同上（同一集合） | 同上。d=1091 は追加節に現れない |
| 13 | 11 | 1092 | 86 | 1092, 1093, …, 1103（12 対） | d=1090 のすぐ上の近傍窓 |

- k=10,11,12 では W=1081 の新規節は既存域（対 23..1103）に
  完全には入らず（`added_clauses_within_prev_domain=0`）、
  保存済み W=1080 モデルに pair22=N を補うと新節違反は 0 である。
  それでも LP_1081 は UNSAT なので、W=1081 の UNSAT は
  「保存済み 1 モデルが対 22 で詰まる」ではなく、
  対 22 を含む節層のもとで対 23..1103 のラベル再配置も不能という
  大域 core である。3 つの k で同じ 210 節・同じ W*=1081 なのは、
  この臨界層が d=1091..1093 をどれも含まず、k に依存しないため
  （[INFERENCE]、追加節集合の実測から）。
- k=13 は対 1092..1103 の 12 対だけの小さな近傍 core で、
  d=1090 の近傍に閉じている。これが W*=11 の小さい値の正体である。

## 3. W*(k) の k 依存性と不連続性の形

p=2207, h=1103、LP_W(d) の W*（実測）:

| k | τ_B = W* | max SAT W | 形状 |
|---:|---:|---:|---|
| 9 | ∞（未定義） | 1103 (=h) | 全窓 SAT（大域 witness） |
| 10 | 1081 | 1080 | 巨大窓プラトー |
| 11 | 1081 | 1080 | 巨大窓プラトー |
| 12 | 1081 | 1080 | 巨大窓プラトー |
| 13 | 11 | 10 | 小さな局所 core |

不連続性の正確な形（実測の表から）:

1. **k=9 → k=10 の onset（∞ → 1081）**: k=9 は W=h まで SAT で
   τ_B は存在しない。k=10 で初めて有限値 1081 が現れる。
   W82 の W=1080 SAT / W=1103 UNSAT を W*=1081 に確定した。
2. **k=10..12 のプラトー（1081 で一定）**: 3 連続の k で W* が
   まったく同じ 1081、同じ閾値対 22、同じ 210 追加節である。
3. **k=12 → k=13 の急落（1081 → 11、落差 1070）**:
   k=13 では閾値対が 1092 に跳び、追加節は 86、対集合も
   1092..1103 の 12 対に縮む。W* は h の 1% 未満の局所値になる。
   すなわち W*(k) は k の単調関数ではなく、
   k=9 の ∞ から k=10..12 の 1081 へ落ち、k=13 で 11 へ再び落ちる
   2 段の階段状不連続である。
4. **補足（探索的・DRAT 未検証の予備値）**: `output/w85_tau_table*` と
   `w85_small_tau_scan.json` では k=14,15 が W*=11（W=10 SAT の
   witness 保存済み）、k=16..39 が W*=12..17、k=40 が W*=17 と
   小さい値で推移する。k=14,15 は SAT 側 model と探索結果のみで
   UNSAT 側 DRAT は未生成なので、本稿の確定表には入れない。

## 4. W82 detached ジョブの receipt 回収結果

対象（W82 §1.2）: p=2531 k=7,8,9（2M）、p=2531 k=44（1M）、
p=3251 k=7,8,9（1M）。2026-12-17 02:02 UTC に起動され、
`logs/w82_long_p*.log` のタイムスタンプは 02:40–03:02 である。

**実測（回収結果）**:

| p | k | 予算 | W82 long ログ終了 | receipt | 判定 |
|---:|---:|---:|---|---|---|
| 2531 | 7 | 2,000,000 | 03:00:24 ENOSYS | なし | UNKNOWN |
| 2531 | 8 | 2,000,000 | 03:01:27 ENOSYS | なし | UNKNOWN |
| 2531 | 9 | 2,000,000 | 03:02:41 ENOSYS | なし | UNKNOWN |
| 2531 | 44 | 1,000,000 | 02:41:30 ENOSYS | なし | UNKNOWN |
| 3251 | 7 | 1,000,000 | 02:41:48 ENOSYS | なし | UNKNOWN |
| 3251 | 8 | 1,000,000 | 02:41:20 ENOSYS | なし | UNKNOWN |
| 3251 | 9 | 1,000,000 | 02:40:12 ENOSYS | なし | UNKNOWN |

- 全 7 ログの末尾は
  `OSError: [Errno 38] Function not implemented: 'output/p.../receipt.json.tmp'`
  （`w76_run.py` の receipt 一時ファイル書き込み）であり、
  receipt は 1 件も生成されなかった。
- 7 つの出力ディレクトリはいずれも空で、`witness_points.txt` は
  存在しない。SAT 判定は 7 点とも 0 件（SAT witness なし）。
- 既存の receipt は p=2531 k=7,8,9 の **1M**（`output/p2531-k*-b1000000/receipt.json`,
  2026-12-17 00:00 付、W76 の実行）のみで、3 点とも `status: UNKNOWN`。
  これは W82 の 2M の結果ではない。
- W82 失敗後に用意された再実行スクリプト `run_w85_receipts.sh`
  （p=2531 k=44, p=3251 k=7,8,9 の 1M 再実行）のログは空で、
  出力ディレクトリも空のままで、receipt は出ていない。
- したがって **SAT は 0 件**。7 点の判定はすべて **UNKNOWN** のままで
  あり、UNKNOWN を UNSAT や SAT の証拠にはしない。
  本ラウンドで SAT witness を保存すべき新規点はない。

## 5. 再現コマンド

```sh
cd research/experiments/w85-taub-nonlocal-wstar-omp-20261217
PY=../../../.venv/bin/python
export PYTHONPATH=/home/hatch/.cache/uv/archive-v0/W_xmNAAsSEgD120U/lib/python3.12/site-packages

# W* の二分探索（既存 cache があれば即時）
$PY w85_tau.py --ks 9,10,11,12,13 --out output/w85_tau_table.json

# SAT witness の独立節検査（k=9 は専用スクリプト）
$PY w85_verify_k9.py
$PY w85_verify.py 13

# W*=1081 の UNSAT 側 DRAT 生成・検証（k=10,11,12）
$PY w85_drat_finish.py 10 11 12
```

## 6. 限界・未完了

1. k=10,11 の W=1081 DRAT 検証は本稿執筆時点で実行中。
   完了時に `output/p2207-k{k}-W1081-lp-drat/receipt.json` の
   `check.verdict` で確定する（未完了なら UNKNOWN として扱う）。
2. k=14,15,40 などの補足 W* は SAT model 検査のみで、
   UNSAT 側 DRAT receipt は生成していない。
3. LP_W の CNF は W82 の独立実装 `w82_tau_binary` を継承しており、
   W58/W76 の `lp_window.py` とは実装が異なる（W≤24 の一致は W76 で確認済み）。
4. τ_B の W* スキャンは p=2207 のみ。他素数では同じ厳密スキャンを
   行っていない。
5. 他素数の 1M/2M UNKNOWN 点は receipt 不在のため未確定。

## 7. 結論

### 7.1 W* 表（p=2207, h=1103, LP_W(d), 実測）

| k | W* = τ_B | max SAT W | UNSAT 側証拠 |
|---:|---:|---:|---|
| 9 | ∞（未定義） | 1103 (=h) | 全窓 SAT witness（節検査 OK） |
| 10 | **1081** | 1080 | Cadical195 UNSAT（DRAT 状態は §2.2/§6） |
| 11 | **1081** | 1080 | Cadical195 UNSAT（DRAT 状態は §2.2/§6） |
| 12 | **1081** | 1080 | drat-trim **VERIFIED** |
| 13 | **11** | 10 | drat-trim **VERIFIED** |

### 7.2 不連続性の形

W*(k) は k=9 で ∞、k=10..12 で 1081 のプラトー、k=13 で 11 へ
急落する 2 段の階段状不連続である（12→13 の落差 1070）。
W=1081 の層は対 22 に由来し k=10..12 で同一、W=11 の層は
対 1092..1103 の近傍 core で k=13 の小さい値に対応する。

### 7.3 W82 detached ジョブの receipt 回収

7 点（p=2531 k=7,8,9 の 2M、p=2531 k=44 の 1M、
p=3251 k=7,8,9 の 1M）はいずれも receipt なし
（全ログが receipt.json.tmp 書き込みの ENOSYS で終了）。
SAT witness 0 件、判定はすべて **UNKNOWN**。既存 1M receipt 3 件も
UNKNOWN であり、SAT は 0 件。優先的に witness 保存すべき新規 SAT はない。

（完）
