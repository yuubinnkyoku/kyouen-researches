# Claim: s=8 ep<0 q0 rank exactly の全称化 (fast lane s11)

- claim_id: 2026-12-20-0500z-s8-epminus-rank-claim
- session: 2026-12-20 ~05:00Z fast lane s11
- status: CLOSED
- opened: 2026-12-20T05:02Z
- closed: 2026-12-20T05:55Z
- scope: 0330z セッション (K2692, R89-UNIV) の次回レジューム候補①。
  s=8, ep<0 (Re(z^8) > 0, φ ∈ (π/17, π/16)) の全有理 spot で rank(box_q0) を
  exactly に決定する:
  (a) box_q0 未満の達成 box 値集合の全称決定 (境界値の閉形式特定を含む)、
  (b) 窓内での値順位の交差 (far×apex2 の ρ₈ ≈ 5.2304 は K2689 で既知、
      crossF×boxq0 の s=6 型交差の有無、その他) の全称記述と rank の相位、
  (c) 方法: 盤面は model_points(5, A, B) の 22 点 (C(22,5) = 26,334 集合)、
      原子は f_a, g_a (a ∈ {2,4,6,8,10}) と定数 1。r89cert (0330z) の
      2 段階認証枠組 (Q(√2) 正確テイラー strip + 2^256 BigInt 区間 interior)
      を s=8 ep− 窓に移植。窓内交差がある場合は交差点で窓を分割して
      各部分窓で値鎖を認証する予定。
  (d) 依存: K2689 (第五値/第六値法則・named 値整数形・ρ₈ 閾値)、
      K2690 (ep<0 chain D < minV < X < Y < box_q0)、K2688 (Y 族・block
      containment)、K2692 (枠組・s=6 ep− の前例)。
- approach (着手方針):
  (1) explore: s=8∧ep− spot (B≤40 程度) で box_q0 未満の達成値を全列挙し
      境界値セットを同定 (f10f6 = f_{s+2}−f_{s−2} = 2sin2φ·g8 が
      SHARP-core analog の候補)。
  (2) 境界値の trig 閉形式と整数形 (z = A+Bi) を polyid で認証。
  (3) 交差点 (far×apex2, crossF×boxq0, その他) を t = cot φ の
      整数多項式の実根として厳密分離し、窓を部分窓に分割。
  (4) certify: 26,334 集合 × gap 条件 + ACH を部分窓ごとに厳密認証。
  (5) enum / sweep (BigInt pin) / 独立 float xcheck / 決定性 2 回。
  (6) 結果が枠組の想定と異なる場合 (達成値が原子基底から外れる等) は
      その時点で主張を縮退し、得られた構造を正直に区別して出版する。
- kind: computation + proof
- K番号: K2693 (仮・main で空き確認済み search_code total_count 0)
- note: 長期レーン (9274/12549 battery) は無関係スコープ。並走 fast lane
  セッションがあれば本 claim の scope を優先して回避されたい。
- result (CLOSED 時点):
  定理 R16-18-UNIV として出版 (K2693, kit s8epminus-rank-0500z-20261220)。
  (a) below-set は 17 形式に完全決定: 常時 15 値 {f10f6, minV, X, Y, far, apex2,
      sr2, Ef8, Eg8, crossG, Gg2, apexB, near, sr1, Gg6} + 条件付き 2 値
      candA (φ<φ1 側) / crossF (φ<φ3 側)。達成値総数は全 φ で 45 不変。
      D=g6−g10 は窓内不達成。
  (b) 窓内交差は 7 本 (t1≈5.174450 candA×boxq0, t2≈5.230445 far×apex2=ρ₈,
      t3≈5.235481 crossF×boxq0, t4≈5.242821 Gg6×candA, t5≈5.331235
      Gg6×crossF, t6≈5.340987 sr1×candA / sr2×Ef8 同一根候補)。
      rank = 16 (φ1<φ<π/16) / 17 (φ3<φ<φ1) / 18 (π/17<φ<φ3)。
  (c) 認証: 58 gap 条件 × 6,526 型 + 396 ACH + 75 ineq、strip (Q(α), α=2cos(π/8),
      F4 体演算) + interior (2^256 BigInt 区間, depth≤46)、428,114 ノード fail 0。
      enum 166 spot / sweep 360 spot / polyid 58 / xcheck X1-X6 / 決定性 2 回、
      全 PASS。
  枠組の拡張 (s=6 から新規): LEOR 分岐 (順序交差ペア両方を達成する型)、
  GE min 設計則 (G-6 偽条件の削除)、pin 辺端マグニチュード保証、
  部分窓達成族 (candA extra 24) の分離。詳細は K2693・log・proof.md §11。
