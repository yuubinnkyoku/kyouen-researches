---
id: K1675
title: "4×11・q=6 盤の極大安全配置の最小サイズ μ(4,11) = 17 の決定 — プロファイル別2固定行探索で Σ=8..16 の全 221 行構成を完全排除（3,279,100 ペア・unknown 0）。q=6 の μ 表は m=10 のみ未確定に"
kind: proposition
date: 2026-12-04
experiment: research/experiments/four-row-q6-mu411-decided-20261204/
topics: [rectangles, maximal-safe, variants]
aliases: [mu four-row q6 m11, 極大安全配置最小サイズ 4行q6 m=11, μ(4,11)]
relations:
- type: extends
  target: K1674
  note: "μ(4,12)=17 の探索器（行サイズ {2,3,4,5}・σ多集合下限 2）を m=12→11 に差し替え（探索核心は不変・m=11 witness に対照を付け直し）。m=13 負の対照の統計が K1674 出版値と全項目一致で相互再現を確認"
- type: depends_on
  target: K1662
  note: "既刊 per-A 完全排除（m=11 全行 ≥2 石・unknown=0）により Σ≤16 の行構造が m=12 と同一の 221 通りに限るという帰着と、q=6 m=10..15 の μ 表。本項で m=11 セルを 17 に確定"
- type: depends_on
  target: K0317
  note: "8点局部円カタログ。本実験の円生成は m=6..16 census と完全一致（m=11 は 76・独立 Fraction 外接円カタログと点集合一致）"
- type: related
  target: K0302
  note: "m≥16 は M_{4,6}=16 から μ=20。μ(4,m) の q=6 表は m=11..15 が 17,17,18,19,19 に確定し、未確定は m=10 のみ（∈[6,16]）に"
artifacts:
- path: research/experiments/four-row-q6-mu411-decided-20261204/README.md
  role: proof
  note: "主張・手法（K1674 と同一機構の m=11 適用）・検証スタック（独立カタログ・正負対照・Stage1/2 全件独立再探索・決定性・K1674 との相互再現）・再現コマンド・範囲と限界"
- path: research/experiments/four-row-q6-mu411-decided-20261204/output/summary_m11.json
  role: data
  note: "221 構成の全走査統計（pairs 3,279,100・quickfail 2,706,505・searched 572,595・unknown 0・witness 0）と検証スタック要約"
- path: research/experiments/four-row-q6-mu411-decided-20261204/scripts/search_mu411.js
  role: verifier
  note: "プロファイル別2固定行探索器（行サイズ {2,3,4,5}・円生成は既刊 verbatim・calib/control11/control11z モード・DUMP_SEARCHED 対応）"
- path: research/experiments/four-row-q6-mu411-decided-20261204/scripts/verify_stage11.py
  role: verifier
  note: "独立 Python 実装（Fraction 外接円カタログ・独立 DFS・独自充填+completion 検査）。searched 全件 572,595 ペアを再探索し全て eliminated"
- path: research/experiments/four-row-q6-mu411-decided-20261204/output/checksums.txt
  role: data
  note: "本体出力と searched ペア CSV（本体非同梱・決定的再生成可能）の md5"
status: computed
---

# μ(4,11) = 17（4×11・q=6・プロファイル別2固定行探索）

## 主張

4×11 盤・q=6（6 点共円または 6 点共線で違反）における極大安全配置の
最小サイズは **μ(4,11) = 17**。

1. **上界 μ ≤ 17**: 既刊の 17 石 witness（rows [0,1],[1,2,6,8,9],
   [1,3,4,6,7],[2,3,4,5,7]・profile (2,5,5,5)）。独立幾何検証器
   （Fraction 厳密・カタログ不使用）で安全・極大を再検証 PASS
   （全 27 空セルブロック）。
2. **下界 μ ≥ 17**: 既刊の per-A 完全排除（K1662 第2実験・m=11 は
   全行 ≥2 石・全 unknown=0）と行 ≤5（水平行の 6 点共線排除）により、
   Σ ≤ 16 の極大安全配置の行構造は行サイズ {2,3,4,5} の全 221 構成
   （m=12 と同一）に限る。本実験は全 221 構成を完全列挙で排除した:
   各構成でプロファイルの2最小行（同サイズは低い行番号）を固定して
   全部分集合対を走査、**合計 3,279,100 ペアで quickfail 2,706,505・
   探索完了排除 572,595・unknown 0・witness 0**。よって Σ ≤ 16 の
   極大安全配置は存在しない。

