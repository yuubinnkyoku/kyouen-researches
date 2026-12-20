# Claim: s=6 ep>0 q0 rank = 4 exactly の全称化 (fast lane s11)

- claim_id: 2026-12-20-0225z-s6-rank4-univ-claim
- session: 2026-12-20 ~02:25Z fast lane s11
- status: OPEN
- opened: 2026-12-20T02:25Z
- scope: K2688 (2355z) §6 と 0200z セッションの次回レジューム②。
  s=6 ep>0 における q0 rank = 4 exactly は 161 spot 有限列挙 [COMPUTED]。
  本項の目標はこれを全有理 spot に全称化すること:
  (a) gap 主張「第三値 (F4) と box_q0 の間に達成値がない」の全称証明、
  (b) gap 主張「D と第二値 (minV) の間」「minV と F4 の間」にも達成値がないことの全称証明
      (rank = 4 exactly は 3 つの gap 全部が必要)、
  (c) 方法: 盤面は 18 点固定 (C(18,5) = 8568 集合)、φ ∈ (π/12, π/11] の
      1 次元窓を厳密有理数区間認証 (Maclaurin 区間評価 + π 区間) で全数検証。
      境界の閉形式 (M-normalized):
      D/M = g(4φ)−g(8φ) (= 2sin2φ·f(6φ) = SHARP-core Δ)、
      minV/M = f(8φ)−g(8φ) (= −2cos8φ)、
      F4/M = f(6φ)−f(2φ) (= 2sin2φ·g(4φ))、
      box_q0/M = f(8φ)+g(8φ) (= 2sin8φ)。
  (d) 依存: SHARP-core (K2680+K2681: D = D(T) が大域最小・等号分類)、
      NOCOLLIDE (K2687: 有理 spot で minV ≠ F4)、K2682/K2686/K2688 の閉形式。
- approach (着手方針):
  (1) float pre-scan (8568 集合 × φ 密 grid) で danger 集合を特定。
  (2) Tier 1 (既知達成族: T/minV/F4/apex-q0) は原子順序の区間認証 + 恒等式で処理。
  (3) Tier 2 (その他 8550 集合) は 3 つの gap 条件の選言
      (box ≥ box_q0 ∨ box ≤ F4 / box ≤ minV ∨ box ≥ F4 / box ≤ D ∨ box ≥ minV)
      を適応的区間分割で全数認証。e→0 で (D,minV) gap が消える問題は
      minV 近傍の集合が Tier 1 のみであることを float scan で確認の上、
      残りは box − minV ≥ 定数マージンで処理する設計。
  (4) enum (161 spot 再現) + sweep (BigInt pin) + 整数形↔三角形恒等式の
      厳密多項式展開検証 + 決定性 2 回バイト一致。
- kind: computation + proof
- result: (open)
