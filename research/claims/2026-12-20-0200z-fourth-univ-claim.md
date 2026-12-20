# Claim: fourth-value rank chain universalization to all even s (I1-I4 hand proofs) (fast lane s11)

- claim_id: 2026-12-20-0200z-fourth-univ-claim
- session: 2026-12-20 ~02:00Z fast lane s11
- status: OPEN
- opened: 2026-12-20T02:00Z
- scope: K2688 (2355z) の系 FOURTH (q0 rank >= 5) の s <= 30 制限を除去する。
  K2688 で I1-I4 は機械区間認証 (s in [8,30]) だったが、本項は:
  (a) I1 (Y > F4) と I2 (Y > minV) の ep>0 完全崩壊 (積和公式で正因子積に落とす)、
  (b) I3 (box_q0 > Y) の解析的上界 + 有理認証定数 (s 非依存・一回認証)、
  (c) I4 (box_q0 > Y) の ep<0 単調性証明 (G(e) の e 単調増加 + G(0) = P(pi/s)+P(2pi/s) > 0)、
  (d) Lemma Y1 の機械認証部分 (v/u 原子順序・u < v) の手証明化 (g(X)-g(Y) = 2 sin((X-Y)/2) P((X+Y)/2) 恒等式で全比較を処理)、
  (e) X 族 box の v-span > u-span の完全崩壊 (X_v - w = 2[cos e - cos(e+2u)] > 0) で V_X = X を確定し
      K2688 chain の "V_X >= X" 記述の論理ギャップを閉じる、
  を全偶数 s >= 8 両分岐で証明し、系 FOURTH を [PROVED] 全称化する。
- approach (着手方針):
  (1) 手証明: u = 2phi, e = |s*phi - pi/2| で角度を統一し、I1 = 2M sin(phi-e)(cos phi - sin phi)、
      I2 = 2M[sin(3phi-e) g(phi) - sin(2phi+e)] への完全崩壊を導出 (いずれも正因子積で > 0 が自明)。
  (2) I3 は cos(x) >= 1-x^2/2, sin(x) <= x で 2[1-(u+e)^2/2-(3u/2-e)(1+u/2)] に下界化し、
      窓内で e 単調増加 (de >= 1/28)・s 単調を示して最悪値 s=8, e->0 の有理数下界に帰着。
  (3) I4 は G(e) := [box_q0 - Y]/M の e に関する厳密単調増加 (G' > (72s+1294)/(175s) > 0) と
      G(0) = P(pi/s) + P(2pi/s) > 0 を示す。
  (4) 機械検証: identity (float grid + BigInt 整数形 spot) / certify (有理認証定数) / sweep
      (s in [8,50] の有理 spot で K2688 の [8,30] を超える新領域を含む確認) の 3 モード・決定性 2 回。
- kind: theorem + computation
- result: (open)
