---
id: K8172
title: 増分極小clutterのC++全SG比較では状態削減が直接配列版の速度を超えない
kind: computation
status: computed
topics: [residual-games, grundy, search-methods, verification, statistics]
aliases: []
relations:
- type: extends
  target: K8168
  note: Python全SGでの増分正規化を同一入力でC++比較。
- type: related
  target: K8122
  note: pair mask/higher edgeの占有配列loopを全mex用に適応し、Boolean短絡と比較しない。
artifacts:
- path: research/experiments/incremental-clutter-cpp-20261231/README.md
  role: source
  note: 方式、入力、再現手順、測定条件。
- path: research/experiments/incremental-clutter-cpp-20261231/bench.cpp
  role: verifier
  note: 全合法状態をraw、直接配列、増分反鎖の三者で照合し計時。
- path: research/experiments/incremental-clutter-cpp-20261231/extract.py
  role: verifier
  note: 既存4群の原blobから入力再構成。
- path: research/experiments/incremental-clutter-cpp-20261231/validated-summary.md
  role: data
  note: O3の7回中央値全8比較。
- path: research/experiments/incremental-clutter-cpp-20261231/parent-summary.md
  role: data
  note: 親独立再実行7回中央値全8比較。
- path: research/experiments/incremental-clutter-cpp-20261231/compare_all.py
  role: verifier
  note: 全辺走査Pythonで独立SGを求め、C++全key/value表と比較。
- path: research/experiments/incremental-clutter-cpp-20261231/compare_all.txt
  role: data
  note: 21,757状態、63,160遷移。
- path: research/experiments/incremental-clutter-cpp-20261231/ubsan.txt
  role: data
  note: 全135入力のUBSan監査。
- path: research/experiments/incremental-clutter-cpp-20261231/MANIFEST.sha256
  role: manifest
  note: 実験成果物ハッシュ。
scope: 4凍結群135残余根の全SG。n≤20の単一word。全mex direct配列はK8122からの適応でありBoolean短絡P/Nではない。計時は有限標本。
evidence: 21,757状態の3実装一致、独立全辺Pythonと全状態key/value一致、63,160合法遷移、UBSan全群、2回×7巡回計時。有限負結果。
---

K8168の残余反鎖をC++全SGへ移植し、raw incident hash、K8122のpair maskと高rank辺を使う直接占有配列の全mex適応版と比較した。元のP/N短絡を残す比較ではない。固定27、既存独立holdout36、fresh36、K8168追加fresh36を原blobから再構成。135根の全21,757合法状態で3方式のSGが一致し、独立Python全辺検査と全状態key/value一致、63,160遷移。UBSan全入力成功。

反鎖版のmemo状態8,750はraw21,757より約59.8%少ないが、O3でsetup込み7巡回比較の全4群×根または根+全子の8セルでraw及び直接配列より遅い。2プロセスで同方向。追加new36群の親再実行中央値は根raw 0.946 ms、core 1.266 ms、直接配列0.368 ms、根+全子0.947、2.159、0.353 ms。一次実行の根1.378、1.862、0.457 ms。各群の合計値であり個別ケース時間ではない。正規化、vector hash/sort、動的記憶等を含む実装コストにより、圧縮が時間短縮にはならない。この規模の直接配列を推奨、共有高速器採用保留。未知全盤やP/N、漸近速度は別。

[再現比較](../../experiments/incremental-clutter-cpp-20261231/README.md)
