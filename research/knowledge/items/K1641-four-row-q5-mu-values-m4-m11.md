---
id: K1641
title: "4×m・q=5 盤の極大安全配置の最小サイズ μ(4,m) の厳密決定 m=4..22 完結 — μ(4,11)=μ(4,12)=μ(4,13)=μ(4,14)=12・μ(4,15)=μ(4,16)=13・μ(4,17)=μ(4,18)=14・μ(4,19)=μ(4,20)=15・μ(4,21)=μ(4,22)=16（12停滞はm=14で終了し以後間隔2で漸増）・μ(4,4)=μ(4,5)=μ(4,6)=8・μ(4,7)=9・μ(4,8)=10・μ(4,9)=μ(4,10)=11"
kind: proposition
date: 2026-12-04
experiment: research/experiments/four-row-q5-mu-minimal-maximal-20261204/
topics: [rectangles, maximal-safe]
aliases: [mu four-row q5, 極大安全配置最小サイズ]
relations:
- type: extends
  target: K1501
  note: "K1501 が残課題とした μ(4,11)=12 の確定（11 石以下の不在列挙）を完了。12 石 witness は全体で 349 個"
- type: extends
  target: K1501
  note: "m=12..16 の上界を更新（2026-12-05、m12plus 実験）: m=12..14 は 14→12 石、m=15,16 は 14→13 石。μ(4,12)=μ(4,13)=μ(4,14)=12・μ(4,15)=μ(4,16)=13"
- type: extends
  target: K1501
  note: "m=19 の下界を確定（2026-12-05、m19 実験）: Σ≤13 完全排除で μ(4,19)≥14。K1501 上界 15 石と併せ μ(4,19)∈{14,15}"
- type: extends
  target: K1501
  note: "μ(4,19)=15 を決定（2026-12-06、m19-s14 実験）: Σ=14 全 10 構成・8,284,950 ペアを完全排除（unknown 0）し、K1501 上界 witness 15 石（outer15）を幾何検証。μ(4,m) 表は m=4..19 で完結"
- type: extends
  target: K1501
  note: "μ(4,19)=15 の第二ホスト確認（2026-12-06、full-resweep second-host 実験）: 出版とは独立の単一セッションが Σ=14 全 8,284,950 ペアをフル再掃引（unknown 0・witness 0・nodes 総和 488,113,907）。nodes 総和は perms 5..9 で出版値と完全一致・perms 0..3 で出版両ホスト和の半分と厳密一致"
- type: extends
  target: K0833
  note: "μ(4,21)=μ(4,22)=16 を決定（2026-12-06、m21-m22 実験）: K0857/K1197 の行欠損極大不存在から全極大安全配置は (4,4,4,4) 16 石、新規 16 石 witness 7 件（m=21×3・m=22×4）を幾何検証 7/7 PASS。あわせて m=20 の上界を 15 に訂正: K0833 witness 帯の m=20 SAT witness s4x20q5_rowY3（15 石）を第三系統（カタログ不使用 Fraction）で再検証 PASS。従来の「m=20 上界 16（K1501）」は出典誤帰属（K1501 の witness 帯は m=8..19 のみ）"
- type: extends
  target: K1501
  note: "μ(4,20)=15 を決定（2026-12-06、m20 実験）: Σ=0..13 全 610 構成・15,164,513 ペアと Σ=14 全 10 構成・11,479,800 ペアを完全排除（unknown 0・witness 0・区間タイリング完全・両掃引を単一実験に統合出版・118+151 チャンク・3 セッション協調）。上界は K0833 witness 帯の m=20 SAT witness s4x20q5_rowY3（15 石・第三系統再検証済み）。q=5 の μ(4,m) 表は m=4..22 で完結"
- type: depends_on
  target: K1501
  note: "盤構造の簡約（非水平直線は 4 点以下・行キャップ・遮断円は 5 点以上円）と 12 石 witness を継承"
- type: depends_on
  target: K1677
  note: "m=12..14 の探索は K1677（q=7）のプロファイル別 2 固定行探索の q=5 移植（NEED=0 円ブロック・32bit popcount・2 マスク placed の q=5 固有修正含む）"
