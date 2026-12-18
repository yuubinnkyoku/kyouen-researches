# circle-65-whale-269329-calibration-0110z-20261218 — critical path rep 269329の実効仕事量校正（h8 canonical pruningの実測）

0110z長期レーンセッションの副成果（269414 grindの並行測定・cgroup 1コアをgrind 2 workerと共有の環境で実施）。
whale帯のcritical path rep 269329（k=2・s1・h8・extras=[]・e=1,029,816,560,841,112）の単独完走見積り
「~91日/1プロセス」（1720zレーン・eを実測1.3e8 c/sで割った値）の妥当性を、実node数ベースで校正した。

## 測定1: h8 repの完了実測（nodes/e 比）

- rep 295662（k2・h8・e=3,634,024）: 完走 nodes=264,240・**nodes/e=0.0727**・closed=731・
  closedMultSum=5,848=8×closed（multiplicity会計が活性）・cyclic 0。
- rep 271597（k2・h8・e=6,127,380,864）: 完走 nodes=267,029,361・**nodes/e=0.0436**・
  wall 25.3s / CPU 6.8s（grind 2 worker競合下）→ 実効 ~2.4e8 c/s（wall）・~9.0e8 c/s（CPU）。
- h1参照（rep 273223・k2・h1・e=1,221,596,464・公刊gate record）: nodes/e=0.356。
- **結論: h8のcanonical pruning（pin安定化群H=D4による部分集合正準列挙）は実装済みかつ作動し、
  実node数はDP計数eの~4.4-7.3%**（h1の0.356と対照）。K2565の「正準列挙はcanon系engineに実装済み」
  （canon-selftest/canon-mut電池）の実規模での再確認。

## 測定2: 269329の部分木サンプリング（7 slice・すべて即完走・nodes=0）

- phase A（thresh 1e10・240s wall予算）は打ち切り: 打ち切り時点2,120 split（部分木）。
  その後のslice実行中に83,474 splitまで自動継続。
- サンプル: 大域側4 slice（c=9,936,874,266・top leaf群）+ 中域3 slice
  （c=4,993,404,800 / 4,265,183,275 / 3,877,174,554）の計7 slice・合計c≈5.3e10。
- **結果: 7/7すべて complete=true・nodes=0・leaves=0・closed=0・cyclic=0（即時完走）**。
  269329のroot分割は c0=1 / c1=e-1 の「1」-heavy経路構造で、サンプリングした「1」-heavy領域は
  H=D4正準列挙が一切訪問しない（すべてのH像が真に小さい）領域。
- **限界（重要）**: サンプリングは予算打ち切りphase Aが展開した木の分割済み部分のみ
  （DP質量の~1.3%）。残り98.7%の質量はc>1e10の未展開153葉にあり、実仕事の所在と総量は未測定。
  「269329が高速に完了する」という主張は本測定からは出ない。

## 含意（ヒューリスティック・非定理）

- 91日見積りは「DP単位のeを実レートで割った上界」であり、h8では実仕事がeの数%〜(1/8)程度に
  なることが実測で裏付けられた。269329への多日数リソース配分の前に、
  **専用セッションでの全木phase A展開（無競合30-60分）+ 葉分布の層化サンプリング**
  による確定校正を先に行うべき（本kitが推奨する次の一手）。

## 再現手順

1. census65on65/canon-plan65再生成（公刊SHA）→ `node canon65par.js canon-slice65 --plan plan65.jsonl --rep 269329 --out pa.jsonl --thresh 1e10 --budget-ms 240000 --only <空ファイル>`
2. `scripts/pick-leaf.js pa.jsonl <e> only.txt`（c∈[9e9,1e10)のtop葉）→ 1つずつ--only実行。
3. `scripts/pick-mid.js`（c∈[2.5e9,5e9)）→ 同様。
4. rep-level測定: rep 295662/271597を単一slice（e<thresh）で完走実行。
5. 全recordは `output/cal-269329-dones.jsonl`（7 done・すべてnodes=0）と
   `output/h8-rate-measurements.json` に機械可読で保存。phase Aの83,474 splitは決定的に再生可能なため出版外。

## 開示

- **11×11空盤はUNKNOWNのまま**。maxCircle(65)≤64 open。サンプリングsliceのcyclic=0は軌道の証明値ではない。
  verdicts不消費。本kitは性能測定であり勝敗の断定要素を含まない。
