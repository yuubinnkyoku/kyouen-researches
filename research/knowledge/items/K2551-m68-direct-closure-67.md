---
id: K2551
title: "n=67 m=68 直接閉包: maxCircle(67) ≤ 67 — 67盤上で m=68 を直接列挙（k4 不可能・k3/k2 all-t=1 計 48 閉集合すべて非円循環）・m≥69 は予算排除。部分盤論法（67⊂68+K2545）に依存しない短絡路線"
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
- maxCircle(67) at most 67 direct m=68 closure on the 67-board
- windows 0.372490354167 and 0.958274667893 at k=3/2 both below flo12(1) so all-t=1 only
- k4 window negative so infeasible, zero cases
- domain len^2<=41 with 88 elements, forcing boundary 42..49 has no primitive vector
- 518/23142 enumerated, 6/42 closed, 0 cyclic
- m=67 workload census 12570 assignments total 3213690216312 (search-free)
relations:
- type: extends
  target: K2545
  note: 同一の証明済み補題系（V・P・CORNER・CHOP・円循環構造補題）を s=66 に適用。K2545 は n=68 で閉 41,604,752・円循環 0 で m=68 を閉じた。本項は n=67 で窓幅が 1.0 未満に縮んだことで t 構造が消え、all-t=1 のみ（k4 は窓負で不可能）となり、計 48 閉集合の非円循環で m=68 を直接排除。閾値 68 → 67
- type: extends
  target: K2533
  note: 計数側（補題P・原始方向接頭和）を不変で使用。P(68)=261,870,156,704,656 は予算内（BUD_2(67)=262,828,431,372,549）なので予算だけでは m=68 を排除できない点が n=68 と異なる（列挙側で閉じる）。m ≥ 69 排除は P(69)−BUD_2(67) = 4,872,677,226,952
- type: related
  target: K2550
  note: 0045z 長期レーンの m=67 グラインド（進行中・K2550 として公告済み）。0045z は m=68 を「67盤⊂68盤 + K2545」の部分盤論法で処理する設計。本項は同一の結論（maxCircle(67) ≤ 67）を部分盤論法を使わない直接列挙で独立に確定し、証明 chain を短くする。m=67 の正確ワークロード表（12,570 割当・総列挙 3,213,690,216,312・16 割当の列挙 0）も同 kit で公刊
artifacts:
- path: research/experiments/circle-67-m68-closure-0030z-20261217/scripts/n67_closure.js
  role: verifier
  note: Node 単一実装。derive/controls/mut/validate/run68/workload67/whale モード。XR2 探索ゼロ計数（flo は l² から直接導出・フィルタ後 index 不整合バグ修正済み）・sum-completion 枝刈り（n70 k2 で 323,985→106,241 nodes）・forcePrefix スライス（n68 k2 whale 21,633,731,990/22,579,526/0 を 8 スライス完走）。検証電池: XR2-N69-125 125/125・PRUNED-N69-125 125/125（閉総数 218,736）・N70-4 4/4（K2541 t2 unit サブケース 476/0/0 の公刊セマンティクスで再実装）・N68 anchors k4/k3 一致・mut 4/4（CHK-MUT 2,682,152 再現）・controls 7/7
- path: research/experiments/circle-67-m68-closure-0030z-20261217/output/run68.json
  role: data
  note: PART A 本番。k4 xr2=0（不可能）・k3 518/6/0（nodes 1,253）・k2 23,142/42/0（nodes 28,573）。全閉集合が非円循環 → maxCircle(67) ≤ 67
- path: research/experiments/circle-67-m68-closure-0030z-20261217/output/workload67.jsonl
  role: data
  note: PART B m=67 ワークロード・センサス全 12,570 行（k4/k3/k2 = 1,948/3,643/6,979・総列挙 3,213,690,216,312・all-t=1 アンカー 94,010,103,392/375,137,385,304/1,375,345,077,648・列挙 0 が 16 割当）。m=67 グラインドの優先順位付けに使用