- type: depends_on
  target: K0857
  note: "4×21 の行欠損極大安全配置の不存在（クラス分割 SAT 75 インスタンス + 第2石 37 バケット全 UNSAT）。行キャップ 4 と併せ「15 石以下 ⟺ 行欠損」により μ(4,21)≥16"
- type: depends_on
  target: K1197
  note: "4×22 の行欠損極大安全配置の不存在（65 direct + 57 第2石サブバケット全 UNSAT）。同様に μ(4,22)≥16"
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
- path: research/experiments/four-row-q5-mu-m12plus-20261204/README.md
  role: proof
  note: "m=12..14 拡張: 主張・q=5 移植の手法（NEED=0 円ブロック等）・多系統検証・範囲と限界"
- path: research/experiments/four-row-q5-mu-m12plus-20261204/output/summary.json
  role: data
  note: "m=12..14 の掃引統計（590 構成×3、総ペア 577,725/850,214/1,210,304、unknown 0）と検証サマリ"
- path: research/experiments/four-row-q5-mu-m12plus-20261204/scripts/search_mu5.js
  role: verifier
  note: "q=5 移植探索器（K1677 系譜・calib/census/controlW/run/merge モード）"
- path: research/experiments/four-row-q5-mu-m12plus-20261204/scripts/verify_stage_q5.py
  role: verifier
  note: "独立 Python 検証器（census/controlW/stage1/stage2、NEED=0 対応）"
- path: research/experiments/four-row-q5-mu-m12plus-20261204/scripts/verify_witness_q5.py
  role: verifier
  note: "カタログ不使用幾何検証器（Fraction 厳密・安全性+極大性）"
- path: research/experiments/four-row-q5-mu-m19-20261205/README.md
  role: proof
  note: "m=19 下界: Σ≤13 完全排除（610 構成・11,439,082 ペア・unknown 0）・多系統検証・範囲と限界"
- path: research/experiments/four-row-q5-mu-m19-20261205/output/m19/summary_s0_13.json
  role: data
  note: "Σ別掃引統計（grand total 11,439,082 ペア）・タイリング検証は scripts/aggregate_check.py"
- path: research/experiments/four-row-q5-mu-m19-s14-20261206/README.md
  role: proof
  note: "μ(4,19)=15 決定: Σ=14 全 10 構成・8,284,950 ペア完全排除・2 セッション協調の記録・多系統検証（タイリング・ホスト間一致・controlW・幾何・stage2・決定性）・範囲と限界"
- path: research/experiments/four-row-q5-mu-m19-s14-20261206/output/summary_s14.json
  role: data
  note: "Σ=14 全 10 構成の掃引統計（(2,4,4,4) 4 構成×662,796 + (3,3,4,4) 6 構成×938,961 = 8,284,950 ペア・unknown 0・witness 0）"
- path: research/experiments/four-row-q5-mu-m19-s14-20261206/scripts/verify_tiling.py
  role: verifier
  note: "チャンク記録の区間和タイリング検証（全構成の区間和集合が [0,permPairs) を過不足なく被覆）"
- path: research/experiments/four-row-q5-mu-m19-s14-20261206/scripts/xhost_check.py
  role: verifier
  note: "ホスト間一致検証（フル完走の nodes 総和一致・チャンク再走査 byte-identical・紛失レコードの .log 集計一致）"
- path: research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/README.md
  role: proof
  note: "μ(4,19)=15 の第二ホスト全再掃引: 単一セッションで Σ=14 全 8,284,950 ペア（出版の紛失レコード perms 4,7,9 も記録レベルで完全）・出版値との nodes 不変量一致・controlW/幾何 5/5・stage2 120,000 ペア・決定性"
- path: research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/verify/comparison_vs_published.json
  role: data
  note: "第二ホスト全再掃引と出版 summary_s14.json の構成別比較（pairs・unknown・witness・nodes 総和・関係の解釈付き）"
