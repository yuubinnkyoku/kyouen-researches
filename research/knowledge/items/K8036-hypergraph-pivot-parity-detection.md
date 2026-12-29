---
id: K8036
title: 禁止超グラフの一般化ピボット極大面検出と反偶奇列挙の独立分岐証明
kind: proposition
status: proved
topics: [residual-games, search-methods, verification, strategy-length, variants]
aliases: []
relations:
- type: extends
  target: K8035
  note: 反偶奇終端の検出器と列挙完全性を独立検査できる分岐証明を具体化する
- type: related
  target: K8032
  note: 極大面交叉DPに必要な終端列挙にも一般化ピボットを適用できる
- type: related
  target: K8034
  note: モジュール分解に依存しない混合rankの極大面列挙手法
artifacts:
- path: research/experiments/hypergraph-pivot-parity-detection-20261230/README.md
  role: proof
  note: 一般化ピボットの分岐完全性、一意性、独立証明検査と実測限界
- path: research/experiments/hypergraph-pivot-parity-detection-20261230/scripts/verify.py
  role: verifier
  note: ピボット3方式、直接勝敗、反偶奇検出、実格子後期残余の測定
- path: research/experiments/hypergraph-pivot-parity-detection-20261230/scripts/reference.py
  role: source
  note: K8035の独立幾何生成と直接探索参照実装
- path: research/experiments/hypergraph-pivot-parity-detection-20261230/scripts/check_certificate.py
  role: verifier
  note: 分岐証明と反偶奇勝敗の独立再構成検査
- path: research/experiments/hypergraph-pivot-parity-detection-20261230/output/audit.json
  role: data
  note: 有限監査と実測時間
- path: research/experiments/hypergraph-pivot-parity-detection-20261230/output/certificate-example.json
  role: certificate
  note: 11×11後期20候補残余での完全反偶奇列挙分岐証明
- path: research/experiments/hypergraph-pivot-parity-detection-20261230/output/certificate-check.json
  role: data
  note: 保存証明の独立検査結果
- path: research/experiments/hypergraph-pivot-parity-detection-20261230/output/repeat-audit.json
  role: data
  note: 時間以外の決定的照合と証明のバイト同一性
- path: research/experiments/hypergraph-pivot-parity-detection-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
scope: "任意有限残余禁止超グラフの極大安全面の完全列挙と片偶奇射影。通常プレイ勝敗判定への適用。"
evidence: "ピボットの必要分岐集合と一意列挙の全称証明、独立分岐証明検査、320合成盤と24後期実格子標本。SAT外部ソルバー未使用。"
---

安全な部分集合Sと合法候補P・既除外合法点Xについて、ピボットxが極大面へ入らないならxを禁止する残余辺の残り点全てを選択する必要がある。従って実現可能な全ブロッカー残余集合の横断集合Wと、xがP内ならxだけを分岐すれば極大安全面の完全一意列挙を保てる。二点禁止のBron–Kerboschピボットを混合rankへ拡張した厳密検出器である。

反偶奇面のみの出力と、安全集合・合法P/X・横断条件・分岐順を独立再構成する前順分岐証明を実装した。実11×11後期残余で検証可能な完全性証明を保存。状態数削減は確認したが、検出費用を含む固定方針の勝敗計算は小標本では直接PNに対して明瞭な高速化を示さなかった。標準空盤は対象外。

[証明・監査](../../experiments/hypergraph-pivot-parity-detection-20261230/README.md)
