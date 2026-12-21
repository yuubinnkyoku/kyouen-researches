---
id: K2164
title: "colfull4/colprof4 の第4マスキングバグ: n>64 で word1 ラップアラウンド・エイリアシング（点 i と i+32 が同一ビット）により n>64 盤面の全 UNSAT が不健全だった発見 + 健全エンジン v5（多語ビットマスク）による校正5件完全一致・陽性対照3件 + 疑い5値の再実行（(7,12)@21 UNSAT 964,973n 完走で cap(7,12) ≤ 20・position(7) ≥ 13 回復・(6,11)@18 は (5,11)@15 と同一木）"
kind: verification
status: verified
topics: [circle-4, collinear-4, 2d-grid, capacity, engine, soundness-audit, bit-mask, complete-enumeration, stabilization-length]
aliases: [colfull5, colprof5, mask aliasing n64, word1 wraparound, soundness audit 20261212]
relations:
- type: refutes
  target: K2163
  note: "K2163 の証拠 (7,12)@21 colfull4 UNSAT 662,046n は n=84 > 64 で word1 エイリアス領域にあり出版時点で不健全だった。本項の colfull5 再実行（UNSAT 964,973n 完走）により同命題は健全に回復した（K2163 は amend 済み）。"
- type: verifies
  target: K2160
  note: "K2160 の position(6)=14 の根拠 (6,11)/(6,12)/(6,13)@18 UNSAT は n=66/72/78 で不健全だった。(6,11)@18・(6,12)@18 は健全再実行（218,022n・964,973n）で真と確認。**(6,13)@18 は健全再実行で SAT 781,873n が発覚——出版 UNSAT は偽で、position(6)=13 に修正（K2160 erratum）。マスキングバグ系譜で初の実証された偽UNSAT。**"
- type: related
  target: K2161
  note: "bitOf 監査系譜の4度目: v1 の32ビットラップ → v2 word0 エイリアシング → colfull3 出版版の word0 残存（K2161）→ 今回の word1 ラップアラウンド。v4 は word0 を直して n≤64 を健全化したが語数を増やさなかったため n>64 で同系バグが再発した。"
- type: depends_on
  target: K2165
  note: "制限定理により (6,11)@18 UNSAT は (5,11)@15 UNSAT（n=55・v4 健全領域・校正一致）から紙で従属し、(6,12)@18 UNSAT は (7,12)@21 UNSAT の独立の紙証明を与える。"
artifacts:
- path: research/experiments/2d-mask-aliasing-audit-20261212/README.md
  role: proof
  note: バグの機械実証・影響範囲・v5 校正・再実行結果・制限定理
- path: research/experiments/2d-mask-aliasing-audit-20261212/scripts/alias_probe.js
  role: code
  note: (7,12) での具体誤発火5件の実出力デモ
- path: research/experiments/2d-mask-aliasing-audit-20261212/scripts/colfull5.js
  role: code
  note: 健全エンジン（ceil(n/32) 語・n≤64 で v4 と語割り当て同一）
- path: research/experiments/2d-mask-aliasing-audit-20261212/scripts/colprof5.js
  role: code
  note: 健全プロファイル探索（同修正）
- path: research/experiments/2d-mask-aliasing-audit-20261212/output/calibration-v5.txt
  role: data
  note: n≤64 出版値との node 数完全一致5件 + n>64 陽性対照
scope: >-
  曲線4点ゲーム（q=4）2D格子の列挙エンジン健全性。対象は出版済み
  colfull4/colprof4 の n>64 盤面での UNSAT 完走5件と、それが支える
  cap/position 主張。SAT 主張は全て無影響（証人は両 ablib 述語で
  独立検証済み）。n≤64 の全出版値は語割り当て同一で影響なし。
---

## バグ（機械実証済み）

出版 colfull4/colprof4 の `bitOf = i < 32 ? [1<<i, 0] : [0, 1<<(i-32)]` は
JS のシフト量 mod 32 により **i ≥ 64 で 1<<(i-32) がラップし、点 i と
i+32 が同一 word1 ビットを共有する**。n=a·b > 64 の盤面で、点 B = A+32
を選んだ状態で点 A を要求するトリガーが誤発火（過剰刈り込み）し、
UNSAT が不健全になる。(7,12)（n=84）で5件の具体誤発火を実出力
（alias_probe.js）。例: 点 p=0 のトリガー {1,14,36} が点 68（=36+32）で
36 不在にもかかわらず発火。

## 影響と回復