- path: research/experiments/circle-67-m68-closure-0030z-20261217/README.md
  role: documentation
  note: 証明全文（m ≥ 69 排除・ドメイン強制 len²≤41・窓幅と t 構造消失・場合分けと全列挙・円循環検査・PART B センサス・実装知見 3 件・環境リセット喪失と再構築の全計数一致の記録）
scope: 標準 n×n 整数格子盤。定理は初等幾何と格子点の整数性のみの全称命題で、有限実験・センサスに依存しない（対照は検査機構の健全性確認のみ）。解析的入力は √2 の有理数境界（239/408）のみで、定理本体は純整数演算（isqrt・1e-12 床・全比較は整数）
evidence: complete_enumeration_universal_proof_with_exact_integer_machine_verification_of_the_direct_m68_closure_on_the_67_board
---

# n=67 m=68 直接閉包（maxCircle(67) ≤ 67）

## 定義

K2541/K2542/K2545 と同一の設定（M(n)・maxCircle(n)・P(m)・弦多角形 Π・
弦ベクトル v_i = t_i·w_i の原始分解・有向方向・欠隅数 k ∈ {2,3,4}）。
**方向窓** := [P(m), 4s − 239k/408]、s = 66。

## 命題

**maxCircle(67) ≤ 67**、すなわち 67×67 標準盤上に 68 点の格子円は存在しない。

## 証明構造

1. **m ≥ 69**: P(69) = 267,701,108,599,501 > BUD_2(67) = 262,828,431,372,549
   （マージン 4,872,677,226,952）。予算側で排除。
2. **m = 68, k = 4**: 窓幅 BUD_4(67) − P(68) = −213,293,959,558 < 0 → 不可能。
3. **m = 68, k ∈ {2,3}**: 窓幅 0.958274667893 / 0.372490354167 はともに
   flo12(1) = 1.0 未満 → t ≥ 2 の構造は予算に入らない → 全弦 t_i = 1・
   方向は相異なる原始ベクトル。強制境界 |w_i| ≤ BUD_2(67) − P(67) =
   6.789226562738 によりドメインは len²≤41 の 88 要素に限る
   （flo12(41) = 6.403124237433 ≤ Lmax < flo12(50) = 7.071067811865・
   42 ≤ l² ≤ 49 に原始ベクトルなし）。88 要素から 68 方向を選ぶ予算内割当は
   XR2（クラス計数ベクトル二項積和・探索ゼロ）で k3 = 518・k2 = 23,142。
   互補側 DFS で閉包（Σv = 0）を満たすものは k3 = 6・k2 = 42 の計 48 集合。
   角度ソート累積多角形の整数外接円検査（cyclicFast・cyclicBig 交叉）で
   **全 48 集合が非円循環**。
4. 以上より 68 点円は存在せず、m ≤ 67。∎（機械検証: run68 モード・出力同梱）

## n=68 との差異（エピステミック）

n=68（K2545）では P(68) > BUD_2(68) で予算側から m=68 を排除できた（閾値は
予算側到達）。n=67 では P(68) = 261,870,156,704,656 ≤ BUD_2(67) なので
**予算だけでは排除できない**（0045z 長期レーンが指摘した通り）。本項は
列挙側（閉集合の全数と円循環 0）で直接閉じた。部分盤論法（67盤⊂68盤 と
K2545）でも同じ結論が従うが、本項はそれに依存しない。

## PART B（m=67 ワークロード・センサス）

m=67（maxCircle(67) ≤ 66 の候補）に必要な正確ワークロードを同 kit で公刊:
ドメイン len²≤157（304 要素・Lmax = BUD_2(67) − P(66) = 12.620178457583）・
t 構造 76/115/167 → 有効割当 1,948/3,643/6,979 = 12,570・
総列挙 3,213,690,216,312・列挙 0 の割当 16。閉計数グラインドは 0045z が
進行中（K2550 予定）。

## 限界

- maxCircle(67) = 67 か 66 以下かは本項では決まらない（m=67 が未処理）。
- 11×11 空盤の勝敗は UNKNOWN（不変）・verdicts 不消費。
- 機械検証は単一 Node 実装（決定論的・全出力同梱・公刊アンカーとの
  全一致）。補題系は K2539/K2542/K2545 で確立済みのものを不変で使用。
