# K2693 addendum: 補題 T1/T3-IRR + T6-COINCIDENCE + P2-FACT (fast lane s11, 0500z)

- session: 2026-12-20 ~05:50Z fast lane s11 (0500z セッションの追い込み)
- status: [PROVED] (記号導出 + 整数恒等式 + 有理根定理 + 厳密 BigInt 二分、全部 exact)
- 親項目: K2693 (定理 R16-18-UNIV)。proof.md §4・§9 の t1/t3 を無理数と確定し、
  §4 の「t6a と t6b は同一根候補」を同一根と昇格する。

## §1 定式化

t = cot φ = A/B (有理 spot では A/B ∈ Q)、e^{iφ} = (t+i)/√(1+t²)。
原子 f_r = sin2rφ−cos2φ, g_r = sin2rφ+cos2rφ は分母 (1+t²)^r を持つので、
窓内交差 7 本 (proof.md §4 の h1..h6b) はそれぞれ

  P_h(t) := (1+t²)^5 · h(φ) ∈ Z[t]   (deg ≤ 10)

の実根として表せる。**ゲーム整数形との厳密一致**: s=8 の M = N^5 正規化で
atom(r) = N^{5−r}·[Im∓Re](z^{2r})、定数 = N^5 より、任意の spot (A,B) で

  P_h(A/B) · B^10 === (左辺のゲーム整数値) − (右辺のゲーム整数値)   (BigInt 完全一致)

(tstar8.js spotCheck: s=8∧ep<0 の 15 spot (B≤12, A≤400, gcd(A,B)=1) × 7 本 =
105 個の exact 一致、mismatch 0。float 経路との一致も max rel 1.5e-12)。

導出された多項式 (deg 10, 例):

- P1 = 4 −10t −58t² +96t³ +184t⁴ −292t⁵ −212t⁶ +112t⁷ +52t⁸ −2t⁹ −2t¹⁰
- P3 = 2 −20t −10t² +160t³ +180t⁴ −264t⁵ −244t⁶ +64t⁷ +74t⁸ −4t⁹ −2t¹⁰

(全 7 本の係数は outputs/s8-tstar8.json に記録)。

## §2 補題 T1/T3-IRR [PROVED]

P1, P3 とも整数係数で、有理根定理の候補 (P1: |c0|=4, |cn|=2 → 12 個、
P3: |c0|=2, |cn|=2 → 8 個) を全部厳密評価して非根。

よって **t1 = cot φ1, t3 = cot φ3 は無理数**。系として全有理 spot で
candA ≠ boxq0 かつ crossF ≠ boxq0 (合流退化なし) であり、rank 二分法

  rank = 16 ⟺ A/B > t1 / 17 ⟺ t3 < A/B < t1 / 18 ⟺ A/B < t3

は全有理 spot で total (K2692 addendum T*-IRR の s=8 版、相位が 2 から 3 に増えた
分だけ境界が 2 本)。

厳密二分 (10^15 スケール整数, 符号は exact BigInt 評価、単調性は certify の
mono 認証済みなので窓内の根はちょうど 1 本):

- t1 ∈ (5174450414008540, 5174450414008541)·10⁻¹⁵  (float: 5.17445041400854…)
- t3 ∈ (5235481030174335, 5235481030174336)·10⁻¹⁵  (float: 5.23548103017433…)

## §3 補題 T6-COINCIDENCE [PROVED] (proof.md の「同一根候補」を昇格)

P6a (sr1−candA) と P6b (sr2−Ef8) の primitive gcd は **次数 7**:

  g66 = 2 − t − 6t² − 3t³ − 2t⁴ − 3t⁵ + 6t⁶ − t⁷

で、g66 | P6a かつ g66 | P6b (剰余 0 を exact 確認)。g66 は h6 bracket
[5.3409, 5.3410] の両端で厳密符号が反転 (exact BigInt) → 窓内に根を持つ。
certify の mono 認証 (h6a' < 0, h6b' < 0 窓全体) により P6a・P6b は
それぞれ窓内に根をちょうど 1 つ持つ。g66 の窓内根は両方の根であるから、

**t6a = t6b := t6** (sr1×candA 交差と sr2×Ef8 交差はちょうど一致する)。

- t6 ∈ (5340987184123465, 5340987184123466)·10⁻¹⁵ (float: 5.34098718412346…)
- g66 の有理根候補 (±1, ±2) は全部非根 → **t6 も無理数**。

系: certify のマージ pin P6 = [min(lo), max(hi)] は過大近似でなかった
(2 交差は同一点)。rank には影響しない (sr1, candA, sr2, Ef8 はいずれも
box_q0 未満の順序鎖内の値で、交差の一致は below-set の同一性を保つ)。

構造的余談: h6a と h6b が次数 10 中 7 次を共有する代数的機構 (φ6 で
g2 = f4+f6+f8 が成立する背後の恒等式) は未特定。後続課題とする。

## §4 恒等式 P2-FACT [PROVED] (K2689 ρ₈ 閾値の t 多項式での再導出)

  P2 = 2t(t+1)(1+t²)² · R(t),   R(t) = t⁴ − 4t³ − 6t² − 4t + 9

が exact 多項式恒等式として成立 (tstar8.js で係数比較一致)。
R は K2689 の far−apex2 = 2N²A(A+B)R(A,B) の斉次 4 次式そのもの
(R(t,1) = t⁴−4t³−6t²−4t+9)。P2 の有理根は t ∈ {0, −1} (自明因子) のみで
R の有理根候補 ±1,±3,±9 は全部非根 → **ρ₈ = t2 も無理数**
(K2689 の観測を認証で補強)。

ほかの窓外有理根 (すべて窓 t ∈ (5.027, 5.343) の外で無害):
P4: t=1, P6a: t=−1, P6b: t=1。

## §5 慣例開示

- 本 addendum の主張はすべて exact 記号計算 (BigInt 整数係数) による [PROVED]。
  float 値 (t の表示) は [OBSERVED] 参考値。
- 単調性 (各 h の窓内根の一意性) は親証明 (certify mono 7 本) に依存し、
  ここでは再証明しない (依存先: kit s8cert.js certify モード)。
- 決定性: tstar8.js は純関数的 (Date 以外に非決定源なし)。
