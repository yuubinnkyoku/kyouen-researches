---
id: K1377
title: "W_24 s=7 の非ドデカッド cap はオクタッド 7 点族 — 補集合 AG(4,2) の平面自由部分集合と flavor 公式"
kind: proposition
status: proved
topics: [grundy, geometry]
aliases:
- octad-flavored caps of the W_24 s=7 game
- safe externals of the octad complement are exactly the AG(4,2) plane-free subsets
- flavor formula 1 + plane-triples + six-set containment
relations:
- type: related
  target: K1342
  note: サイズ別分解（非ドデカッド層個数 97,152/728,640/1,700,160/2,040,192/373,520/30,912 との個数恒等式）
- type: related
  target: K1346
  note: ドデカッド層（本定理の補集合側。dodecad∩octad ≤ 6 が自明方向の根拠）
- type: related
  target: K1347
  note: 極大 13-cap = ドデカッド + 1 点。k=13 の 30,912 = 759×8×112/22 が全体と閉じる
- type: related
  target: K1350
  note: 全層 census の D_k 欠け列（k=7 は 6,072 = 759×8、k=8 は 97,152）が本定理の入口
- type: related
  target: K1348
  note: 非ドデカッド層の Grundy（1/1/2/2 パターン）との機構接続は次の一手
artifacts:
- path: research/experiments/w24-s7-octad-residual-20261128/README.md
  role: log
  note: census・flavor 公式・証明の全体記録
- path: research/experiments/w24-s7-octad-residual-20261128/output/census.json
  role: data
  note: (O,x) 3 種 × e=1..6 の安全部分集合・flavor 全数 census
- path: research/experiments/w24-s7-octad-residual-20261128/output/census.json.note
  role: data
  note: e=6 追補（safe 112・flavor 22 一様・30,912 で閉じる）と 2-オクタッド/平面の直接検証
- path: research/experiments/w24-s7-octad-residual-20261128/scripts/census_octad_residual.py
  role: solver
  note: 安全部分集合 census（759 オクタッド直接読み込み）
- path: research/experiments/w24-s7-octad-residual-20261128/scripts/flavor_decomposition.py
  role: solver
  note: flavor のルート分解（N4 平面ルート + N2 六点集合ルート）
- path: research/experiments/w24-s7-octad-residual-20261128/scripts/flavor12_distinct.c
  role: solver
  note: 全 safe 12-cap の flavor f(C) 全数計算（極大/非極大/ドデカッド分類付き）
- path: research/experiments/w24-s7-octad-residual-20261128/output/flavor12_distinct.json
  role: data
  note: flavor 一様性の全数結果（極大 12 全部 12、非極大非ドデカッド全部 11、ドデカッド 0、恒等式一致）
- path: research/experiments/w24-s7-octad-residual-20261128/scripts/extension_lemma.py
  role: solver
  note: 13-cap 拡張補題の検証（閉じた公式 42/14/4/1、3 つの x で全一様）
- path: research/log/2026-11-28-w24-octad-residual.md
  role: log
  note: 発見順・判断・次の一手（拡張補題の証明は追補4）
scope: W_24（S(5,8,24)、759 オクタッド）の s=7 ゲーム（局面 = 各オクタッドと高々 7 点）における、サイズ 8..13 の cap のうち dodecad をどれも含まないものの構造。
evidence: 固定 (オクタッド O, 省略点 x) について cap = (O∖{x}) ⊔ S（S ⊆ 16 点補集合）と書くと、(1) S safe ⟺ S が補集合上の AG(4,2) の平面を含まない（8 を完成させるのは |O′∩O|=4・x∉O′ のオクタッドの外側 4 点 = 平面だけ、交差 {0,2,4} から証明；unsafe 4-集合はちょうど 140 平面、e=5 unsafe 1680 = 140×12）。(2) flavor 公式 flavor = 1 + #{3 点部分集合 T の平面 P(T) の第 4 点 q(T) ∉ S} + [e=5 かつ S ⊆ O′∖O となる (|O′∩O|=2, x∉O′) オクタッドの有無] が e=1..6 の全数計算と完全一致（1/1/2/5/11or12/22；|O′∩O|=4 は 280 = 140+140 で各平面に x∉ 側と x∈ 側の 2 オクタッド、x∉ 側だけが 7 に達する — 直接検証済み）。(3) 個数恒等式 759×8×{16, 120, 560/2, 1680/5, —, 112/22} が {97,152, 728,640, 1,700,160, 2,040,192, —, 30,912} に が K1342 の非ドデカッド層 k=8..11 と k=13 全体に完全一致（e=5 は d11+外点族 373,520 との混合で別分解）。7-of-octad を含む cap が dodecad を含まないのは dodecad∩octad ≤ 6 から自明で、逆方向は上記個数恒等式（M24 の (O,x) 対推移性で全 (O,x) に展開）により k ≤ 11 で成立。k=13 の 30,912 = 759×8×112/22 は「全 13-cap が 22 個のオクタッド 7 点部分を持つ」ことを意味する。
k=12 も解決: 全 1,393,616 safe 12-cap の flavor f(C) を全数計算した結果、**極大 12-cap 1,020,096 個は全部 f=12、非極大非ドデカッド 370,944 個は全部 f=11、ドデカッド 2,576 個は全部 f=0** とクラス一様で、1,020,096×12 + 370,944×11 = 16,321,536 = 759×8×2688 が完全一致（e=5 census の frame 別 2016/672 分割 = 1,020,096×12/6072、370,944×11/6072 と整合）。すなわち dodecad 以外の全 12-cap もオクタッド 7 点族で、flavor 多重度はクラス識別子になる（12=極大・11=非極大）。全数計算は board_w24.txt の 759 オクタッドを直接読み込み、3 種の x で完全一様を確認。
---

# W_24 s=7 のオクタッド flavored cap

- dodecad を含まない cap（サイズ 8..11）は、あるオクタッドの 7 点
  (O∖{x}) と、補集合 16 点（AG(4,2) 構造）の**平面自由**部分集合 S の
  和集合として完全に分解される。
- flavor 公式（ちょうど 7 点を共有するオクタッドの個数）:
  1 + 平面 3 点部分集合の数 + [e=5 の六点集合ルート]。
- 個数恒等式により非ドデカッド層 k=8..11 が完全に説明され、
  k=13 は「全 13-cap が flavor 22」で閉じる。
- k=12 は d11+外点族（K1349 の 370,944）との混合で、e=5 の
  flavor 11/12（672/2016 per (O,x)）が対応。

## 限界

- e ≥ 7（cap ≥ 14）は局面が存在しないため対象外。
- flavor 公式の「各平面に 2 オクタッド」は 1 つの O での直接検証 +
  M24 推移性による展開＋20 ランダム (O,x) スポット検証（全 20 で e=5 分割
  {11:672, 12:2016} 一様、seed 20261128）で補強（全 759 反復は未実施）。
- Grundy 機構への接続は K1379 で解決（2 族再帰 + Golay 弁、
  flavor 12 = 極大 G=0・11 = 非極大 G=1 の対応も機構的に導出）。
- 13-cap 拡張補題（追補4）は閉じた公式で証明・全数検証済み。
