---
id: K1672
title: "4×14・q=6 盤の極大安全配置の最小サイズ μ(4,14) = 19 の決定 — 一般化2不足行探索で Σ=16 (4,4,4,4)・Σ=17 {5,4,4,4}・Σ=18 {5,5,4,4} の全 11 行構成を完全排除（11,022,011 ペア・unknown 0）"
kind: proposition
date: 2026-12-04
experiment: research/experiments/four-row-q6-mu414-decided-20261204/
topics: [rectangles, maximal-safe, variants]
aliases: [mu four-row q6 m14, 極大安全配置最小サイズ 4行q6 m=14, μ(4,14)]
relations:
- type: extends
  target: K1669
  note: "μ(4,15)=19 の2不足行探索を一般化（固定2行=不足行・自由2行=任意目標石数・自由不足行は充填完了時ブロック検査）。Σ=18 (4,5,5,4) 構成は K1669 の m=14 実行と全統計一致で相互再現"
- type: depends_on
  target: K1662
  note: "既刊 per-A 完全排除（m=14 全行 ≥4 石・unknown=0）により Σ≤18 の行構造が 11 通りに限るという帰着と、q=6 m=10..15 の μ 表。本項で m=14 セルを 19 に確定"
- type: depends_on
  target: K0317
  note: "8点局部円カタログ。本実験の円生成は m=6..16 census 17,24,35,46,61,76,95,114,137,162,191 と完全一致"
- type: related
  target: K0302
  note: "m≥16 は M_{4,6}=16 から μ=20。m=15 と m=14 がともに 19 で、μ(4,m) の q=6 表の未確定は m=10..13 に残る"
artifacts:
- path: research/experiments/four-row-q6-mu414-decided-20261204/README.md
  role: proof
  note: "主張・一般化2不足行探索の手法・検証スタック（独立カタログ・正負対照・Stage1/2 全件独立再探索・決定性）・再現コマンド・範囲と限界"
- path: research/experiments/four-row-q6-mu414-decided-20261204/output/summary_m14.json
  role: data
  note: "11 構成の全走査統計（pairs 11,022,011・quickfail 7,789,144・searched 3,232,867・unknown 0・witness 0）"
- path: research/experiments/four-row-q6-mu414-decided-20261204/scripts/search_mu414.js
  role: verifier
  note: "一般化2不足行探索器（円生成は既刊 q48_q6_exclusion.js 系譜から verbatim・calib/control10/control15 モード付き）"
- path: research/experiments/four-row-q6-mu414-decided-20261204/scripts/verify_stage12.py
  role: verifier
  note: "独立 Python 実装（Fraction 外接円カタログ・独立 DFS・独自充填+completion 検査）。searched 全件 3,232,867 ペアを再探索し全て eliminated"
- path: research/experiments/four-row-q6-mu414-decided-20261204/output/checksums.txt
  role: data
  note: "searched ペア CSV（本体非同梱・決定的再生成可能）の sha256"
status: computed
---

# μ(4,14) = 19（4×14・q=6・一般化2不足行探索）

## 主張

4×14 盤・q=6（6 点共円または 6 点共線で違反）における極大安全配置の
最小サイズは **μ(4,14) = 19**。

1. **上界 μ ≤ 19**: 既刊の 19 石 witness（rows [0,1,2,3],[1,3,8,10,12],
   [3,5,6,8,10],[4,5,6,7,9]）。独立幾何検証器（Fraction 厳密・カタログ
   不使用）で安全・極大を再検証 PASS。
2. **下界 μ ≥ 19**: 既刊の per-A 完全排除（K1662 第2実験・m=14 は
   全行 ≥4 石・全 unknown=0）と行 ≤5（水平行の 6 点共線排除）により、
   Σ ≤ 18 の極大安全配置の行構造は次の 11 構成に限る:
   - Σ=16: (4,4,4,4) — 1 構成
   - Σ=17: {5,4,4,4} の 4 順序 — 4 構成
   - Σ=18: {5,5,4,4} の 6 順序 — 6 構成（うち (4,5,5,4) は K1669 で
     m=14 が既に排除済み・本実験で相互再現）
   本実験は全 11 構成を完全列挙で排除した: 各構成で 2 本の不足行（4 石）を
   固定し全 C(14,4)² = 1,002,001 ペアを走査、**合計 11,022,011 ペアで
   quickfail 7,789,144・探索完了排除 3,232,867・unknown 0・witness 0**。
   よって Σ ≤ 18 の極大安全配置は存在しない。

