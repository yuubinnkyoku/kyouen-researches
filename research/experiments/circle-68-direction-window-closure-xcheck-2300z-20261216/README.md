# n=68 方向窓閉包 xcheck（2300z セッション）— K2545 独立交叉検証

kit: `circle-68-direction-window-closure-xcheck-2300z-20261216`（長期レーン・2300z セッション）
対象: **K2545**（`circle-68-direction-window-closure-2150z-20261216`・2150z+2305z セッション出版）
結果: **94/94 サブケースクラスで閉計数・円循環完全一致・円循環 0**

## 何を検証したか

K2545 は maxCircle(68) < 68（P×CHOP 閾値 69 → 68・行転送必要域 [17,67]）を
94 t サブケース（k4:18・k3:32・k2:44）の全列挙で閉じた。本 kit はこれを
**別セッションで独立に構築した 2 実装**で再計算し、サブケースクラスごとに
機械比較した:

1. **`scripts/n68_closure.js`（2300z・互補側列挙）**: 除外集合 E' 側から
   列挙する独立実装（恒等式 Σflo(W) ≤ bound ⟺ Σflo(E') ≥ TOT′−bound・
   降順 flo + 接尾辞 MAX 枝刈り・閉条件は t 重みつき・円循環は Float64
   高速厳密判定 det = −x·M30 + y·M31 − q·M32（|det| < 2^53 で BigInt 不要・
   BigInt det4 と 58,907 件比較で不一致 0））。
   **対称性簡約をしない全 1,417 ケース列挙**（K2545 は正準割当 × 軌道倍率）。
2. **`scripts/n68_forward.js`（2300z・前方 DFS）**: 出版済み n69_closure.js
   （blob ae1400cc）の n=68 移植・第 3 アルゴリズム。最重ケース
   k2 t1（whale）を前方側から独立計算。

K2545 エンジン（2150z+2305z）は repo 公刊材料から再構築された前方 DFS・
対称性簡約（正準割当 + 軌道倍率）・isqrt24 項別床・角度ソート円循環
（2105z 第 3 方式）で、本 kit とは**コード共有なし**。

## 検証結果

`scripts/xcheck_compare.js`（本 kit 同梱）が両側の結果をクラス単位で照合:

- **閉計数（軌道和）**: 94/94 クラスで完全一致（k4 計 1,341,896・
  k3 計 6,823,692・k2 計 33,439,164・総計 41,604,752）
- **円循環**: 両側とも全クラス 0
- **列挙数**: K2545 は正準割当の列挙、本 kit は割当ごとの列挙。
  対称性により同一クラスの割当はすべて同数なので、K2545 の値は
  本 kit の各割当の値と一致（94/94 クラスで検証）

| k | K2545 サブケース | K2545 閉 | 2300z ケース | 2300z 閉 | 一致 |
|---|---|---|---|---|---|
| 4 | 18 | 1,341,896 | 193 | 1,341,896 | ✓ |
| 3 | 32 | 6,823,692 | 408 | 6,823,692 | ✓ |
| 2 | 44 | 33,439,164 | 816 | 33,439,164 | ✓ |
| 計 | 94 | 41,604,752 | 1,417 | 41,604,752 | ✓ |

2300z 側の割当ごとの総列挙は 37,849,619,720（対称性簡約なし・
K2545 の正準割当ベース 29,690,122,434 との差は軌道重複分）。
assemble は 1,417 ケース完全性（missing 0）と cyclic 0 を機械確認
（`output/summary.json`）。

詳細は `output/xcheck-report.json`（94 クラスの per-class 比較・
PASS/FAIL・per-k totals）と `output/k2545-reference.json`
（K2545 出版値 94 エントリの引用）。

## 2300z 実装の単体検証（K2545 比較とは独立）

`n68_closure.js` は derive / validate / controls / mut の 4 モードを持つ
（`output/validate.log`・`output/controls.log`・`output/mut.log` 参照）:

- **derive**: 全定数が出版値と一致（n=68・s=67・BUD_k = 268 − 239k/408・
  P(68)/P(69) 公刊一致・マージン 0.872677226952・ドメイン len² ≤ 116 の
  224 要素・Lmax = 10.789226562738・窓幅 3.786706/4.372490/4.958275・
  t 構造 17/31/43・ケース展開 193/408/816 = 1,417）
- **validate**: n=70 出版計数再現（28/4/0・4,740/28/0・122,288/184/0・
  t2 476/0/0）・n=69 全 125 ケースが出版 node-forward-all.json と
  per-case 一致（総計 173,337,984/218,736/0）・n=68 k4/k3 all-t=1
  probe 再現（926,267,228/1,041,328/0・4,609,269,082/4,990,622/0）
- **controls**: 陽性対照 POS（n=4, m=8・実在 8 点円をちょうど 1 集合検出・
  頂点 = s=3 切り取り正方形）・T-REAL（n=7 実円・t=4 弦 (4,−4) の
  t ≥ 2 パイプライン実円検証・1 点摂動で非円循環を検出）・NEG・
  DETFAST（高速円循環 vs BigInt det4・58,907 件・不一致 0）
- **mut**: 予算 1 スワップ緩和で k4 t2@単位 列挙 1,920,600 → 2,682,152
  （K2542 出版 CHK-MUT 値の正確再現）・cyclic 破壊は陽性対照で即検出・
  閉条件破壊はピン留め計数（60/2）で検出・ケース数 pin 1,417

## 1,417 vs 1,485（ケース数の精緻化注記）

2000z feasibility 探査キットの見積もりは 1,485 ケース（197/432/856）だったが、
同一 (c, len²) クラスの異なる構造へ同じベクトルを二重ピン留めする無効割当
（例: 構造 [[1,1],[2,1]] の両アイテムへ (1,0) を割当）を含んでいた。
正準 cases_for（used-set 付き）に従う有効割当は **1,417（193/408/816）** で、
K2545（有効割当 193/408/816）と一致する。探査キットは参考データであり
検証ではないため erratum ではなく精緻化注記とする。

## whale（k2 t1）の 3 実装一致

最重サブケース k2 t1 は 3 実装で独立計算した:

| 実装 | 列挙 | 閉 | 円循環 |
|---|---|---|---|
| K2545（前方・対称性簡約） | 21,633,731,990 | 22,579,526 | 0 |
| 2300z 互補側（case 601） | 21,633,731,990 | 22,579,526 | 0 |
| 2300z 前方（n68_forward.js k2） | 21,633,731,990 | 22,579,526 | 0 |

（前方側の値は `output/forward-k2.txt` に依る・
n68_forward.js は n=69 回帰 1,920,600/3,496/0 と n=68 k4 前方
926,267,228/1,041,328/0 で互補側と一致済み）

## 位置づけ・限界

- 本 kit は K2545 の**独立検査**（kind: verification）であり、定理の新規
  証明や拡張ではない。maxCircle(68) < 68 の証明責任は K2545 側にある。
- 両セッションの実装は同一の出版済み方法論（K2541/K2542 の補題系と
  列挙原理）に立脚するため、方法論自体の誤りは本 xcheck では排除できない。
  ただし実装バグ・割当洩れ・対称性簡約の軌道計算誤り・円循環検査の
  偽陰性は、異なるアルゴリズム（前方/互補・簡約/非簡約・2 円循環方式）
  で独立に再現できなければ検出される構造になっている。
- 11×11 空盤は **UNKNOWN（不変）**。verdicts 不消費・check.py/build.py
  未実施（repo checkout なし・慣例開示）・PC 到達不可（scheduled task）。

## 再現

```
node scripts/n68_closure.js derive                  # 定数・t構造・ケース 1,417
node scripts/n68_closure.js validate                # 回帰（n=70/n=69/n=68 probe）
node scripts/n68_closure.js controls                # 陽性・陰性対照・DETFAST
node scripts/n68_closure.js mut                     # 変異検出
node scripts/n68_closure.js run --from 0 --to 1417 --stripe 0 --stripes 2 --out output/results-s0.jsonl
node scripts/n68_closure.js run --from 0 --to 1417 --stripe 1 --stripes 2 --out output/results-s1.jsonl
node scripts/n68_closure.js assemble --out output/results-s0.jsonl --out2 output/results-s1.jsonl
node scripts/n68_forward.js k2                      # 前方側 whale
node scripts/xcheck_compare.js output/results-s0.jsonl output/results-s1.jsonl output/k2545-reference.json
```

`run` は JSONL resume 対応（完了 id をスキップ・sandbox リセット耐性）。
本番は 2 ストライプ並列（偶数 709 ケース・奇数 708 ケース）で実行した。
