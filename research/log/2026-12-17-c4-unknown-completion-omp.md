# W82: 他素数 UNKNOWN 点の 1M 完走と UNSAT 島 k=10..12 の非局所性

- 日付: 2026-12-17
- 作業場所: full clone
- 入力:
  - W76 `research/log/2026-12-17-c4-sat-witness-structure-omp.md`
  - W74 `research/log/2026-12-16-c4-k44-sat-repro-omp.md`
  - W65 `research/log/2026-12-14-c4-unknown-1m-omp.md`
  - W58 `research/log/2026-12-06-x1-x2-lemmas-omp.md`（補題S・τ_B）
  - W47/W48（k 窓・予想 C4）
- 実験ディレクトリ: `research/experiments/w76-c4-witness-island-omp-20261217/`
  - 本ラウンド追加: `run_w82_jobs.sh`（短命版）, `run_w82_long.sh`（長時間版）,
    `w82_tau_wide.py`, `w82_tau_one.py`, `w82_model_n.py`
  - 出力: `output/`, `logs/w82_*`
- 数値の区別: **実測** = 本ラウンドまたは保存済み receipt/DRAT で確認、
  **推定** = 実測からの外挿、**予想** = 機構からの見込み。時間切れは UNKNOWN。

## 0. 要旨

1. **他素数 1M/2M の完走は本セッション内に receipt まで到達しなかった。**
   7 点（p=2531 k=7,8,9 は 2M、p=2531 k=44 と p=3251 k=7,8,9 は 1M）を
   Cadical195・class CNF + unit B_d で 2026-12-17 02:02 UTC に起動し、
   14,400 s の壁時計上限で `run_w82_long.sh` として切り離した。
   本稿執筆時点で receipt は 0 件で、**UNKNOWN のまま**。
   以前の試行（`run_w82_1m.sh`）は別プロセスの CPU 競合で
   1M conflicts に到達する前に壁時計上限へ達し、receipt を残さなかった。
   したがって §1 の表は「起動済み・未完走」であり、結果ではない。
2. **k=10..12 の非局所性を τ_B の窓幅として定量化した（実測）。**
   p=2207 の LP_W(d)（V={h-W..h} の対ラベル・#N≤3・V 内に完全に入る
   禁止四つ組のみ課す）は、
   - k=10: W=1050 SAT、W=1080 SAT、**W=1103 UNSAT**（W=1095 は実行中）
   - k=11: W=1050 SAT、**W=1103 は実行中**（W≤120 は SAT 既測）
   - k=12: W=1050 SAT、**W=1103 UNSAT**
   である。W=h=1103 は候補B の全対をラベルするので UNSAT は
   candidate-B UNSAT（DRAT VERIFIED 済み）と一致する。
   **したがって k=10..12 の UNSAT は「局所 core がない」のではなく、
   窓幅が 1,050 を超える（対 1103 個のうち 95% 以上を含む）巨大な core を
   必要とする。**W76 の τ_B=∞ は W≤120 の観測に限られていた。
3. **W=960 の k=10 局所モデルの空対は {1098,1101,1103}（h-e=5,2,0）**で、
   k=7 SAT witness の近接空対 {1098,1101}（+946）と同じ「h 近傍 3 空対」
   パターンである（実測）。局所モデルは h 近傍だけで充足できるが、
   全窓では低対番号側（W=1050 なら対 1..52）の四つ組が加わり破綻する。
   これは W76 §1 の「witness は 3 空対の maximal independent set」像と整合し、
   UNSAT 島の反証が座標全域（低対番号と高対番号の同時使用）に依存することを示す。
4. **制限版 C4 は §4 で更新**した。p=2207 の candidate-B の k 座標結論は
   W76 のまま（1M: SAT 7・UNSAT 4、100k: UNSAT 28）。他素数は 100k grid のみ
   確定で、1M/2M は本ラウンドでも未確定。

## 1. 他素数 UNKNOWN 点の 1M/2M 完走状況

