---
id: K1676
title: "4×10・q=6 盤の極大安全配置の最小サイズ μ(4,10) = 16 の決定 — 行ごと下限 {2,1,2,1} を許容するプロファイル別2固定行探索で Σ=6..15 の全 332 行構成を完全排除（1,296,775 ペア・unknown 0）。q=6 の μ 表は m=6..15 全確定"
kind: proposition
date: 2026-12-04
experiment: research/experiments/four-row-q6-mu410-decided-20261204/
topics: [rectangles, maximal-safe, variants]
aliases: [mu four-row q6 m10, 極大安全配置最小サイズ 4行q6 m=10, μ(4,10)]
relations:
- type: extends
  target: K1675
  note: "μ(4,11)=17 の探索器（K1674 系譜・探索核心不変）の構成列挙をσ多集合順列から行ごと下限付きタプル直列挙に一般化（外側行 [2,5]・内側行 [1,5]）。1 石固定行の需要機構（9 個・行ブロック不能）と 1 石自由行の completion が新規に動く"
- type: depends_on
  target: K1662
  note: "既刊 per-A 完全排除（m=10 行下限 {2,1,2,1}・unknown=0）により Σ≤15 の行構造が 332 通りに限るという帰着と、q=6 m=10..15 の μ 表。本項で m=10 セルを 16 に確定し q=6 の μ 表を m=6..15 で完結"
- type: depends_on
  target: K0317
  note: "8点局部円カタログ。本実験の円生成は m=6..16 census と完全一致（m=10 は 61・独立 Fraction 外接円カタログと点集合一致）"
- type: related
  target: K0302
  note: "m≥16 は M_{4,6}=16 から μ=20。本項の完了により μ(4,m) の q=6 表は m=6..15 が 12,13,14,16,16,17,17,18,19,19、m≥16 が 20 で全 m≥6 が確定"
artifacts:
- path: research/experiments/four-row-q6-mu410-decided-20261204/README.md
  role: proof
  note: "主張・行ごと下限付き構成列挙の手法・検証スタック（独立カタログ・正負対照・Stage1/2 全件独立再探索・決定性）・再現コマンド・範囲と限界"
- path: research/experiments/four-row-q6-mu410-decided-20261204/output/summary_m10.json
  role: data
  note: "332 構成の全走査統計（pairs 1,296,775・quickfail 1,079,599・searched 217,176・unknown 0・witness 0）と検証スタック要約"
- path: research/experiments/four-row-q6-mu410-decided-20261204/scripts/search_mu410.js
  role: verifier
  note: "プロファイル別2固定行探索器（行ごと下限付き構成列挙・円生成は既刊 verbatim・calib/control10/control10z モード・DUMP_SEARCHED 対応）"
- path: research/experiments/four-row-q6-mu410-decided-20261204/scripts/verify_stage10.py
  role: verifier
  note: "独立 Python 実装（Fraction 外接円カタログ・独立 DFS・独自充填+completion 検査）。searched 全件 217,176 ペアを再探索し全て eliminated"
- path: research/experiments/four-row-q6-mu410-decided-20261204/output/checksums.txt
  role: data
  note: "本体出力と searched ペア CSV（本体非同梱・決定的再生成可能）の md5"
status: computed
---

# μ(4,10) = 16（4×10・q=6・行ごと下限付きプロファイル別2固定行探索）

## 主張

4×10 盤・q=6（6 点共円または 6 点共線で違反）における極大安全配置の
最小サイズは **μ(4,10) = 16**。これにより **q=6 の μ(4,m) 表は
m=6..15 が 12,13,14,16,16,17,17,18,19,19 で全確定**
（m≥16 は μ=20・K0302）。

1. **上界 μ ≤ 16**: 既刊の 16 石 witness（rows [2,3,4,5,6],[0],
   [1,3,4,5,8],[3,4,5,6,7]・profile (5,1,5,5)）。独立幾何検証器
   （Fraction 厳密・カタログ不使用）で安全・極大を再検証 PASS
   （1 石行を含む witness・全 24 空セルブロック）。
