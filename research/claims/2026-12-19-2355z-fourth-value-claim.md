# Claim: fourth-value family identification + 系FOURTH (fast lane s11)

- claim_id: 2026-12-19-2355z-fourth-value-claim
- session: 2026-12-19 ~23:55Z fast lane s11
- status: OPEN
- opened: 2026-12-19T23:56Z
- scope: K2687 (2310z) の次の順位構造: 第四値 (4th distinct achieved box value)。
  系 THIRD で q0 族は第三値でないこと (rank ≥ 4) が [PROVED] 済みだが、
  rank ≥ 4 が sharp か、rank ≥ 5 がどこまで成り立つか未確定。
  本項の目標:
  (a) 第四値達成 5 点集合の構造特定 (canonical 形・族分類・s=6 の特殊性)、
  (b) 第四値の box 閉形式 (三角・整数形) の導出と span 恒等式の証明、
  (c) q0 rank ≥ 5 の全称証明 (可能なら認証定数つき) と rank=4 sharpness の特定、
  (d) block containment (第一〜第四値の corner block 局在) の検証。
- approach (着手方針):
  (1) 2310z セッションの探索結果 (第四値の原子分解: max 原子 = g(2φ-e) が
      両分岐で統一、s=6 は apex 族) を起点に Y 族の span 恒等式を手証明。
  (2) fourthrank.js (enum/sweep/factor/certify) で 794 spot 完全列挙・
      9154 spot pin・厳密有理数区間認証。
  (3) q0 rank の chain 証明: ep<0 は D < minV < X < Y < box_q0、
      ep>0 は D < min{minV,F4} < max < Y < box_q0 (I1-I4 を認証)。
      s=6 ep<0 は apex chain (I6/I7)、s=6 ep>0 は rank=4 exactly を enum で確認。
- kind: computation + proof