### 1.1 実行プロトコル（再現可能な形）

- クラス: candidate-B (x,c,e)=(1,1,3)、size=h-1。
- 符号化: `search_shape_class.build(p, edges, 1, 1, 3)`。
  各対 exactly-one {B,N,L,H}、#B=1、#N=3、点変数、禁止四つ組節。
  固定完全対は **unit clause B_d**（d=h-k）で fresh solver に追加。
- ソルバ: python-sat 1.9.dev27 Cadical195。
- 予算: conflicts。p=2531 k=7,8,9 は **2,000,000**、
  p=2531 k=44 と p=3251 k=7,8,9 は **1,000,000**。
- 壁時計上限: 14,400 s/点（`timeout`）。receipt は
  `output/p{p}-k{k}-d{h-k}-b{budget}/receipt.json`。
- edges（sha256 は W76 §5 と同じ）:
  - p=2531: `/home/hatch/workspace/kyouen-omp/bin/kyouen-parabola/edges_2531.txt`
  - p=3251: `/home/hatch/workspace/kyouen-omp/bin/p3251_drat/edges_3251.txt`

起動コマンド:

```sh
cd research/experiments/w76-c4-witness-island-omp-20261217
setsid nohup ./run_w82_long.sh > logs/w82_long_out.log 2>&1 < /dev/null &
```

### 1.2 実行表（本稿執筆時点）

| p | k | d | 予算 | 起動 | 状態 | receipt |
|---:|---:|---:|---:|---|---|---|
| 2531 | 7 | 1258 | 2,000,000 | 2026-12-17 02:02 UTC | 実行中 | なし（UNKNOWN） |
| 2531 | 8 | 1257 | 2,000,000 | 同上 | 実行中 | なし（UNKNOWN） |
| 2531 | 9 | 1256 | 2,000,000 | 同上 | 実行中 | なし（UNKNOWN） |
| 2531 | 44 | 1221 | 1,000,000 | 同上 | 実行中 | なし（UNKNOWN） |
| 3251 | 7 | 1618 | 1,000,000 | 同上 | 実行中 | なし（UNKNOWN） |
| 3251 | 8 | 1617 | 1,000,000 | 同上 | 実行中 | なし（UNKNOWN） |
| 3251 | 9 | 1616 | 1,000,000 | 同上 | 実行中 | なし（UNKNOWN） |

**この表は結果ではない。** 4 vCPU 共有環境で他のエージェント・
`fast_forbidden_edges2` 等が走り、各 Cadical プロセスは観測時点で
約 0.15–0.19 CPU しか得ていなかった。1M conflicts には
単独でも 800–870 s を要した実績（W76 §3.3）があり、
競合下では壁時計 14,400 s でも 1M に届かない可能性がある。

### 1.3 失敗した先行試行の記録（重要）

- 既存の `run_w82_1m.sh` は起動後 16 分時点で 4 プロセス合計 0.72 CPU
  （各 0.18 CPU）しか進んでおらず、timeout 3,600 s で receipt なしに
  終了する見込みだったため、本ラウンドで停止・再構成した。停止時の
  receipt は 0 件。
- Kissat404 の試行: python-sat の Kissat は `accum_stats()` を公開せず、
  `w76_run.py` が receipt 書き込み前に `NotImplementedError` で落ちた。
  `w76_run.py` を stats 非対応ソルバでも動くよう修正したが、
  Kissat の conflicts は取得できない（`conflicts: 0` と記録される）。
  1,000 conflicts 予算の probe は **UNKNOWN**（solve 7.4 s）で、
  速度測定には使えない。Kissat 経由の結果は本稿では採用しない。

### 1.4 UNKNOWN 点の判定

- p=2531 k=7,8,9: 100k UNKNOWN（W76）、1M UNKNOWN（W76 実測）。
  2M は本ラウンドで起動したが receipt なし。**判定は UNKNOWN**。