## 根拠

- **帰着**: m=14 の per-A 排除（出版済み・全 unknown=0）から全行 ≥4 石。
  Σ ≤ 15 は 4×4=16 > 15 で不可能。行 ≤5 と合わせて上記 11 構成のみ。
- **E 特徴づけ（既刊・証明済み L4）**: 極大安全 ⟺ 安全 + 全空セルが
  行ブロック（行がちょうど 5 石）または円ブロック（所属カタログ円が
  5 石）。円は2水平行と各 ≤2 点で交わるため任意の2行について
  f[c] ≤ 4・NEED[c] = 5−f[c] ≥ 1。
- **一般化2不足行探索**: プロファイルの2不足行を固定し、自由2行を
  目標石数へ需要ベース分枝探索。固定不足行の空セル（各 10・計 20）は
  DFS の需要（ブロック円は a[c] = NEED[c] ちょうど・quick check は
  f[c]+cntFree[c] ≥ 5 の円の存在）、満杯行の空セルは自動ブロック、
  **自由不足行**（Σ=16/17）の空セルは充填完了時の completion check
  （全充填列挙・各リーフで f[c]+a[c] = 5 の円を検査）。実測では
  全ペアが DFS 内で排除され充填フェーズ到達 0（nodes max 26）。
- **検証スタック**（詳細は実験 README）:
  (i) 円カタログ較正 m=6..16 完全一致、(ii) 独立 Fraction 外接円
  カタログが m=10/14/15 で点集合として一致（m=14 は 6 点円 126 +
  8 点円 11）、(iii) 正の対照: m=10 (4,5,5,4) witness を
  fix (0,1)=(4,満杯)・free (2,3)=(5,4) で再発見（completion 経路を
  実走・Node fillLeafs 25 / Python 199）+ m=15 公表 witness 再発見、
  (iv) 負の対照: m=15（Σ≤18 は (4,5,5,4) に限る既刊）で同じ 10 構成を
  全走査し witness 0・unknown 0、(v) **Stage 2**: Python 独立実装が
  searched 全件 3,232,867 ペアを再探索し全て eliminated、
  (vi) **Stage 1**: quickfail 分類が s16a0 全ペア 1,002,001 +
  他 10 構成 step=7 系統サンプル 1,431,430 で不一致 0、
  (vii) 幾何検証器で上界 witness PASS、(viii) 決定性 byte-identical
  （searched CSV 再生成一致・sha256 記録）、(ix) 内部整合: 同一 fix
  ペアの構成は searched 集合が同一 CSV sha256、水平反射で移る
  fix ペアは searched 数が一致。
- **K1669 との相互再現**: Σ=18 (4,5,5,4) 構成（fix [0,3]）の本実験の
  全統計（quickfail 874,351・searched 127,650・nodes max 25・sum 440,927・
  ヒストグラム）が K1669 の出版 m=14 結果と完全一致。

## 範囲と限界

- 全行 ≥4 石という帰着は出版済み per-A 排除の引用であり本項で再証明
  しない。この前提が崩れれば Σ ≤ 18 に 3 石行を含む行構造が現れるが、
  m=14 では機械検証済み（unknown=0）。
- Stage 1 は s16a0 のみ全ペア、他は系統サンプル。ただし Stage 2 が
  quickfail 通過全ペアを独立再探索しており分類の両側をカバーする。
- μ(4,10..13) の境界は不変。μ(4,13) の決定には行 ≥3 のもとで
  3 石行を含む Σ=13..18 の全プロファイル（約 75 構成）の排除が必要で、
  本項の一般化機構で直接着手可能な次候補。
- μ は極大サイズ最小の量で勝敗・Grundy を含まない。11×11 との接続なし。
