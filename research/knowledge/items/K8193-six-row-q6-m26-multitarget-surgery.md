---
id: K8193
title: "(6,6) 出版 witness 全4種の完全 two-edit 近傍は 6x25/6x26 両盤で witness-free — マルチターゲット手術 25,218,864 最終状態・0 safe-maximal（局所的負）+ 出版 11-27 単一ターゲット負の別系統実装による再現"
kind: proposition
status: computed
topics: [maximal-safe, rectangles, search-methods, verification, frontier-bookkeeping]
aliases: []
date: 2026-12-30
scope: "6 x 25 / 6 x 26 整数格子盤・q=6・標準ルール・出版 (6,6) witness 4種（6x23 anchor・6x24 class{1}/{2}・6x25 class{2}）の完全 two-edit 近傍（ターゲットセル固定なし）"
evidence: "完全列挙（候補数閉形式 in-engine assert）・Exact Fraction 曲線算術・r=1 fast/naive 全数交差照合・1/2石移動損傷からの再発見陽性対照（各 exactly 1 witness）・決定性 8/8 byte 同一・method-disjoint 独立検証器（セル直構成・seed 表・bitset 不使用）で棄却サンプル 1,915/1,915 再確認 + U census 8/8 一致・tamper 遮断閾値緩和 fail-loud（78,992 spurious）・single-target 較正として出版 7x31 m=31 記録（2,140,633/1/1・R/A 完全一致）と出版 6x26 記録（836,890/0/0・T-curve c4=3 c3=3）を別系統実装で正確再現"
relations:
  - {type: extends, target: K1217, note: "6x26 前線の two-edit 層を出版 m=25 witness 単体（11-27 single-target・T=(25,2) 固定）から出版 witness 全4種×6x25/6x26 両盤（ターゲット固定なし）へ拡張し閉じた。M_{6,6} ∈ [26,495] 不変・前線 6x26 のまま"}
  - {type: related, target: K1215, note: "6x24 class{1}/class{2} witness を種として使用（出版正本と stone-for-stone 一致）"}
  - {type: related, target: K0815, note: "6x23 anchor witness を種として使用（出版 kit extended_verify_input anchor_w6x23_w23pub と一致）"}
  - {type: related, target: K0827, note: "seven-row m=31 two-edit surgery（本手法の源流・較正対象）"}
artifacts:
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/README.md, role: log, note: "実験README（主張・完全性論証・対照・再現手順）"}
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/MANIFEST.sha256, role: manifest, note: "66ファイルのsha256"}
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/output/multi-c1-b26.json, role: data, note: "8主走査の代表（全て candidates 公式一致・safe 0・witnesses 0）"}
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/output/calib_m31.json, role: data, note: "single-target 較正（出版 7x31 m=31 記録の完全再現）"}
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/output/surgery-m26.json, role: data, note: "出版 11-27 単一ターゲット記録 836,890/0/0 の別系統実装による独立再現"}
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/scripts/surgery_multi.py, role: verifier, note: "マルチターゲット engine（完全遮断場合分け・bitset 高速経路・naive/rmax 交差照合モード）"}
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/scripts/spotcheck_indep.py, role: verifier, note: "method-disjoint 独立再検証器"}
  - {path: research/log/2026-12-30-six-row-q6-m26-multitarget-surgery-declaration.md, role: log, note: "単一オーナー宣言（publish-then-execute・宣言 commit 0b2252a0）"}
---

# (6,6) 出版 witness 全4種の完全 two-edit 近傍は両盤で witness-free

## 命題（computed・有限機械計算）

出版 (6,6) witness 4種 W（6x23 anchor・6x24 class{1}・6x24 class{2}・6x25 class{2}・いずれも29石）と
盤 B ∈ {6x25, 6x26} の各組に対し、完全 two-edit 近傍

  S' = W − R + A（1 ≤ |R| ≤ 2・0 ≤ |A| ≤ |R|〔サイズ上限 29 より a ≤ r〕・A は空セル）

を完全列挙した結果（候補数は閉形式 29(1+|E|) + 406(1+|E|+C(|E|,2)) と in-engine assert で一致・
6x25: 3,000,630・6x26: 3,304,086・計8走査 25,218,864 最終状態）、
**どの組にも safe な行欠損極大配置は1つも存在しない**。

