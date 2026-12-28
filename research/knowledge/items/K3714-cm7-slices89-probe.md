---
id: K3714
title: "c=j−8 ライン境界スライス S9 (c=−9) / A10 (c=k−10) の経験的 probe — K3712 交互法則の事前登録予測が s=8 で的中 (S9 m≥10 移動サンドイッチ alive)、A10 は k≥10 dead + k=9 孤立 alive 行 (FIT@1)、基底行普遍形 ECHO(s+(m 奇),0)"
kind: empirical-law
status: empirical
topics: [grundy, residual-games]
aliases: [cm7 slices s=8, S9 sandwich prediction, A10 isolated alive row, boundary alternation law 6th point, c=j-8 oracles]
relations:
- type: confirms-predictively
  target: K3712
  note: "K3712 の単トークン境界交互法則 (dead ⟺ s 奇) は s=3..7 を全証明済み。本 probe は実行前に登録した予測「S9 (s=8 偶) は m≥10=s+2 で移動サンドイッチ alive」を検証し、的中 (m=10..40, z≤80)。法則が予測的であることを初めて示した点"
- type: related
  target: K3713
  note: "S9/A10 は c=j−8 ラインの族外 oracle (K3712 の A9/S8 が c=j−7 に果たした役割)。prove_slices8.py で全称証明すれば交互法則 6 点目が証明済みになり、c=j−8 死条件分類器に着手可能"
- type: related
  target: K3705
  note: "A 側 (全 1 族) の非交互性に新データ点: alive は s=5 (A7, k≥4 半直線) と s=8 (A10, k=9 の単独行) のみで質的に異なる"
artifacts:
- path: research/experiments/cm7-slices89-2230z-20261228/NOTES-cm7slices89.md
  role: notes
  note: 予測の事前登録・結果テーブル・系列表 (s=3..8)・基底行普遍形・A10 k=9 異常の記述・master theorem 接続
- path: research/experiments/cm7-slices89-2230z-20261228/probe_slices89.py
  role: probe
  note: S9 (m≤40) / A10 (k≤40) の値テーブル + 行分類タグ (PURE/FIT@w/ECHO(w,lo)/OTHER)
- path: research/experiments/cm7-slices89-2230z-20261228/output/probe_slices89.txt
  role: output
  note: 生ログ (行分類タグつき値テーブル)
- path: research/experiments/cm7-slices89-2230z-20261228/engine.py
  role: code
  note: pin 447f639d (全キット共通 blob)
- path: research/experiments/cm7-slices89-2230z-20261228/MANIFEST-sha256
  role: manifest
date: 2026-12-28
scope: "c=j−8 ライン (s=8) の境界スライス: S9 セル H(m+z−9,(m,),z) (m≤40, z≤80)、A10 セル H(2k+z−10,(1^k),z) (k≤40, z≤80)。c=j−7 ライン本体・11×11 は管轄外"
evidence: "経験的: engine pin 447f639d 直接計算、有限グリッド (m,k≤40, z≤80)。S9 予測は probe 実行前に K3712 法則から演繹し事前登録済み。証明なし・有限観察"
---

# c=j−8 境界スライス S9/A10 の経験的 probe (K3714)

K3712 が確立した単トークン境界交互法則 (dead ⟺ s 奇) の
**事前登録予測を s=8 で検証した probe**。予測どおりなら
S9 (c=−9, s=8 偶) は m≥10=s+2 で移動サンドイッチ alive
であるはずで、実際に m=10..40 (z≤80) 全行で FIT@m が確認された。
A10 (c=k−10) は予測なしの新データ点。

## 結果 (経験的・未証明)

**S9**: m=1: FIT@9 / m=2..9: ECHO(8+(m 奇),0) /
**m=10..40: FIT@m 移動サンドイッチ (alive, 予測的中)**。
基底行は S8 の ECHO(7+(m 奇),0) と完全同型 (w が +1)。

**A10**: k=1: FIT@9 / k=2..8: ECHO 階段 w=7−2⌊(k−2)/2⌋
((2,3)→7, (4,5)→5, (6,7)→3, (8)→1) /
**k=9: FIT@1 (孤立 alive 行)** — 全 1 族の alive は
A7 (s=5, k≥4) 以来 / **k=10..40: PURE (dead)**。

## 意義

- 交互法則が**予測的**であることを初めて実証
  (s=3..7 はフィット、s=8 は予測→的中)。
- S9/A10 が c=j−8 ラインの族外 oracle として揃った。
  prove_slices8.py (K3700 枠組み) で全称証明すれば
  交互法則 6 点目が証明済みになる。
- A10 k=9 の孤立 alive 行は A 側の非交互性の新しい型
  (A7 の半直線型でなく単独行型)。

## 注意

- すべて経験的 (m,k≤40, z≤80 の有限グリッド)。証明ではない。
- 11×11 空盤 UNKNOWN 不変。verdicts 不消費。全行 adoption-pending
  scratch。WIN/LOSS 判定は chain-owner 専権。check.py / build.py
  未実行 (PC 到達不可、scheduled task)。
