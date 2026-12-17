---
id: K2559
title: "first(q0) ≤ nfull*(q0) の初等定理（盤フィット弱形の全称化）+ nfull*−first ギャップの完全分解（62分母: 分布 {0:40, 1:7, ≥2:15}・窓形の全称反例確定・loophole 発生率 6/62）"
kind: proposition
status: proved
topics:
- first-appearance
- class-invariant
- board-fit
- circle-lattice-points
- number-theory
aliases:
- theorem (elementary): first(q0) <= nfull*(q0) for every q0 with a primitive >=5-point class at minM; the class realizing nfull* fits entirely in an nfull* x nfull* board and integer translation preserves the reduced denominator
- complete gap table over q0=3..64 (62 denominators): gap distribution {0:40, 1:7, >=2:15}, max gap 23 at q0=63; the window form first in {nfull*, nfull*-1} is refuted as a universal rule with 15 counterexamples (the K2549-era belief "q0=11 only, others <=1" was a selection artifact of appeared denominators)
- mechanism decomposition: subset(minM) mechanism (a minM class contains a 5-subset strictly tighter than its full bbox) in 10 of 15 gap>=2 cases; loophole mechanism (no minM class achieves first, witness M > minM) in {21, 25, 41, 47, 53, 63}, incidence 6/62
relations:
- type: proves
  target: K2547
  note: 同項の盤フィット則の弱形 first(q0) ≤ nfull*(q0) を全称定理として証明（出現済み15分母の観察から昇格）。窓形 first∈{nfull*,nfull*−1} は全称形が反例確定（15反例）
- type: extends
  target: K2549
  note: 同項の次課題3（nfull*−ncut* ギャップ≥2 の条件）を完全表の下で再評価: ギャップ≥2 は 15/62 で珍しくなく、subset と loophole の2機序に分解
- type: depends_on
  target: K2554
  note: first 表（q0=1..80）と同一性定理に依存
- type: related
  target: K2544
  note: loophole 6 分母（21,25,41,47,53,63）は minM が first を達成しない例として K2544 の minq 構造（FIRSTHIT）と対になる
- type: related
  target: K2557
  note: growth フィット（first ≈ 3.95·q0^0.795・R²≈0.69）は K2557 が q0≤100 全体で独立に実施したフィット（β=0.795・R²=0.687）と指数が一致。本項のギャップ分析自体は q0≤64 のみを使用し K2557 の表には依存しない
artifacts:
- path: research/experiments/first-ext-xcheck-gap-0315z-20261217/outputs/gap-analysis.json
  role: data
  note: 62 分母の gap 表（nfull*・first・gap・minM・witnessM・機序分類）+ 分布・loophole 集合
- path: research/experiments/first-ext-xcheck-gap-0315z-20261217/scripts/gap_analysis.py
  role: verifier
  note: gap 表の構築スクリプト（nfull-audit.json〔2250z kit〕と first 表〔0130z kit〕から・弱形 62/62・負ギャップ 0 を検査）
- path: research/experiments/first-ext-xcheck-gap-0315z-20261217/README.md
  role: documentation
  note: ギャップ分析の方法と機序分類の定義
scope: q0=3..64（nfull* は K2547 監査の 62 分母）のギャップ表は有限計算。定理 first(q0)≤nfull*(q0) は全称（minM に原始 ≥5 点類が存在する限り）。11×11 空盤は UNKNOWN 不変・verdicts 不消費
evidence: elementary_proof_via_minM_class_board_fit_and_translation_denominator_preservation_complete_gap_table_62_denominators_two_mechanism_decomposition_witnessM_vs_minM_classification_negative_gap_zero_62_62
---

# first ≤ nfull* の定理とギャップの完全分解

## 定理（弱形盤フィット則の全称化）

> **first(q0) ≤ nfull*(q0)**（minM(q0) に原始かつ ≥5 点の類が存在
> する限り、すべての q0 で成立）。

証明（初等）: nfull*(q0) を達成する minM の原始類（≥5 表現）を
1つ取る。類の点 P=(z+w0)/q0 全体の bbox は nfull*×nfull* に収まる
（nfull* の定義）。この bbox を nfull* 辺の盤に整数平行移動で
載せると、円は盤内に ≥5 点を持ち、K2543 の RC 対応により中心の
簡約分母は q0・整数平行移動は簡約分母を保存する（K2554 同一性定理
と同じ補題）。ゆえにこの円は nfull*×nfull* 盤の盤円として出現し
first(q0) ≤ nfull*(q0)。∎

これにより K2547 の「弱形 first≤nfull*（15/15 観察）」は観察から
定理へ昇格した（62/62 は一致性検査として付随）。

## ギャップの完全分解（q0=3..64・62 分母）

gap := nfull*(q0) − first(q0)（≥0・定理より負にならない）。

- **分布**: {0: 40, 1: 7, ≥2: 15}。最大 23（q0=63）。
- **窓形 first∈{nfull*, nfull*−1} の全称形は反例確定**: 15 反例
  （11, 15, 20, 21, 23, 25, 35, 39, 41, 43, 47, 55, 59, 61, 63）。
  K2549 期末時点の「gap≥2 は q0=11 のみ・他は ≤1」は出現済み分母
  （gap=0/1 に偏って早期出現する選択バイス）によるものだった。
