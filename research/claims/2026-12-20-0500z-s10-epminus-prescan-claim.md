# Claim: s=10 ep<0 q0 rank prescan (fast lane s11, second task)

- claim_id: 2026-12-20-0500z-s10-epminus-prescan-claim
- session: 2026-12-20 ~05:45Z fast lane s11 (0500z セッションの第 2 タスク)
- status: CLOSED
- opened: 2026-12-20T05:45Z
- closed: 2026-12-20T05:52Z
- scope: K2693 (s=8 ep− rank 全称化) のレジューム候補③。
  s=10, ep<0 (Re(z^10) > 0, φ ∈ (π/21, π/20)) の q0 rank 全称化に先立つ prescan:
  (a) below-set の経験的同定 (B≤40, exact Re(z^10)>0 spot 156 個,
      C(26,5) = 65,780 集合の BigInt 全列挙)、
  (b) 値順位の交差の全検出 (dense scan + 重複除去 + 境界判定)、
  (c) 交差の整数多項式化 P_h(t) = (1+t²)^6·h ∈ Z[t] と pairwise gcd による
      一致 (s=8 の t6 型) の有無確認、
  (d) certify の見積り (型数・条件数・境界体)。
- kind: computation (prescan。全称証明は含まない)
- note: 次回の certify セッションは本 claim の結果 (kit s10epminus-prescan-0500z-20261220)
  を起点にすること。rank 全称化の claim は別に stake すること。
- result (CLOSED 時点) [COMPUTED]:
  (a) below-set = 26 常時 + 3 条件付き (+f10+1 ⊃ +g4+f8 ⊃ +g6+f8, 高 t 側入れ子)。
      未同定 0。達成値総数 67 不変 (s=6: 27 / s=8: 45 と同様の不変性)。
  (b) rank(box_q0) ∈ {27, 28, 29, 30} (4 相位, 88/25/12/31 spot)。
      box_q0 交差 3 本: t ≈ 6.486055 / 6.548211 / 6.571333 (interior)。
      K2689 の観測下界 rank ≥ 23 を 27..30 に精密化。
      交差は全部で 14 本 (ラベル 15, 重複 1): interior 12 + 境界 2
      (φ=π/20 で f8+g8 = f2+g2, f12 = g2 が縮退、strip C0/C1 処理が必要)。
  (c) interior 交差に同一地点の一致なし (pairwise gcd の samePoint は境界組のみ、
      ほかの共有因子は次数 ≤ 2 の窓外根)。s=8 の t6 型の一致は s=10 にはない。
      → pin 12 本 + 境界 strip。
  (d) 整数多項式検査: P_h(A/B)·B^12 === ゲーム整数値差 (12 ペア × 6 spot,
      不一致 0)。K=6 枠組は tstar8 の一般化でそのまま動作。
      境界 φ0 = π/20 の原子値は cos18° ∈ Q(√5) を含む体に落ちる
      (s=8 の Q(α), α = 2cos(π/8) に相当)。
