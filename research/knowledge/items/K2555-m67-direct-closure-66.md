---
id: K2555
title: "n=66 m=67 直接閉包: maxCircle(66) ≤ 66 — 66盤上で m=67 を直接列挙（71割当・XR2総列挙37,332,936・閉49,656すべて非円循環・k4窓正で9割当が初めて復活）・m≥68は予算排除。Python独立vantage（Fraction外接円・x/y枝刈りなし）全一致"
kind: theorem
status: proved
topics:
- curve-size-census
- counting-bound
- geometry
- universal-theorem
- circle-lattice-points
- minimum-maximal-size
aliases:
- maxCircle(66) at most 66 direct m=67 closure on the 66-board
- windows 1617657935287/2203442249012/2789226562738 at k=4/3/2 in flo12 units, all with t-structures 2/4/6 so k4 assignments return (9 cases) unlike n=67 where the k4 window was negative
- domain len^2<=74 with 152 primitive elements, forcing boundary Lmax = BUD_2(66) - P(66) = 8620178457583
- 71 assignments enumerated 37,332,936 (k4 298,384 / k3 3,826,456 / k2 33,208,096), zero assignments none
- closed 49,656 / cyclic 0 -> closureProven, 0.54 s
- m=66 on 66-board groundwork census 89,797 assignments total enumeration 146,093,494,473,324 (search-free)
relations:
- type: extends
  target: K2551
  note: 同一の直接閉包方式（V・P・CORNER・CHOP・円循環構造補題系・XR2計数・互補側DFS・角度ソート外接円検査）を s=66 に適用。K2551 は n=67 で m=68 を閉じた。本項は n=66 で m=67 を閉じ、閾値を 67 → 66 に短縮。n=67 と異なり k4 窓幅が正（1,617,657,935,287）なので k4 割当が復活し（9ケース・列挙 298,384）、t 構造も残る（2/4/6）。予算だけでは P(67) = 256,039,204,809,811 ≤ BUD_2(66) = 258,828,431,372,549 のため m=67 を排除できず、列挙側（閉 49,656 全非円循環）で閉じる点は K2551 と同型
- type: extends
  target: K2533
  note: 計数側（補題P・原始方向接頭和・P(m)アンカー）を不変で使用。P(65)=244,377,301,020,121・P(66)=250,208,252,914,966・P(67)=256,039,204,809,811・P(68)=261,870,156,704,656 はエンジンに埋込み済みで derive66 が 0030z precompute kit・0045z TABLE 両アンカーと一致を確認。m ≥ 68 排除は P(68) − BUD_2(66) = 3,041,725,332,107
- type: related
  target: K2553
  note: 0045z TABLE / proj-consts の n=66 定数（割当 14,645/27,032/48,120・N66 サブケース計数）と本 kit の census66on66 が交叉一致（89,797 割当・総列挙 146,093,494,473,324）。本項の m=67 キャンペーン定数（窓幅・ドメイン 152 要素・Lmax）は derive66 が TABLE 値と独立再導出で一致
- type: related
  target: K2552
  note: K2552 は K2545/K2551 の第 4 実装による独立検証だった。本項も同慣例に従い、Node エンジンとコードを共有しない Python 独立 vantage（xr66_vantage.py・Fraction 外接円検査・x/y 枝刈りなし）で 71 割当構造・XR2 計数・閉計数 49,656/0・leaves==enumeration 恒等式 37,332,936 を全再現
artifacts:
- path: research/experiments/circle-66-m67-closure-0200z-20261217/scripts/n66_closure.js
  role: verifier
  note: 0030z 公刊エンジン（blob 3f041dc1）の拡張。PRIM rmax=15・P(m) アンカー埋込み。モード: derive66/census66/run67on66/census66on66/mut66 + 継承 validate/controls/mut/run68/workload67/whale。検証電池: validate --full 4/4（XR2-N69-125・PRUNED-N69-125 閉総数 218,736・N70-4・N68-ANCHORS whale込み・2m28s）・controls 7/7（POS-N4M8・C2-S5-8PT 陽性対照）・mut 4/4・mut66 3/3（KILL 1 件はアンカー定数変異・BENIGN 2 件は証明面外の値変異で機序特定済み）・run68 K2551 再現（518/6/0・23,142/42/0・k4 不可能）・whale 8 スライス（公刊 whale.jsonl と per-slice 完全一致・closed 22,579,526/cyclic 0）・workload67 回帰（12,570 行・総列挙 3,213,690,216,312・16 ゼロ割当 idx 一致・取得可能な 295 行が公刊と行単位完全一致）
