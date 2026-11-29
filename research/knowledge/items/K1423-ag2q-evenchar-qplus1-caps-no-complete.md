---
id: K1423
title: "AG(2,2^e) 偶数qサイズq+1 cap: 完全cap不存在・u=0常時 (全称・初等) + 偶数qサイズq完全capの u=2 全称確定 (K1421 開放(i)/K1418 開放(a)/K1419 開放(a) 解決)"
date: 2026-11-29
type: finite-geometry
status: complete
experiment: research/experiments/ag2q-evenchar-qplus1-caps-20261129/
declaration: d6b53278
kit: cc10f704
---

# K1423: 偶数qサイズq+1 cap の完全性なしと全方向被覆

q = 2^h (h≥2) の AG(2,q) について、サイズ q+1 の cap を3つ全称定理で特徴づけ、
K1421 の残る開放 (i) と K1418/K1419 の開放問題を閉じた。

## 結果

1. **定理T1 [PROVEN・全称・初等]**: サイズ q+1 cap S は常に u(S)=0 (全 q+1 方向決定済み)。
   u≥2 なら S∪{∞₁,∞₂} は arc (未決定性と cap 性で3共線を全排除) だがサイズ q+3 > q+2
   で最大 arc サイズに矛盾。u=1 なら S∪{∞_d} は (q+2)-arc で ℓ_∞ がちょうど1点
   (∞_d) を含む接線になるが、K1421 補題L1 ((q+2)-arc は接線なし) に矛盾。
2. **定理T2 [PROVEN・全称]**: **サイズ q+1 の完全 cap は存在しない**。
   S は PG の (q+1)-arc なので核 n を持ち (古典NUC・K1421 定理C と同一引用)、
   n∈ℓ_∞ なら方向 n が未決定になり T1 に矛盾、ゆえに n∈AG で、n を通る全直線は
   S とちょうど1点しか交わらないため n は未攻撃点 (追加可能点)。
   **K1419 開放 (a)「サイズq+1の全方向被覆完全cap は存在するか」を否定的に解決**:
   全方向被覆は自動 (T1) だが完全性は不可能。
3. **定理T3 [PROVEN・文献引用]**: Segre の代数包絡+Hasse–Weil による上下界
   (Ball–Lavrauw \"Arcs in finite projective spaces\" expository Theorem 50:
   偶数qで hyperoval に含まれない完全 arc はサイズ ≤ q−√q+1) により、偶次数
   PG(2,q) に完全 q-arc は存在しない (q > q−√q+1 (q≥4)・hyperoval の真部分集合は
   残点が必ず追加可能)。**K1421 開放 (i)「u=0⟹不完全」と K1418 開放 (a) を全称完結**:
   K1421 二分法 (u∈{0,2}) と併せ、AG(2,2^h) のサイズ q 完全 cap は常にちょうど
   u=2・D=q−1 で、K1421 系E の同値 (hyperoval secant-section ⟺ 完全) が全称で成立。

## 検証

- **[EXHAUSTIVE] q=4**: impl A (Node DFS) と impl B (Python 2^16 全サブセット力ず) が
  完全一致。cap 総数 1,792・完全分布 {4:120, 6:48}・サイズ4 u-hist [720,0,120]
  (完全⟺u=2) は K1408/K1421 と正確一致。**サイズ5 cap 288個すべて u=0 かつ不完全**。
- **[EXHAUSTIVE] q=8**: cap 総数 9,136,800・完全分布 {6:959616, 8:20160, 10:12544}・
  サイズ8 u-hist [564480,0,20160] は K1408/K1418/K1421 と正確一致。
  **サイズ9 cap 125,440個すべて u=0 かつ不完全** (T1/T2 の全数確認)。
- **[WITNESS] e=2..7 (q=4..128)**: 円錐曲線 C={(t:t²:1)}∪{(0:1:0)}・核 (1,0,0)・
  ℓ_∞={X=Y+βZ} (Tr(β)=1) による決定的 witness 族。|S|=q+1・cap・u=0・不完全・
  核未攻撃・核を通る全アフィン直線が S とちょうど1点、全 e で PASS。
- **[HEURISTIC]** q=16 (seed 2・サイズ17 greedy arc 60標本/473 restarts)・
  q=32 (seed 3・60,000 restarts 中 6 到達・到達率開示): 全標本 u=0・完全 0。
  探索的な否定的主張ではなく到達標本の定理整合確認。
- 二重独立実装 (乗法シフト DFS vs log/exp 表 2^16 力ず)。fetch-back 11/11 byte-exact・
  出版 byte からの fresh run FRESH-RUN-OK (fresh_run.log byte 同一)。
  開発中バグ (JS 符号付きシフトによる q=8 完全性判定の偽陰性→`>>> 0` で解決・
  放物線 witness で確認、impl B 未完成関数の削除) は宣言に事前開示。

## 接続・備考

- K1422 (並走・奇数qサイズq二分法・完全⟺u=1) と双対: 偶数qサイズqは完全⟺u=2
  (T3 で全称確定)、奇数qサイズqは完全⟺u=1 (K1422)。サイズq+1 は偶数qで完全capなし
  (T2)、奇数qでは external 切断が完全 (K1422 定理4)。
- K1421 開放 (ii) (u=0 cap の構造) と K1419 開放 (b) (secant-uniformity) は開放のまま。
- T3 の原典照合は K1437 で完了 (2026-11-29・Thm 49/50/51 の定理文を HTML 原典から
  抽出し確認・引用は正確)。q=4,8 は本キット全数で整合。
- 標準 11×11 空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・
  S2・全 closure class は全時点 UNKNOWN・verdict 不消費 (有限幾何 bookkeeping のみ)。