- path: research/experiments/four-row-q5-mu-m21-m22-20261206/README.md
  role: proof
  note: "μ(4,21)=μ(4,22)=16 決定: K0857/K1197 による下界 16 + 新規 16 石 witness 7 件の幾何検証 7/7 PASS・m=20 上界 15 の出典訂正（K0833 witness・第三系統再検証）・outer15 の 4×20 非極大の負記録・範囲と限界"
- path: research/experiments/four-row-q5-mu-m21-m22-20261206/output/witnesses.jsonl
  role: data
  note: "witness 8 件 = 新規 16 石 (4,4,4,4) 満行 witness 7 件（m=21×3・m=22×4・満行は行遮断により極大性は自動）+ K0833 m=20 SAT witness 15 石の第三系統再検証"
- path: research/experiments/four-row-q5-mu-m21-m22-20261206/scripts/verify_witness_q5.py
  role: verifier
  note: "カタログ不使用幾何検証器（出版 m19-s14 実験と byte-identical・sha256 eea2d606）"
- path: research/experiments/four-row-q5-mu-m20-20261206/README.md
  role: proof
  note: "μ(4,20)=15 決定: Σ≤13+Σ=14 完全排除（15,164,513+11,479,800 ペア・3 セッション協調）・上界 witness・多系統検証（controlW 5/5・stage2 60,000 ペア・決定性 byte-identical）・範囲と限界"
- path: research/experiments/four-row-q5-mu-m20-20261206/output/summary_s14.json
  role: data
  note: "Σ=14 全 10 構成の掃引統計（(2,4,4,4) 4 構成×920,550 + (3,3,4,4) 6 構成×1,299,600 = 11,479,800 ペア・unknown 0・witness 0・nodes 総和 681,613,211）"
- path: research/experiments/four-row-q5-mu-m20-20261206/output/summary_s0_13.json
  role: data
  note: "Σ=0..13 全 610 構成の統合統計（15,164,513 ペア・unknown 0・witness 0）"
- path: research/experiments/four-row-q5-mu-m20-20261206/scripts/verify_m20.py
  role: verifier
  note: "タイリング・統合検証（Σ=14 は 10 perm・Σ≤13 は 610 (σ,perm) 组の区間タイリングと不変量チェック）"
status: computed
---

# 4×m・q=5 極大安全配置の最小サイズ μ(4,m) = 8,8,8,9,10,11,11,12,12,12,12,13,13,14,14,15,15,16,16 (m=4..22)

## 主張

4×m 盤・q=5（禁止: 同一円・直線上の 5 点）における極大安全配置の最小サイズ
μ(4,m) は:

| m | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 |
|---|---|---|---|---|---|---|---|----|----|----|----|----|----|----|----|----|----|----|----|
| μ(4,m) | 8 | 8 | 8 | 9 | 10 | 11 | 11 | 12 | 12 | 12 | 12 | 13 | 13 | 14 | 14 | 15 | 15 | 16 | 16 |
| 最小 witness 数 | 77 | 19 | 7 | 8 | 42 | 104 | 4 | 349 | 4* | 2* | 2* | 1* | 1* | 1* | 1* | 1* | 1† | 全† | 全† |

（* m=12..19 の数は「witness を含む 2 固定行ペアの記録数」であり
各サイズの極大安全配置の総数の全数ではない。μ 決定に必要な
「Σ≤k−1 の完全不在」と「Σ=k の存在 ≥1」は両側とも完全に確定。
m=19 の 15 石 witness は K1501 outer15（profile (3,4,4,4)・
rows [[0,4,9],[5,6,9,16],[3,9,12,13],[5,6,9,10]]）で幾何検証済み）
（† m=20 は SAT 由来 witness 1 件〔s4x20q5_rowY3・2 固定行ペア記録数
ではなく witness 数〕。m=21,22 は全極大安全配置がちょうど 16 石
〔K0857/K1197〕のためクラス全体が最小 witness。）

特に:

1. **μ(4,11) = 12**。≤11 石の極大安全配置は存在せず（Σ≤11 全 554
   プロファイルの完全列挙で 0 件）、12 石は 349 個（profile 内訳
   (0,4,4,4):316, (1,3,4,4):16, (2,2,4,4):17）。
   K1501 の残課題（11 石以下の不在列挙）を完了。