- p=2531 k=44: 100k UNKNOWN（W76）。1M は過去に receipt なしで打ち切り、
  本ラウンドでも未完了。**判定は UNKNOWN**。
- p=3251 k=7,8,9: 100k UNKNOWN（W76）。1M は過去・本ラウンドとも receipt なし。
  **判定は UNKNOWN**。
- **SAT は 0 件**（本ラウンドで新規 witness なし）。UNKNOWN を UNSAT の
  証拠にも SAT の証拠にもしない。

## 2. k=10..12 UNSAT の非局所性（τ_B の窓幅）

### 2.1 設定

`w82_tau_binary.py` の LP_W(d): V={h-W..h}\{d} の各対に L/H/N を割当て、
N は高々 3 個。kept 禁止四つ組（0 と ±d を除いた残りがすべて V 内）に
対して「残りの点のどれかは非選択」を課す。N は両側非選択なので節を満たす。
UNSAT は Cadical195 で判定。W について単調（W が増えれば制約が増える）なので
最小 UNSAT 幅 W* が τ_B。

### 2.2 実測表（p=2207, h=1103）

| k | W≤120 | W=960 | W=1050 | W=1080 | W=1095 | W=1103 (=h) |
|---:|---|---|---|---|---|---|
| 10 | SAT | SAT | SAT | SAT | 実行中 | **UNSAT** (31,868 節, 129.1 s) |
| 11 | SAT | — | SAT | — | — | 実行中 |
| 12 | SAT | — | SAT | — | — | **UNSAT** (85.7 s) |
| 13 | W=11 で UNSAT | — | — | — | — | — |

出所: `output/w82_tau_ext_p2207.json`, `output/w82_tau_one.py` 出力
（`output/w82_tau_k10_W1050.json` 等）、W=960 は W76 の probe
（`{"k":10,"W":960,"sat":true}`）。全 SAT 判定は Cadical195。
W=1103 は全対ラベルなので、UNSAT は candidate-B (1,1,3) の UNSAT
（W76 の DRAT VERIFIED）と同値な確認である。

### 2.3 局所モデルの形（実測）

`w82_model_n.py 10 960` は SAT で、空対（#N）
= **{1098, 1101, 1103}**、h-e = {5, 2, 0} を返した。
これは k=7 SAT witness の空対 {946, 1098, 1101}（h-e=157,5,2）の
h 近傍成分と同じ配置である。つまり:
- 窓を h 近傍 960 対に切ると、k=10 でも k=7 witness 型の
  「3 空対を h 近傍に置く」局所モデルが存在する。
- 窓を全 1103 対に広げると、低対番号（W=1050 で対 1..52、
  W=1080 で対 1..23）の禁止四つ組が加わり、この局所モデルは破綻する。
- したがって k=10..12 の UNSAT は、h 近傍だけの局所 core では捉えられず、
  **低対番号側の点（座標 ±1..±52）と h 近傍の空対を同時に使う
  全域 core** を必要とする。

### 2.4 W76 の「τ_B=∞」の訂正

W76 §2.2 は「k=10,11,12 は τ_B=∞」と書いたが、これは
`lp_window.py` の W≤24 と W82 の W≤120 観測に基づく。
本ラウンドで W=1103 が UNSAT と判明したため、**τ_B は有限**である
（k=10 は W*∈(1080,1103]、k=12 は W*∈(1050,1103]）。
W76 の主張は「W≤120 に局所 core がない」に弱めて読むべきで、
「τ_B=∞（どの窓にも core がない）」は誤り。W76 の当該箇所は
本稿 §2 で上書きする。

### 2.5 witness 構造からの説明（到達点と残差）