- path: research/experiments/circle-66-m67-closure-0200z-20261217/scripts/xr66_vantage.py
  role: independent-verifier
  note: Python 独立実装。71 ケース割当構造・XR2 per-case 計数・補完側 DFS 閉計数を Fraction 演算の外接円検査・x/y 枝刈りなしで再計算し、closed=49,656/cyclic=0・leaves==enumeration（37,332,936）を全一致。3 回実行 byte-identical
- path: research/experiments/circle-66-m67-closure-0200z-20261217/output/run67on66.jsonl
  role: data
  note: 本番。全 71 ケース closed=49,656 / cyclic=0 → closureProven=true（0.54 秒）。3 回実行 byte-identical（sha256 508ea777…）
- path: research/experiments/circle-66-m67-closure-0200z-20261217/output/census66.json
  role: data
  note: キャンペーン66 XR2 センサス。総列挙 37,332,936（k4 298,384/k3 3,826,456/k2 33,208,096）・ゼロ割当なし
- path: research/experiments/circle-66-m67-closure-0200z-20261217/output/census66on66-compact.jsonl.part-0
  role: data
  note: PART B m=66 ワークロード・センサス compact 表の前半（part-0..3 の4分割で公刊。結合 sha256 d706cfec5dfcebab7e0522c76c72d7145dc6dc0ce400602105666f78453078af・cat part-0 part-1 part-2 part-3 で復元）。全 89,797 行（k4 14,645/k3 27,032/k2 48,120・0045z TABLE と一致・総列挙 146,093,494,473,324 ≈ m=67-on-67 の約45倍・最大スライス k2 all-t=1 47.0T・ゼロ割当 504・1e6 未満 78,551）。各行 {"i":idx,"e":enumeration} で idx 順 = エンジン census66on66 順、extras 再現可能。4 回 byte-identical
- path: research/experiments/circle-66-m67-closure-xcheck-0250z-20261217/scripts/xr66_third.py
  role: independent-verifier
  note: 0250z 第三者検証（xcheck）。Node（第1）・同梱 vantage（第2）とコード非共有の独立第 3 実装。直接 F 列挙（保持集合側）・min 基準 budget 枝刈り・整数交叉乗算円循環検査 (d·rx−a)²+(d·ry−b)²==a²+b²・Fraction(cot) 角度ソート・クラス別部分多重集合 t 構造列挙。ハイブリッド実行（65 ケース非枝刈りで leaves==xr2 厳密恒等式 919,712・6 ケース x/y 帯枝刈りで closed/cyclic 厳密・leaves≤xr2 許容）。22 checks 全 PASS（割当構造 71/71・XR2 総列挙 37,332,936・closed 49,656/cyclic 0・T0 自己テスト 17 項込み）。3 回 byte-identical（7977a7d9…）。同 kit に外部変異 4 種（3 KILL / 1 BENIGN 機序特定済み・kit 内蔵 7 変異と重複なし）と公刊 verifier 再実行記録（run67on66 3×・vantage 1× byte-identical）を同梱
- path: research/experiments/circle-66-m67-closure-0200z-20261217/README.md
  role: documentation
  note: 成果・再現コマンド・検証電池・エピステミック状態（11×11 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施慣例の開示）・決定性記録（determinism-3x.md）・MANIFEST-sha256 同梱
scope: 標準 n×n 整数格子盤。定理は初等幾何と格子点の整数性のみの全称命題で、有限実験・センサスに依存しない（対照は検査機構の健全性確認のみ）。解析的入力は √2 の有理数境界（239/408）のみで、定理本体は純整数演算（isqrt・flo12・全比較は整数）
evidence: complete_enumeration_universal_proof_with_exact_integer_machine_verification_plus_cross_language_independent_vantage_of_the_direct_m67_closure_on_the_66_board
---