2. **μ(4,12) = μ(4,13) = μ(4,14) = 12**（2026-12-05 追加、m12plus 実験）。
   Σ=0..11 全 555 構成（自明な空構成を含む）の 2 固定行ペア
   300,837 / 417,348 / 566,868 を完全排除（unknown 0）、Σ=12 で
   witness 4/2/2 件。K1501 の m=12..14 上界 14 石を 12 石に更新。
   μ(4,m) は m=11..14 で 12 に停滞。
2b. **μ(4,15) = μ(4,16) = 13**（2026-12-05 追加、m12plus 実験）。
   Σ=0..12 全 590 構成の 2 固定行ペア 1,689,638 / 2,312,513 を
   完全排除（unknown 0）、Σ=13 で witness（いずれも profile (1,4,4,4)、
   m=15: [[0],[3,4,11,12],[3,6,9,12],[1,2,13,14]]、
   m=16: [[4],[2,4,11,13],[4,6,9,11],[5,6,7,8]]）。
   **12 停滞は m=14 で終了し m=15 で 13 に増加**。
   K1501 の m=15,16 上界 14 石を 13 石に更新。
2c. **μ(4,17) = 14**（2026-12-05 追加、m12plus 実験）。
   Σ=0..13 全 610 構成・6,233,928 ペアを完全排除（unknown 0、
   Σ=13 は 3,121,200 ペア・20 構成）、Σ=14 で witness
   （profile (2,4,4,4)、rows [[0,5],[3,5,12,14],[5,7,10,12],[6,7,8,9]]）。
   K1501 の m=17 上界 15 石を 14 石に更新。μ は 13 (m=15,16) →
   14 (m=17) と漸増し、witness profile も (1,4,4,4)→(2,4,4,4) と遷移。
2d. **μ(4,18) = 14**（2026-12-05 追加、m12plus 実験）。
   Σ=0..13 全 610 構成・8,509,610 ペアを完全排除（unknown 0）、
   Σ=14 で witness（profile (2,4,4,4)、
   rows [[2,15],[2,4,13,15],[6,7,10,11],[7,8,9,10]]）。
   K1501 の m=18 上界 15 石を 14 石に更新。μ は m=17,18 で 14。
2e. **μ(4,19) = 15**（2026-12-06 決定）。下界: Σ=0..13 全 610 構成の
   2 固定行ペア **11,439,082** を完全排除（unknown 0・witness 0・
   2026-12-05 m19 実験）し、さらに Σ=14 全 10 構成
   （(2,4,4,4) 型 4 構成・各 662,796 ペア + (3,3,4,4) 型 6 構成・
   各 938,961 ペア）の 2 固定行ペア **8,284,950** を完全排除
   （unknown 0・witness 0・2026-12-06 m19-s14 実験）。
   上界: K1501 の outer15 witness（15 石・profile (3,4,4,4)・
   rows [[0,4,9],[5,6,9,16],[3,9,12,13],[5,6,9,10]]）を
   カタログ不使用幾何検証器で安全+極大を検証し PASS。
   よって **μ(4,19) = 15**。μ は 14 (m=17,18) → 15 (m=19) と漸増し、
   witness profile は (2,4,4,4)→(3,4,4,4) と遷移。
   **q=5 の μ(4,m) 表は m=4..19 で完結**（m=20 は 2f-bis・m=21,22 は
   2f で決定済み）。
