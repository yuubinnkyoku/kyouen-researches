---
id: K8056
title: 独立word予算付き残余P/Nディスパッチとn20までの実終盤比較
kind: proposition
status: proved
topics: [residual-games, search-methods, verification, statistics]
aliases: []
relations:
- type: extends
  target: K8045
  note: packed判定の安全なquota付き入口を設計。
artifacts:
- path: research/experiments/packed-dispatch-20261230/README.md
  role: proof
  note: 正しさと予算恒等式、実測の限界。
- path: research/experiments/packed-dispatch-20261230/scripts/dispatch.cpp
  role: verifier
  note: 独立SG照合とquota監査。
- path: research/experiments/packed-dispatch-20261230/scripts/make_cases.py
  role: verifier
  note: 凍結実局面の再現。
- path: research/experiments/packed-dispatch-20261230/output/audit.json
  role: data
  note: 実27局面、乱数80、7704予算条件。
- path: research/experiments/packed-dispatch-20261230/output/audit-repeat.json
  role: data
  note: 再計測。
- path: research/experiments/packed-dispatch-20261230/output/ubsan-audit.json
  role: data
  note: UBSan独立監査。
- path: research/experiments/packed-dispatch-20261230/output/cases.txt
  role: data
  note: 全27残余入力。
- path: research/experiments/packed-dispatch-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: 有限残余clutterの通常プレイP/Nのみ。本番DFPNとSGは未置換。
evidence: 既存閉形式・圧縮とpackedの厳密性、途中UNKNOWN破棄、予算恒等式、独立SGと7704条件監査。
---

別予算を前払いするpacked入口は確定値のみを返し、未完了は従来の厳密法へfallbackする。n20以下の27凍結実11×11終盤で既存C++残余root比約3.6–14.6倍の有限観測を得たが、大きめの組では配列memo比で遅い。現行DFPNの直接高速化や全盤勝敗ではなく、opt-in入口設計の独立検証である。

[証明・監査](../../experiments/packed-dispatch-20261230/README.md)
