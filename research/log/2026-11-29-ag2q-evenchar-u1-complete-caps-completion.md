# 2026-11-29 高速レーン完了: K1425 AG(2,16)/AG(2,32) の u=1 完全 cap 存在 (K1424 予想C1 反例)

- 宣言: research/log/2026-11-29-ag2q-evenchar-u1-complete-caps-declaration.md
  (commit 0b956de4・HEAD pin 0dfd47f9・fetch-back byte一致)
- キット: research/experiments/ag2q-evenchar-u1-complete-caps-20261129/
  (commit 1f90297c・9 file・fetch-back 9/9 byte-exact)
- 知識項目 (仮番号): research/knowledge/items/K1425-ag2q-evenchar-u1-complete-caps.md
- K1424 item 更新: 予想C1 に反例参照を追記 (同一commit)。

## 結果 (宣言予測との照合)

1. **極大 cap ⟺ 完全 cap** [PROVEN・全称・初等] — greedy 極大化が完全 cap 構成に正当化される。
2. **AG(2,16) にサイズ10・u=1 の完全 cap、AG(2,32) にサイズ16・u=1 の完全 cap が存在**
   [PROVEN・構成的]。witness 3件は独立実装 (全ペア secant 列挙・別構造) で
   cap・完全・u=1 を検証 3/3 PASS。
3. **K1424 予想C1 は反例で閉鎖** (h=4,5)。宣言どおり。K1424 定理A/B は無傷。
   q=4,8 全数の u∈{0,2} 観測は有限事実として存続。
4. **新予想C1' [OPEN]**: 完全 cap は u≤2。q16/q32 標本で u≥3 ゼロ。
5. [HEURISTIC] 統計・較正は宣言予測どおり (q16 {0:18651,1:515,2:834}・
   q32 {0:3906,1:94}・較正 3点全部既出版値と一致)。

## 開発バグ開示 (宣言どおり)

独立検証器初版は水平 secant (dy=0, dx≠0) の slope 探索を range(1,q) で
抜いていた → range(0,q) に修正し全 witness PASS。greedy・抽出側に影響なし。

## 次課題候補

- 予想C1' (u≤2) の証明または u≥3 完全 cap の探索 (q=64 greedy)
- u=1 完全 cap の構造分類 (どのサイズに出現するか: q16 では 10/11/12 のみ、
  9/13/16/18 には標本ゼロ — サイズ別出現パターンの法則性)
- K1421 開放(ii) u=0 cap 構造、K1419 開放(b) secant-uniformity
