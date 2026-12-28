---
id: K3716
title: "単トークンスライス族 S_c のマスター定理 (全 c≥0、c について一様な全称証明) — 基底行 1≤m≤c は ECHO(c−1+(m 奇),0)、m≥c+1 は c 奇で移動サンドイッチ FIT@m (alive) / c 偶で純パリティ (dead)。境界交互法則 (alive ⟺ s 偶) が全 s≥−1 の定理に昇格し S4..S9 の個別証明をすべて包含、S10/S11/… を一挙に証明。c=0..3 は新領域"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [single-token slice master theorem, alternation law all s, uniform-in-c proof, S_c closed form, boundary oracle for every line]
relations:
- type: generalizes
  target: K3715
  note: "K3712/K3715 で s=3..8 の 6 点を個別証明した交互法則を全 s に拡張。K3715 証明中の観察 (closure 値は行型・z 地域・パリティのみで決まり c の大きさに非依存) が本定理の鍵"
- type: subsumes
  target: K3693
  note: "単トークン境界の個別定理 (S4..S8 相当点) は本定理の c=4..8 の特殊ケースとして包含"
- type: related
  target: K3713
  note: "ライン c=j−t の族外 oracle は S_{t+1}/A_{t+2}。S 側が全 t で証明済みになったため、任意の今後のライン (c=j−9, −10, …) の死条件分類器に単トークン境界 oracle が常備された"
- type: related
  target: K3714
  note: "A 側 (全 1 族) は本定理の対応物を持たない (非交互・閾値不規則)。A 側の一般形が次の自然な目標"
artifacts:
- path: research/experiments/cm7-slicesgeneral-2230z-20261228/NOTES-cm7slicesgeneral.md
  role: notes
  note: 定理陈述・c 一様証明の構造 (P1-P3 + 記号 case 列挙)・代表点検証による手導出スリップ 2 件の捕捉と修正の開示・c=0..3 新領域・意義
- path: research/experiments/cm7-slicesgeneral-2230z-20261228/prove_slices_general.py
  role: verification
  note: 記号 case 列挙 42 恒等式 (B0/B1/B2/B3/T1/T2/D1/D1'/D2、純パリティ算術) + 代表点機械検証 40 (手導出スリップ検出器) + closure grid 3,375,336 セル (c=0..15, m≤300, z≤700) + 生 engine クロスチェック 961,760 セル + 遠方スポット 1,326、ALL PASS
- path: research/experiments/cm7-slicesgeneral-2230z-20261228/output/prove_slices_general.txt
  role: output
  note: 検証実行ログ (ALL PASS)
- path: research/experiments/cm7-slicesgeneral-2230z-20261228/probe_slices_general.py
  role: probe
  note: 一般形の事前確認 (c=0..15, m≤50, z≤150, 112,690 セル engine 直接照合 BAD=0)
- path: research/experiments/cm7-slicesgeneral-2230z-20261228/output/probe_slices_general.txt
  role: output
  note: probe 実行ログ (ALL PASS)
- path: research/experiments/cm7-slicesgeneral-2230z-20261228/engine.py
  role: code
  note: pin 447f639d (全キット共通 blob)
- path: research/experiments/cm7-slicesgeneral-2230z-20261228/MANIFEST-sha256
  role: manifest
date: 2026-12-28
scope: "単トークンスライス族 S_c (セル H(m+z−c,(m,),z)、m≥1、c≥0、すべての z≥0 (R≥0))。全 1 族スライス・(m,b,1^j) ライン本体・11×11 は管轄外"
evidence: "全称証明 (c について一様): R 帰納 + 記号パリティ case 列挙 42 恒等式 (closure 値は行型・z 地域・パリティのみで決まるという観察に基づく) + 代表点機械検証 40 (2 件の手導出スリップを捕捉・修正、claim は一貫して正しかった) + 数値検証 (closure 3,375,336 セル + engine 961,760 セル + far spots 1,326、すべて BAD=0、c=0..15)。engine pin 447f639d"
---

# 単トークンスライス族 S_c のマスター定理 (K3716・証明済み)

K3715 の証明中に得た観察 — closure 方程式に入る値は行型・z 地域・
パリティのみで決まり c の大きさに依存しない (分岐点は echo 頭
{c−1, c} と FIT 頭 {m−1, m} のみ) — を利用し、**s を1点ずつ証明する
代わりに全 c≥0 を一度に全称証明した**。

## 定理

すべての c≥0、m≥1、z≥0 (R=m+z−c≥0) に対し:

- 基底行 1≤m≤c: ECHO(w,0)、w=c−1+(m%2):
  2@{z≤w: z≡w}、0@{z≤w: z≢w}、m%2@z>w
- m≥c+1、**c 奇**: 移動サンドイッチ FIT@m (alive)
- m≥c+1、**c 偶**: 純パリティ m%2 (dead)

**系**: 単トークン境界の alive/dead 交互法則 (alive ⟺ s 偶、
dead ⟺ s 奇) は**すべての s≥−1 で定理**。S4..S9 の個別証明
(K3693..K3715) を包含し、S10, S11, … を一挙に証明。
c=0..3 は新領域 (c=1: m≥2 alive、c=0: 全行 dead)。

## 証明の構成

P1: R 帰納 (全着手が R を 1 減らす、R=0 終端 0)。P2: closure 方程式
mex({A}∪{B}) の値が (行型、z 地域、パリティ) のみで決まることから、
行型×地域×パリティの全列挙 (42 恒等式、純パリティ算術) が全 c を
同時に検証する。P3: 各 case の記号 opts を代表点 40 個で実計算照合
(手導出スリップ 2 件を実際に捕捉・修正 — B3c の opts 誤りと T2d の
地域分割漏れ。claim 自体は一貫して正しく closure grid は常に BAD=0)。
数値検証: c=0..15 で closure 3,375,336 セル + 生 engine 961,760 セル +
遠方スポット、すべて BAD=0 (子モデルの c 非依存性を含む)。

## 意義

- スライス系列 S 側の完全閉包。実験→予想→全称証明プログラムの
  到達点。
- 今後任意のライン (c=j−9, −10, …) の死条件分類器に
  単トークン境界 oracle が常備された。
- 次の自然な目標: A 側 (全 1 族) の一般形 (非交互・閾値不規則、
  A7 半直線型 / A10 単独行型 alive の説明)。

## エピステミック定型

pinned engine の残余ゲームモデルの Grundy 値についての全称定理。
11×11 空盤への含意は主張しない。11×11 空盤 UNKNOWN 不変。
verdicts 不消費。全行 adoption-pending scratch。WIN/LOSS 判定は
chain-owner 専権。check.py / build.py 未実行 (PC 到達不可、
scheduled task)。
