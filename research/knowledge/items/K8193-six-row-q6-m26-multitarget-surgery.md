---
id: K8193
title: "(6,6) 出版 witness 全4種の完全 two-edit 近傍: 6x25/6x26 両盤で witness-free（25,218,864 状態・局所的負）+ 自己盤走査で11件の新 witness（前線へ向け witness 密度 6/4/1/0 と希薄化・m=25 の 2-edit isolation は m=25 特有）"
kind: proposition
status: computed
topics: [maximal-safe, rectangles, search-methods, verification, frontier-bookkeeping]
aliases: []
date: 2026-12-30
scope: "6 x 23..26 整数格子盤・q=6・標準ルール・出版 (6,6) witness 4種（6x23 anchor・6x24 class{1}/{2}・6x25 class{2}）の完全 two-edit 近傍（ターゲットセル固定なし・6x25/6x26 両盤 + 3種の自盤）"
evidence: "完全列挙（候補数閉形式 in-engine assert）・Exact Fraction 曲線算術・r=1 fast/naive 全数交差照合・1/2石移動損傷からの再発見陽性対照（各 exactly 1 witness）・決定性 8/8 byte 同一・method-disjoint 独立検証器（セル直構成・seed 表・bitset 不使用）で棄却サンプル 1,915/1,915 再確認 + U census 8/8 一致・tamper 遮断閾値緩和 fail-loud（78,992 spurious）・single-target 較正として出版 7x31 m=31 記録（2,140,633/1/1・R/A 完全一致）と出版 6x26 記録（836,890/0/0・T-curve c4=3 c3=3）を別系統実装で正確再現・自己盤3走査（追加宣言 c7e48a84 の後の公式 run・決定性 byte 同一・予備走査と byte 同一）で11件の safe 行欠損極大 witness を発見し from-scratch method-disjoint 検証 17/17（11 witness PASS + 4 seed 陽性対照 PASS + 2 陰性対照 FAIL-as-expected）・合同照合（translation+{id,H,V,HV} と D4 の正準形・11件 pairwise 非合同・出版16石リスト〔4 seed + K0815 w66_23 8件 + K0815 extended 4件〕と0一致・K0815 第9類は欠損行軌道 {0,5} vs {1,4}/{2,3} で合同排除）・追加宣言2（98588e55）後の公式22走査（11新種×6x25/6x26・決定性 byte 同一・予備走査と byte 同一）は両盤とも完全負（69,351,876 状態・safe 0・witness 0）で method-disjoint 検証器が U census 22/22 MATCH・棄却サンプル 1,903/1,903 を再確認（0見逃し）"
relations:
  - {type: extends, target: K1217, note: "6x26 前線の two-edit 層を出版 m=25 witness 単体（11-27 single-target・T=(25,2) 固定）から出版 witness 全4種×6x25/6x26 両盤（ターゲット固定なし）へ拡張し閉じた。M_{6,6} ∈ [26,495] 不変・前線 6x26 のまま"}
  - {type: related, target: K1215, note: "6x24 class{1}/class{2} witness を種として使用（出版正本と stone-for-stone 一致）"}
  - {type: related, target: K0815, note: "6x23 anchor witness を種として使用（出版 kit extended_verify_input anchor_w6x23_w23pub と一致）。自己盤走査の合同照合で K0815 の 6x23 深除去 8 witness・列拡張 4 witness を参照正本として使用"}
  - {type: related, target: K0827, note: "seven-row m=31 two-edit surgery（本手法の源流・較正対象）"}
