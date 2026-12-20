# Claim: s=8 ep+ q0 rank = 12 exactly の全称化 (fast lane s11)

- claim_id: 2026-12-20-0540z-s8-epplus-rank-claim
- session: 2026-12-20 ~05:40Z fast lane s11
- status: CLOSED
- opened: 2026-12-20T05:40Z
- closed: 2026-12-20T06:35Z
- scope: 0330z セッション (K2692, R89-UNIV) の次回レジューム候補①の ep+ 側対称。
  0500z 並走セッションが s=8 ep− (claim 2026-12-20-0500z-s8-epminus-rank-claim) を
  stake 済みのため、本項は ep+ 側 (Re(z^8) < 0, φ ∈ (π/16, π/15]) に限定する。
  s=8, ep+ の全有理 spot で rank(box_q0) を exactly に決定する:
  (a) 探索済み (B≤40, A≤400, 150 spot, BigInt 全列挙 C(22,5)=26,334 集合):
      box_q0 未満の達成 box 値は spot 不変でちょうど 11 値
      {D=g6−g10, minV=f10−g10, F4=f8−f4, far=g6−f4, near=f10−f4, mv2=g4−f4,
       apex2=f4+g4, cross=g8−f2, crossF=f8−f2, cf2=f6+1, X=g2+g10}
      (M=N⁵ 正規化・原子 f_a,g_a, a∈{2,..,10})。達成値総数 (box_q0 超も含む) も
      45 で不変 [COMPUTED]。
  (b) 値順位の交差は apex2×cross の 1 箇所のみ (float 20k 点走査・他 65 pair は
      窓内不変。左端 π/16 は Re(z^8)=0 の退化点で D=minV, far=near, mv2=apex2,
      cross=crossF=cf2, X=boxq0 が縮退し、区別は C1>0 テイラーで処理)。
  (c) 方法: r4cert (0225z) の 2 段階認証枠組 (左端退化 strip + 2^256 BigInt 区間
      interior) を s=8 ep+ に移植。左端 φ0=π/16 の原子値は Q(√2, β) (β=√(2−√2),
      4 次体) に落ちるため、Q(√3) の代わりに 4 次体の厳密演算 (厳密ゼロ判定は
      係数ゼロ、符号は適応精度区間評価) を実装する。交差は順序非依存条件
      (3 項選言 4 本) で処理し、rank は両側で 12 (交差は rank に影響しない)。
  (d) 依存: K2681 (SHARP-core D), K2685 (QG boxq0=2Im(z^{s+2})), K2686 (F4),
      K2689 (E1/E2=near/far, EMIRROR, cross/crossF), K2690 (ep+ chain, minV),
      K2692 (枠組・s=6 の前例)。いずれも照合用で証明は自足 (A0 を直接認証)。
- approach (着手方針):
  (1) r12cert.js: enum / sweep / polyid / certify の 4 モード。
  (2) certify: 26,334 集合 × 13 gap 条件 (A0..A5, S1..S4 交差対応, A9..A11)
      + 144 ACH = 約 342k タスク。区別不等式 12 本 (うち 6 本は左端 C0=0・C1>0)。
  (3) 交差 apex2×cross: h = cross−apex2 の h' < 0 窓内認証 + 両端符号で
      交差はちょうど 1 つ [PROVED]、t* = cot φ* の挟み込み [COMPUTED]。
  (4) 独立検証: enum 150 spot / sweep (B≤60, A≤1200) BigInt pin / polyid
      (整数形恒等式 + rung lemma 40 本 + minV−D=near−far 恒等式) /
      独立 float xcheck / 決定性 2 回 byte 一致。
- kind: computation + proof
- K番号: K2694 (push 直前に空き再確認: search_code total_count 0)
- note: 長期レーン (9330/12549 battery) は無関係スコープ。0500z 並走セッションは
  本 claim (s=8 ep+) を回避されたい。
- result (CLOSED 時点):
  定理 R12-UNIV として出版 (K2694, kit s8epplus-rank12-0540z-20261220)。
  (a) below-set は 11 形式に完全決定 (spot 不変、150 spot enum 全一致)。
      値鎖 D<minV<F4<far<near<mv2<min(apex2,cross)<max(apex2,cross)<crossF<cf2<X<boxq0。
      rank(box_q0) = 12 exactly、全窓一様 (相位遷移なし — 交差は両値とも
      boxq0 未満のため rank に無影響)。達成値総数 45 不変、D は大域最小 (A0)。
  (b) 窓内交差は apex2×cross の 1 本のみ。h=cross−apex2 全窓厳密単調減少 (h'<0 認証)、
      h(π/16)>0 (Q(√2,β) 符号)、h(π/15)<0 ⟹ 交差 φ* は窓内にちょうど 1 つ。
      t* = cot φ* ∈ (24/5, 29/6) (spot (24,5) h<0 / (29,6) h>0 の BigInt 挟み込み)。
  (c) addendum T*-IRR + NO-TIE [PROVED]: P_h(t) = (1+t²)^5·h = 2t(t−1)·q8(t)、
      q8 = t⁸−12t⁶−48t⁵−26t⁴−32t³−12t²+16t+1 は有理根なし (±1 非根) ⟹ t* 無理数。
      P_h の有理根は {0,1} (8φ≡0 mod π/2 の自明交差、窓外) ⟹ 有理 spot では
      常に cross≠apex2 (11 値は常に distinct)。
  (d) 認証: 13 gap 条件 (S1..S4 は順序非依存 3 項選言) × 6,526 signature 型
      (26,334 集合から dedupe) + 144 ACH (全族恒等 pair つき) + 区別 12 (うち 6 本は
      左端 C0=0∧C1>0 の Q(√2,β) テイラー) + h 認証 = fail 0 (98,194 ノード、~4 秒、
      epsbar≈2.77e-4、決定性 2 回 byte 一致)。
      polyid 49 / enum 150 spot (valsOK・achOK・rank12・orderOK・dMinOK・total45 全 150)
      / sweep 350 spot fail 0 (交差内部性 above 208 / below 142) /
      独立 float xcheck (grid 2^17 + 150 spot) viol=0。
  (e) 構造副産物: minV−D = near−far = −2Re(z⁸)(A²−B²−2AB) (EMIRROR 整合、
      ep 符号そのものに比例)、D = 2sin2φ·f8 (SHARP-core analog)、
      signature 型数 6,526 は K2693 (ep−) と同一 (盤面共有の相互検証)。
