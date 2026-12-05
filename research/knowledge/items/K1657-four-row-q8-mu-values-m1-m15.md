---
id: K1657
title: "4×m・q=8 盤の極大安全配置の最小サイズ μ(4,m) の厳密決定 m=1..15 — μ(4,8)=25・μ(4,9)=26・μ(4,10)=27（新規）・μ(4,4..7)=3m+3・μ(4,m)=min(3m+3, m+17, 28)（全 m≥4）"
kind: proposition
date: 2026-12-04
experiment: research/experiments/four-row-q8-mu-minimal-maximal-20261204/
topics: [rectangles, maximal-safe, variants]
aliases: [mu four-row q8, 極大安全配置最小サイズ, 4行q8 μ値]
relations:
- type: extends
  target: K1641
  note: "4×m の μ(4,m) を q=5 から q=8（q=2w 境界）へ拡張。E=盤\\S 特徴づけ・単独円計数・framework 完全列挙の手法は同型だが実装は独立"
- type: depends_on
  target: K0077
  note: "m≥16 の μ=28 は K0077（m≥11 全極大 28 石・g(S)=(28−|S|) mod 2）からの系。m=10 27石 witness は正の対照（本項で最小性を強化）"
- type: depends_on
  target: K0317
  note: "8点円カタログ census（m≤72 で局部円 (1,3,3,1) 型のみ・C8(m)=[m−3]₊）。本実験は m≤12 を Fraction 厳密演算で独立再列挙し一致"
- type: depends_on
  target: K0813
  note: "P(4)=8（円と水平線の交点≤2）により円違反は盤上ちょうど 8 点の円のみ"
- type: verifies
  target: K0077
  note: "m=12..15 の容量超え欠損レベル（m=12: 21..24、m=13: 25..28、m=14: 29..32、m=15: 33..36）を独立手法で完全排除し K0077 の m≥11 主張を再検証"
- type: related
  target: K1654
  note: "3行版 μ(3,m) の q≥7 tail（3·min(m,q−1)）に対し、4行 q=8 は q=2w 境界で円違反が残るケース。μ(4,8..10)=25,26,27 の m+17 帯は 3行版にない構造"
- type: related
  target: K1718
  note: "本項実験出力の deficientHist（|E| キー・Σ=4m−|E|）・witnessCountAtMax・family 内訳・dfs rowfilter 分割が、K1718 の仮定なし幾何直接センサス（E特徴づけ定理不使用・from-scratch カタログ・定義通りの安全/極大判定）と完全一致。μ..壁の全レベル表は K1718 で確定"
artifacts:
- path: research/experiments/four-row-q8-mu-minimal-maximal-20261204/README.md
  role: proof
  note: "主張・E特徴づけ定理（証明）・計数補題・手法・多系統検証・再現コマンド・範囲と限界"
- path: research/experiments/four-row-q8-mu-minimal-maximal-20261204/output/mu4m_q8_results_20261204.json
  role: data
  note: "μ表 m=1..15・閉形式・m=4..7 完全ヒストグラム・m=8..10 witness 数と family 内訳・m=12..15 空レベル・検証記録"
- path: research/experiments/four-row-q8-mu-minimal-maximal-20261204/output/witnesses_mu_level.jsonl
  role: data
  note: "μレベル witness 全 8964 件（m=4..10 で 8,36,144,256,400,1720,6400）"
- path: research/experiments/four-row-q8-mu-minimal-maximal-20261204/output/capacity_witnesses_m11_m15.json
  role: data
  note: "m=11..15 容量 28 石 witness（明示族 row0=row3={1..m−7}, row1=row2={m−7..m−4}∪{0..m−12}）"
- path: research/experiments/four-row-q8-mu-minimal-maximal-20261204/output/catalog_q8_m1_12.json
  role: data
  note: "8点円カタログ m=1..12（Fraction 厳密・K0317 と一致）"
- path: research/experiments/four-row-q8-mu-minimal-maximal-20261204/scripts/enum_mu4m_q8.js
  role: verifier
  note: "JS 列挙器（m≤7 全数ブルートフォース + 行ベクトル×X/Y分解×単独円単射割当 framework、dump モード付き）"
- path: research/experiments/four-row-q8-mu-minimal-maximal-20261204/scripts/brute_mu4m_q8.py
  role: verifier
  note: "Python 独立再実装（m=4..7 全数ブルートフォース・m=8..10 μレベル・m=12,13 スポット）全件一致"
- path: research/experiments/four-row-q8-mu-minimal-maximal-20261204/scripts/verify_witness.py
  role: verifier
  note: "カタログ不使用幾何検証器（全三点組円・全ペア直線の直接計数で安全+極大を検証）"
- path: research/experiments/four-row-q8-mu-minimal-maximal-20261204/scripts/catalog.py
  role: verifier
  note: "8点円カタログ独立全列挙（Fraction 厳密演算・m=1..12）"