artifacts:
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/README.md, role: log, note: "実験README（主張・完全性論証・対照・再現手順）"}
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/MANIFEST.sha256, role: manifest, note: "207ファイルのsha256（自己盤追加30 + レイヤー2追加111ファイル込み）"}
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/output/multi-c1-b26.json, role: data, note: "8主走査の代表（全て candidates 公式一致・safe 0・witnesses 0）"}
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/output/calib_m31.json, role: data, note: "single-target 較正（出版 7x31 m=31 記録の完全再現）"}
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/output/surgery-m26.json, role: data, note: "出版 11-27 単一ターゲット記録 836,890/0/0 の別系統実装による独立再現"}
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/scripts/surgery_multi.py, role: verifier, note: "マルチターゲット engine（完全遮断場合分け・bitset 高速経路・naive/rmax 交差照合モード）"}
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/scripts/spotcheck_indep.py, role: verifier, note: "method-disjoint 独立再検証器"}
  - {path: research/log/2026-12-30-six-row-q6-m26-multitarget-surgery-declaration.md, role: log, note: "単一オーナー宣言（publish-then-execute・宣言 commit 0b2252a0）"}
  - {path: research/log/2026-12-30-six-row-q6-m26-selfboard-surgery-declaration.md, role: log, note: "自己盤スコープ拡張の追加宣言（publish-then-execute・commit c7e48a84・予備走査で witness 11件発見を開示後に公式 run）"}
  - {path: research/log/2026-12-30-six-row-q6-m26-newwitness-layer-declaration.md, role: log, note: "新11 witness の 6x25/6x26 レイヤー追加宣言2（publish-then-execute・commit 98588e55・予備走査全負を開示後に公式 run）"}
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/output/layer2/, role: data, note: "追加宣言2の公式22走査 + 決定性 double 22 + 棄却サンプル22（6x25/6x26 両盤・safe 0・witness 0・候補数公式一致）"}
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/logs/spotcheck-layer2.log, role: data, note: "method-disjoint 再検証（U census 22/22 MATCH・棄却サンプル 1,903/1,903 再確認・0見逃し）"}
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/output/multi-w23-b23.json, role: data, note: "自己盤3走査の代表（6x23: 2,437,566/6/6・6x24 c1: 2,711,790/4/4・6x24 c2: 2,711,790/1/1・全て U=∅）"}
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/output/witnesses-selfboard/, role: data, note: "新 witness 11件（29石・行欠損・R/A 来歴付き・6x23 6件・6x24 class{1} 4件・6x24 class{2} 1件）"}
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/output/verify-fromscratch-selfboard.json, role: data, note: "from-scratch 検証電池 17/17（method-disjoint・Fraction・11 witness + 4 seed 陽性 + rm1/add1 陰性対照）"}
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/output/congruence-selfboard.json, role: data, note: "合同照合（11件 pairwise 非合同・出版16石リストと0一致・第9類は欠損行軌道で排除・K0808-K0811 歴史 witness は当時未照合として開示→追加宣言3で閉鎖）"}
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/output/historical-congruence/, role: data, note: "追加宣言3（歴史合同照合の閉鎖）: K0808-K0811 の出版座標10 witness（m=15..21）の from-scratch 再検証 10/10・新11 witness との合同照合 0/110・seed 0/40・m=8..14 は span 境界で排除・sd 26..32・歴史 pairwise 10類（m=15/17/19 に各2類以上という追加観察）・決定性 2走 byte 同一・制御全 PASS"}
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/output/witnesses-2hop/, role: data, note: "追加宣言4（2-hop 自盤 census）: 新11 witness の自盤 two-edit 近傍11走査で289 witness 発見→6x23 127合同類（既知7再発見+新120）・6x24 8類（6再発見+新2）。122新 witness 全件 from-scratch 検証 PASS・参照34正準形と衝突0・span 17..21/21..22・欠損行は 6x23 全て行1"}
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/output/m26-allplacement/, role: data, note: "追加宣言4（6x26 全配置レイヤー）: 既知15種の全 minx 配置85構成の two-edit 近傍は全て完全負（safe-maximal 0・witness 0・280,847,310 状態・U census パターン違反0）。鏡映は盤対称性で冗長。出版 shift-0 15走査と合わせ全配置（対称性除き完全）で witness-free"}
  - {path: research/log/2026-12-30-six-row-q6-2hop-census-allplacement-declaration.md, role: declaration, note: "追加宣言4 ad6aedf5（publish-then-execute・予備結果開示済み・公式 run は宣言後に実施し 192/192 byte 同一）"}
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/scripts/verify_witness_fromscratch.py, role: verifier, note: "任意盤 witness の from-scratch 検証器（engine と method-disjoint）"}
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/scripts/congruence_check.py, role: verifier, note: "正準形合同照合器（canon4/D4・欠損行軌道）"}
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/ref/k0815_w66_23.json, role: data, note: "合同照合参照正本（K0815 6x23 深除去 8 witness・fetch 一致）"}
  - {path: research/experiments/six-row-q6-m26-multitarget-surgery-20261230/ref/k0815_extended.json, role: data, note: "合同照合参照正本（K0815 列拡張 4 witness・fetch 一致）"}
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
- **〔追加宣言2で強化〕既知 (6,6) witness 全15種（出版4＋新11）の完全 two-edit 近傍は
  6x25/6x26 両盤で witness-free**（30走査・94,570,740 最終状態）。6x26 witness（存在するなら）
  は既知 witness 全てから編集距離 ≥ 3。全30移植走査で safe-maximal 0。