# n=66 m=67 直接閉包（maxCircle(66) ≤ 66）

## 定義

K2541/K2542/K2545/K2551 と同一の設定（M(n)・maxCircle(n)・P(m)・弦多角形 Π・
弦ベクトル v_i = t_i·w_i の原始分解・有向方向・欠隅数 k ∈ {2,3,4}）。
**方向窓** := [P(m), 4s − 239k/408]、s = 66。

## 命題

**maxCircle(66) ≤ 66**、すなわち 66×66 標準盤上に 67 点の格子円は存在しない。

## 証明構造

1. **m ≥ 68**: P(68) = 261,870,156,704,656 > BUD_2(66) = 258,828,431,372,549
   （マージン 3,041,725,332,107）。予算側で排除。
2. **m = 67, ドメイン強制**: 窓幅 BUD_k(66) − P(67) = 1,617,657,935,287 /
   2,203,442,249,012 / 2,789,226,562,738（k=4/3/2・flo12 単位）。t 構造は
   2/4/6。強制境界 |w_i| ≤ BUD_2(66) − P(66) = 8,620,178,457,583 により
   ドメインは len²≤74 の 152 要素に限る（flo12(74) = 8,602325267042 ≤
   Lmax < flo12(75) = 8,660254037844）。予算内割当は XR2（クラス計数
   ベクトル二項積和・探索ゼロ）で 71 ケース（k4 = 9・k3 = 19・k2 = 43）。
   **n=67（K2551）と異なり k4 窓幅が正**のため k4 割当が存在する。
3. **m = 67, 全列挙と閉包検査**: XR2 総列挙 37,332,936（k4 298,384・
   k3 3,826,456・k2 33,208,096・ゼロ割当なし）。互補側 DFS で閉包
   （Σv = 0）を満たすものは計 49,656。角度ソート累積多角形の整数外接円
   検査（cyclicFast・cyclicBig 交叉）で **全 49,656 集合が非円循環**
   （cyclic = 0 → closureProven = true、実行 0.54 秒）。
4. 以上より 67 点円は存在せず、m ≤ 66。∎（機械検証: run67on66 モード・
   出力同梱・Python 独立 vantage 全一致）

## n=67 との差異（エピステミック）

- n=67（K2551）では k4 窓が負で割当ゼロ・t 構造が消滅し all-t=1 のみ
  （計 48 閉集合）だった。n=66 では窓幅がすべて正で t 構造 2/4/6 が残り、
  割当 71・閉集合 49,656 に増えるが、閉包・円循環検査は同一の機構で完走。
- 予算だけでは m=67 を排除できない（P(67) ≤ BUD_2(66)）点は K2551 の
  m=68 と同型で、列挙側で閉じた。部分盤論法（66盤⊂67盤 と K2551）でも
  同じ結論が従うが、本項はそれに依存せず証明 chain を短くする。

## 検証電池（全 PASS・kit 同梱）

- validate --full 4/4（XR2-N69-125・PRUNED-N69-125 閉総数 218,736・N70-4・
  N68-ANCHORS whale 込み・2 分 28 秒）
- controls 7/7（POS-N4M8・C2-S5-8PT 陽性対照を含む）・mut 4/4・
  mut66 3/3（KILL 1 件 = アンカー定数変異・BENIGN 2 件 = 証明面外の変異、
  機序は数学的に特定済み）
- run68 K2551 再現（k3 518/6/0・k2 23,142/42/0・k4 不可能）・
  whale 8 スライス（公刊値と per-slice 完全一致・closed 22,579,526/cyclic 0）・
  workload67 回帰（12,570 行・総列挙 3,213,690,216,312・16 ゼロ割当 idx 一致・
  取得可能 295 行が公刊と行単位一致）