status: computed
---

# 4×m・q=8 極大安全配置の最小サイズ μ(4,m) = 4,8,12,15,18,21,24,25,26,27,28,28,28,28,28 (m=1..15)

## 主張

4×m 盤・q=8（禁止: 同一円・直線上の 8 点）における極大安全配置の最小サイズ μ(4,m) は:

| m | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | ≥16 |
|---|---|---|---|---|---|---|---|---|---|----|----|----|----|----|----|-----|
| μ(4,m) | 4 | 8 | 12 | 15 | 18 | 21 | 24 | 25 | 26 | 27 | 28 | 28 | 28 | 28 | 28 | 28 |

特に:

1. **閉形式 μ(4,m) = min(3m+3, m+17, 28)（全 m ≥ 4）**。
   m=4..7 は 3m+3 帯、m=8..10 は m+17 帯（最大欠損 E は常に欠損行 4 セル:
   |E|max = 3(m−7)+4）、m≥11 は 28 天井。
2. **μ(4,8)=25・μ(4,9)=26・μ(4,10)=27 は新規**（K0077 は m≥11 と m=10 の 27 石
   witness のみ既知で、最小性は未決だった）。μレベル witness は 400・1720・6400 個。
3. **μ(4,4)=15 … μ(4,7)=24 (=3m+3) は証明付き**（上界: 単独円計数 |E| ≤ m−3、
   下界: 明示 witness。全数ブルートフォースと完全一致）。
4. **m=12..15 の容量超え欠損レベルを完全排除**（m=12: |E|=21..24、m=13: 25..28、
   m=14: 29..32、m=15: 33..36 が全て 0 件）し、K0077 の m≥11 排除を独立手法で再検証。
   μ(4,11..15)=28 は計数上界+明示容量 witness 族で成立。

## 根拠

- **E特徴づけ定理（証明）**: S 極大安全 ⟺ E=盤\S が (1) 各カタログ円 ≥1 空き、
  (2) 各行 ≥ m−7 空き、(3) 各空きセルは行遮断（行の空き=m−7）または単独円サービス
  （|C∩E|={x} の円が x を含む）。円違反は P(4)=8（K0813）より盤上ちょうど 8 点の円のみ、
  直線違反は水平行のみ（非水平直線は ≤4 点）。カタログは K0317 census
  （本実験で m≤12 を Fraction 厳密演算の独立全列挙で再確認: 局部円 C_k のみ、m−3 個）。
- **計数補題（証明）**: 単独円は 1 セルしかサービスできない → 欠損行の空き総数 ≤ m−3。
  m≤7 では全空きがサービス要 → |E| ≤ m−3 → μ ≥ 3m+3（witness で達成）。
- **列挙**: 行ベクトル（e_r ≥ m−7・欠損計数 ≤ m−3）→ X セル（欠損行・円被覆セルのみ）→
  単独円単射割当 → F 回避 Y セル（行遮断行）→ 被覆判定。特徴づけ定理により完全。
  m=4..7 では仮定なし全数ブルートフォース（円和集合 2^|union|）とヒストグラム完全一致。
- **検証**: (i) JS brute = JS framework = Python brute = Python framework（m=4..7 完全
  ヒストグラム）、(ii) Python 独立再実装が μレベル件数 400/1720/6400 と空レベルを完全再現、
  (iii) カタログ不使用幾何検証器（全三点組円・全ペア直線の直接計数）で μレベル witness
  全 8964 件 + 容量 witness 5 件が PASS、負の対照で健全性確認、
  (iv) μ(4,10)=27 は K0077 の m=10 27 石 witness と整合。

## 範囲と限界

- m=8..10 のμ値は証明済み特徴づけ上の完全列挙による機械決定
  （m=10 の |E|=14 排除は機械のみ。|E|=15,16 は手証明あり）。
  m=1..7 は証明+仮定なし全数列挙の双方。m≥16 は K0077（証明済み）に還元し、
  本項の独立再検証は m=15 まで。
- m=8..10 のμ..壁レベルのヒストグラムは本実験出力に含まれる
  （mu4m_q8_results_slim.json の deficientHist・キーは |E|=空きセル総数・
  Σ=4m−|E| で読む。項目本文では μレベル witness 数のみ展開していた）。
  μ未満レベルは定義より 0（dfs は m=8 |E|=8・m=9 |E|=11,12・
  m=10 |E|=14..16 も走査済みで空）。全レベルの独立確定と
  |E| キー解釈の確認は K1718（2026-12-05 追記）。- min(3m+3, m+17, 28) の m≥16 直接証明（K0077 不使用）は open。
- μは極大サイズ最小の量で勝敗・Grundyを含まない（m≥11 の Grundy は K0077 の帰結としてのみ言及）。
