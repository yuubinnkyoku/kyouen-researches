---
id: K2151
title: "(a,b) 一般箱の予算タイト容量曲線と飽和閾値の達成側: m_sat(2,4)=14・m_sat(2,5)=17・m_sat(3,4)=20・m_sat(2,6)=20（いずれも ceil((3ab+3)/2) と厳密一致、下限=両述語検証済み飽和証人・上限=K2150 系A1）+ capacity(2,4,m)=5,8,10,12,14,16,17..24 (m=1..14・m≥6 予算タイト=m+10)・capacity(2,5,m)=6,9,12,14,16,18,19,21..30 (m=1..17・m≥8 予算タイト=m+13)・capacity(3,4,m) m=8..20 予算タイト=m+16（m=7 は 21≤cap≤22 のギャップ）・capacity(2,6,m) m=9,12..20 予算タイト=m+16（m=6,7,8,10,11 にギャップ）"
kind: theorem
status: proved
topics: [circle-4, collinear-4, 3d-box, maximal-safety, stabilization-length, capacity, pair-sum-budget, explicit-witness, complete-enumeration, budget-tightness]
aliases: [ab capacity curve, budget-tight regime, saturation threshold achieved, m_sat 2-4 2-5 3-4 2-6, pair-sum budget tightness general boxes]
relations:
- type: depends_on
  target: K2150
  note: 上限は K2150 定理A（ペア和予算補題・全称・紙証明）と系A1/A2（minPairs 被覆・m_sat ≥ ceil((3ab+3)/2)）。本項目は達成側（下限証人）を与え、(2,4),(2,5),(3,4),(2,6) で閾値の厳密性を確定。K2150 未解決①「一般 (a,b) 箱の予算タイト性の達成側」をこの4箱で解決
- type: related
  target: K1936
  note: 禁止組生成器の較正（B(3,3,m) 組数 m=3..7 が出版表と完全一致）
- type: related
  target: K1743
  note: 既知の小箱容量 (2,4,4)=12・(2,4,5)=14・(3,4,4)=15 を探索器較正点として再現
- type: related
  target: K1744
  note: (2,3,m)=min(m+7,18) が m=5..11 で本キットの完全再計算と完全一致（全レベル予算タイト）。飽和点 m=11=ceil(21/2) も予算閾値と一致
- type: related
  target: K1928
  note: (2,2,8)=12 飽和証人を再現・検証。m_sat(2,2)=8=ceil(15/2) と整合
- type: related
  target: K1922
  note: (3,3,4)=13 が K1922 センサス出版値と一致（較正点）
artifacts:
- path: research/experiments/ab-budget-tightness-20261212/scripts/ablib.js
  role: code
  note: (a,b,m) 一般化禁止組生成器（Ptolemy 等号 BigInt / 有理数外心+共面性の2述語・feas モード）。K1936 出版表と一致
- path: research/experiments/ab-budget-tightness-20261212/scripts/capsearch_ab.js
  role: code
  note: 容量探索器（プロファイル全列挙×格子自己同型群正準化×増分対称性枝刈り・高さ反転正準化・ペア和単射性で2+2組を厳密処理・armed機構は包含semantics・P2/P4枝刈り・mono価値順序・dirty-state リセット）。バグ履歴は README に文書化
- path: research/experiments/ab-budget-tightness-20261212/scripts/verify_ab.js
  role: code
  note: 証人独立検証器（全 C(N,4) 組×2述語・列石数・高さ範囲検査）
- path: research/experiments/ab-budget-tightness-20261212/scripts/quadgen_ab.js
  role: code
  note: 禁止組カウンタ（countall・較正用）と feas JSON 生成
- path: research/experiments/ab-budget-tightness-20261212/scripts/drive_curve.js
  role: code
  note: 容量曲線ドライバー（resumable JSONL・N_budget から降順・UNSAT完走/SAT/タイムアウト区別・証人自動検証）
- path: research/experiments/ab-budget-tightness-20261212/output/curve_2_4.jsonl
  role: data
  note: (2,4) 全曲線 m=1..14（全レベル完走・14証人）
- path: research/experiments/ab-budget-tightness-20261212/output/curve_2_5.jsonl
  role: data
  note: (2,5) 全曲線 m=1..17（全レベル完走・17証人）
- path: research/experiments/ab-budget-tightness-20261212/output/curve_3_4.jsonl
  role: data
  note: (3,4) 曲線 m=1..20（m=7 の N=22 のみ未確定・20証人）
- path: research/experiments/ab-budget-tightness-20261212/output/curve_2_6.jsonl
  role: data
  note: (2,6) 曲線 m=1..20（m=6,7,8,10,11 にギャップ・15証人）
- path: research/experiments/ab-budget-tightness-20261212/output/curve_3_3.jsonl
  role: data
  note: 較正: (3,3) m=1..7 が K2150 出版曲線と完全一致
- path: research/experiments/ab-budget-tightness-20261212/output/curve_2_3.jsonl
  role: data
  note: 較正: (2,3) m=5..11 が K1744 min(m+7,18) と完全一致
- path: research/experiments/ab-budget-tightness-20261212/output/witnesses/
  role: data
  note: 85証人 w_a_b_m_N.json（全て両述語で違反0・curve_*.jsonl の verified フラグ）
- path: research/experiments/ab-budget-tightness-20261212/README.md
  role: doc
  note: 主結果表・証拠区分（紙証明/構成/完全列挙/ギャップ）・較正表・バグ履歴・再現手順・MANIFEST-sha256