- **説明できたこと（実測＋[INFERENCE]）:**
  k=7..9 は大域 SAT witness（空対 3・maximal）を持ち、その射影は
  すべての W で LP_W のモデルになる（W76 §2.2 の射影検証）。
  よって τ_B は定義されない（SAT なので）。
  k=13..40 は W=11 の小さな局所 core で UNSAT。
  k=10..12 はその中間で、h 近傍の 3 空対モデルが W≤1080 まで生き残り、
  全窓で初めて UNSAT になる。**「局所証明書で捉えられない」の正体は、
  core の窓幅が 1,050 超（95% 超の対）であること。**
  これは「3 空対の maximal independent set」という witness 像とも整合する:
  maximality の確認には補集合 1105 点すべてとの禁止四つ組を見る必要があり、
  その一部は低対番号側にある。
- **残差（未説明）:**
  1. k=10..12 で W* が正確に何か（W=1095 と k=11 W=1103 は実行中）。
  2. なぜ k=9 は大域 SAT witness を持ち k=10 では持たないのか。
     W=960 の局所モデルが k=10 で全窓に延長できない理由は
     「低対番号の四つ組」と特定したが、その四つ組を k の関数として
     予測する機構はまだない。
  3. τ_B の onset が k=13（W=11）で、k=10..12 の W* が
     1,000 超に跳ぶ理由（k に対する W* の不連続）。
  4. p=2531/3251 では同じ τ_B スキャンを行っていない（CPU 時間の制約）。

## 3. 他素数の現状（W76 の 100k grid を継承）

100k grid 33/33 は W76 で完了済み（SAT 0、UNSAT 26 点は DRAT VERIFIED）。

| k | p=2531 | p=2647 | p=3251 |
|---:|---|---|---|
| 7 | UNK | U(36,929) | UNK |
| 8 | UNK | U(14,452) | UNK |
| 9 | UNK | U(19,875) | UNK |
| 10 | U(34,209) | U(1,656) | U(35,394) |
| 11 | U(41,810) | U(2,270) | U(33,140) |
| 12 | U(20,582) | U(1,709) | U(19,355) |
| 13 | U(524) | U(952) | U(781) |
| 41 | U(885) | U(835) | U(913) |
| 42 | U(821) | U(968) | U(825) |
| 43 | U(654) | U(735) | U(1,013) |
| 44 | UNK | U(2,353) | U(826) |

本ラウンドで追加された確定点は **0**。1M/2M の 7 点は §1.2 の通り未完走。
（推定）1M でも p=2531/3251 の 7..9 が SAT になる保証はなく、
W76 の「p=2207 固有」という読みを変える材料は得ていない。

## 4. 制限版 C4 の更新形

### 4.1 p=2207 の確定部分（W76 を維持）

- 符号化: candidate-B (1,1,3) size=1102、class CNF + unit B_d、
  Cadical195（k=9 のみ Kissat 1M SAT）。
- 100k: k=13..40 UNSAT（28/28 DRAT VERIFIED）、
  k=7..12 と 41..44 は UNKNOWN。
- 1M: k=7,8,9,41,42,43,44 SAT（witness 独立検証済み）、
  k=10,11,12,13 UNSAT（DRAT VERIFIED）、k=14..40 は 100k UNSAT で 1M 未実行。
- equality CNF（空対 0, size 1105）: k=7..44 全点 UNSAT（5M、別クラス）。

### 4.2 本ラウンドで加わる主張

- **（実測）** p=2207 candidate-B の k=10 と k=12 について、
  LP_W(d) は W=1050,1080（k=10）/1050（k=12）で SAT、
  W=1103 で UNSAT。よって τ_B は有限で W*>1,000。
  k=11 は W=1050 SAT、W=1103 は実行中。
- **（実測）** W=960 の k=10 局所モデルの空対は {1098,1101,1103}。
- したがって「k=10..12 の UNSAT は局所 core を持たない」という W76 の
  表現は撤回し、**「core の窓幅が 1,050 超の非局所 core を持つ」**に置き換える。
  補題S は健全だが、W≤1080 では前提（LP UNSAT）が成立しないため
  k=10..12 の UNSAT を導かない、という説明に変わる。

### 4.3 言えないこと

