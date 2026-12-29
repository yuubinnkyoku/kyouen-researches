---
id: K3756
title: "7x28 (w=7, q=7) witness surgery: m=27 witness 全配置 (2類) と m=26 witness 全配置 (3 orbit) のいずれからも、2連続安全手 (編集距離<=4, 中間配置safe) 以内に row-deficient maximal-safe 41石配置は存在しない (1手・2手とも完全否定; (7,7) 前線での最初の孤立性バウンド)"
kind: proposition
status: computed
date: 2026-12-29
topics: [rectangles, maximal-safe, seven-row-q7, witness-surgery, edit-distance-bound]
aliases: [m28 surgery isolation, q7 witness edit-distance bound]
relations:
- type: depends_on
  target: K0826
  note: "(7,7) family band item (witnesses 7x7..7x26, upper 708); band extended to 7x27 by the class-split completion d22d0587 (M_{7,7} in [28,708]); this result adds the first isolation bound at the frontier width 7x28 and leaves the range unchanged"
- type: depends_on
  target: K3755
  note: "same-session (7,8) 7x26 surgery result; identical machinery (surgery.js/phase2c.js/ab.js + the single pinned sat.js fcc0cfd8 shared across both lanes), q=7 analogue established here"
artifacts:
- path: research/experiments/seven-row-q7-m28-surgery-20261229/
  role: proof
  note: "surgery kit: witness source, both seeds, placement census, repair1 records, negative controls, complete 2-move progress JSONLs, aggregate summary, A/B validation records"
- path: research/log/2026-12-29-seven-row-q7-m28-surgery-declaration.md
  role: declaration
- path: research/log/2026-12-29-seven-row-q7-m28-surgery-completion.md
  role: completion-log
scope: "7x28 board, q=7 (7 stones on a common circle or line = loss), 41-stone row-deficient (rows [6,6,6,5,6,6,6]) maximal-safe configurations within symmetric-difference distance <= 4 of a placement of the dual-verified 7x27 or 7x26 witnesses, reachable by sequentially safe stone moves. NOT a width-absence statement."
evidence: "complete finite enumeration, exact integer arithmetic, pinned verifier decide"
---

# K3756: 7x28 witness surgery — 1手・2連続安全手の完全否定 (編集距離バウンド)

## 主張 (有限完全列挙による確定; 全称定理ではない)

1. **配置同値分類** (`seeds_placements.json`): 7x27 witness (41石,
   rows [6,6,6,5,6,6,6], dual-verified) の 7x28 への8配置 (4反射 x
   dx∈{0,1}) は盤対称でちょうど2類 — A = {id@0, H@1, V@0, HV@1}
   (未ブロック (27,3)), B = {id@1, H@0, V@1, HV@0} (未ブロック (0,3))。
   両類とも safe で未ブロックセルはちょうど1個 (欠損行 y=3 の空き列側)。
   2026-11-28 m28 class-split 宣言の開示と一致。両類は盤同型
   (H_board で互いに移り合う) なので統計は構造的にほぼ一致するが、
   first-move key 集合の共通部分は 852個中 97個のみ (別探索)。
2. **1手 (編集距離<=2) surgery: 両類で完全否定** (各類: safety filter
   675棄却 + t-block filter 110棄却を経て 158 候補が pinned
   verifyConfig に到達、0 hits)。
3. **2手 (編集距離<=4, 中間配置 safe) surgery: 両類で完全否定**:
   class A 852 safe first moves / 13,725 s2候補 / 76,675 exact
   second-move 評価 / 0 hits; class B 852 / 13,727 / 76,662 / 0。
   総計 1,704 safe first moves, 27,452 s2候補, 153,337 exact
   second-move 評価, **0 hits** (q=7 では special-case verifyConfig
   呼び出しは 0 件だった)。
4. **m=26 witness シード族 (part 2, 2-target seeds)**: 7x26 rowY3
   witness (41石, dual-verified) の 7x28 への12配置はすべて safe で
   未ブロックセルちょうど2個 (ともに row 3)、3 orbit に分類。
   3代表 (id@0 / id@1 / id@2) の完全2手探索: 各 905 safe first
   moves / 13,533 s2候補 / 73,416・73,416・73,441 exact 評価 /
   **0 hits** (1手 repair は phase-1 の HIT1 チェックで挟むが
   発生せず)。A/B 検証 id@0 seed で 905/905 PASS。
   **総計 (両シード族)**: 5 non-equivalent placements, 4,419 safe
   first moves, 68,051 s2候補, 373,610 exact second-move 評価,
   0 hits。

## 手法と正当性

(7,8) m26 kit (K3755) と同一機械の q=7 適用。各段の棄却は必要条件と
して exact (help-set intersection の補題: 中間配置 C1 で未ブロックの
target を第2手後にブロックする曲線は新石 s2 を含み r2 を含まない;
r2 を含むなら C1 で既に >= q-1 = 6 石となり矛盾。ゆえに s2 は C1 の
target を通る (q-2)=5石曲線上または target 自身)。最終決定は pinned
verifyConfig、MISMATCH guard 0件。
- fast decider の A/B 検証: 両クラスの全 safe first move 852/852 +
  852/852 で from-scratch 参照 (C1 全曲線再列挙の独立コード経路) と
   一致、pinned verifyConfig(C1) も全件整合 (両方 PASS)。
- 較正: native 7x27 census が dual-verified witness と bit-exact
  (safe, maximal, unblocked [], 22 blockers)。負対照: rm(0,3) →
  safe だが not maximal; add(27,3) → maximal safe だが42石
  (rows [6,6,6,6,6,6,6]) で row-deficient でなく witness ではない。

## 帰結

7x28 の row-deficient witness は、既知の 7x27 witness または 7x26
witness のいかなる配置からも2つの連続的に安全な石移動以内に存在しない
— (7,7) 前線 (width 7x28) での最初の定量的孤立性バウンド。
2026-11-15 の結果 (7x27 における m=26-seed 近傍は sd 4 + 直線3追加で
枯渇) と合わせ、(7,7)・(7,8) 両前線で検証された surgery 近傍は
すべて負: 連続幅間の witness jump は小さくない。
M_{7,7} ∈ [28,708] は不変。

## 非主張 (non-claims)

- 編集距離バウンドのみ。7x28 に witness が存在しないという幅の不在は
  主張しない。
- 「jump pair」(両手が単独では unsafe だが jointly safe な組) は
  対象外。3手以上は未実施。
- 2026-11-28 の SAT-side m28 宣言3件 (class-split / classes012 /
  deep-deficiency) は本結果と手法が disjoint。それらの所有権は無傷。
- 標準 11x11 空盤は常に UNKNOWN。verdicts 不消費。WIN/LOSS 判定は
  chain owner 専権。conflict counts は bookkeeping。
