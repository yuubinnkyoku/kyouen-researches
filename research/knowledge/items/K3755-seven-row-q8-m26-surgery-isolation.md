---
id: K3755
title: "7x26 (w=7, q=8) witness surgery: 既知 witness 配置からの編集距離バウンド — m=25 witness 全配置 (2類) と m=24 witness 全配置 (4 orbit) のいずれからも、2連続安全手 (編集距離<=4, 中間配置safe) 以内に row-deficient maximal-safe 48石配置は存在しない (1手・2手とも完全否定)"
kind: proposition
status: computed
date: 2026-12-29
topics: [rectangles, maximal-safe, seven-row-q8, witness-surgery, edit-distance-bound]
aliases: [m26 surgery isolation, witness edit-distance bound, sequentially-safe move bound]
relations:
- type: depends_on
  target: K0825
  note: "(7,8) family band item (witnesses 7x8..7x24, M_{7,8} >= 25, upper 651); this result adds the first quantitative isolation bound at m=26 and leaves M_{7,8} in [26,651] unchanged"
- type: depends_on
  target: K0854
  note: "row-line blocking proposition; the deficient-row line is the unique (q-2)-stone curve through the unblocked cell in both m=25 placement classes"
artifacts:
- path: research/experiments/seven-row-q8-m26-surgery-20261229/
  role: proof
  note: "surgery kit (part 1: machinery + 1-move negatives + placement censuses; part 2: complete 2-move negatives, progress JSONLs, aggregate summary, A/B validation records)"
- path: research/log/2026-12-29-seven-row-q8-m26-surgery-takeover.md
  role: declaration
- path: research/log/2026-12-29-seven-row-q8-m26-surgery-completion.md
  role: completion-log
scope: "7x26 board, q=8 (8 stones on a common circle or line = loss), 48-stone row-deficient (rows [7,7,7,6,7,7,7]) maximal-safe configurations within symmetric-difference distance <= 4 of a placement of the published 7x25 / 7x24 witnesses, reachable by sequentially safe stone moves. NOT a width-absence statement."
evidence: "complete finite enumeration, exact integer arithmetic, pinned verifier decide"
---

# K3755: 7x26 witness surgery — 1手・2連続安全手の完全否定 (編集距離バウンド)

## 主張 (有限完全列挙による確定; 全称定理ではない)

1. **配置同値分類** (part 1, `seeds_w25_placements.json` / `seeds_w24_placements.json`):
   7x25 witness (48石, rows [7,7,7,6,7,7,7]) の 7x26 への8配置 (4反射 x dx∈{0,1}) は
   盤対称でちょうど2類 — {id@0, H@1, V@0, HV@1} と {id@1, H@0, V@1, HV@0}
   (H_board は sigma@d -> (H.sigma)@(1-d))。両類とも safe で未ブロックセルは
   ちょうど1個 (欠損行 y=3 の空き列側; class A = id@0 の target (25,3),
   class B = id@1 の target (0,3) — class B は公開済み shift1_on_m26.json と
   bit-exact 一致)。7x24 witness (rowY3, 48石) の12配置は4 orbit
   (代表 id@0, id@1, id@2, H@2)、いずれも safe で未ブロックセルはちょうど2個。
2. **1手 (編集距離<=2) surgery: 両類で完全否定** (part 1,
   `repair1_classA_dx0.json` / `repair1_classB_dx1.json`): 各類で
   safety filter 680棄却 + t-block filter 114棄却を経て 166 候補が pinned
   verifyConfig に到達、0 hits。
3. **2手 (編集距離<=4, 中間配置 safe) surgery: 6代表すべて完全否定**
   (part 2, `p2c_summary.json` + progress JSONL 6ファイル):
   class A 936 safe first moves / 12,878 s2候補 / 81,879 exact second-move
   評価 / 4,086 special-case verifyConfig; class B 936 / 12,878 / 81,872 /
   4,092; w24 の4 orbit は各 972 / 12,072 / 84,408 / 0。
   総計 5,760 safe first moves, 74,044 s2候補, 501,383 exact second-move
   評価, 8,178 special-case verifyConfig, **0 hits**。
   4 orbit の統計が完全一致するのは偶然 (first-move key 集合の共通部分は
   972個中 211/87/4/211/171/524 — `p2c_summary.json` keySetDistinctness)。

## 手法と正当性

Witness surgery: witness を 7x26 に配置し、exact 整数演算 (circleABC/lineABC
正規化整数形, pinned sat.js から byte-clone) の石移動探索で修復を試みる。
2手探索の各段の棄却はすべて必要条件として exact:
- 第1手の safety filter: s を通る全 (q-1)=7石曲線が除去石 r を含べし。
- 第2手の help-set intersection: 中間配置 C1 で未ブロックの target c が
  第2手後にブロックされる曲線は新石 s2 を含み r2 を含まない (r2 を含むなら
  C1 で既に >= q-1 石となり c がブロック済みと矛盾)。ゆえに s2 は C1 の
  c を通る (q-2)=6石曲線上 (または c 自身) になければならない。
- 最終決定は pinned verifyConfig (hit 候補と target 占有除去の special
  case はすべて verifyConfig が直接判定; uncoveredMove と verifyConfig の
  不一致は MISMATCH として記録されるが 0 件)。
- fast decider uncoveredMove の A/B 検証 (`ab.js`): class B seed の全 safe
  first move 936/936、w24 id@0 seed の 972/972 で、incremental uncovered
  集合が独立コード経路の from-scratch 参照 (C1 の全曲線再列挙) と一致し、
  pinned verifyConfig(C1) も全件整合 (verdict PASS)。
- 較正 4/4: m=25 witness native census, class B shift census (公開
  shift1_on_m26.json と bit-exact), 負対照 rm(2,3)/add(0,0)。環境リセット
  (2026-12-29 ~04:20Z) 前後で bit-exact 再現。

## 帰結

7x26 の row-deficient witness は、既知の 7x25 / 7x24 witness のいかなる配置
からも、2つの連続的に安全な石移動 (編集距離<=4, 中間配置 safe) 以内に
存在しない — witness 孤立性に関する最初の定量的バウンド。
M_{7,8} ∈ [26,651] は不変。

## 非主張 (non-claims)

- 編集距離バウンドのみ。7x26 に witness が存在しないという幅の不在は
  主張しない (M_{7,8} の下界は 26 のまま)。
- 「jump pair」(両手が単独では unsafe だが jointly safe な組) は
  2手探索の対象外であり、主張しない。
- 3手以上の探索は未実施。
- 標準 11x11 空盤は常に UNKNOWN。verdicts 不消費。WIN/LOSS 判定は
  chain owner 専権。conflict counts は bookkeeping。
