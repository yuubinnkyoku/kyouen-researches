---
id: K1641
title: "4×m・q=5 盤の極大安全配置の最小サイズ μ(4,m) の厳密決定 m=4..11 — μ(4,11)=12（12石349個・11石以下不在）・μ(4,4)=μ(4,5)=μ(4,6)=8・μ(4,7)=9・μ(4,8)=10・μ(4,9)=μ(4,10)=11"
kind: proposition
date: 2026-12-04
experiment: research/experiments/four-row-q5-mu-minimal-maximal-20261204/
topics: [rectangles, maximal-safe]
aliases: [mu four-row q5, 極大安全配置最小サイズ]
relations:
- type: extends
  target: K1501
  note: "K1501 が残課題とした μ(4,11)=12 の確定（11 石以下の不在列挙）を完了。12 石 witness は全体で 349 個"
- type: depends_on
  target: K1501
  note: "盤構造の簡約（非水平直線は 4 点以下・行キャップ・遮断円は 5 点以上円）と 12 石 witness を継承"
artifacts:
- path: research/experiments/four-row-q5-mu-minimal-maximal-20261204/README.md
  role: proof
  note: "主張・簡約補題 L1-L3・手法・多系統検証・再現コマンド・範囲と限界"
- path: research/experiments/four-row-q5-mu-minimal-maximal-20261204/output/mu4m_results_20261204.json
  role: data
  note: "各 m の μ・完全ヒストグラム（m=11 は Σ≤12）・カタログ円数"
- path: research/experiments/four-row-q5-mu-minimal-maximal-20261204/output/min_witnesses_m4_m11.json
  role: data
  note: "各 m の最小サイズ witness 全件（77+19+7+8+42+104+4+349）"
- path: research/experiments/four-row-q5-mu-minimal-maximal-20261204/scripts/enum_mu4m.js
  role: verifier
  note: "JS 列挙器（profile×bulk/extra フレームワーク・円カタログ・枝刈り・resume 対応）"
- path: research/experiments/four-row-q5-mu-minimal-maximal-20261204/scripts/verify_witness.py
  role: verifier
  note: "独立検証器: 5 点共円・共線を 4×4 小行列式で直接判定（円方程式不使用）"
- path: research/experiments/four-row-q5-mu-minimal-maximal-20261204/scripts/brute_mu4m.py
  role: verifier
  note: "Python 全数ブルートフォース（m=4,5 の基準・Fraction 円方程式）"
status: computed
---

# 4×m・q=5 極大安全配置の最小サイズ μ(4,m) = 8,8,8,9,10,11,11,12 (m=4..11)

## 主張

4×m 盤・q=5（禁止: 同一円・直線上の 5 点）における極大安全配置の最小サイズ
μ(4,m) は:

| m | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|----|----|
| μ(4,m) | 8 | 8 | 8 | 9 | 10 | 11 | 11 | 12 |
| 最小 witness 数 | 77 | 19 | 7 | 8 | 42 | 104 | 4 | 349 |

特に:

1. **μ(4,11) = 12**。≤11 石の極大安全配置は存在せず（Σ≤11 全 554
   プロファイルの完全列挙で 0 件）、12 石は 349 個（profile 内訳
   (0,4,4,4):316, (1,3,4,4):16, (2,2,4,4):17）。
   K1501 の残課題（11 石以下の不在列挙）を完了。
2. **μ(4,8) = 10** — K1501 の 14/15 石 witness 帯（m=8..19）の m=8 では
   10 石で足りる。μ(4,9)=μ(4,10)=11、μ(4,7)=9、μ(4,4)=μ(4,5)=μ(4,6)=8。
3. m=4..10 の Σ≤15 サイズ別個数（完全ヒストグラム）を確定
   （例: m=10 は {11:4, 12:2141, 13:148804, 14:2578498, 15:13321284}）。
   m=11 は Σ≤12 まで完了（13..15 は進捗ファイルから再開可能）。

## 根拠（有限完全列挙）

- 簡約補題: (L1) 非水平直線は 4×m 盤と 4 点以下で交わり 5 点共線は水平行のみ
  → 行キャップ 4。(L2) 遮断円・違反円はいずれも盤上 5 点以上を通る
  → 円カタログ（5 点以上円: m=4 で 5 円 … m=11 で 112 円）のみが関与。
  (L3) 16 石満杯配置は必ず不安全 → 安全な極大配置は 15 石以下
  → Σ≤15 列挙は全体の完全列挙（m=11 は μ 決定に Σ≤12 で十分）。
- 列挙: profile (a0..a3) × bulk 3 行 DFS + extra 行 E ループ。
  カタログ円の石数 cnt を増分更新し cnt≥5 で安全枝刈り、
  葉で cov4/cov3/cov2 被覆判定（円と水平行の交点 ≤2 により判定は完全）。
- 検証: (i) m=4,5 で Python 全数ブルートフォース（独立実装・Fraction）と
  ヒストグラム完全一致、(ii) 枝刈り無効化再列挙が m=6,7,8 と
  m=11 Σ≤11 で同一結果（0 件）、(iii) 独立検証器（4×4 小行列式による
  5 点共円・共線直接判定）で m=4,5 全 8166 件 + m=6..10 最小 witness 全件
  + 標本 + m=11 の 349 件すべて PASS、(iv) m=11 Σ=12 が K1501 の
  small12/small12b を再発見（正の対照）、(v) 決定性（再実行で一致）。

## 範囲と限界

有限機械列挙（q=5・m=4..11）。m≥12 は open。m=11 のサイズ 13..15 の
ヒストグラムは未完了（μ 値には影響しない）。μ(4,m) の一般則
（m+2 の挙動から m=11 で 12 への停滞など）は未解析の観察事項。
