---
id: K2161
title: "出版 colfull3.js の bitOf 監査: word0 エイリアシングが残存（K2156 が「修正した」と記述した v2 バグの word1 のみ修正）→ n>32 盤面の UNSAT は不健全。cap(5,11)=14 は出版時点で健全証明を欠いていた（c3 TIMEOUT・完走は colfull3 のみ）が今回 218,022n で健全完走し修復。偽 UNSAT の実例 (7,7)@14 で捕捉・局所化、出版値の全面監査"
kind: fact
status: proved
topics: [soundness-bug, bitOf, aliasing, engine, 2d-grid, capacity, audit, positive-control, false-unsat]
aliases: [colfull3 bitOf audit, word0 aliasing residual, cap 5x11 soundness repair, false unsat 7x7 at 14, positive control catches bug]
relations:
- type: amends
  target: K2156
  note: K2156 の「colfull3.js — colfull with the v3 bitOf fix」は誤り。出版 colfull3.js の bitOf [1<<(i&31), i<32?0:1<<(i-32)] は word0 で点 i と i+32 がビットを共有（word1 のみ修正済み）。K2156 が colfull3 に依拠した (5,11)@15 UNSAT（191,776n）は不健全。cap(5,11)=14 は今回の健全完走（218,022n）で修復され、値は不変。
- type: related
  target: K2153
  note: v2 bitOf エイリアシング（K2153/K2156 で発見・文書化）の系譜。v2→v3 で word1 は修正されたが colfull3 の word0 には同じバグが残存していた。3度目の「独立実装の相互矛盾によるバグ捕捉」——今回は陽性対照（既知 SAT 盤面で証人が再発見できるか）が捕捉した。
- type: related
  target: K2160
  note: K2160 の全結果は本項の修正後エンジンで実行。エイリアス時と修正後の node 数比較で過剰刈り込みを定量（7〜12%）。SAT 探索は最大183倍遅くなっていた（(5,12): 641,319n→3,501n）。
artifacts:
- path: research/experiments/2d-strips-sumbound-a6-20261212/README.md
  role: proof
  note: 監査の全記録: 偽 UNSAT の再現・局所化・出版値の健全性マップ・node 数の前後比較
- path: research/experiments/2d-strips-sumbound-a6-20261212/scripts/trace_witness.js
  role: code
  note: 偽発火局所化デバッガ。出版 (7,7)@14 証人がどの枝刈りで失われるかを1点単位で特定（点39・点38の word0 偽ビット6がトリガー{6,8,19}を満装填）
- path: research/experiments/2d-strips-sumbound-a6-20261212/output/cp4_7x7_14.json
  role: data
  note: エイリアス bitOf での偽 UNSAT 記録（1,434,807n・UNSAT は誤り）
- path: research/experiments/2d-strips-sumbound-a6-20261212/output/cp4fix_7x7_14.json
  role: data
  note: 修正後の SAT 記録（28,074n・出版証人と逐語一致）——修正の陽性対照
scope: >-
  出版済みエンジンの健全性監査と修復。出版 colfull3.js の bitOf は
  word0 エイリアシングを残し n>32 の UNSAT を不健全にする。
  cap(5,11)=14 の出版証明はこの不健全実行のみで支撑されていたため、
  健全完走で修復した（値は不変）。他の出版値はすべて健全な
  c3_（v3一般DFS）完走で支撑されていることを確認。
---

## 事実

### 1. 出版 colfull3.js の bitOf はエイリアシングを残存

出版版（v3キット・MANIFEST sha256 1615edb5…）の bitOf:

```js
const bitOf = (i) => [1 << (i & 31), i < 32 ? 0 : 1 << (i - 32)];
```

- word1（第2成分）は正しい（i<32 → 0、i≥32 → 1<<(i−32)）。
- **word0（第1成分）は 1<<(i&31) のまま**: i≥32 でも word0 にビットを立てる
  ため、点 i と点 i+32 が word0 の同じビットを共有する。
  これは K2156 が v2 のバグとして文書化した機構そのもの
  （トリガー誤発火 → 過剰刈り込み → n>32 の UNSAT 不健全）。