- Python 独立 vantage: 71 割当構造・XR2 計数 71/71・補完側 DFS 閉計数 71/71
  （closed 49,656/cyclic 0・Fraction 外接円検査・x/y 枝刈りなし）・
  leaves==enumeration 恒等式（37,332,936）
- 決定性: run67on66 3×・vantage 3×・census66on66 4×・mut66 3×・census66 3×
  すべて byte-identical（determinism-3x.md）

## 第三者検証（0250z xcheck・独立第 3 実装）

- 0250z セッション（K2555 著者セッションと独立）が xcheck kit
  `research/experiments/circle-66-m67-closure-xcheck-0250z-20261217/` で
  検証。kit 取得時の git blob SHA 26/26・MANIFEST 25/25・compact 結合
  sha256 一致（X0）。
- 公刊 verifier 再実行: run67on66 3 回が公刊 jsonl と byte-identical
  （sha256 508ea777… ×3）・同梱 Python vantage 1 回が公刊 vantage.json と
  byte-identical（83b66d71…）（X1）。
- 独立第 3 実装 `xr66_third.py`（Python・第 2 実装ともコード非共有・
  補集合でなく保持集合 F の直接列挙・整数交叉乗算の円循環検査・
  Fraction(cot) 角度ソート等の独立軸）が 22 checks 全 PASS:
  割当構造 71/71・XR2 37,332,936（byK 一致）・per-case closed/cyclic
  全一致（49,656/0）・非枝刈り 65 ケースで leaves==enumeration 厳密
  （919,712）（XR）。3 回 byte-identical。
- 外部変異 4 種（kit 内蔵 7 変異と重複なし）: boundK 分母 407（KILL・
  closed 451,392）・閉包 TY 除去（KILL・"closed set does not close"）・
  M30 符号反転（KILL・陽性対照 FAIL）・窓+1（BENIGN・cost が窓+1
  ちょうどの t 構造なし）（X2）。
- 構造観察: 第 3 実装の枝刈り 6 ケースすべてで pruned leaves == closed
  （計 47,728）。主張ではなく観察として記録。
- census66on66（PART B ワークロード表）の第三者検証: エンジン再実行が
  公刊 compact 表と全 89,797 行で不一致 0（総列挙
  146,093,494,473,324・byK 一致）。さらに第 3 実装流用の独立
  スポットチェック（xr66_census66_spotty.py）が 10/10 PASS:
  ドメイン 416・窓幅・t 構造 556/385/274・割当集合 89,797 完全一致・
  計数再計算 623 件（all-t=1・巨大 15・ゼロ 504・最小非ゼロ・
  無作為 100）すべて一致（3 回 byte-identical）。
- erratum 候補（chain-owner 判断待ち）: 0200z セッションログ実装知見の
  「m=67 キャンペーンでは逆像閉性により leaves==列挙だった」は Node
  エンジンの run67on66 については誤り（公刊 leaves 総和 5,485,513 =
  列挙の 14.7%・per-case node-leaves ≤ xr2 は 71/71 成立）。
  leaves==enumeration は枝刈りなしの vantage 側のみで成立。
  closed/cyclic・本項の閉包主張への影響なし。

## PART B（m=66 ワークロード・センサス・閉包主張なし）

maxCircle(66) ≤ 65 の候補に必要な正確ワークロードを同 kit で公刊:
m=66 on 66-board センサス全 89,797 割当（k4 14,645/k3 27,032/k2 48,120・
0045z TABLE と一致）・総列挙 **146,093,494,473,324（約146T・m=67-on-67
の約45倍）**・最大スライス k2 all-t=1 47.0T（k3 14.8T・k4 4.46T）・
ゼロ割当 504・列挙 1e6 未満 78,551。compact jsonl の idx 順はエンジン
census66on66 順で extras から再現可能。グラインドは未着手（次課題）。

## 限界

- maxCircle(66) = 66 か 65 以下かは本項では決まらない（m=66 が未処理）。
- 11×11 空盤の勝敗は UNKNOWN（不変）・verdicts 不消費。
- 機械検証は Node エンジン + コード非共有の Python vantage のクロス言語
  二重実装（決定論的・全出力同梱・公刊アンカーとの全一致）。