## 帰結（frontier-bookkeeping）

- **出版 witness のどれかから two-edit（a ≤ r）以内にある 6x25/6x26 witness は存在しない**。
  6x26 witness（存在するなら）は出版 witness 全てから編集距離 ≥ 3。局所的負のみで
  6x25/6x26 の不在は主張しない。**M_{6,6} ∈ [26, 495] 不変・前線 6x26 のまま**。
- 2026-11-27 single-target 負（m=25 種・T=(25,2) 固定・836,890 候補 0 safe-maximal）と合わせ、
  出版 witness 集合の周りの two-edit 層は両幅で閉じた。同記録は本項の
  `surgery-m26.json` で別系統実装（7行 m=31 エンジン系統の移植）により計数完全一致で
  独立再現された（T-curve census c4=3・c3=3 も一致）。

## 観測（機械 census・独立検証器で再確認）

1. **移植構造**: 各出版 witness の広幅盤移植は、追加列ごとにちょうど1個の未遮断セルを
   欠損行に残す（6x25→1個・6x26→2個・6x23→6x26 3個。class{1}/w23 は行1・class{2}/m25 は行2）。
   出版 11-27 kit の one-stone-short 特定 T=(25,2) を含め 8/8 run で U census が
   method-disjoint 検証器と一致。
2. **自己盤 isolation**: m=25 witness は自盤 6x25 では U=∅ だが、その完全 two-edit 近傍
   （3,000,630 状態・純除去 a=0 を含む）にも safe-maximal が存在しない。
   2編集の世界では各石が極大性の意味で過剰な石を持たない。
3. **連続幅 witness ジャンプの一貫性**: sd ≥ 34 観測（11-27）と本項の編集距離 ≥ 3 境界は
   同型の「前線 witness は既知 witness から遠い」構造（five-row m=26/m=24・seven-row m=32 と同型）。

## 方法と検証

- `surgery_multi.py`: 出版 single-target 手術の完全遮断場合分け
  （c=5: t=0 free / t=1 k=1 / t=2 k=2・c=4: k=1+t・c=3: k=2・c−t ≤ 2 は |A| ≤ 2 で不可能・
  除去は遮断曲線を生成しない）をターゲット固定なしに一般化。U-first sound prefilter
  （k=1 union bitmask + k=2 pair test）→ 全生存候補に出版ロジックの safe_and_max 全盤検査。
- 検証: (1) r=1 で prefilter あり/なし全数交差照合（3,538 候補・完全一致）。
  (2) 陽性対照: m=25 witness を safe な 1石/2石移動で損傷した seed から、完全近傍
  （3,000,630 状態）の中で元 witness をちょうど1件・正しい R/A で再発見。
  (3) 決定性: 8走査 run1/run2 byte 同一。
  (4) method-disjoint 独立検証器（S' から各未遮断セルを通る全直線/円を直接構成・Fraction・
  seed 表・場合分け・bitset 不使用）で、シード抽出した prefilter 棄却 1,915/1,915 件が
  really not-maximal と再確認（0 件の見逃し）・U census 8/8 一致。
  (5) tamper: 遮断閾値 Q−1→Q−2 緩和で 78,992 件の spurious が発生し fail-loud
  （公式 0 と発散）。
- 種の来歴: 6x25 種は出版 sha256 pin と byte 一致、他3種は出版 kit ファイルと stone-for-stone 一致。

## 限界

- 有限機械計算であり、完全性は場合分けの健全性と検証系の健全性まで。
  6x26 全体の witness 不在は主張しない（編集距離 ≥ 3 の境界は局所）。
  SAT レーン（class splits・minpos-REST・multidef・deep-deficiency）の INDET 状態は不変。
- 標準 11x11 空盤・二石 root・第三手・S2・closure class は全時点 UNKNOWN・verdict 不消費。
  candidates/safe 数は bookkeeping。check.py/build.py 未実行（PC 到達不可・標準開示）。

## 更新履歴

- 2026-12-30: 本項作成（実験 `six-row-q6-m26-multitarget-surgery-20261230`）。
  高速レーン・solver-free。出版 11-27 single-target 負の別系統再現を併録。
