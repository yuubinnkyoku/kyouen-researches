# 2026-11-29 高速レーン完了: K1423 AG(2,2^e) サイズq+1 cap の完全性なし + 偶数qサイズq二分法の全称完結

- 宣言: research/log/2026-11-29-ag2q-evenchar-qplus1-caps-declaration.md (commit d6b53278・HEAD pin 58d11c6a・fetch-back byte一致)
- キット: research/experiments/ag2q-evenchar-qplus1-caps-20261129/ (commit cc10f704・11 file・fetch-back 11/11 byte-exact)
- 知識項目: research/knowledge/items/K1423-ag2q-evenchar-qplus1-caps-no-complete.md

## 結果 (事前登録予測との照合)

1. **定理T1 [PROVEN・全称・初等]**: q=2^h (h≥2) の AG(2,q) でサイズ q+1 cap は常に u=0。
   u≥2 なら S∪{∞₁,∞₂} が arc でサイズ q+3 > q+2 (最大arcサイズ) に矛盾。
   u=1 なら S∪{∞_d} が (q+2)-arc で ℓ_∞ がその接線 (S̄∩ℓ_∞={∞_d} の1点) になるが、
   K1421 補題L1 ((q+2)-arc は接線なし) に矛盾。全ての状況確認は PROOF.md。
2. **定理T2 [PROVEN・全称]**: サイズ q+1 の完全 cap は存在しない。
   (q+1)-arc の核 n (古典NUC・K1421 定理C と同じ引用) は T1 (u=0) より ℓ_∞ に置けず
   (方向 n が未決定になる)、ゆえに n∈AG で n を通る全直線が S と1点 → n 未攻撃。
   **K1419 開放問題 (a) を否定的かつ強い形で解決** (サイズq+1 cap は全方向被覆が自動で、完全は不可能)。
3. **定理T3 [文献引用]**: Ball–Lavrauw expository Theorem 50 (Segre 代数包絡+Hasse–Weil:
   偶数qで hyperoval 非包含の完全 arc はサイズ ≤ q−√q+1) より偶次数 PG(2,q) に完全
   q-arc は存在しない (q > q−√q+1 for q≥4・hyperoval 真部分集合は必ず未攻撃点を持つ)。
   **K1421 開放 (i) / K1418 開放 (a) を全称完結**: AG(2,2^h) のサイズq完全cap は常に
   ちょうど u=2・D=q−1・hyperoval secant-section (K1421 系E の同値が全称で iff になる)。

## 実測 (事前登録どおり・逸脱ゼロ)

- [EXHAUSTIVE] q=4 (impl A DFS + impl B 2^16 力ず完全一致): cap 総数 1,792 (空込み1,793)・
  完全分布 {4:120, 6:48}・サイズ4 u-hist [720,0,120] 完全⟺u=2 — K1408/K1421 較正一致。
  **サイズ5: 288個すべて u=0・不完全** (T1/T2 全数確認)。
- [EXHAUSTIVE] q=8 (impl A): cap 総数 9,136,800・完全分布 {6:959616, 8:20160, 10:12544}・
  サイズ8 u-hist [564480,0,20160] — K1408/K1418/K1421 較正完全一致。
  **サイズ9: 125,440個すべて u=0・不完全** (T1/T2 全数確認)。
- [WITNESS] e=2..7 (q=4..128・impl B): 円錐曲線 C={(t:t²:1)}∪{(0:1:0)}・核 (1:0:0)・
  ℓ_∞={X=Y+βZ} (Tr(β)=1) の AG 像が |S|=q+1・cap・u=0・不完全・核未攻撃・
  核を通る全アフィン直線が S とちょうど1点。全 e で PASS。
- [HEURISTIC] q=16 (seed 2): ランダムgreedy サイズ17 arc 60標本 (473 restarts)・全 u=0・完全0。
  q=32 (seed 3): 60,000 restarts 中 6 到達 (到達率開示)・全 u=0・完全0。

## 検証・hygiene

- fetch-back 11/11 byte-exact (curl + cmp)。出版 byte からの fresh run (scripts/fresh_run.sh):
  FRESH-RUN-OK q4_node.json / q8_node.json / verify_b.json、fresh_run.log も byte 同一
  (FRESH-RUN-OK ×3 が出版ログと一致)。
- 開発中バグ2件を宣言に事前開示: (a) impl A の JS 符号付きシフト (1<<31<0) による
  q=8 完全性判定の偽陰性 → `>>> 0` 正規化で解決・放物線 witness で完全性 true を確認。
  (b) impl B 初期ドラフトの未完成関数 → 出版版で削除。
- 並走 K1422 (奇数qサイズq・宣言 b87c4d85) と主題非重複 (宣言時に明示)。

## 残る開放 (本項目由来)

- K1421 開放 (ii) u=0 cap の構造 (サイズq・偶数q) は開放のまま (T3 は完全性のみ閉じた)。
- K1419 開放 (b) secant-uniformity の一般化は開放のまま。
- T1/T2 の奇数q対応物: K1422 が奇数qサイズqを閉じたが、奇数qのサイズq+1 cap
  (external 切断が完全・u=1 になり得る) は別構造で、本キットの範囲外。
- 標準 11×11 空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・
  S2・全 closure class は全時点 UNKNOWN・verdict 不消費 (有限幾何 bookkeeping のみ)。