これにより q=6 の μ 表は **m=11..15 が 17,17,18,19,19 に確定**し、
未確定は m=10 のみ（∈[6,16]・m≥16 は μ=20・K0302）。

## 根拠

- **帰着**: m=11 の per-A 排除（出版済み・全 unknown=0）から全行 ≥2 石。
  行 ≤5 と合わせて Σ ≤ 16 は 221 構成のみ（Σ=8 は 2×4=8 で
  プロファイル (2,2,2,2) が実現可能な最小Σ）。
- **E 特徴づけ（既刊・証明済み L4）**: 極大安全 ⟺ 安全 + 全空セルが
  行ブロック（行がちょうど 5 石）または円ブロック（所属カタログ円が
  5 石）。円は各水平行と ≤2 点で交わるため任意の2行について
  f[c] ≤ 4・NEED[c] = 5−f[c] ≥ 1（infeasible 分岐は不発火）。
- **プロファイル別2固定行探索**: K1674 の探索器（σ多集合下限 2・
  探索核心は不変）を m=11 に適用。固定行のうち 5 石未満の行の空セルは
  DFS の需要（2 石行は需要 9 個・ブロック円は a[c] = NEED[c] ちょうど・
  quick check は f[c]+cntFree[c] ≥ 5 の円の存在）、満杯固定行の空セルは
  自動ブロック、目標 <5 の自由行の空セルは充填完了時の completion check。
  完全性: 221 構成はサイズ多集合の全順序をカバーし、各構成内では
  該当プロファイル配置の2最小行がまさに固定行になる
  （K1672/K1673/K1674 と同一の網羅議論）。
- **検証スタック**（詳細は実験 README）:
  (i) 円カタログ較正 m=6..16 完全一致（m=11 は 76）、
  (ii) 独立 Fraction 外接円カタログが m=11 で Node カタログと点集合
  として一致（76 = 76・過不足 0）、
  (iii) 正の対照 2 種: m=11 witness を fix (0,1)=(2石,満杯) で再発見
  （2 石固定行の需要機構を実走・Node/Python 各 7 ノード）+ 同 witness を
  fix (2,3)=(満杯,満杯)・需要ゼロ・targets (2,5)・2 石行 completion で
  再発見（**fillLeafs 3,619 が Node/Python 両実装で完全一致**）、
  (iv) 負の対照: m=13（既刊で全行 ≥3・2 石行プロファイルは不可能）で
  Σ=8..12 の全 66 構成を走査し witness 0・unknown 0・**統計が K1674 の
  出版済み negctl_m13_s{8..12}.json と全項目一致**（search_mu411.js と
  search_mu412.js の相互再現）、
  (v) **Stage 2**: Python 独立実装が searched 全件 572,595 ペア
  （221 構成すべて）を再探索し全て eliminated、
  (vi) **Stage 1**: quickfail 分類が step=7 系統サンプル
  （221 構成・合計 476,960 ペア）で不一致 0（両方向）、
  (vii) 幾何検証器で上界 witness PASS、(viii) 決定性: 全 9 Σ 掃引の
  不改変再実行が byte-identical（searched CSV は md5 記録・決定的再生成）。

## 範囲と限界

- 全行 ≥2 石という帰着は出版済み per-A 排除の引用であり本項で再証明
  しない。この前提が崩れれば Σ ≤ 16 に 0..1 石行を含む行構造が現れるが、
  m=11 では機械検証済み（unknown=0）。
- Stage 1 は系統サンプル（step=7）。ただし Stage 2 が quickfail 通過
  全ペアを独立再探索しており分類の両側をカバーする。
- witness の最小性は保証しない（上界は「このサイズの極大が実在する」
  ことのみを主張）。
- μ(4,10) の決定には行 ≥{2,1,2,1} のもと 1 石行を含む全プロファイルの
  排除が必要で、1 石行の固定は C(10,1)=10 で小さいが行ごとに異なる
  行下限のため arrangementOf の一般化と、行ブロック不能な 1 石行の
  空セル 10 個がすべて円ブロック必須になる需要機構の拡張が必要。
  本項の機構の直接の次候補。
- 実行中に sandbox 環境リセットが 1 回発生したが、出版済みファイルは
  GitHub から復元し対照値がリセット前後で完全一致することを確認済み
  （成果はこまめに出版する運用の有効性を実証）。
- μ は極大サイズ最小の量で勝敗・Grundy を含まない。11×11 との接続なし。
