---
id: K2232
title: "cap(9,9) ≥ 18: 9×9盤18点quad-free証人のmin-conflictsランダムウォークによる発見（LCG決定的・約60秒）と3述語族検証——(9,9)@18 DFSは構成的SAT確定により不要化、対角線列 a=1..9 は 1,3,5,7,9,11,14,15,≥18"
kind: computation
status: computed
topics: [circle-4, collinear-4, 2d-grid, capacity, explicit-witness, local-search, min-conflicts, randomized-search, reproducible]
aliases: [cap 9 9 18, 9x9 18 witness, witness hunt, min-conflicts walk, cap99 18]
relations:
- type: extends
  target: K2201
  note: cap表itemの対角(9,9)セル。下限17（0105z・(9,9)@17 SAT 431n）を18に更新。上限≤20（K2199 locus kill）は不変で cap(9,9) ∈ [18,20]。
- type: related
  target: K2182
  note: kmax=2での(9,9)@18 UNSAT（748,423n・1115zキット）と整合: 本証人は列高3の列を2本含み（colProfile {3,2,2,1,1,2,2,3,2}）、k2空間外。cap(9,10) ≥ 18 の先行例と同じ「構成的下限」の型。
- type: related
  target: K2221
  note: 0105zが起動した(9,9)@18 colprof6 DFS（5.22M nodesまで進行・ckpt保護）は本証人によりSATが構成的に確定したため不要化・停止（ckptはfinal-mootとして保存）。後続は(9,9)@19（UNSAT完走ならcap(9,9)=18完全確定）。
- type: related
  target: K2160
  note: 対角線列 a=1..9 は 1,3,5,7,9,11,14,15,≥18。a+7連鎖下限（a=9で16）との差は2（0105zの≥17で差1→本項で差2）。連鎖自体（a=8..80）への影響なし。
artifacts:
- path: research/experiments/2d-cap99-18-hunt-0235z-20261213/README.md
  role: proof
  note: 主張・手法・検証3族・ネガティブ結果・エピステミック状態
- path: research/experiments/2d-cap99-18-hunt-0235z-20261213/output/witness_9x9_18.json
  role: data
  note: 18点証人（idx・座標・colProfile・検証記録）
- path: research/experiments/2d-cap99-18-hunt-0235z-20261213/output/verify_9x9_18.txt
  role: data
  note: 出版pin verify_witness.py（行列式族・9c1346e3）WITNESS-OK
- path: research/experiments/2d-cap99-18-hunt-0235z-20261213/scripts/hunt18.js
  role: code
  note: 発見エンジン（min-conflicts walk・LCG決定的・seed 12345で再現）
- path: research/experiments/2d-cap99-18-hunt-0235z-thirdparty-xcheck-0434z-20261213/README.md
  role: verification
  note: "0434z第三者検証（XCHECK-0434Z OK・独立3軸: Bareiss行列式・有理円あてはめ・Ptolemy整数判定・出版実装とコード共有なし・3060全組禁止quad 0・5x5 grounding 12,650組3軸一致）"
- path: research/experiments/2d-cap99-18-hunt-0235z-thirdparty-xcheck-0434z-20261213/scripts/xcheck_cap99_18.py
  role: verifier
  note: "独立3軸検証器（X1..X6・自己完結・外部ファイル非依存）"
scope: >-
  曲線4点ゲーム（q=4）の2D格子容量 cap(9,9) の構成的下限。
  明示18点証人の存在は機械検証済みの有限事実であり、11×11空盤の
  game-theoretic 値とは無関係。探索の失敗（ネガティブ結果）は
  UNSAT の証拠として主張しない。
---

# cap(9,9) ≥ 18: 18点構成証人のランダム化発見