- 2026-11-27 single-target 負（m=25 種・T=(25,2) 固定・836,890 候補 0 safe-maximal）と合わせ、
  出版 witness 集合の周りの two-edit 層は両幅で閉じた。同記録は本項の
  `surgery-m26.json` で別系統実装（7行 m=31 エンジン系統の移植）により計数完全一致で
  独立再現された（T-curve census c4=3・c3=3 も一致）。

## 観測（機械 census・独立検証器で再確認）

1. **移植構造**: 各出版 witness の広幅盤移植は、追加列ごとにちょうど1個の未遮断セルを
   欠損行に残す（6x25→1個・6x26→2個・6x23→6x26 3個。class{1}/w23 は行1・class{2}/m25 は行2）。
   出版 11-27 kit の one-stone-short 特定 T=(25,2) を含め 8/8 run で U census が
   method-disjoint 検証器と一致。
2. **自己盤 isolation（→ 同日追加宣言で m=25 特有と判明）**: m=25 witness は自盤 6x25 では
   U=∅ だが、その完全 two-edit 近傍（3,000,630 状態・純除去 a=0 を含む）にも safe-maximal が
   存在しない。2編集の世界では各石が極大性の意味で過剰な石を持たない。
   **他3種の自盤走査（下記追加宣言節）では合計11件の witness が発見され、この isolation は
   m=25 witness 特有の性質とした。**
3. **連続幅 witness ジャンプの一貫性**: sd ≥ 34 観測（11-27）と本項の編集距離 ≥ 3 境界は
   同型の「前線 witness は既知 witness から遠い」構造（five-row m=26/m=24・seven-row m=32 と同型）。

## 自己盤走査（追加宣言 c7e48a84・同日後半セッション）

親宣言のスコープ（6x25/6x26 両盤）を3種の自盤へ拡張（m=25 種の自盤は親宣言の m25-b25 が
既にカバー）。追加宣言の出版後に公式 run（各2走・決定性 byte 同一・予備走査と byte 同一）。

- **w23-b23**（6x23 anchor 自盤・U=∅）: 2,437,566 候補（公式一致）・safe 6・**witness 6件**
- **c1-b24**（6x24 class{1} 自盤・U=∅）: 2,711,790 候補・safe 4・**witness 4件**
- **c2-b24**（6x24 class{2} 自盤・U=∅）: 2,711,790 候補・safe 1・**witness 1件**

全11件は29石・行欠損（rows [5,4,5,5,5,5] x10・[5,5,4,5,5,5] x1）・safe（最大曲線石数 5）・
極大（未遮断セル 0）の witness で、from-scratch 検証器（method-disjoint・Fraction・全三点組
census）で検証（陽性対照: 出版4 seed が自盤で PASS・陰性対照: 1石除去→非極大・1石追加→非安全）。

- **境界不変**: 6x23/6x24 は既に witness がある盤面のため M_{6,6} ∈ [26,495] 不変・前線 6x26
  のまま。witness census（合同類）は追加宣言4の 2-hop census で 6x23 ≥ 127類・6x24 ≥ 9類に拡大。
- **〔追加宣言4で強化〕6x26 全配置負**: 既知15種の全平行移動配置（対称性を除き完全・100配置）の
  two-edit 近傍は 6x26 で witness-free（15出版+85新走査・330,408,600 状態）。6x26 witness は
  既知 witness のいかなる配置からも編集距離 ≥ 3。
- **合同**: 11件は pairwise 非合同（canon4/D4）。照合した出版16石リスト（4 seed・K0815
  w66_23 8件・K0815 extended 4件）のいずれとも非合同。K0815 第6弾の第9合同類（6x23・
  rows 4,5,5,5,5,5・石リスト未出版）は欠損行軌道 {0,5} vs 本11件の {1,4}/{2,3} で排除。
  K0808–K0811 の歴史 witness との照合は追加宣言3（同日・`output/historical-congruence/`）で閉鎖:
  出版座標のある10 witness（m=15..21・全29石）は from-scratch 再検証 10/10 PASS の上で新11件・
  seed4件のいずれとも非合同（0/110・0/40）。座標未出版の K0808 m=8..14 は span 境界で排除
  （m≤14 盤の config は span_x≤13・span_y≤5・新11件は span_x≥17・span_y=5・translation+D4 は
  span 多重集合を保存し swap 也不能）。よって新11件は出版 (6,6) witness 記録全体と非合同。
  歴史 witness pairwise は10類（m=15/17/19 に各2類以上）。sd は全対 26..32（≥13 石移動）。
