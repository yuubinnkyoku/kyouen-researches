# Claim: s=6 ep>0 q0 rank = 4 exactly の全称化 (fast lane s11)

- claim_id: 2026-12-20-0225z-s6-rank4-univ-claim
- session: 2026-12-20 ~02:25Z fast lane s11
- status: CLOSED
- opened: 2026-12-20T02:25Z
- closed: 2026-12-20T02:55Z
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
- result: **CLOSED — 達成。定理 R4-UNIV [PROVED] (K2691)**。
  s=6, ep>0 の全有理 spot で box_q0 未満の達成値はちょうど {D, minV, F4}
  (3 個、D < minV < F4 < box_q0)、box_q0 も apex/q0 族が達成、
  よって q0 rank = 4 exactly。
  設計変更: 方針 (3) の「定数マージン」設計は不採用。φ0 = π/12 で
  D(φ0) = minV(φ0) = 1 が起き、154 danger 集合 (Tier1 18 + 非 Tier1 136)
  の margin が 0 に退化するため、左端は Q(√3) 正確テイラー (C0, C1, C2) +
  |T''| 上界の strip 認証で ε0 > 0 を構成 (全 25722 タスク noStrip 0、
  εbar ≈ 8.51e-4)、内部 [φ0+εbar, π/11] は 2^256 scaled BigInt 区間演算 +
  Maclaurin 剰余つき厳密区間 + π = 4(atan(1/2)+atan(1/3)) 区間の
  共有適応分割木 (maxDepth 11) で認証した (2 段階認証)。
  依存は SHARP-core (cited) のみで、NOCLIDE には非依存
  (3 値の区別 D<minV<F4<box_q0 を本項が単独認証)。
  独立検証: polyid 36 恒等式、enum 161 spot 完全一致、sweep 360 spot
  box5 === 整数形 (BigInt)、独立 float クロスチェック 5000φ × 8568 集合 =
  42,840,000 組合せ違反 0、決定性 2 回 byte 一致。すべて allOK。
  成果物: K2691 item、research/experiments/s6rank4-univ-0225z-20261220/
  (proof.md, r4cert.js, model.js, xcheck.js, outputs/ 4 JSON,
  MANIFEST-sha256.txt)、research/log/2026-12-20-s6rank4-0225z.md。
  K2688 §6 [COMPUTED] を [PROVED] に昇格、K2687 系 THIRD を s=6 ep>0 で
  sharp 化 (rank = 4 exactly)。