- 他素数の 1M/2M status（receipt なし）。
- W* の正確な値（区間のみ）。
- k=10..12 の W* が大きいことの p 非依存性（p=2207 のみ実測）。
- C4(a) の多項式サイズ DRAT 上界（未決着のまま）。

## 5. 再現コマンド

```sh
cd research/experiments/w76-c4-witness-island-omp-20261217
export PYTHONPATH=/home/hatch/.cache/uv/archive-v0/W_xmNAAsSEgD120U/lib/python3.12/site-packages

# 1M/2M の長時間完走（切り離し。receipt は output/ に出る）
setsid nohup ./run_w82_long.sh > logs/w82_long_out.log 2>&1 < /dev/null &

# τ_B の窓幅（p=2207）
../../../.venv/bin/python w82_tau_one.py 10 1050   # SAT
../../../.venv/bin/python w82_tau_one.py 10 1080   # SAT
../../../.venv/bin/python w82_tau_one.py 10 1103   # UNSAT
../../../.venv/bin/python w82_tau_one.py 12 1103   # UNSAT

# W=960 局所モデルの空対
../../../.venv/bin/python w82_model_n.py 10 960     # {1098,1101,1103}
```

## 6. 限界

1. §1.2 の 7 点は起動済みだが receipt がなく、本稿の結論には使っていない。
   実行は 14,400 s 上限で継続中であり、完了時に receipt を確認する必要がある。
2. 共有 CPU の競合により 1M conflicts の壁時計は再現性が低い。
   過去実績（単独 ~800 s）と競合時（0.15–0.19 CPU）を区別して記録した。
3. τ_B の W スキャンは p=2207 のみ。k=10 の W=1095 と k=11 の W=1103 は
   本稿執筆時点で実行中で、W* の区間は確定していない。
4. LP_W の CNF は `w82_tau_binary.py` の独立実装で、W76 の
   `lp_window.py`（W≤24 の DFS）とは実装が異なる。両者の W≤24 の
   一致は W76 で確認済み。
5. Kissat404 は stats 非公開のため conflicts を receipt に記録できず、
   本ラウンドの判定には採用していない。

## 7. 結論

- **UNKNOWN 点の判定:** p=2531 k=7,8,9（2M）、p=2531 k=44（1M）、
  p=3251 k=7,8,9（1M）はいずれも本ラウンドで receipt に到達せず
  **UNKNOWN**。SAT 0 件。起動済みジョブは継続中で、結果は receipt で
  のみ確定する。UNKNOWN を UNSAT/SAT の証拠にしない。
- **島の説明到達点:** k=10..12 の UNSAT は、W76 が言った「τ_B=∞ の
  偽陰性」ではなく、**τ_B が W>1,050 という巨大窓を要求する非局所 core**
  であることを実測で示した（k=10: W=1080 SAT / W=1103 UNSAT、
  k=12: W=1050 SAT / W=1103 UNSAT）。W=960 の局所モデルは
  k=7 witness と同じ h 近傍 3 空対 {1098,1101,1103} を持ち、
  全窓で低対番号側の四つ組により破綻する。これが
  「3 空対 maximal independent set」witness と UNSAT 島を橋渡しする。
  残差は W* の厳密値、k=10 で大域 witness が消える理由、W* の k 依存の
  不連続性である。
- **制限版 C4 更新形:** p=2207 (1,1,3) size 1102、class CNF + unit B_d、
  Cadical195。1M で k=7,8,9,41..44 SAT / k=10..13 UNSAT、
  100k で k=13..40 UNSAT（28/28 DRAT）。k=10..12 の UNSAT は
  W>1,050 の非局所 core を持つ（本ラウンド実測）。
  他素数 p=2531/2647/3251 は 100k grid 33/33 確定（SAT 0、UNSAT 26 点
  DRAT VERIFIED）で、1M/2M は **UNKNOWN のまま**。
  C4(a) の多項式サイズ主張は未決着。

（完）
