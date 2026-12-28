---
id: K3718
title: "even-t ライン c=j−t の統一分類器 (t=4,6,8,10、t=10 は純ホールドアウト) — 右領域非有界 (z0=m−b−1)、普遍 fast 移行 j_f=t、2 レジーム頭法則 h(j)=z0−2⌊j/2⌋ (j≤t) / z0−2j+t (j≥t)、j_max=⌊(z0+t)/2⌋、死の穴 m−b∈[max(0,t+2−2b), t−2]。c=j−8 での発見を含む (K3713 の c=j−7 とは質的に異なる構造)"
kind: empirical-law
status: holdout-verified
topics: [grundy, residual-games]
aliases: [even-t line classifier, unbounded right region, universal fast transition j_f=t, c=j-8 death classifier, two-regime head law]
relations:
- type: generalizes
  target: K3713
  note: "c=j−7 分類器は odd-t 側。本稿は even-t 側の対応物で、構造が質的に異なる (非有界 vs 有界 band、普遍 j_f vs 行依存 j_f)"
- type: related
  target: K3716
  note: "S_{t+1} oracle (b=1, j=0 の B子、z+1)。t 偶 → t+1 奇 → alive (交互法則) → 右領域非有界、という機構仮説の S 側"
- type: related
  target: K3717
  note: "A_{t+2} oracle ((1,2) 行の A子 1^{j+2})。t 偶 → t+2 偶: k=t+1 FIT@1 単独行、k≥t+2 死"
- type: related
  target: K3715
  note: "c=j−8 境界スライス S9/A10 は本稿 t=8 ラインの oracle。A10 の階段 2≤k≤8 が (1,2) 行の j=0..6 の構造に反映"
artifacts:
- path: research/experiments/cm7-lines-t47-2230z-20261228/NOTES-cm7lines.md
  role: notes
  note: 統一法則の陳述・発見経緯 (c=j−8 probe → 仮説 → c=j−6 中的中 → t=4..10 検証)・機構仮説・次課題
- path: research/experiments/cm7-lines-t47-2230z-20261228/probe_death8.py
  role: probe
  note: c=j−8 初期 probe (K3713 手法の直適用、b=1..6, m≤35, j≤16, z≤45)。c=j−7 との質的差異を発見
- path: research/experiments/cm7-lines-t47-2230z-20261228/output/probe_death8.txt
  role: output
  note: 初期 probe 出力 (j_max/z0 行列・行分類シーケンス)
- path: research/experiments/cm7-lines-t47-2230z-20261228/probe_death8b.py
  role: probe
  note: 拡張 probe: 右側 j キャップ解除 (jmax=34)・b=1 m=64 まで band エッジ探索・ホールドアウト b=7..10・死の穴マップ。z0=m−b−1・j_max=⌊z0/2⌋+4・j_f=8 普遍・穴 [max(b,10−b), b+6] を確立
- path: research/experiments/cm7-lines-t47-2230z-20261228/output/probe_death8b.txt
  role: output
  note: 拡張 probe 出力 (4 パート)
- path: research/experiments/cm7-lines-t47-2230z-20261228/probe_death6.py
  role: probe
  note: c=j−6 予測検証 probe (S7 alive 仮説)。非有界・C=3・j_f=6=t の的中
- path: research/experiments/cm7-lines-t47-2230z-20261228/output/probe_death6.txt
  role: output
  note: c=j−6 probe 出力
- path: research/experiments/cm7-lines-t47-2230z-20261228/verify_even_lines.py
  role: verification
  note: t=4,6,8,10 統一法則検証器 (行マップ・頭法則・j_max・穴・非有界)。t=10 は純ホールドアウト。各 t 4,221 セル + 非有界スポット、全 BAD=0
- path: research/experiments/cm7-lines-t47-2230z-20261228/output/verify_even_lines.txt
  role: output
  note: 検証ログ (ALL PASS)
- path: research/experiments/cm7-lines-t47-2230z-20261228/engine.py
  role: code
  note: pin 447f639d (全キット共通 blob)
- path: research/experiments/cm7-lines-t47-2230z-20261228/MANIFEST-sha256
  role: manifest
date: 2026-12-29
scope: "(m,b,1^j) 族のライン c=j−t (セル H(m+b+2j+z−t,(m,b,1^j),z)、m≥b≥1) の t 偶 (4,6,8,10)。11×11 は管轄外"
evidence: "経験的法則 + ホールドアウト検証 (t=10 は事前 probe なしの純ホールドアウト): 各 t 4,221 セル (b≤6, m≤36, j≤20, z≤50) の行マップ・頭法則・j_max・穴検証 + 非有界スポット (m≤48/64)、全 BAD=0。c=j−8 は b=7..10 ホールドアウトでも j_max 全件一致。engine pin 447f639d"
---

# even-t ライン c=j−t の統一分類器 (K3718・ホールドアウト検証済み・未証明)

## 法則 (t ∈ {4,6,8,10})

行マップ (d=m−b, s=b+m):
- **(L) 左領域 s ≤ t**: z0=(t−1)+(s%2)、j_max=(t−1)+[s≡t+3 (mod 4)]。
- **(LT) 左遷移 s=t+1**: j=0 PURE、j_max=t−1。
- **(H) 死の穴 d∈[max(0,t+2−2b), t−2]** (b≥2): 全列 PURE。
- **(R) 右領域 d≥t−1**: z0=d−1、頭 h(j)=z0−2⌊j/2⌋ (j≤t) /
  z0−2j+t (j≥t)、**普遍移行 j_f=t**、j_max=⌊(z0+t)/2⌋。
- **上側 band エッジなし** (右領域は非有界)。

行型: z0=t−2 misfire / t−1 ECHO ペア / t E/F 交互 / ≥t+1 FIT ペア。

## 意義

- K3713 (c=j−7) とは質的に異なる even-t 構造の確立。
- K3713 (g) の「行依存 j_f」が odd-t 特有と判明。even-t では j_f=t。
- S_{t+1} oracle aliveness (K3716 交互法則) が band 構造を制御する
  機構仮説の S 側。

## エピステミック定型

本項は有限グリッド上の経験的法則 (ホールドアウト検証含む) で
あり、いずれも未証明。11×11 空盤への含意は主張しない。
11×11 空盤 UNKNOWN 不変。verdicts 不消費。全行 adoption-pending
scratch。WIN/LOSS 判定は chain-owner 専権。check.py / build.py
未実行 (PC 到達不可、scheduled task)。