scope: >-
  曲線4点ゲーム（q=4・共円または共線の4点禁止）の3D箱 B(a,b,m) における
  容量曲線の (a,b) 一般化。(1) K2150 のペア和予算上限の達成側を (2,4),(2,5),
  (3,4),(2,6) で確定し、飽和閾値 m_sat=ceil((3ab+3)/2) の厳密性を7箱
  （既出版 (2,2),(2,3),(3,3) を含む）で確認。(2) 予算タイト領域の開始点
  m_tight の実測（(2,4)=6, (2,5)=8, (3,4)=8, (2,6)=9/12）と予算不足領域の
  完全列挙。(3) 未確定ギャップの正確な区間開示（(3,4,7)∈{21,22}、
  (2,6) m=6,7,8,10,11）。11×11 空盤・verdicts には影響しない。
---

## 主結果

**m_sat(2,4)=14, m_sat(2,5)=17, m_sat(3,4)=20, m_sat(2,6)=20。**
いずれも ceil((3ab+3)/2) と厳密一致。証明: 下限は検証済み飽和証人
（3ab 点・両述語で全 C(N,4) 組違反0）、上限は K2150 系A1
（m_sat ≥ ceil((3ab+3)/2)）と m = m_sat−1 での予算上限
N_budget = 3ab−1 < 3ab（K2150 定理A から自明）。

既出版の (2,2)=8（K1928）・(2,3)=11（K1744）・(3,3)=15（K2150）と合わせ、
**7箱すべてで m_sat = ceil((3ab+3)/2) が厳密に成立**。
一般予想「m_sat(a,b) = ceil((3ab+3)/2)」の達成側は (a,b) ≤ (3,4) の全箱で確認済み。

## 容量曲線（完全確定部分）

- **capacity(2,4,m)** = 5,8,10,12,14,16,17,18,19,20,21,22,23,24 (m=1..14)。
  m=6..14 は予算タイト（=N_budget=m+10）。m=1..5 は予算不足
  （cap < N_budget、上位レベル UNSAT 完走で確定）。
- **capacity(2,5,m)** = 6,9,12,14,16,18,19,21,22,...,30 (m=1..17)。
  m=8..17 は予算タイト（=m+13）。m=7 は 19 < 20（N=20 UNSAT 完走）。
- **capacity(3,4,m)** = 6,10,13,15,18,20,21..22,24,25,...,36 (m=1..20)。
  m=8..20 は予算タイト（=m+16）。m=5,6 は予算不足。**ギャップ: m=7 ∈ {21,22}**
  （N=23 UNSAT 完走・N=21 SAT・N=22 は 90..120s で未確定）。
- **capacity(2,6,m)** = 6,10,13,16,18,19..20,21..22,22..23,25,24..26,25..27,
  28,29,30,31,32,33,34,35,36 (m=1..20)。m=9,12..20 は予算タイト（=m+16）。
  **ギャップ: m=6 ∈ {19,20}, m=7 ∈ {21,22}, m=8 ∈ {22,23},
  m=10 ∈ {24,25,26}, m=11 ∈ {25,26,27}**（下限証人は全て検証済み）。

## 証拠の区分

- **上限（全称・紙証明）**: K2150 定理A・系A1/A2 をそのまま使用（再証明しない）。
- **下限（構成的）**: 85証人、全て Ptolemy 等号（BigInt）と有理数外心+共面性の
  独立2述語で全 C(N,4) 組を検査し違反0。
- **精確値**: 証人 + 上位全レベルの完全列挙 UNSAT（timeout なし完走）。
  探索は列プロファイル全列挙（格子自己同型群正準化・高さ反転正準化）×
  高さ割当完全 DFS、枝刈りは全て必要条件。
- **ギャップ**: タイムアウトレベル。区間として開示し過大主張しない。

## 較正

探索器は出版値と系統的に較正: 禁止組数 B(3,3,m) m=3..7 = K1936、
(3,3) 曲線 m=1..7 = K2150（UNSAT 側含む完全一致）、(2,3) 曲線 m=5..11 =
K1744 min(m+7,18)（完全一致）、点値 (2,4,4)=12・(2,4,5)=14・(3,4,4)=15 =
K1743、(2,2,8)=12・(2,3,11)=18・(3,3,15)=27 = K1928/K1744/K2150。
再構築時に発見した実装バグ2系統（マスク包含 semantics・TIMEOUT 後の状態汚染）
は修正済みで、実験キットの README に文書化。汚染下の偽 UNSAT は破棄・再計算済み。

## 未解決・次課題

1. ギャップクローズ: (3,4,7,N=22)、(2,6) m=6,7,8,10,11 の未確定レベル。
   決定的探索では 90..120s で未確定。ランダム化リスタート等の工夫が必要。
2. (2,7), (3,5) の飽和閾値（予想 23, 24）。飽和証人は 42, 45 点で未発見。
3. budget-perfect 証人のペア和割当構造の一般則（K2150 未解決②）。
4. 予算タイト開始点 m_tight(a,b) の一般則: 実測 (2,3)=5, (3,3)=8, (2,4)=6,
   (2,5)=8, (3,4)=8, (2,6)=9（m=10,11 未確定だが m=9 と m≥12 はタイト）。
5. m=1（純2D・共円+共線4点禁止）の容量: (2,4)=5, (2,5)=6, (2,6)=6, (3,4)=6,
   (3,3)=5。2D格子の no-4-concyclic-or-collinear 最大集合として独立研究価値。
