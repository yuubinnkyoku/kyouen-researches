# Claim: third-value family identification + box_q0 > third (fast lane s11)

- claim_id: 2026-12-19-2310z-third-value-claim
- session: 2026-12-19 ~23:10Z fast lane s11
- status: OPEN
- opened: 2026-12-19T23:15Z
- scope: K2686 (2200z) 次回レジューム 1「box_q0 > third の全称証明」。
  762 spot 完全列挙 (s=6,8,10) で box_q0 > third は [COMPUTED] 済みだが、
  第三値候補族が未特定 (third = max{minV, F4} は約半数の spot・残りは別族)。
  本項の目標:
  (a) 第三値達成 5 点集合の構造特定 (index 集合の canonical 形・族分類)、
  (b) その box 閉形式 (三角・整数形) の導出、
  (c) box_q0 > third_box の全称証明 (可能なら認証定数つき)、
  (d) できなければ第三値族の全称下界と有限検証の拡張。
- approach (着手方針):
  (1) f4rank.js enum を拡張: third 達成 index 集合を記録・canonical 化
      (rung 番号・符号パターン・apex 有無) して族分類する。
  (2) 族ごとに (u,v) 値の多重集合から box 閉形式を導出 (K2685 Th.QG と
      同一手法: rung 補題 rc[r] = M e^{-2ir phi i} による u/v 値の三角表示)。
  (3) 閉形式を整数形 (N = A^2+B^2 冪の BigInt) に直して sweep 照合。
  (4) box_q0 閉形式 (K2685) との比較を認証定数つきで厳密化。
  (5) 機械検証: 拡張 enum (第三値族の全数検証) + 決定性 2 回。
- kind: computation + (可能なら) proof
- relation: K2686 (残課題・q0 族の非第三値化), K2682 (第二値法則・F4 閉形式),
  K2685 (box_q0 閉形式・位相図), K2680 (box 補題)
- constraints: repo checkout なし (check.py/build.py 未実施・慣例開示)。
  PC 到達不可 (scheduled task)。11x11 空盤 UNKNOWN 不変・verdicts 不消費。
  並走検知: push 直前必ず main 再取得。K 番号は push 直前に main で再確認
  (K2686 = 2200z 使用済み、K2687 を本項で使用予定)。