正しい v3 は twod_capacity3.js のとおり
`i < 32 ? [1<<i, 0] : [0, 1<<(i-32)]`（語の完全分離）。
K2156 の記述「colfull3.js — colfull with the v3 bitOf fix」は誤りで、
修正が完全なのは twod_capacity3.js のみ。

### 2. 捕捉経緯: 陽性対照が偽 UNSAT を捕捉

本キットの colprof4（colfull3 から bitOf を継承して構築）が
**(7,7)@14 で偽 UNSAT（1,434,807 nodes・完走）**を返した。
出版 (7,7)@14 証人 [0,1,5,8,9,19,20,24,26,28,38,39,41,42] は
両述語で再検査しても有効（違反0）であり矛盾。

trace_witness.js で証人を DFS の枝刈りに通すと、**点 39（列5・行4）で
トリガー誤発火**と特定: 直前に置いた点 38（≥32）の word0 偽ビット6が、
点 39 のトリガー {6, 8, 19}（点 6 は未配置）を満たしてしまう。
bitOf を語完全分離に修正すると **(7,7)@14 は SAT・28,074 nodes・
出版証人と逐語一致**。

教訓: **「既知 SAT 盤面で証人が再発見できるか」の陽性対照は
UNSAT 主張の前に必須**。単一実装の完走 UNSAT は bitOf 系バグを
自力では検出できない（v2→v2.5→v3 に続き3度目の同系バグ）。

### 3. cap(5,11)=14 の健全性修復

- 出版キット内の (5,11)@15 UNSAT の支撑:
  c3_5x11（v3一般DFS）は **617,021,440 nodes で TIMEOUT**（完走せず）。
  完走していたのは **colfull3 の 191,776 nodes のみ（不健全）**。
  すなわち **cap(5,11)=14 の上限は出版時点で健全な完走証明を持たなかった**
  （値は偶然正しかった）。
- 今回 colfull4（bitOf修正・補題S和刈り）で **UNSAT@15 を 218,022 nodes・
  3.75s で完走**し、cap(5,11)=14 が健全に確定。
  エイリアスは木の 12% を刈っていたが、刈られた枝はすべて行き止まりだった。
- cap(5,10)=14 の上限は単調性（cap(5,10) ≤ cap(5,11)）で (5,11) から
  従属するため、同時に健全化。

### 4. 出版値の全面監査（他はすべて健全）

| 値 | 支撑 | 健全性 |
|---|---|---|
| (4,8)=11 | n=32（エイリアス構造的に不可能） | OK |
| (4,9)=12, (5,12)=15 | 補題R上界（UNSAT 不要） | OK |
| (5,7)=11, (5,8)=12, (5,9)=13, (6,7)=13, (6,8)=13 | c3_ 完走 UNSAT | OK |
| (7,7)=14 | c3_ 両順序 + colprof4 今回 | OK（三重） |
| (5,10)=14 | 単調性 ← (5,11) | 今回健全化 |
| **(5,11)=14** | **colfull3（不健全）のみ** | **今回 218,022n で修復** |

### 5. エイリアシングの定量（同一探索の修正前後）

| 実行 | エイリアス bitOf | 修正後 | 過剰刈り |
|---|---|---|---|
| (5,11)@15 UNSAT | 191,776n | 218,022n | 12% |
| (6,11)@18 UNSAT | 191,022n | 205,863n | 7% |
| (6,12)@18 UNSAT | 609,744n | 691,930n | 12% |
| (6,6)@12 UNSAT | 90,852n | 90,852n | 0% |
| (5,12)@15 SAT | 641,319n | **3,501n** | 証人への経路を刈り**183倍遅延** |

過剰刈りは 7〜12% と小さいが、残り 88〜93% の木に証人がいない保証には
ならないため、n>32 の UNSAT はすべて再実行が必要（本キットで実施）。

## エピステミック状態

- bitOf の読み取り・比較は出版バイト（sha256 照合済み）に対する事実。
- 偽 UNSAT の再現・局所化は機械実行（trace_witness.js・キット output）。
- cap(5,11)=14 の修復は完全列挙（UNSAT@15 完走 218,022n・timeoutなし）。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。WIN/LOSS 裁定は
  chain owner 専限。check.py/build.py 未実行（repo checkout なし・慣例開示）。