2. **下界 μ ≥ 16**: 既刊の per-A 完全排除（K1662 第2実験・m=10 は
   行下限 {2,1,2,1}（外側行 ≥2・内側行 ≥1）・全 unknown=0）と行 ≤5
   （水平行の 6 点共線排除）により、Σ ≤ 15 の極大安全配置の行構造は
   タプル (a0,a1,a2,a3)（a0,a3∈[2,5]・a1,a2∈[1,5]）の全 332 構成に限る:
   - Σ=6: 1 / Σ=7: 4 / Σ=8: 10 / Σ=9: 20 / Σ=10: 33 / Σ=11: 46 /
     Σ=12: 56 / Σ=13: 60 / Σ=14: 56 / Σ=15: 46 構成
   本実験は全 332 構成を完全列挙で排除した: 各構成でプロファイルの
   2最小行（同サイズは低い行番号）を固定して全部分集合対を走査、
   **合計 1,296,775 ペアで quickfail 1,079,599・探索完了排除
   217,176・unknown 0・witness 0**（Σ=6/7 は全ペア quickfail）。
   よって Σ ≤ 15 の極大安全配置は存在しない。

## 根拠

- **帰着**: m=10 の per-A 排除（出版済み・全 unknown=0）から行下限
  {2,1,2,1}。行 ≤5 と合わせて Σ ≤ 15 は 332 構成のみ（Σ=6 は
  2+1+2+1=6 で (2,1,2,1) が実現可能な最小Σ）。
- **E 特徴づけ（既刊・証明済み L4）**: 極大安全 ⟺ 安全 + 全空セルが
  行ブロック（行がちょうど 5 石）または円ブロック（所属カタログ円が
  5 石）。1 石行の空セルは行ブロック不能のためすべて円ブロック必須。
  円は各水平行と ≤2 点で交わるため任意の2行について
  f[c] ≤ 4・NEED[c] = 5−f[c] ≥ 1（infeasible 分岐は不発火）。
- **行ごと下限付き構成列挙**: K1675 の探索器（探索核心は不変）の
  構成列挙をσ多集合順列から行ごと下限付きタプル直列挙に置き換えた
  のみ。固定行のうち 5 石未満の行の空セルは DFS の需要（1 石行は
  需要 9 個・ブロック円は a[c] = NEED[c] ちょうど・quick check は
  f[c]+cntFree[c] ≥ 5 の円の存在）、満杯固定行の空セルは自動ブロック、
  目標 <5 の自由行の空セルは充填完了時の completion check
  （1 石自由行を含む）。完全性: 332 構成は行ごと下限を満たす全タプルを
  カバーし、各構成内では該当プロファイル配置の2最小行がまさに固定行に
  なる（K1672〜K1675 と同一の網羅議論を 1 石行に拡張）。
- **検証スタック**（詳細は実験 README）:
  (i) 円カタログ較正 m=6..16 完全一致（m=10 は 61）、
  (ii) 独立 Fraction 外接円カタログが m=10 で Node カタログと点集合
  として一致（61 = 61・過不足 0）、
  (iii) 正の対照 2 種: m=10 witness を fix (0,1)=(満杯,1石) で再発見
  （1 石固定行の需要機構を実走・Node 7 / Python 6 ノード）+ 同 witness を
  fix (2,3)=(満杯,満杯)・需要ゼロ・targets (5,1)・1 石行 completion で
  再発見（**fillLeafs 3,531 が Node/Python 両実装で完全一致**）、
  (iv) 負の対照: m=11（既刊で全行 ≥2・1 石行プロファイルは不可能）で
  Σ=6..15 の全 332 構成を走査し witness 0・unknown 0
  （μ(4,11)=17・K1675 と整合）、
  (v) **Stage 2**: Python 独立実装が searched 全件 217,176 ペア
  （332 構成すべて）を再探索し全て eliminated、
  (vi) **Stage 1**: quickfail 分類が step=7 系統サンプル
  （332 構成・合計 200,195 ペア）で不一致 0（両方向）、
  (vii) 幾何検証器で上界 witness PASS（1 石行を含む witness の初検証）、
  (viii) 決定性: 全 10 Σ 掃引の不改変再実行が byte-identical
  （searched CSV は md5 記録・決定的再生成）。

## 範囲と限界

- 行下限 {2,1,2,1} という帰着は出版済み per-A 排除の引用であり本項で
  再証明しない。この前提が崩れれば Σ ≤ 15 に 0 石行を含む行構造が現れるが、
  m=10 では機械検証済み（unknown=0）。
- Stage 1 は系統サンプル（step=7）。ただし Stage 2 が quickfail 通過
  全ペアを独立再探索しており分類の両側をカバーする。
- witness の最小性は保証しない（上界は「このサイズの極大が実在する」
  ことのみを主張）。
- 本項で q=6 の μ(4,m) は m≥6 全域で確定。残る未確定は q=7 の
  m=10..12（∈[18,23]）と q=5・q=8 の一部（K1641・K1657参照）。
- μ は極大サイズ最小の量で勝敗・Grundy を含まない。11×11 との接続なし。