2f. **μ(4,21) = μ(4,22) = 16**（2026-12-06 決定、m21-m22 実験）。
   下界: 行キャップ 4（L1）により 15 石以下の配置は必ず行欠損型
   （4 行×キャップ 4 で 15 石以下ならある行は 3 石以下）。K0857（4×21:
   クラス分割 SAT 75 インスタンス + 第2石 37 バケット・全 UNSAT）と
   K1197（4×22: 65 direct + 57 第2石サブバケット・全 UNSAT）の
   行欠損極大安全配置不存在により、4×21・4×22 の全極大安全配置は
   行占用 (4,4,4,4)・16 石。上界: 満行 16 石 witness を新規構成
   （m=21: 3 件・m=22: 4 件・満行は空セル追加が必ず水平 5 点共線を
   作るため極大性は自動）し、カタログ不使用幾何検証器で 7/7 PASS。
   よって **μ(4,21) = μ(4,22) = 16**（全極大安全配置がちょうど 16 石）。
   あわせて **m=20 の上界を 15 に訂正**: K0833 witness 帯の m=20 SAT
   witness（s4x20q5_rowY3・15 石・rows [4,4,4,3]）が存在し、第三系統
   （カタログ不使用 Fraction）で再検証 PASS。従来の「m=20 上界 16
   （K1501）」は出典誤帰属（K1501 の witness 帯は m=8..19 のみ）。
   負記録: K1501 outer15（μ(4,19) witness）は 4×20 では極大でない
   （空セル (19,0) が安全に追加可能・m=19 witness の m=20 転用は不可）。
   μ(4,20) の下界は m20 実験（2f-bis）で確定済み。
2f-bis. **μ(4,20) = 15**（2026-12-06 決定、m20 実験
   four-row-q5-mu-m20-20261206・Σ≤13 と Σ=14 を単一実験に統合）。
   下界: Σ=0..13 全 610 構成の 2 固定行ペア **15,164,513** を完全排除
   （unknown 0・witness 0・151 チャンク・2026-12-06 07:04 UTC 完了）し、
   さらに Σ=14 全 10 構成（(2,4,4,4) 型 4 構成・各 920,550 ペア +
   (3,3,4,4) 型 6 構成・各 1,299,600 ペア）の 2 固定行ペア
   **11,479,800** を完全排除（unknown 0・witness 0・118 チャンク・
   3 セッション協調・区間タイリング完全・nodes 総和 681,613,211）。
   上界: K0833 witness 帯の m=20 SAT witness s4x20q5_rowY3
   （15 石・profile (4,4,4,3)・rows [[7,8,12,13],[4,5,6,14],
   [2,7,9,11],[1,4,19]]・第三系統カタログ不使用 Fraction で再検証 PASS）。
   よって **μ(4,20) = 15**。**q=5 の μ(4,m) 表は m=4..22 で完結**:
   8,8,8,9,10,11,11,12,12,12,12,13,13,14,14,15,15,16,16。
   経験則 μ = 13 + ⌊(m−15)/2⌋ は m=15..22 の全 8 幅で成立
   （各幅とも有限全数掃引で μ を決定済み）。
2g. **μ(4,m) ≤ 16（全称キャップ・全 m≥1）**: 行キャップ 4（L1）により
   4×m 盤の安全配置は各行 4 石以下・全体で 16 石以下。空配置から
   「安全を保つ空セル」を 1 つずつ貪欲に追加する延長は有限盤で停止し、
   停止点は極大安全配置（追加可能な空セルが残らない定義そのもの）。
   よって極大安全配置が存在し μ(4,m) ≤ 16 は全 m で成立（K1730）。
   経験則 μ = 13 + ⌊(m−15)/2⌋ は m=23 で 17 を予測するが、キャップに
   より m≥23 への延長は不可（μ(4,23) は 16 以下）。
3. **μ(4,8) = 10** — K1501 の 14/15 石 witness 帯（m=8..19）の m=8 では
   10 石で足りる。μ(4,9)=μ(4,10)=11、μ(4,7)=9、μ(4,4)=μ(4,5)=μ(4,6)=8。
4. m=4..10 の Σ≤15 サイズ別個数を確定
   （例: m=10 は {11:4, 12:2141, 13:148804, 14:2578498, 15:13321284}）。
   m=11 は Σ≤12 まで完了（13..15 は進捗ファイルから再開可能）。
   【2026-12-06 訂正】上記は Σ≤15 のヒストグラムであり、m≥7 には
   別に安全な満行 16 石クラスが存在する（K1730）。サイズ 16 クラスの
   厳密個数は m=4,5,6: 0（完全列挙）・m=7: 257・m=8: 38,427・
   m=9: 2,668,217・m=10: 62,508,741（m=11 以降は K1730 の
   counts_m4_13.txt）。m=4..6 では Σ≤15 ヒストグラムがそのまま
   全体の完全ヒストグラム。
