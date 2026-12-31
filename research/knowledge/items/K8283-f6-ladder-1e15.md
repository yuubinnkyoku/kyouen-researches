---
id: K8283
title: "mult=35 初出 674,227,909,592,904、mult=70 初出 303,986,011,051,617 と F=6 系残り 8 mult の s<=1e15 不在"
kind: computation
status: computed
topics: [three-row-q4, mult, first-occurrence, absence-ladder, number-theory]
aliases: [f6-ladder-1e15, mult35-mult70-first-occurrence]
relations:
  - {type: extends, target: K8282, note: "search6@1e14 whale の 1e15 拡張。mult=35/70 を FOUND に、残り 8 mult の不在境界を 1e14 から 1e15 に更新"}
  - {type: extends, target: K8278, note: "不在ラダーの F=6 系 11 mults の行更新 (ladder_table.txt in-place)"}
  - {type: depends_on, target: K8270, note: "search6 エンジン (factorS/multFromFac/henselRoot) と forced-mult 分類 (K_min=6)"}
  - {type: depends_on, target: K8272, note: "gap class の構造。pbound は 1e15 で 100,000 = (1e30+8)^(1/6)"}
  - {type: depends_on, target: K8277, note: "pell60: S=1 span <= 1.21e46 は Pell family でありその mult 集合に 11 mults は含まれない"}
  - {type: verifies, target: K8282, note: "scan_10@1e17 の出版 hits を 11 mults で直接 re-grep (9,480 行中 0 行) し >=10 脚を firsthand に再確認"}
artifacts:
  - {path: research/experiments/three-row-q4-whale-1e15-20261231/README.md, role: experiment-kit, note: "手法・被覆論証・検証の正本"}
  - {path: research/experiments/three-row-q4-whale-1e15-20261231/output/whale6_hits_1e15_verified.txt, role: output, note: "23 span の三方向検証記録"}
  - {path: research/experiments/three-row-q4-absence-ladder-20261231/output/ladder_table.txt, role: output, note: "ラダー表 11 行の更新後の状態"}
date: 2026-12-31
---

# mult=35・mult=70 の初出と F=6 系の 1e15 拡張

## 命題 (有限計算、Smax = 10^15)

3 行 q=4 固定幅ゲームの span s (<= 10^15) のうち、winning move 数
mult(s) = 35 となる最小の s は **674,227,909,592,904** である
(s^2+8 = 2^3 * 17^6 * 41^4 * 833094965771017、D = 70、S = 0、
指数パターン {6,4,1})。mult=35 の span は 10^15 以下にちょうど 2 つ
(もう 1 つ: 962,740,117,167,312、同一構造 17^6 * 41^4 * P)。

mult(s) = 70 となる最小の s は **303,986,011,051,617** である
(s^2+8 = 17^6 * 41^4 * 1873 * 723336640121、D = 140、S = 0、
指数パターン {6,4,1,1})。mult=70 の span は 10^15 以下にちょうど 4 つ。
4 つ目 (783,549,840,636,831) は 17^4 * 41^6 * 19681 * 78629817209 型で
v_17 = 4: 41^6 を担体とするため 17 本体の列挙には現れず、
partA 脚 ([41,1e4] の直接全素因数分解) でのみ発見された
(多脚被覆が効いている実例)。

mult=126 の span は 10^15 以下にちょうど 17 個 (初出は変わらず
73,279,847,655,963、K8282)。17 個すべて v_17 = 6・パターン {6,2,2,1,1}。

また、F=6 系 (K_min = 6) の残り 8 個の mult
{49, 98, 105, 140, 147, 175, 189, 196} は 10^15 以下に span を持たない
(従来の不在境界 10^14 から更新)。

## 根拠

10^15 以下の対象 mult の span の完全列挙。K_min = 6 より各 span は
split 素数 p <= (10^30+8)^(1/6) = 100,000 の p^6 | s^2+8 を持つ。
被覆は素朴なれで完了:

1. **S=1 パターン**: 出版済み pell60 (K8277/K8278)。mult 集合に
   11 mults は含まれない (引用)。
2. **最大指数 >= 10 の S=0 パターン**: 出版済み scan_10@1e17
   (1e17 は 1e15 を含む) の hits (9,480 行) を 11 mults で直接 re-grep
   し 0 行 (本セッションで firsthand に再実行)。
3. **最大指数 6..9 の S=0 パターン**: 3 つに分解:
   - p = 17 (本体、~82.7M 候補): パターン列挙法 (whale6_patterns.js、
     K8282 で開発・1e12 EXACT MATCH 検証済み、不改変)。80 ケース、
     3,414,252 タプル、224,688 候補を完全素因数分解、ヒット 22
     (mult=35 ×2、mult=70 ×3、mult=126 ×17)。完了後の再実行で
     factored dump が byte-identical。
   - p in [41, 1e4] (294 素数、442,029 候補): 直接全素因数分解
     (partA_smallprimes.js、不改変)。2 回の独立実行で mult
     ヒストグラム完全一致。F=6 ヒットは mult=70 の 1 行のみ
     (17^4 * 41^6 型)。
   - p in (1e4, 1e5] (2,089 gap 素数): 直接 (c, p) 正方形判定
     49,567,179 対で 0 span (gap6_check_1e15.js、新規: 高速 square
     test = float prefilter + BigInt 確定、1e14 で出版出力と
     field-for-field 一致で検証済み)。Hensel 経路交叉検査も
     PASS (2,089 素数、進行基底 0)。

## 検証 (独立 3 経路)

- **構造検証**: 23 span すべて combo_verify (正準方程式・境界・重複
  チェック) PASS (mult=35: combos=70, hits=35; mult=70: combos=140,
  hits=70; mult=126: combos=252, hits=126; すべて selfConj=0)。
- **交叉確認**: 新規 20 span を含む 5e10 幅の s 窓を素朴エンジン
  (window_scan.js = 出版済み search6_1e14_chunk.js と同一候補ロジック、
  1e14 の出版窓 [73250000000001, 73300000000000] を field-identical に
  再現して検証) で掃引し、全行とも全フィールド一致・0 miss。
- **再現性**: whale は完了後に再実行して byte-identical、partA は
  2 回実行してヒストグラム完全一致、gap6 は決定論的 (1e14 検証で
  二重実行一致)。

## 構造観察 (mult=126 の第二構造、完全リストに基づく)

1e15 以下の mult=126 span はすべて v_17 = 6・パターン {6,2,2,1,1}。
ケース別の walked 統計がその理由を示す: {6,2,2,1,1} ケースのみが
CRT モジュラス A = 17^6 * q^2 <= 1e15 を許し (q <= 1.6e4)、
224,617 候補を歩いた。他の m=126 パターンはすべて
A_min = 17^6 * q1^f1 * ... > 1e15 (例: {6,3,2,2} は
17^6 * 41^3 * 73^2 = 8.9e15) で CRT 構築時に全クラス死ぬ。
mult=35 ({6,4,1}) と mult=70 ({6,4,1,1}) の新規 span も同様に
17^6 と指数 4 の小さい split 素数 (41 または 89) を持つ
(partA の 41^6 型 1 件を除く)。これは 1e15 以下に対する認証済み
有限分類であり、密度定理ではない。

## 限界

- 有限計算であり、10^15 を超える範囲には何も主張しない。
- 素朴トラック (16 chunk 全掃引) の 1e14 レンジは引き続き未完
  (K8282 から変更なし。パターン法の完全列挙が主張の根拠)。
- mult=126 の 17 span の密度挙動 (1e14 で 3 → 1e15 で 17) の
  解析的説明は今後の課題 (heuristic として上の構造観察に留める)。
- WIN/LOSS のゲーム論的意味 (span が losing position であること) は
  mult 閉形式 (K8269) に依存し、本項目は数論的計算の範囲に限る。
