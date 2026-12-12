# parabola-s-extension-1350z-20261212 — 放物線盤 s(n) の n=23..30 拡張と K2191 予想の n=25 反例

放物線 y=x²、整数窓 [−n,n]（m=2n+1 点）、零和4部分集合ゲーム。
最小極大サイズ s(n) を完全探索で確定する。

## 主結果（このキットの時点）

- **s(23) = 8**（k≤7 完全不在・k=8 証人検証済み）
- **s(24) = 8**（同上）
- **s(25) = 9**（k≤7 完全不在・**k=8 完全不在 155,782,435 nodes**・k=9 証人検証済み）
  → **K2191 予想 s(n)=4+⌊√(n−3)⌋ の予想値 8 に反する最初の反例**。
  s=8 ブロックは n=19..24 で終わり、s=9 への移行は予想の n=28 ではなく **n=25**。
- **s(26) = 9**（k≤8 完全不在 221,004,500 nodes・k=9 証人検証済み）。
- **s(27) = 9**（k=7 76,508,802n・k=8 309,200,347n 完全不在・k=9 証人検証済み）。
- **s(28) = 9**（k=8 完全不在 426,920,014 nodes・k=9 証人検証済み）。
  元予想の s=9 移行点 n=28 は s=9 ブロックの内部にあり、
  予想が n=28 で偶然正しい値を与える一方、n=25..27 は反例。
- **s(29) = 9**（k=8 完全不在 582,361,180 nodes・941s・k=9 証人
  t={−29,−28,−9,0,2,4,8,9,14} 検証済み。k=8 は計数上可能 51≤56 なので
  この探索が本質的）。
- **s(30) = 9**（k=8 完全不在 785,597,537 nodes・1339s・k=9 証人
  t={−30,−29,−3,0,2,3,4,11,20} 検証済み。k=8 は計数上可能 53≤56）。
  **s=9 ブロックは n=25..30 で確認**（k=8 計数可能域 n=25..31 のうち n=31 が残り）。
- n=31 k=8 + n=31..46 k=9 証人掃引: フォローアップドライバで実行中
  （着地次第、search_log.jsonl・results_s.json・K2200 に追記）。

## 鳩の巣補題（paper remark・1420z xcheckキットP3と同時独立導出）

（補題自体は parabola-zerosum-thirdparty-xcheck-1420z-20261212 の P3（13:52Z出版）
が repo 内で先に出版。当キットの追加は s(n) 決定への適用: n=25..31 で k=8 が
計数上可能であることの指摘と n=3..29 全点のタイト性機械確認。）

サイズ k の飽和集合は m−k ≤ C(k,3) を必要とする
（外点 t は S の零和3点組のみがブロックでき、各3点組の和は1値 →
高々 C(k,3) 個の外点しかブロックできない）。
n=25 では k≤7 はこの補題で先験的に不可能（44 > 35）、k=8 は計数上可能
（43 ≤ 56）だが完全探索で不在 — すなわち **s(25)=9 の決定は計数では
決まらず k=8 の全数探索が本質**。補題は全既知 s(n) 値と無矛盾
（assemble_results.py が各探索に pigeonhole_feasible/redundant を記録）。

## 実装と較正

- `solver/satsearch.mjs` — 出版 Go ソルバー
  （`research/experiments/parabola-zerosum-20261212/solver/satsearch.go`）の
  Node.js 移植。DFS順序・剪定・ノード計数の意味論を完全保存
  （JSの32bit演算制約のためビットマスクを lo/hi 2語に分割）。
- **較正**: n=15,19,20,21,22 × k=6,7,8 の全15探索が出版 go_search.json と
  **ノード数・found・exhausted・証人 t 値まで完全一致**
  （output/calibration.jsonl + check_calibration.py → CALIBRATION OK=15 BAD=0）。
  本コンテナに Go ツールチェーンが無いため、Go実装の結果は
  「同一アルゴリズムの第2実装による木同一性」で再確認された。
- `solver/independent_satcheck.mjs` — **独立第3実装**（BigInt 単語マスク・
  逆順序DFS・構造的に異なるコード）。n=22 k=6/k=8 で前方実装と
  ノード数一致（盤の t→−t 対称性により逆順序木は前方木と同型）・
  証人は前方証人の鏡像。**n=25 k=8 の完全不在を独立確認**
  （output/indep_n25_k8.jsonl）。
- 証人は Python で独立検証（零和述語 + 一般化円行列式 + 飽和性、
  verify_witness.py / assemble_results.py 内蔵）。

## 再現

```
python3 gen_instances.py 15 19 20 21 22 23 24 25 26 27 28
./run_calibration.sh && python3 check_calibration.py
node solver/independent_satcheck.mjs solver/instance_n22.json 6 2000000000
./run_remaining.sh   # n=25 k9 → n=26..28（時間がかかる）
python3 assemble_results.py
```

決定性: satsearch.mjs は全走査で決定的（ノード数はマシン非依存・
較正で出版値と一致）。wall 時間は参考記録。

## ファイル

- `geom.py` — parabola-zerosum-20261212/geom.py と同一（出典明記）
- `gen_instances.py` — 盤インスタンス生成
- `solver/satsearch.mjs` — 主ソルバー（Go移植・較正済み）
- `solver/independent_satcheck.mjs` — 独立実装（BigInt・逆順序）
- `run_calibration.sh` + `check_calibration.py` — 較正（15探索 vs 出版値）
- `run_remaining.sh` — 本番ドライバ（結果は output/search_log.jsonl に追記）
- `verify_witness.py` — 証人独立検証
- `assemble_results.py` — results_s.json 組立 + 鳩の巣補題クロスチェック
- `input/published_go_search.json` — 出版値の写し（値レベル・バイト写しでない点に注意）
- `input/recorded_foreground_runs.json` — セッション前半の前景実行の記録
  （search_log.jsonl と同じコマンドで再現可能）
- `output/` — calibration.jsonl・search_log.jsonl・indep_n25_k8.jsonl・results_s.json

## 限界・エピステミック状態

- s(23), s(24), s(25) は完全列挙による確定値（単回実行・較正済みエンジン、
  n=25 k=8 のみ独立実装で二重確認）。n=26..28 は結果ファイルのとおり。
- 鳩の巣補題は自明な paper remark（本文に証明付き）。
- K2191 の予想式は n=25 で反例により **refuted**（n=3..24 では一致）。
  予想の修正版は未提出（s=9 ブロックの終端 n=29..31 のデータ待ち）。
- 11×11 空盤は UNKNOWN のまま。本キットは放物線盤のみに主張。