5. カタログ円数（盤上 ≥5 点円）は m=4..11 で 5,10,17,28,39,62,85,112、
   m=12..20 で 139,170,209,250,287,328,375,434,487。
   サイズ別は 5/6/8 点円のみで **7 点円は m=4..20 で不存在**。

## 根拠（有限完全列挙）

- 簡約補題: (L1) 非水平直線は 4×m 盤と 4 点以下で交わり 5 点共線は水平行のみ
  → 行キャップ 4。(L2) 遮断円・違反円はいずれも盤上 5 点以上を通る
  → 円カタログ（5 点以上円: m=4 で 5 円 … m=11 で 112 円）のみが関与。
  (L3) 16 石満杯配置は必ず不安全 → 安全な極大配置は 15 石以下
  → Σ≤15 列挙は全体の完全列挙（m=11 は μ 決定に Σ≤12 で十分）。
  【2026-12-06 エラータム】L3 の結論は m=4,5,6 では真（満行 16 石
  クラスの完全列挙で 0 件を機械確認）だが **m≥7 では偽**: 安全な満行
  (4,4,4,4) 16 石配置が m=7 で初めて存在し（最小幅 m*=7）、m≥8 でも
  ブロック構成で存在する（K1730）。L3 の論証はカタログ円が左端列の
  石を 5 個以上載せることを要求し、満行配置は左端列を回避できる。
  よって「Σ≤15 列挙は全体の完全列挙」は m=4,5,6 のみで成立し、
  m≥7 の列挙結果は 16 石クラスを含まない（μ 値は m=4..22 の全幅で
  不変。μ は最小サイズであり 16 石クラスの存在は最小値を動かさない）。
- m=4..11 の列挙: profile (a0..a3) × bulk 3 行 DFS + extra 行 E ループ。
  カタログ円の石数 cnt を増分更新し cnt≥5 で安全枝刈り、
  葉で cov4/cov3/cov2 被覆判定（円と水平行の交点 ≤2 により判定は完全）。
- m=12..14 の列挙（m12plus 実験）: K1677（q=7）のプロファイル別
  2 固定行探索の q=5 移植。行サイズ列 (a0..a3)∈[0,4]^4 を全列挙し
  2 最小行を固定、残り 2 行を需要ベース分枝探索。q=5 固有:
  円ブロック |C∩S|=4、NEED=0 円ブロック（固定行のみで 4 石が載る円は
  有効・自由行の石は容量 0 で禁止）、32bit popcount（m≥17 で POP16 が
  破綻する移植バグを発見修正）、placed 2 マスク化（m≥16 で 32bit ラップ）。
- m=4..11 の検証: (i) m=4,5 で Python 全数ブルートフォース（独立実装・Fraction）と
  ヒストグラム完全一致、(ii) 枝刈り無効化再列挙が m=6,7,8 と
  m=11 Σ≤11 で同一結果（0 件）、(iii) 独立検証器（4×4 小行列式による
  5 点共円・共線直接判定）で m=4,5 全 8166 件 + m=6..10 最小 witness 全件
  + 標本 + m=11 の 349 件すべて PASS、(iv) m=11 Σ=12 が K1501 の
  small12/small12b を再発見（正の対照）、(v) 決定性（再実行で一致）。
- m=12..14 の検証（多系統・両実装）: (i) 較正 — m=10・m=11 の μ 遷移を
  両方向で再現（Σ=10/11 排除と Σ=11/12 witness、K1641 公表値と一致）、
  (ii) カタログ census — m=4..11 円数が公表値と完全一致、m=12..20 は
  両実装一致、(iii) 幾何検証 — witness 全 21 件（m=10..14）と K1501 上界
  witness 11 件がカタログ不使用・Fraction 厳密検証器で PASS、
  (iv) controlW — 全 witness を独立 Python 実装が再発見（21/21+11/11）、
  (v) stage2 — m=12 Σ=11 標本 1,452 ペアの独立再排除、Σ=12 witness
  構成 1,875 ペアで排除と witness（同一ペア・同一 rows）の独立一致、
  (vi) 決定性（byte-identical 再実行）。
