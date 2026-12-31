---
id: K8282
title: "mult=126 の初出 s=73,279,847,655,963 と F=6 系残り 10 mult の s<=1e14 不在"
kind: computation
status: computed
topics: [three-row-q4, mult, first-occurrence, absence-ladder, number-theory]
aliases: [mult126-whale-1e14, f6-ladder-1e14]
relations:
  - {type: extends, target: K8278, note: "不在ラダーの F=6 系 11 mults の不在境界を 1e10 から 1e14 に拡張し、mult=126 を FOUND に更新"}
  - {type: depends_on, target: K8270, note: "search6 エンジン (factorS/multFromFac/henselRoot) と forced-mult 分類 (K_min=6)"}
  - {type: depends_on, target: K8272, note: "gap class の構造。pbound は K8280 erratum により 1e14 では 46,415"}
  - {type: depends_on, target: K8277, note: "pell60: S=1 span <= 1.21e46 は Pell family でありその mult 集合に 11 mults は含まれない"}
  - {type: verifies, target: K8278, note: "1e12 での全 span 集合一致 (8,551/8,551 EXACT MATCH) により 17 進行の列挙法を独立検証"}
  - {type: related, target: K8281, note: "0520z レーンの S-side census (<=1e9) とは独立。本項目は F=6 系の 1e14"}
artifacts:
  - {path: research/experiments/three-row-q4-whale-1e14-20261231/README.md, role: experiment-kit, note: "手法・被覆論証・検証の正本"}
  - {path: research/experiments/three-row-q4-whale-1e14-20261231/output/whale6_hits_1e14_verified.txt, role: output, note: "3 ヒットの三方向検証記録"}
  - {path: research/experiments/three-row-q4-absence-ladder-20261231/output/ladder_table.txt, role: output, note: "ラダー表 11 行の更新後の状態"}
date: 2026-12-31
---

# mult=126 の初出と F=6 系の 1e14 拡張

## 命題 (有限計算、Smax = 10^14)

3 行 q=4 固定幅ゲームの span s (<= 10^14) のうち、winning move 数
mult(s) = 126 となる最小の s は **73,279,847,655,963** である。
mult(s) = 126 となる span は 10^14 以下にちょうど 3 つ存在する
(残り 2 つ: 85,310,712,035,064、90,965,930,234,367)。

また、F=6 系 (K_min = 6) の残り 10 個の mult
{35, 49, 70, 98, 105, 140, 147, 175, 189, 196} は
10^14 以下に span を持たない (従来の不在境界 10^10 から更新)。

初出 span の構造: s^2 + 8 = 17^6 * 89^2 * 409^2 * 4073 * 41222521、
D = 252、S = 0、指数パターン {6,2,2,1,1}。3 span とも
17^6 を含み (v_17 = 6)、D = 252 = 2 * 126、combo 検証
(combos = 252, hits = 126, selfConj = 0) PASS。

## 根拠

10^14 以下の対象 mult の span の完全列挙。被覆は 3 つの素なれで完了:

1. **S=1 パターン**: 出版済み pell60 (K8277/K8278) により
   S=1 span <= 1.21e46 は Pell family に限られ、その mult 集合に
   11 mults は含まれない (引用)。
2. **最大指数 >= 10 の S=0 パターン**: 出版済み scan_10@1e17 等
   (K8278) で漏れなく列挙済み。出版済み hits ファイルを 11 mults で
   grep し 0 行。
3. **最大指数 6..9 の S=0 パターン**: 素 p (<= 46,415 = K8280 erratum
   の pbound) の p^6 | s^2+8 で 3 つに分解:
   - p = 17 (本体、~8.29M 候補): パターン列挙法 (whale6_patterns.js、
     本実験で開発) で完全列挙。80 ケース、560 CRT クラス、
     1,552,270 タプル、22,471 候補を完全素因数分解、ヒット 3
     (すべて mult=126)。
   - p in [41, 1e4] (294 素数、44,205 候補): 直接全素因数分解。
     mult ヒストグラムに 11 mults は 0 件。
   - p in (1e4, 46415] (878 gap 素数): (c, p) 正方形直接判定
     495,043 対で 0 span。Hensel 経路交叉検査も PASS。

## 検証 (独立 3 経路)

- **手法検証**: 1e12 でテスト mults {7,14,21,28,42,56,63,84} に対し
  パターン列挙法が素朴エンジン (v_17 >= 6 の行) と完全一致
  (8,551 = 8,551、0 欠落・0 矛盾)。
- **構造検証**: 3 ヒットとも combo_verify (正準方程式・境界・重複
  チェック) PASS。
- **交叉確認**: 3 ヒットを含む 5e10 幅の s 窓を素朴エンジン
  (出版済み chunk 実行器) で掃引し、3 行とも全フィールド一致で再現。
- **再現性**: whale 本体・partA とも決定論的で、byte-identical 再実行
  を確認済み。

## 限界

- 有限計算であり、10^14 を超える範囲には何も主張しない
  (mult=126 の 2 番目以降の密度、他の mult の 10^14 超の初出は未確定)。
- 素朴トラック (16 chunk 全掃引) は未完 (chunk 11 が 298s 予算超過、
  chunk 0-6 完了分は統計のみ記録)。上記の主張はパターン法の完全
  列挙に基づき、素朴トラックに依存しない。残 chunk のレシピは
  absence-ladder キットに出版済み。
- WIN/LOSS のゲーム論的意味 (span が losing position であること) は
  mult 閉形式 (K8269) に依存し、本項目は数論的計算の範囲に限る。
