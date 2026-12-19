---
id: K2647
title: "定理（k=3 での (★)・(P3) 全称化・機械証明）: すべての k=3 クラス（m = p³u）で W/2 は rung 高さでない（(★)）かつ pos = #{H_i < W/2} ≤ 2（(P3)）・定理 C3 の 62 セル分解の系・pos の完全地図（最大 pos = 2 で緊密）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- eps1
aliases:
- THEOREM (universal (star)/(P3) for k=3, machine proof, 0040z): for every k=3 class (m = p^3*u, notation of K2645/T3a) — equivalently every rational t = A/B > 1 — (star) W/2 is never a rung height: W/2 != H_i for i = 0..3; (P3) pos = #{i : H_i < W/2} <= 2. Proof: on each of the 62 certified cells of the theorem C3 decomposition (K2646), W equals the active region-menu value w; for every height H_i and every W-menu item T of the region, the polynomial 2*H_i - T is a clique atom of the region's atom set (pool pair (H_i, -H_i)) — certified by exact key membership over 7 regions x 4 heights x all menu items (k3pos.py); atoms are sign-constant on cells (cells contain no atom root: all atom roots in the region window are breakpoints, there are no rational breakpoints, and the 6 region boundaries are irrational), hence for every rational t > 1: 2*H_i(t) - W(t) != 0 (star), and pos is cell-constant; direct certification at all 62 cell sample points gives max pos = 2 (P3, tight). Upgrades the finite support of K2645 (2549 units, 0 violations) to universal for k=3, extending S10f/S10g (proved for k <= 2)
- COROLLARY (pos map, closed form per region, t-ordered): R1: pos = 2 (near t = 1) then 1; R2: 1; R3: 1 (failure regions have pos = 1); R4: 1 then 0; R5: 0 -> 1 -> 2 -> 1; R6: 1 -> 2; R7: 1 then 0. pos = 2 is attained on parts of R1, R5, R6, so the bound 2 cannot be lowered
relations:
- type: depends_on
  target: K2646
  note: 定理 C3 の 62 セル分解（勝者 = active メニュー値）と原子機構（クリーク原子 2H_i − T・有理ブレークポイント 0・無理境界）をそのまま使用する系
- type: related
  target: K2645
  note: (★)・(P3) の k=3 支持はそれまで有限（2549 単位・0 違反）。本項目で全称に昇格
- type: related
  target: K2643
  note: k ≤ 2 での (★)・(P3) 全称証明（S10f・S10g）の k=3 拡張。k=4/k=5 は K2653 で全称化
- type: related
  target: K2653
  note: k=4/k=5 への拡張（0440z・C4/C5 認証済み W/D 地図上の同一枠組み・22/40 W-piece）。上界 pos ≤ 2 は k ≤ 5 で不変
artifacts:
- path: research/experiments/c3-indep-reproof-0040z-20261219/scripts/k3pos.py
  role: proof
  note: 系の認証器（原子所属 7×4×全メニュー項・62 セルで (★)・(P3)・pos 地図）
- path: research/experiments/c3-indep-reproof-0040z-20261219/outputs/pos_log.txt
  role: data
  note: 認証ログ（max pos = 2・リージョン別 pos 完全地図）
- path: research/experiments/c3-indep-reproof-0040z-20261219/proof.md
  role: proof
  note: §7 系としての論証（クリーク原子の符号一定性から (★)・セル定数性から (P3)）
- path: research/log/2026-12-19-c3-indep-reproof-0040z.md
  role: log
  note: セッション記録（独立再証明・相互検証・本系の導出・次回レジューム）
---

## 命題

**定理（k=3 での (★)・(P3) 全称化・機械証明）**: すべての k=3 クラス
（m = p³u・記号は K2645/T3a。同値にすべての有理 t = A/B > 1）に対し:

1. **(★)**: W/2 は rung 高さでない（W/2 ≠ H_i、i = 0..3）。
2. **(P3)**: pos = #{i : H_i < W/2} ≤ 2（緊密: R1・R5・R6 の一部で pos = 2）。

**系（pos の完全地図）**: リージョンごとの pos（t 順）:
R1: 2→1 / R2: 1 / R3: 1 / R4: 1→0 / R5: 0→1→2→1 / R6: 1→2 / R7: 1→0。

## 対象範囲

すべての k=3 クラス（m = p³u・p・u 上限なし）。有限実験ではなく、
定理 C3 の 62 セル分解からの論証的帰結（セル上の有限回の厳密検査 +
全称的な符号一定性論証）。

## 現在の根拠

- 定理 C3（K2646）の 62 セル: 各セルで W = active メニュー値 w（認証済み）。
- 原子所属: 各リージョンで 2H_i − T（i = 0..3・T は W メニュー全項）は
  すべてクリーク原子（プール対 (H_i, −H_i)）であることを
  k3pos.py が厳密検査（恒等的に 0 となる組合せなし）。
- 符号一定性: セルは原子の根を含まない（窓内の全原子根 = ブレークポイント・
  有理ブレークポイント 0・6 境界は無理数）⟹ 有理 t > 1 で 2H_i − W ≠ 0。
  pos はセル定数 ⟹ 62 サンプル点での直接計算で全セル pos ≤ 2。
- 独立整数 brute: 62 セルで W を純整数で再計算し (★)・pos を検査
  （k3check.py partB と同じ経路）。

## 限界

- 無理代数点（ブレークポイント・境界）では 2H_i = W が起こり得るが、
  クラス実現点（有理 t）には現れない。実数全体での (★) は
  有限個の例外点つき。
- (★)・(P3) は k ≤ 2 で全称証明済み（S10f・S10g）・k=4/k=5 は K2653 で
  全称化済み。k ≥ 6 は未着手。
  PQ 族（m = pq）も未着手（rung 高さの辞書自体が未導出）。
- w2 gap ≥ 4（修正予想・K2645 の有限観察）は本項目では全称化しない
  （整数スケールでの別議論が必要: |2H_i − W| = u|N| の下界）。
- Lean 形式化は未実施。check.py/build.py 未実施（repo checkout なし・
  慣例開示）。verdicts 不消費・11×11 空盤 UNKNOWN 不変。