不健全だった出版 UNSAT 5件: (6,11)@17・(6,11)@18・(6,12)@18・(6,13)@18・
(7,12)@21（n=66/66/72/78/84）。影響する主張: cap(6,11)=16・cap(6,12)=17・
cap(6,13)=17 の上界、position(6)=14、cap(7,12) ≤ 20、position(7) ≥ 13。
**最終判定（09:41Z）: 4件は健全再実行で真と確認（回復）、1件は偽だった
（(6,13)@18 → SAT・cap(6,13)=18・position(6)=13 に修正——出版主張としては
初の反証）。**

健全エンジン v5（colfull5/colprof5・ceil(n/32) 語）:
- 校正: n≤64 出版値と node 数完全一致5件（(4,9) SAT 1,266n・(5,11)
  UNSAT 218,022n・(5,12) SAT 3,501n・colprof (5,11) 218,022n・
  colprof (7,7) 686,004n）。
- 陽性対照（n>64・エイリアス領域）: (6,11)@16 SAT 19,843n・
  (6,14)@18 SAT 87,397n・(6,12)@17 SAT 134,091n、いずれも witness
  両述語検証済み。

再実行（健全・完走）:
- **(7,12)@21 UNSAT 964,973n（12.2分・timeoutなし）→ cap(7,12) ≤ 20・
  position(7) ≥ 13 が健全な完全列挙として回復**。v4 の 662,046n は
  ~31% を誤刈りした同じ結論への偶然の到達。**事後判明: この命題は
  K2166（列満杯パリティ境界定理）により紙2ステップで従属し、機械実行は
  不要だった（(7,12) は境界 3a = 2b−3 かつ b 偶数）。**
- **(6,11)@18 UNSAT 218,022n**: v5 の探索木が (5,11)@15 と深度別
  ノード分布まで完全一致（6列目不達）— 制限定理（K2165）の機械的
  可視化。(5,11)@15 UNSAT（健全）から紙で従属し、二重に回復。
- **(6,12)@18 UNSAT 964,973n（8.7分・timeoutなし・2026-12-12 09:29Z
  完走）→ cap(6,12) ≤ 17 が回復**（下限17は a6 セッション証人で
  cap(6,12)=17 が健全に確定）。**nodes・sumPruned が (7,12)@21 と
  完全一致（964,973n・191,008,670）—— K2165 探索木同一性の2例目。**
  v4 の 691,930n は誤刈り付きの同じ結論。
- **(6,13)@18 SAT 781,873n・witness 18点両述語検証済み（09:41Z完走）**
  —— **出版 colfull4 の UNSAT 2,085,062n は偽だった**（エイリアス
  過剰刈りが実在する列満杯証人を含む枝を刈った）。**マスキングバグ
  系譜で初の実証された偽UNSAT**（K2161 の word0 事例は結論が偶然真）。
  帰結: cap(6,13)=18・**position(6)=13（出版値14は K2160 erratum で
  修正）**。K2165 双対で (5,13)@15 SAT・(4,13)@12 SAT が紙従属
  （(5,13)@15 は colfull5 356n で機械確認済み）。
- **(6,11)@17 UNSAT 2,072,751n（colprof5・16.4分・timeoutなし・
  09:39Z完走）→ cap(6,11)=16 が健全に確定**（下限16は colprof5
  (6,11)@16 SAT 19,843n witness）。v4 の 1,707,292n は誤刈り付きの
  同じ結論（こちらは真）。
- 残る実行: (7,13)@21（position(7) ∈ {13,≥14} と leftmost(13) の
  決定権がここにある——(6,13)@18 SAT のため K2165 では従属しない）・
  (7,12)@20（cap(7,12) ∈ [16,20]）。
- 追加対照（2026-12-12 09:33-38Z）: **(5,13)@15 SAT 356n・witness 両述語
  検証済み**（n=65 エイリアス領域の陽性対照・(5,12)@15 SAT からの埋め込み
  予測どおり・K2165 双対の確認）。**(3,6)@9 UNSAT 85n**（K2166 の
  最小ケース）。

## 教訓

1. 語配列ビットマスクは盤サイズから語数を導く（固定語数にしない）。
2. **UNSAT の健全性は陽性対照では証明できない**: (6,14)@18 SAT（n=84）
   は v4 でも発見できており n>64 の対照として機能していたが、過剰
   刈りは検出しなかった。UNSAT には独立の健全実装が必要。
3. エンジン流用時に「検証済み盤面サイズの上限」（今回 n ≤ 64）を
   明記する。