- **witness 密度の構造観察〔追加宣言4で修正〕**: 元 seed の 1-hop では前線へ向かって
  6（6x23 anchor）/ 4（6x24 c1）/ 1（6x24 c2）/ 0（6x25）と希薄化したが、これは 1-hop 限定の
  観察だった。2-hop census（追加宣言4）では 6x23 の two-edit 到達圏は密（127類・新120件）。
  m=25 witness の自盤 1-hop 隔離はそのまま成立するが、「後方盤の近傍も疎」という一般化は
  正しくない。6x23 の6件はいずれも anchor と同じ紧凑 bbox 18x6。

## 新11 witness の 6x25/6x26 レイヤー（追加宣言2 98588e55・同セッション）

追加宣言1で発見した11新 witness を種とする完全 two-edit 近傍を 6x25/6x26 両盤で完全列挙
（22構成・追加宣言2の出版後に公式 run・各2走決定性 byte 同一・予備走査と byte 同一）。

- **完全負**: 69,351,876 最終状態・**safe-maximal 0・witness 0**（全構成で候補数は閉形式と一致）。
  移植 U census は「追加列ごと1個・欠損行」で既存構造と同一（class{1} 系は行1・class{2} 系は行2）。
- **〔訂正 2026-12-30 同セッション〕safe カウンタの意味**: engine の `safe` カウンタは
  `safe_and_max` 合格数（= safe-maximal の数）であり、safe だが非極大の配置は数えない。
  初稿（追加宣言2文面・README 初版・csv 初版）の「safe すら 0＝安全配置そのものが不在」は
  誤読だった。実際、各走査の純除去候補 435件（1石除去29 + 2石除去406・a=0）は自明に safe であり、
  移植盤（U ≠ ∅）では除去が未遮断セルを遮断できないため決して極大にならない。よってレイヤーの
  witness-free 性の内容はすべて a ≥ 1 候補にある。主結果（safe-maximal 0・レイヤー閉鎖）は不変。
- 検証: method-disjoint 検証器で U census 22/22 MATCH・棄却サンプル 1,903/1,903 再確認
  （rate 4e-5・サンプリングが主走査 JSON に影響しないことを byte 同一で確認）。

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
- 2026-12-30（同日後半）: 追加宣言 `c7e48a84` により3種の自盤スキャンを公式実行し
  **11件の新 witness を発見**（6x23 6件・6x24 4+1件・全29石行欠損・from-scratch 検証
  17/17）。観測2（自己盤 isolation）は m=25 特有と修正。witness 密度 6/4/1/0 の
  希薄化を観測。境界不変（M_{6,6} ∈ [26,495]・前線 6x26）。
- 2026-12-30（同日・追加宣言2 `98588e55`）: 新11 witness を種とする 6x25/6x26 両盤の
  two-edit レイヤー22走査を公式実行し**完全負**（69,351,876 状態・safe-maximal 0・witness 0・
  U census 22/22・棄却 1,903/1,903 再確認）。既知15種の two-edit 層は両盤で閉鎖
  （30走査・94,570,740 状態）。境界不変。
- 2026-12-30（同日・訂正）: engine の `safe` カウンタは safe-maximal を数える（safe単独でない）。
  初稿の「safe すら 0」解釈を訂正（純除去435候補/走査は自明に safe・移植盤では非極大）。
  主結果（両盤で safe-maximal 0・レイヤー閉鎖・M_{6,6} ∈ [26,495]）は影響なし。
- 2026-12-30（同日・追加宣言4 `ad6aedf5`）: 2-hop 自盤 census（11走査・289発見・6x23 127類
  〔新120〕・6x24 8類〔新2〕・122/122 from-scratch 検証・衝突0）と 6x26 全配置レイヤー
  （85走査・完全負・出版15走査と合わせ全配置 witness-free・330,408,600 状態）を公式実施。
  公式 run は予備と 192/192 byte 同一。census: 6x23 ≥ 127類・6x24 ≥ 9類（閉包でない下界）。
  密度希薄化観察を 1-hop 限定として修正。境界不変（M_{6,6} ∈ [26,495]・前線 6x26）。
- 2026-12-30（同日・追加宣言3: 歴史合同照合の閉鎖）: K0808-K0811 の出版座標10 witness
  （m=15..21）を from-scratch 再検証（10/10 PASS・新検証器・厳密整数演算）し、新11 witness・
  seed4件との合同照合を実施: 0/110・0/40・歴史 pairwise 10類。座標未出版の m=8..14 は
  span 境界で排除。新11件の新規性が出版 (6,6) 記録全体に対して確定。sd 26..32。
  追加観察: m=15/17/19 に各≥2合同類（K0811 の「一致」は石数一致の意・座標同一でない）。
  決定性 2走 byte 同一・制御全 PASS・verdict 不消費・境界不変。
