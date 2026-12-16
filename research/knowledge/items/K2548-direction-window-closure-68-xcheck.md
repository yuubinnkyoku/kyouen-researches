---
id: K2548
title: "n=68 方向窓閉包の独立交叉検証 — 2300z 互補側全 1,417 ケース列挙・前方側第 3 実装が K2545 の 94 サブケース計数（閉 41,604,752・円循環 0）を完全再現"
kind: verification
status: verified
topics:
- curve-size-census
- counting-bound
- geometry
- universal-theorem
- circle-lattice-points
- minimum-maximal-size
aliases:
- independent cross-check of the n=68 direction window closure
- complement-side full 1417-case enumeration without symmetry reduction
- forward-side third implementation of the k2 t1 whale
- per-class agreement of closed counts with the symmetry-reduced K2545 engine
- fast Float64 cyclic check cross-verified against BigInt det4 on 58907 closed sets
relations:
- type: verifies
  target: K2545
  note: 2300z セッション（別長期レーン）が K2545 とコード共有なしに構築した互補側列挙（対称性簡約なし・全 1,417 ケース）と前方 DFS 第 3 実装で K2545 の 94 サブケースを再計算し、閉計数（軌道和）が 94/94 クラスで完全一致（k4 1,341,896・k3 6,823,692・k2 33,439,164・総計 41,604,752）・円循環は両側 0・列挙数は正準割当と割当ごとで一致。最重 k2 t1（21,633,731,990 列挙）は 3 実装一致
- type: related
  target: K2542
  note: 2300z 互補側実装の回帰検証で n=69 全 125 ケースを出版値と per-case 一致（173,337,984/218,736/0）させ、n=70 出版計数も再現。t=4 実円対照 T-REAL と高速円循環判定の BigInt 交叉（58,907 件・不一致 0）は K2542 の対照体系を拡張
artifacts:
- path: research/experiments/circle-68-direction-window-closure-xcheck-2300z-20261216/scripts/n68_closure.js
  role: verifier
  note: 互補側列挙エンジン（derive/validate/controls/mut/run/assemble）。除外集合 E' 側・恒等式 Σflo(W) ≤ bound ⟺ Σflo(E') ≥ TOT′−bound・降順 + 接尾辞 MAX 枝刈り・t 重みつき閉条件・Float64 高速円循環（det = −x·M30+y·M31−q·M32・|det| < 2^53・BigInt det4 と 58,907 件不一致 0）。JSONL resume 対応
- path: research/experiments/circle-68-direction-window-closure-xcheck-2300z-20261216/scripts/n68_forward.js
  role: verifier
  note: 前方 DFS 第 3 実装（出版 n69_closure.js ae1400cc の n=68 移植）。n=69 回帰 1,920,600/3,496/0・n=68 k4 前方 926,267,228/1,041,328/0 一致・k2 t1 whale 前方計算
- path: research/experiments/circle-68-direction-window-closure-xcheck-2300z-20261216/scripts/xcheck_compare.js
  role: verifier
  note: 2300z per-case 結果（1,417 ケース）と K2545 出版 94 サブケース値の機械比較（クラス変換・軌道和突合・列挙数一致・円循環 0・per-k totals・GRAND）。rc=0 で全一致
- path: research/experiments/circle-68-direction-window-closure-xcheck-2300z-20261216/output/results-s0.jsonl
  role: data
  note: 偶数ストライプ 709 ケースの per-case 結果（id・k・extras・effBound・enumerated・closed・cyclic）
- path: research/experiments/circle-68-direction-window-closure-xcheck-2300z-20261216/output/results-s1.jsonl
  role: data
  note: 奇数ストライプ 708 ケースの per-case 結果
- path: research/experiments/circle-68-direction-window-closure-xcheck-2300z-20261216/output/xcheck-report.json
  role: data
  note: 94 クラス比較レポート（nPass=94・nFail=0・GRAND 一致）
- path: research/experiments/circle-68-direction-window-closure-xcheck-2300z-20261216/output/k2545-reference.json
  role: data
  note: K2545 出版 results.jsonl の 94 最終エントリ引用（@27f68858）
- path: research/experiments/circle-68-direction-window-closure-xcheck-2300z-20261216/output/forward-k2.txt
  role: data
  note: 前方側 k2 t1 whale の出力（3 実装一致の第 3 点）
- path: research/experiments/circle-68-direction-window-closure-xcheck-2300z-20261216/output/summary.json
  role: data
  note: assemble 出力（1,417 ケース完全性・cyclic 0・per-k totals）
- path: research/experiments/circle-68-direction-window-closure-xcheck-2300z-20261216/README.md
  role: documentation
  note: 交叉検証報告（検証対象・3 実装の違い・94 クラス一致表・単体検証・1,417 vs 1,485 精緻化注記・whale 3 実装一致・限界）
scope: 標準 n×n 整数格子盤の方向窓閉包（n=68・s=67・ドメイン len² ≤ 116 の 224 有向原始ベクトル）。本項は K2545 の検査であり新規命題の主張なし
evidence: independent_two_implementation_per_class_reproduction_of_the_published_94_subcase_counts_with_full_non_symmetry_reduced_case_enumeration
---

# n=68 方向窓閉包の独立交叉検証（2300z）

## 定義

K2545 が出版した n=68 方向窓閉包（maxCircle(68) < 68）の 94 t サブケース
（k4:18・k3:32・k2:44・有効割当 193/408/816 = 1,417 ケース）を、別セッション
（2300z 長期レーン）がコード共有なしに構築した 2 実装で再計算した結果の
機械比較。

## 検証内容と結果

1. **閉計数の完全一致**: 互補側全 1,417 ケース列挙（対称性簡約なし・
   割当ごとに明示列挙）のクラス別軌道和が K2545 の 94 サブケース値と
   94/94 クラスで完全一致（k4 1,341,896・k3 6,823,692・
   k2 33,439,164・総計 41,604,752）。
2. **円循環 0 の再現**: 両側とも全クラスで円循環候補 0。
3. **列挙数の一致**: K2545（正準割当 × 軌道倍率の対称性簡約）の列挙数は
   同一クラスの各割当の列挙数と一致（対称性による・94/94 クラスで検証）。
4. **whale の 3 実装一致**: 最重サブケース k2 t1（21,633,731,990 列挙・
   22,579,526 閉）が K2545 前方（簡約）・2300z 互補（case 601）・
   2300z 前方（n68_forward.js）の 3 実装で完全一致。
5. **単体回帰**: 2300z 実装は n=70 出版計数・n=69 全 125 ケース出版値・
   n=68 k4/k3 all-t=1 probe 出版値を per-case 再現し、陽性対照
   （POS・T-REAL t=4 実円）・変異検出（CHK-MUT 出版値 2,682,152 再現・
   ピン留め計数・ケース数 pin 1,417）も PASS。

## 限界

- 同一の出版済み方法論（補題 V・P・CORNER・CHOP・円循環構造補題）に
  両実装が立脚するため、方法論自体の誤りは本検査の射程外。
- 実装バグ・割当洩れ・軌道倍率の誤り・円循環の偽陰性は、前方/互補・
  簡約/非簡約・2 種の円循環判定という独立経路で再現できなければ
  検出される構造である。
- 11×11 空盤は UNKNOWN（不変）。
