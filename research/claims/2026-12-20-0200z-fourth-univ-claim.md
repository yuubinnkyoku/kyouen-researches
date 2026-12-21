# Claim: fourth-value rank chain universalization to all even s (I1-I4 hand proofs) (fast lane s11)

- claim_id: 2026-12-20-0200z-fourth-univ-claim
- session: 2026-12-20 ~02:00Z fast lane s11
- status: CLOSED
- opened: 2026-12-20T02:00Z
- closed: 2026-12-20T03:10Z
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
- result: (closed) すべての要素が完了し、系 FOURTH-univ [PROVED] を確立:
  - I1: Y - F4 = 2M sin(phi-e) P(phi) > 0 (完全崩壊、補題 I1a: 2 sin u g(u-e) + P(2u-e) = g(e))。
  - I2: Y - minV = 2M[sin(3phi-e) g(phi) - sin(2phi+e)] > 0 (g(phi) > 1 と
    3phi-e >= 2phi+e (u >= 4e、窓定義そのもの) の 2 行証明)。
  - I3: box_q0 - Y >= 2M B、B = 1-(u+e)^2/2-(3u/2-e)(1+u/2)、窓内 dB/de >= 1/28 > 0
    (有理定数和 27/28)、B > 1-3pi/16-5pi^2/256 > 713219/3268864 > 0 (pi < 355/113)。
  - I4: G(e) = [box_q0-Y]/M は窓内で e について厳密単調増加
    (s G' >= -2 + (4-s)(10/7) + (2s+4)(23/25) = (72s+1294)/175 > 0)、
    G(0) = P(pi/s)+P(2pi/s) > 13/25 > 0。
  - Lemma Y1-univ: Y 族 v/u 原子順序の全比較 (14+14) を手証明化
    (g(X)-g(Y) = 2 sin((X-Y)/2) P((X+Y)/2) で pi/4 跨ぎも処理。
    K2688 の機械依存比較 f((s+2)phi) vs f((s-2)phi) は g > 1 > P で崩壊)。
    u < v は vspan-uspan = 2[cos(u-e)-cos(2u-e)] (ep>0) / 2[cos(u-e)-cos(e+2u)] (ep<0)
    の完全崩壊。
  - Lemma XW: X_v - w = 2[cos e - cos(e+2u)] > 0 かつ X_v = 2 sin(e+u) g(u) = X/M
    ⟹ V_X = X が常に成立 (K2688 chain の "V_X >= X" ギャップを解消)。
  - 系 FOURTH-univ [PROVED]: q0 rank >= 5 が全偶数 s >= 8 両分岐で成立
    (ep>0: D < min{minV,F4} < max{minV,F4} < Y < box_q0、
    ep<0: D < minV < V_X = X < Y < box_q0)。
  - 機械検証 allOK: identity 2783 grid 点 (s in {8..64})、sweep 12804 有理 spot
    (s in [8,50]、s > 30 は 4367 spot の新領域、BigInt 整数形)、certify 20 項目、
    決定性 2 回 byte 一致。sweep の min margin は手証明の漸近と一致
    (I2 min = 0.00540 at s=48 vs 5pi^2/(4s^2) = 0.00537、I4 min = 0.5414 at s=8 vs P(pi/8))。
  - 成果物: research/experiments/fourthuniv-0200z-20261220/ (proof.md・fourthuniv.js・
    outputs 3 件・README.md・MANIFEST-sha256.txt)、K item、log 2026-12-20-fourthuniv-0200z.md。
