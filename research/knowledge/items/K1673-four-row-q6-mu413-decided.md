---
id: K1673
title: "4×13・q=6 盤の極大安全配置の最小サイズ μ(4,13) = 18 の決定 — プロファイル別2固定行探索で Σ=12..17 の全 66 行構成を完全排除（10,981,113 ペア・unknown 0）"
kind: proposition
date: 2026-12-04
experiment: research/experiments/four-row-q6-mu413-decided-20261204/
topics: [rectangles, maximal-safe, variants]
aliases: [mu four-row q6 m13, 極大安全配置最小サイズ 4行q6 m=13, μ(4,13)]
relations:
- type: extends
  target: K1672
  note: "μ(4,14)=19 の一般化2不足行探索をプロファイル別に拡張（固定2行=2最小行で石数 3/4/5 を許容・自由行=プロファイル目標・目標<5 の自由行は充填完了時 completion 検査）。m=13 では行下限が 3 石になるため 3 石固定行の需要機構が新規に動く"
- type: depends_on
  target: K1662
  note: "既刊 per-A 完全排除（m=13 全行 ≥3 石・unknown=0）により Σ≤17 の行構造が 66 通りに限るという帰着と、q=6 m=10..15 の μ 表。本項で m=13 セルを 18 に確定"
- type: depends_on
  target: K0317
  note: "8点局部円カタログ。本実験の円生成は m=6..16 census 17,24,35,46,61,76,95,114,137,162,191 と完全一致（m=13 は 114・独立 Fraction 外接円カタログと点集合一致）"
- type: related
  target: K0302
  note: "m≥16 は M_{4,6}=16 から μ=20。μ(4,m) の q=6 表は m=13,14,15 が 18,19,19 に確定し、未確定は m=10..12 に残る"
artifacts:
- path: research/experiments/four-row-q6-mu413-decided-20261204/README.md
  role: proof
  note: "主張・プロファイル別2固定行探索の手法・検証スタック（独立カタログ・正負対照・Stage1/2 全件独立再探索・決定性）・再現コマンド・範囲と限界"
- path: research/experiments/four-row-q6-mu413-decided-20261204/output/summary_m13.json
  role: data
  note: "66 構成の全走査統計（pairs 10,981,113・quickfail 8,747,391・searched 2,233,722・unknown 0・witness 0）と検証スタック要約"
- path: research/experiments/four-row-q6-mu413-decided-20261204/scripts/search_mu413.js
  role: verifier
  note: "プロファイル別2固定行探索器（円生成は既刊 verbatim・calib/control13/control13z/control10z モード・DUMP_SEARCHED 対応）"
- path: research/experiments/four-row-q6-mu413-decided-20261204/scripts/verify_stage13.py
  role: verifier
  note: "独立 Python 実装（Fraction 外接円カタログ・独立 DFS・独自充填+completion 検査）。searched 全件 2,233,722 ペアを再探索し全て eliminated"
- path: research/experiments/four-row-q6-mu413-decided-20261204/output/checksums.txt
  role: data
  note: "本体出力と searched ペア CSV（本体非同梱・決定的再生成可能）の md5"
status: computed
---

# μ(4,13) = 18（4×13・q=6・プロファイル別2固定行探索）

## 主張

4×13 盤・q=6（6 点共円または 6 点共線で違反）における極大安全配置の
最小サイズは **μ(4,13) = 18**。

1. **上界 μ ≤ 18**: 既刊の 18 石 witness（rows [0,1,4],[2,4,7,9,10],
   [1,3,4,7,10],[2,3,6,7,9]・profile (3,5,5,5)）。独立幾何検証器
   （Fraction 厳密・カタログ不使用）で安全・極大を再検証 PASS
   （全 34 空セルブロック）。
2. **下界 μ ≥ 18**: 既刊の per-A 完全排除（K1662 第2実験・m=13 は
   全行 ≥3 石・全 unknown=0）と行 ≤5（水平行の 6 点共線排除）により、
   Σ ≤ 17 の極大安全配置の行構造は行サイズ {3,4,5} の全 66 構成に限る:
   - Σ=12: (3,3,3,3) — 1 構成
   - Σ=13: {3,3,3,4} の 4 順序 — 4 構成
   - Σ=14: {3,3,4,4}×6 + {3,3,3,5}×4 — 10 構成
   - Σ=15: {3,3,4,5}×12 + {3,4,4,4}×4 — 16 構成
   - Σ=16: {3,3,5,5}×6 + {3,4,4,5}×12 + (4,4,4,4)×1 — 19 構成
   - Σ=17: {3,4,5,5}×12 + {4,4,4,5}×4 — 16 構成
   本実験は全 66 構成を完全列挙で排除した: 各構成でプロファイルの
   2最小行（同サイズは低い行番号）を固定して全部分集合対を走査、
   **合計 10,981,113 ペアで quickfail 8,747,391・探索完了排除
   2,233,722・unknown 0・witness 0**。全構成で充填フェーズ到達 0
   （nodes max 34・sum 7,729,446）。よって Σ ≤ 17 の極大安全配置は
   存在しない。

