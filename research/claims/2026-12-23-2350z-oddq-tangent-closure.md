# Claim: 接線 t 値クロージャー(K3109 → proved)— 2350z 2026-12-23

Status: CLOSED (K3109 を conjectured → proved に更新して出版。キット:
research/experiments/oddq-tangent-closure-2350z-20261223/ を新設、
log: research/log/2026-12-23-oddq-tangent-closure-2350z.md)

高速レーン 2350z セッション。1 点を出版する。

## 主張

1. **[PROVED] 接線 t 値定理 (K3109、conjectured → proved 更新)**:
   非対称 M-対 rep 線 j の接線類対 τ_j(両クラスが接する唯一の
   類対 {i,d−i}、双璧線は接線クラスなし)は **t_P(τ_j) = t_j** を
   満たす唯一の類対(t_P は K3071 Thm 4.1 / K3099 のペア t 値、
   t_j は K3077 デッキ側線 t 値)。
   - **本定理は 2215z の出版時点で既に証明済みだった K3052 Thm B +
     K3071 Lem 2.2 / Thm 2.3 / Cor 2.4 / Thm 4.1 の直接の系**だった
     (2215z はこれを見落とし conjectured として出版)。導出:
     (i) τ_j の両クラスが j に接するので K3071 Lem 2.2(接線判定
     D_{c(P)}(L)=0 ⟺ t(L)=t_P)から t(j)=t_P(τ_j)。
     (ii) 一意性は R4(t_P 相異なる性)。
     (iii) {t_P}={t_j: 非対称 rep 線} は K3071 Thm 4.1(非対称
     M-対 ↔ {t_P} 全単射、t は M 不変)。
     (iv) 双璧線 t 値 = χ=+1 側は Thm 4.1(双璧 ↔ GF(q)∖{t_P})+
     K3111(線レベル二分法)。
   - **系1: τ 全単射(2210z 定理)の独立再証明**。(i)+(ii)+Thm 4.1
     から j ↦ τ_j は非対称 rep 線(=(q+1)/2 本)と類対(=(q+1)/2 個)
     の全単射。
   - **系2: K3099 Lemma TWIN の第2独立証明**。K3077 Thm SZ
     (双璧 M-対 ⟺ χ_q(A²+BC)=−1)+ K3111
     (χ_q(t²−N(m²))=−χ_q(A²+BC))+ K3109(iv) ⟹ 双璧 ⟺
     χ_q(t²−N(m²))=+1・{t_P}=χ=−1 側。2215z が「条件的別証明
     路線」として残したルートが完成。K3099 の直接証明
     (トレースファイバー)とは独立。
   - **独立再導出(証明には不使用・交差検証用)**: GF(q) トレース
     形式判別式による接線判定の別導出
     **disc_i(ℓ)·N(c_i) = 2(t(ℓ)−t_P(i))**(5行展開:
     Tr(x)²=Tr(x²)+2N(x)、Tr(y)Tr(z)=Tr(yz)+Tr(yz^q)、
     c_i^{q−1}=−ζ^i、n²−4NuNv=m²(K3111 Lemma DISC))。
     K3051 (2.3)/K3071 Lem 2.2 と正規化違いで同値。新定理ではなく
     独立別導出として位置づける。

## エビデンス

- 証明: research/experiments/oddq-tangent-closure-2350z-20261223/
  notes/tangent-closure.md(§2 導出チェーン、§3 (D) 恒等式、§4
  Lemma TWIN ルート、§5 検証、§6 status)。証明本体は既存 proved
  項目(K3052・K3071・K3111)の引用のみで有限計算に依存しない。
- 数値検証(独立実装・全非拡散線軌道×全類・等式レベル):
  verify_disc_identity.py で q∈{3,5,7,11,13,17,19,23,29,31}。
  (D) 恒等式・T1(接線={i: t_P(i)=t(ℓ)})・T2(profile 公式)・
  T3(双璧/非対称構造)・T4(t 基底独立性)・setEq({t_P}=非対称 t
  集合)・disj(双璧 t との素性)全 ALL PASS(q=23: 29s、q=29: 40s、
  q=31: 55s)。K3071 キット t_span.py V3(rep 線・q≤23)の
  カバレッジ拡大。
- 2215z キットの旧検証(rep 線・q≤31・delta_probe.py)は数値証拠
  として K3109 item に残す。

## セッション記録(並走・重複回避)

- K3109 が conjectured のままであることを出版直前の list_commits
  (直近50件)で再確認(丸レーンは K3119 まで消費・n11 battery 群は
  不接触・2210z fastlane cont は K3114-oddq-mod4-shadow)。本更新は
  既存 K3109 のみで**新規 K 番号は不使用**。
- 2215z の「次回レジューム: K3109 証明攻撃が最優先」は、証明攻撃
  ではなく「既存 proved item との alias 精査」で解決した。教訓:
  新規予想を出版する前に、既存の proved 項目の系になっていないか
  を確認する(特に接線・t 値まわりは K3071 が強力)。

## 並走

- 丸レーン(K3112-K3119)・n11 battery 群(12255/7869/11038/9498/
  12146)・2210z fastlane cont(K3114 mod4 shadow)に不接触。
- K3109 の proved 化を他セッションが先に行っていないことを
  出版前に再 fetch して確認済み。
