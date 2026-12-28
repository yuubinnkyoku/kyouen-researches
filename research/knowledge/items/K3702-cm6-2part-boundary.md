---
id: K3702
title: "2-part 境界族 (m,1^j) on c=j−6 の経験的分類則 — m≥8 で全 j PURE (b 境界の完全な死)、m=1 は A7 と構造的同一 (証明済み)、m=2..7 は有限コア (echo→sandwich 結晶化、大 j で固定位置) (経験的、wide-grid 検証済み、未証明)"
kind: observation
status: open
topics: [grundy, residual-games]
aliases: [2-part family c=j-6, b-boundary law, 2-part dead tail]
relations:
- type: related
  target: K3701
  note: "(m,b,1^j) 族の b 境界 (b=1 の b-ムーブ子が 2-part 族)。prove_cm6.py カバーグリッド帰納に必要な最後の境界ピース。dead core (d≤4, m+b≥8 PURE) と一貫"
- type: related
  target: K3698
  note: "m=1 行は X=(1^{j+1}), R=2(j+1)+z−7 で A7 と厳密に同一 (構造的必然、証明済み)。j=0 の m≥8 PURE は S6 m≥7 純パリティと整合"
- type: related
  target: K3700
  note: "S7 (単トークン, c=−7) の m≥8 移動サンドイッチと対照的: 2-part の m≥8 は 1 が加わっても死ぬ。スライス系列と境界族の層構造が確定"
artifacts:
- path: research/experiments/cm6-2part-2026z-20261228/NOTES-cm6-2part.md
  role: notes
  note: 法則の陈述・位置づけ (prove_cm6.py の b 境界)・構造の読み方・検証スコープと限界
- path: research/experiments/cm6-2part-2026z-20261228/probe_cm6_2part.py
  role: probe
  note: 2-part 族の行分類器 (SANDWICH/PURE/ECHO/OTHER)、m≤20 × j≤10 で OTHER=0
- path: research/experiments/cm6-2part-2026z-20261228/verify_cm6_2part.py
  role: verification
  note: 統合検証: wide grid m=1..40 × j=0..24 × z≤80 + deep-z (z≤200) + deep-j (j≤40)、計 116,493 セル ALL PASS BAD=0
- path: research/experiments/cm6-2part-2026z-20261228/output/probe_cm6_2part.txt
  role: output
  note: 分類テーブル (m≤20 × j≤10)
- path: research/experiments/cm6-2part-2026z-20261228/output/verify_cm6_2part.txt
  role: output
  note: 検証実行ログ (116,493 セル ALL PASS)
- path: research/experiments/cm6-2part-2026z-20261228/engine.py
  role: code
  note: pin 447f639d (全キット共通 blob)
- path: research/experiments/cm6-2part-2026z-20261228/MANIFEST-sha256
  role: manifest
date: 2026-12-28
scope: "2-part 族 (m,1^j) on c=j−6 (R=m+2j+z−6)、m≥1、j≥0、z≥0、R≥0。検証範囲: m≤40、j≤24 (wide) / j≤40 (spots)、z≤80 (wide) / z≤200 (spots)。11×11 は管轄外"
evidence: "有限グリッド検証: verify_cm6_2part.py 計 116,493 セル ALL PASS BAD=0 (engine pin 447f639d)。m=1 行は A7 (K3698) として証明済み。それ以外は経験的・未証明 (m>40、j>40、z>200 は未検証)"
---

# 2-part 境界族 (m,1^j) on c=j−6 の経験的分類則 (K3702)

(m,b,1^j) 族 (K3701) の cm6 master theorem 化に必要な b 境界 (b=1 の b-ムーブが
2-part 族に移る) を分類。**m≥8 で全 j PURE (境界の完全な死)**、m=1 は A7 と
構造的同一 (証明済み)、m=2..7 は有限コア。wide-grid 検証 116,493 セル ALL PASS。
**m=1 を除き経験的・未証明。**

## 法則 (詳細は NOTES-cm6-2part.md §1)

σ = (m+j)%2、R = m+2j+z−6 ≥ 0。

- **m=1**: A7 (K3698、証明済み)。k=j+1: k=1: 0@5,2@6,1@≥7 / k=2: 2@4 /
  k=3: 2@{2,4},0@{1,3},1@≥5 / k≥4: sandwich@4。
- **m=2..7**: 有限コア。j の増加とともに ECHO(w,0) → SANDWICH に結晶化し、
  大 j で固定位置 (m=2: @3, m=3: @2, m=4: @1, m=5: @2, m=6: @1, m=7: @0) に。
- **m≥8**: 全 j で PURE(σ)。

## 意義

1. **prove_cm6.py の境界が閉じた**: (m,b,1^j) 帰納に必要な境界は
   ①m=1 行 = A7 (証明済み)、②2-part 族 (本アイテム、m≥8 は純粋で容易)、
   ③A8/S7 (K3700、証明済み)。残る本体は Case A の (d,j) 一様代数
   (K3701 の 13 例外セルが初期条件)。
2. **境界の死の層構造**: 単トークン S7 は m≥8 で移動サンドイッチ (生存)、
   2-part は m≥8 で全 j PURE (死)、3-part は d≥8 で sandwich (生存)。
   「1 の数」と「トークン数」が交互に生死を決める構図。
3. **m≥8 j=0 の PURE は S6 m≥7 純パリティ (K3698) と同一行**:
   R = m+z−6 は S6 スライスの R = m+z−6 と一致。既存定理が本法則の
   一部分をすでに証明している。

## エピステミック状態

- 本法則は経験的・未証明 (m=1 行を除く。有限グリッド検証のみ、範囲は scope 参照)。
- 11×11 は UNKNOWN のまま。