## 根拠

- **帰着**: m=13 の per-A 排除（出版済み・全 unknown=0）から全行 ≥3 石。
  行 ≤5 と合わせて Σ ≤ 17 は上記 66 構成のみ（Σ=12 は 3×4=12 で
  プロファイル (3,3,3,3) が実現可能な最小Σ）。
- **E 特徴づけ（既刊・証明済み L4）**: 極大安全 ⟺ 安全 + 全空セルが
  行ブロック（行がちょうど 5 石）または円ブロック（所属カタログ円が
  5 石）。円は2水平行と各 ≤2 点で交わるため任意の2行について
  f[c] ≤ 4・NEED[c] = 5−f[c] ≥ 1（infeasible 分岐は不発火）。
- **プロファイル別2固定行探索**: K1672 の機構を固定行石数 3/4/5 に
  一般化。固定行（2最小行）のうち 5 石未満の行の空セルは DFS の需要
  （ブロック円は a[c] = NEED[c] ちょうど・quick check は
  f[c]+cntFree[c] ≥ 5 の円の存在）、満杯固定行の空セルは自動ブロック、
  目標 <5 の自由行の空セルは充填完了時の completion check。
  完全性: 66 構成はサイズ多集合の全順序をカバーし、各構成内では
  該当プロファイル配置の2最小行がまさに固定行になる（K1672 と同一の
  網羅議論を 3/4/5 石行に拡張）。
- **検証スタック**（詳細は実験 README）:
  (i) 円カタログ較正 m=6..16 完全一致（m=13 は 114）、
  (ii) 独立 Fraction 外接円カタログが m=13 で Node カタログと点集合
  として一致（114 = 114・過不足 0）、
  (iii) 正の対照 3 種: m=13 witness を fix (0,1)=(3石,満杯) で再発見
  （3 石固定行の需要機構を実走）+ 同 witness を fix (2,3)=(満杯,満杯)・
  需要ゼロ・targets (3,5)・3 石行 completion で再発見
  （fillLeafs 122,446 が Node/Python 両実装で完全一致）+
  m=10 witness を需要ゼロ・両行 completion で再発見（fillLeafs 133
  が両実装で完全一致）、
  (iv) 負の対照: m=14（既刊で全行 ≥4・3 石行プロファイルは不可能）で
  Σ=12..15 の全 31 構成を走査し witness 0・unknown 0、
  (v) **Stage 2**: Python 独立実装が searched 全件 2,233,722 ペア
  （66 構成すべて）を再探索し全て eliminated、
  (vi) **Stage 1**: quickfail 分類が step=7 系統サンプル
  （66 構成・合計 1,577,576 ペア）で不一致 0（両方向）、
  (vii) 幾何検証器で上界 witness PASS、(viii) 決定性: 全 6 Σ 掃引の
  不改変再実行が byte-identical（searched CSV は md5 記録・決定的再生成）。

## 範囲と限界

- 全行 ≥3 石という帰着は出版済み per-A 排除の引用であり本項で再証明
  しない。この前提が崩れれば Σ ≤ 17 に 0..2 石行を含む行構造が現れるが、
  m=13 では機械検証済み（unknown=0）。
- Stage 1 は系統サンプル（step=7）。ただし Stage 2 が quickfail 通過
  全ペアを独立再探索しており分類の両側をカバーする。
- witness の最小性は保証しない（上界は「このサイズの極大が実在する」
  ことのみを主張）。
- μ(4,10..12) の境界は不変（[6,16]/[8,17]/[8,17]）。μ(4,12) の決定には
  行 ≥2 のもと 2 石行を含む全プロファイルの排除が必要で、プロファイル
  構成数が急増するため別途の効率化が要る。
- μ は極大サイズ最小の量で勝敗・Grundy を含まない。11×11 との接続なし。