- **機序分解**（witnessM と minM の比較）:
  - **subset(minM) 型**（10/15）: minM の類の 5 点部分集合が
    フル bbox より小さい盤に収まる。15, 20, 23, 35, 39, 43, 55,
    59, 61（+11・K2549 の記録から M=27625=minM）。
  - **loophole 型**（6/62）: minM のどの類も first を達成せず、
    witness M > minM。{21, 25, 41, 47, 53, 63}。
    q0=63 が最大 gap 23（minM 45,351,085→ncut5 213 に対し
    M=51,642,565→190）。
- gap=1 の 7 分母のうち q0=53 は loophole（M=11,153,545>10,414,625）。
  残り（3, 4, 9, 10, 16, 46）は witness 記録なし（出版値確定）。

## growth 傾向（参考・K2557 と一致）

first の大域傾向としての冪則フィット（指数 0.795）は K2557 が
q0≤100 の完全表で独立に実施済み（R²=0.687）であり、本セッションの
再計算も同一の指数を与えた（R²≈0.69）。フィットは乖離が大きく
（残差 sd ~40・first/q0 ∈ [0.6, 5.9]）、全称主張ではない。first の
変動は witness M の素因数構造（loophole・類の広がり）に支配される。

## エピステミック状態

定理（first≤nfull*）は全称・初等証明。ギャップ表・機序分類は
62 分母の有限計算（分類は witness 記録に依存・q0=11 は K2549 の
記録から）。loophole 発生の算術的条件（どの minM 構造が first を
達成しないか）は未解決。growth フィットはヒューリスティック。
11×11 空盤は UNKNOWN 不変・verdicts 不消費。

## 次課題

1. loophole 型の算術的特徴づけ（minM の類計数・類の幾何と
   ncut5 の関係から「minM が first を達成する条件」を予想→証明）。
2. subset 型の一般則（フル bbox と最小 5 点部分集合の差の理論化）。
3. nfull* の q0=65..100 拡張（nfull_audit.py の移植・gap 表の延長）。

## アドエンダム（0315z 追加・loophole 集合の訂正 8/62 と dichotomy）

**訂正**: minM（K2544 完全表）の原始類の ncut5 を直接計算すると、
loophole（minM が first を達成しない）は **8 分母
{9, 21, 25, 41, 46, 47, 53, 63}**（発生率 8/62）。
本文の 6 分母は witnessM 記録ベースの分類で、first 表に witnessM の
記録がなかった q0=9・46 が unknown に分類されていた。両分母とも
witness M > minM を認証（q0=9: M=32,045 > 27,625・
q0=46: M=791,282 > 772,850・config_enum s=first 実行 +
出版 class_check.py で ncut5 = first を再現）。

**dichotomy 法則（62/62・全称形は予想）**: minM の原始類の
ncut5 最小値はすべての q0 ∈ [3, 64] で {first(q0), nfull*(q0)} の
いずれかちょうど（中間値なし）。loophole ⟺ 最小値 = nfull* > first、
すなわち minM の最良 5 点部分集合が argmin 類のフル bbox と一致し
部分集合の緩みがゼロ。

**loophole 8 分母の witness**（kit
`loophole-support-0315z-20261217`・outputs/loophole-witnesses.json）:
比 witnessM/minM ∈ [1.024, 1.244]。minM・witness とも素因数は
すべて ≡ 1 mod 4（q0=46 は +単一の 2）で、これは K2560 の支持族
定理により全称的に必然。5/8 は大きな共通核を共有
（q0=63: 5·13·37·109 共通・173→197 交換・q0=9/21: 5·13·17・
q0=25: 17·29·37・q0=53: 5·13·29）。q0=21 の witness 1,022,125 は
q0=29 の minM と一致。

機序分類の更新: subset(minM) 型 10 件・loophole 型 8 件（gap≥2 は
15 = subset 10 + loophole {21, 25, 41, 47, 63}・gap=1 の loophole
は {9, 46, 53}）。loophole 発生の算術的条件（どの minM 構造が
first を達成しないか）は引き続き未解決だが、探索は K2560 の族 F に
制限できる。

## アドエンダム 2（0430z 追加・witness の大域最小性確定と valley 構造）

kit `loophole-minwitness-0430z-20261217`（K2561）により、loophole 8 分母の
witness は**すべて大域最小**（M\* = witnessM）であることが確定した。
F ∩ [minM, witnessM] の昇順全列挙（1,048,205 メンバー・3 vantage 完全一致）
で、ncut5min = first を満たす M は各区間で witness ただ 1 つ。

- **中間 carrier 4 件の発見**（いずれも新規・原始 ≥5 類を持つが first を
  達成しない）: q0=25 の 1,723,189（ncut5min = 101 = nfull\*）・
  q0=41 の 3,806,725（94 = nfull\*）・q0=47 の 6,569,225（108）・
  q0=53 の 10,960,325（122）。
- **ncut5min > nfull\* の実例 2 件**: q0=47（108 > 103）・q0=53（122 > 108）。
  ncut5min は M について単調でなく、minM の類が最もコンパクトとは
  限らない（gap の有限計算・nfull\* 再計算は 8 分母とも出版値一致）。
- dichotomy は 3 vantage（Node window 法・Python combinations 法・出版
  brute-force）で 64/64 再確認（INTERMEDIATE 0）。
- q0=9 の手計算候補 {27,898, 28,250, 28,561, 28,730, 31,117, 31,450} は
  すべて first(9)=34 を達成しない（原始 ≥5 類なし）ことも確定。