- m=19 Σ=14 の掃引（2026-12-06、m19-s14 実験）: 上記 m12plus 系の
  search_mu5.js を不改変で使用。検証: (i) タイリング — 全 10 構成の
  チャンク区間和が [0,permPairs) を過不足なく被覆、(ii) ホスト間一致 —
  2 セッション協調で perms 0..3 は両ホスト独立完走の nodes 総和完全一致
  （84,594,824/55,279,859/31,447,633/44,460,617）、perms 6,8 の chunk
  再走査が byte-identical、紛失レコードは prev .log 集計と一致、
  (iii) controlW — m=15..18 の μ witness + m=19 上界 witness 5 件を
  Node 探索器が再発見、(iv) 幾何検証 — 同 5 件が Fraction 厳密で PASS、
  (v) stage2 — 両プロファイル型・両ホストから 4×30,000 ペアを独立
  Python 実装で再排除（全件 eliminated）、(vi) 決定性 — 再実行
  byte-identical。stage1 は Σ=14 全チャンク quickfail=0 のため空（開示）。
- μ(4,19) の第二ホスト全再掃引（2026-12-06、full-resweep second-host 実験）:
  出版とは独立の毎時並走実行が同一結論に到達し、第二ホスト検証として
  出版。単一セッションで Σ=14 全 10 構成・8,284,950 ペアをフル再掃引
  （unknown 0・witness 0・nodes 総和 488,113,907・全 61 チャンクが完全な
  JSONL レコードで、出版版でレコードを紛失した perms 4,7,9 も記録レベルで
  完全）。検証: (i) タイリング — 出版 verify_tiling.py 不改変で PASS
  （かつ pairs 総和==permPairs の重複なし検査）、(ii) 出版値との一致 —
  nodes 総和が perms 5..9 で出版 nodes_sum_all_chunks と完全一致
  （perm 5 は出版の分割被覆和と一致）、perms 0..3 で出版両ホスト和の
  半分と厳密一致、(iii) controlW・幾何検証 — 出版と同一の witness 5 件で
  5/5、(iv) stage2 — perms 0,5 の 60,000 ペアずつ計 120,000 ペアを独立
  Python 実装で再排除（全件 eliminated）、(v) 決定性 — perm 1 [0,200000)
  と perm 5 [0,100000) の再実行が byte-identical。

## 範囲と限界

有限機械列挙（q=5・m=4..22・μ 表完結。m=20 は m20 実験で Σ≤13+Σ=14
全排除 + 15 石 witness で決定。m=21,22 は K0857/K1197 の行欠損
不存在 + 16 石 witness で決定・下界側は両 item の有限機械検証 scope を
継承）。
m=11 のサイズ 13..15 のヒストグラムは未完了（μ 値には影響しない）。
m=19 の Σ=15 witness の全数 census は未実施（μ 決定には K1501 witness の
存在確認のみが必要・幾何検証済み）。
μ(4,m) の一般則は未解析の観察事項（m=11..14 の 12 停滞→13→14→15→16
の漸増構造の説明なし。m=15..22 で μ = 13 + ⌊(m−15)/2⌋ という経験則は
観察であって証明ではない。この経験則は μ(4,23)=17 を予測するが、
全称キャップ μ(4,m) ≤ 16（2g・K1730）により m=23 以降への延長は不可）。

【2026-12-06 エラータム】簡約補題 L3「16 石満杯配置は必ず不安全」は
m=4,5,6 でのみ真で m≥7 では偽（安全な満行 16 石配置の最小幅 m*=7・
サイズ 16 クラスの厳密個数 m=7:257・m=8:38,427・m=9:2,668,217・
m=10:62,508,741 は K1730）。これにより item 4 の m=7..10 ヒストグラムは
「Σ≤15 の範囲」であり全体の完全ヒストグラムではない（m=4..6 は完全）。
μ 表（m=4..19）・μ(4,21)=μ(4,22)=16 の決定・m=20 の上下界には
影響しない。あわせて従来版の「経験則は μ(4,23)=16 を予測する」は
算術誤り（13+⌊8/2⌋=17）のため訂正した。