> **再掃番記録 (2026-12-13 0400z)**: K2230 → K2232。0200zレーン出版の
> K2230-largek-hybrid-kills（03:09Z先着・main上で番号重複）との衝突を解消するため
> AGENTS.md「K番号の衝突を解消する」に従い後発の本項を再採番。内容・SHA無変更
> （旧パス research/knowledge/items/K2230-cap99-18-witness-hunt.md・旧SHA b53f642b）。

## 主結果

- 9×9盤に18点の quad-free（共円4点も共線4点も含まない）集合が存在する:
  `[[7,0],[3,0],[6,6],[0,6],[5,8],[7,3],[8,4],[5,3],[1,0],[1,2],[0,2],[7,1],[2,7],[6,8],[0,7],[4,5],[8,8],[2,3]]`
- **cap(9,9) ∈ [18,20]**（下限 17→18。上限 ≤20 は K2199 locus kill）。
- 対角線列 a=1..9: **1, 3, 5, 7, 9, 11, 14, 15, ≥18**。

## 発見方法（存在主張は方法の健全性に依存しない）

- min-conflicts ランダムウォーク（hunt18.js）: 17点集合に最小違反点を
  加えた18点集合から出発し、違反quad内の点を除去→17点baseのaddable
  セルを全計算→あれば即完了（0違反の18点＝証人）、なければ最小違反の
  セルを無作為に選んで継続。LCG（seed 12345）により完全決定的で
  **同seedで同一証人を再現**（restart 20854・約60秒）。
- 事前の系統的延長（ext18.js: 既知17点証人3種の+1点・1点除去2点追加・
  2点除去3点追加）は全滅——既知証人はいずれも「凍結」構造
  （addable セル0〜3個）。ランダム化が本質的だった。
- 開発中バグの開示: 初版ウォークは違反quadに含まれない点を除去した
  偽証人（viol=1）を返しうる不健全実装だった。fullViol による返却前
  検証で viol=1 の偽陽性を検出・修正（違反quad内の点を除去するよう
  変更）し、修正後に真の viol=0 証人を発見。修正版が出版対象。

## 検証（3述語族・すべて C(18,4)=3060 全組）

| 族 | 実装 | 判定 |
|---|---|---|
| Ptolemy+有理外接円 | ablib.js（engine verify3d と同一・BigInt） | viol=0 |
| 整数行列式 det[[x²+y²,x,y,1]] | verify_witness.py（出版pin 9c1346e3・Python整数） | WITNESS-OK |
| float64 行列式 | verify_f64.js（独立実装・座標≤8で中間値<2^53） | WITNESS-OK |

第三者検証（0434z長期レーン・**XCHECK-0434Z OK**・キット
`2d-cap99-18-hunt-0235z-thirdparty-xcheck-0434z-20261213/`）: 出版実装と
コード共有なしの独立3軸（Bareiss小数なし整数行列式・有理円/直線あてはめ
（Fraction Cramer）・Ptolemy整数判定 (pq−rs−tu)²=4·rs·tu）で
C(18,4)=3060 全組の禁止quad 0 を再現。grounding: 5×5盤 C(25,4)=12,650
全組で3軸完全一致（禁止quad 826件の正の対照つき）・負の対照（正方形の
4隅・同一直線上4点）は全軸で検出・idx/座標/colProfile 整合。

## ネガティブ結果（UNSATの証拠として主張しない）

- (8,9)@18: グリーディ185,910リスタートで17点に到達せず。出版(8,9)@17
  証人からのseedwalk 200秒で証人なし。→ colprof6 DFS（試行4・ckpt保護・
  0235z実行中）が決定的に担当。
- (9,9)@19: 新18点証人からのseedwalk 200秒で証人なし。→ colprof6 DFS
  （0235z実行中）が担当。

## エピステミック状態

- 本項は構成的存在主張（下限）のみ。上限・完全確定は(9,9)@19（UNSATなら
  =18）と(9,9)@20以降に残る。
- 11×11空盤はUNKNOWNのまま。verdicts不消費。
- check.py/build.py未実行（repo checkoutなし・慣例開示）。
