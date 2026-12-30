---
id: K8125
title: 禁止pair次数優先の静的頂点順序はBoolean状態数を削減するが小盤で実時間は悪化
kind: computation
status: computed
topics: [residual-games, search-methods, verification, statistics]
aliases: []
relations:
- type: related
  target: K8120
  note: 増分live maskの1訪問費用と異なる探索順序の比較。
artifacts:
- path: research/experiments/static-order-lazy-mask-20261230/README.md
  role: proof
  note: 固定順序の写像、外部要求順不変性、有限実測の設計と限界。
- path: research/experiments/static-order-lazy-mask-20261230/compare.cpp
  role: verifier
  note: 元座標の全SG、合法mask、Booleanメモ比較、setup込み計時。
- path: research/experiments/static-order-lazy-mask-20261230/holdout.py
  role: verifier
  note: 7×7別標本の厳密行列式と結果非参照の生成。
- path: research/experiments/static-order-lazy-mask-20261230/holdout.txt
  role: data
  note: 凍結した別標本36盤。
- path: research/experiments/static-order-lazy-mask-20261230/holdout.json
  role: data
  note: 生成seed、合法prefix、点IDと残余辺。
- path: research/experiments/static-order-lazy-mask-20261230/verify.sh
  role: verifier
  note: 固定Git blob照合、再生成、O2とUBSan。
- path: research/experiments/static-order-lazy-mask-20261230/audit.txt
  role: data
  note: 3独立process比較結果。
- path: research/experiments/static-order-lazy-mask-20261230/replay.txt
  role: data
  note: 親独立3process再実行。
- path: research/experiments/static-order-lazy-mask-20261230/MANIFEST.sha256
  role: manifest
  note: 入力・コード・有限検証記録のSHA-256。
scope: late11の凍結27残余と独立7×7 greedy標本36残余、n≤20、通常プレイBoolean短絡・固定順序・無制限memo。共有cloudの有限観測、本番導入・11×11全盤勝敗は主張しない。
evidence: 全12802合法局面、39199合法遷移の独立SG、元座標出力、全書込Boolean memo、live mask一致。各標本O2三processとUBSanを独立再実行。
---

[増分live mask C++実装](../../experiments/incremental-live-mask-cpp-20261230/README.md)のlazy探索で、禁止pair次数降順・元rank≥3辺接続数降順・元ID昇順の1回の置換を使う。LSBループ自体は不変、元座標への逆写像で答える。固定順の場合、各局面で要求する子のprefixは子の真の勝敗で定まり、無制限memoの計算キー集合は外部要求順に依存しない。

凍結27盤 rootのみ2413→1345、root後全子4313→3452（44.3%/20.0%減）。結果非参照の7×7別標本36盤では2736→1733、4515→3544（36.7%/21.5%減）。全root・全合法状態・子と元ID出力一致。

しかし置換・初期化・破棄込みの小中群全セルで減速（固定27 paired 0.776–0.861倍、別標本0.721–0.804倍）。最大群は概ね同等〜6%高速。親再実行でも最大群のみ概ね同程度（固定27 0.990–1.075倍、別標本1.003–1.073倍）。探索数改善を以前の速度比と乗算できない。実時間の一律改善ではなく本番導入保留という負の証拠。

[コード・監査・限界](../../experiments/static-order-lazy-mask-20261230/README.md)
