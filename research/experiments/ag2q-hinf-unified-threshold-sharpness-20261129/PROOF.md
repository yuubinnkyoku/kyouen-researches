# PROOF.md — K1439: 統一閾値定理 T6 と構成的シャープネス T7

設定は K1437 T2 と同一: PG(2,q), q 偶数。hyperoval H = (q+2)-arc
(各 PG 直線は H と 0 or 2 点で交わる)。チャート直線 ℓ∞、
hinf = |H∩ℓ∞| ∈ {0,2} (H は arc なので任意の直線との交点数は偶数、
特に ℓ∞∩H は 0/2/q+2 以外ありえず、ℓ∞ が H の secant なら 2、
external なら 0)。S ⊆ H∖ℓ∞ (アフィン側の H 点), |S| = t。
u(S) = ℓ∞ の (q+1) 方向のうち S の secant が覆わない方向数。
K1437 T2 (part (1)) より H∩ℓ∞ の方向はつねに未決定なので u(S) ≥ hinf。

## T6 (統一閾値定理・全称)

**主張.** 任意の偶数 q ≥ 4、hyperoval H、チャート ℓ∞、S ⊆ H∖ℓ∞ に対し

  u(S) = hinf が成り立つのは t ≥ (q+2−hinf)/2 + 1 を仮定すれば十分。

すなわち hinf=0 では t ≥ q/2+2 (K1437 T2 を回収)、**hinf=2 では
t ≥ q/2+1 でよい (K1437 T2 の仮定を hinf=2 において 1 だけ改善)**。

**証明.** d ∈ ℓ∞, d ∉ H (d ∉ H∩ℓ∞ ⟺ d ∉ H) を固定する。
d 方向のアフィン直線のうち H を含むものを数える。
p ∈ H∖ℓ∞ を任意にとると p を通る d 方向の直線 ℓ は H と 0 or 2 点で
交わるが p ∈ ℓ∩H なので |ℓ∩H| = 2。他方は ℓ∩ℓ∞ = {d} ∉ H なので
もう 1 点はアフィン。よって d 方向のアフィン secant は H∖ℓ∞ の
(q+2−hinf) 点を 2 点ずつ丁度分割する (各点はちょうど 1 本の d 方向線に
載り、それは secant)。secant の本数は (q+2−hinf)/2。

d が未決定 ⟺ S の secant で d 方向のものが存在しない ⟺ 各 secant が
S を高々 1 点含む (非 secant の d 方向線は H を含まないので S を含まない)
⟸ t ≤ (q+2−hinf)/2。

対偶: t ≥ (q+2−hinf)/2 + 1 なら鳩の巣によりある secant が S を
2 点含み、d は決定される。全ての d ∉ H が決定されると
u(S) = |H∩ℓ∞| = hinf。∎

## T7 (シャープネス構成・全称)

**主張.** t₀ := (q+2−hinf)/2 とし、d* ∈ ℓ∞∖H を任意にとる。
d* 方向の (q+2−hinf)/2 本のアフィン secant (H∖ℓ∞ を 2 点ずつ分割)
の各々から 1 点ずつ選んだ集合 S は cap で |S| = t₀ かつ u(S) ≥ hinf+1。

**証明.** S ⊆ H なので cap (arc の部分集合)。d* 方向の secant は
各々 S をちょうど 1 点含み、非 secant は S を含まないので d* は未決定。
H∩ℓ∞ の hinf 方向も未決定 (K1437 T2 part (1))。よって
u(S) ≥ hinf + 1 > hinf。∎

- hinf=0: t₀ = q/2+1 は K1438 T5 の再現 (独立再構成)。
- **hinf=2: t₀ = q/2 で u ≥ 3 が常に構成可能 — K1438 残務 2 (hinf=2 側の
  対応する最適性) を閉鎖。T6 と T7 を合わせ、hinf=2 に対する T2 型の
  閾値 t ≥ q/2+1 は改善不能。**

注意 (u の値の正確な読み): 実測の witness u は hinf+1 より大きくなりうる
(q=16 secant chart で regular は u=10、LS は u=4)。T7 は下界の構成であり、
t ≤ t₀ での u の最大値の一般式は本項目では主張しない (下の限界参照)。

## 帰結 (K1437/K1438 との接続)

- K1437 T2 の証明は hinf を固定せず (q+2−hinf)/2 ≤ q/2+1 を使っていたため
  t ≥ q/2+2 を必要とした。T6 は同じ論証を hinf 別に丁度実行したものであり、
  T2 は T6 の hinf=0 側の系。
- K1438 T5 は T7 の hinf=0 側。よって K1438 残務「hinf=2 の場合の対応する
  最適性」は T6+T7 (hinf=2) で閉鎖。
- K1435 の q=8 観測「t ≥ 6 で u = |H∩ℓ∞|」は T6 で hinf=2 では t ≥ 5、
  hinf=0 では t ≥ 6 に精密化される。実験で q=8 secant chart の全
  t=5 部分 (56 subset) が u=2 を確認済み。

## 有限検証 (EXHAUSTIVE・本 kit)

全 8 パート (q=8: regular × 2 chart、q=16: regular / monomial σ=8 /
Lunelli-Sce × 2 chart) で H∖ℓ∞ の**全部分集合**を列挙し
(t ≤ 18, 総 255 + 1023 + 4×(65535 + 262143) = 1,312,234 subset):

- T6: t ≥ threshold の全 subset で u = hinf (違反 0)。part 別 threshold:
  hinf=2 → q/2+1, hinf=0 → q/2+2。
- T7: t = t₀ での違反 (u > hinf) subset 数: q8-secant 70 ( = C(8,4) 全部)、
  q8-external 198、q16 regular-secant 2,790 / external 8,432、
  q16 monomial8-secant 2,790 / external 8,432 (regular と一致 = Frobenius³∘
  座標交換で projective 同値であることと整合)、
  **q16 Lunelli-Sce-secant 3,462 / external 8,264 (非正則 hyperoval でも
  T6/T7 成立、しかも統計は regular と異なり独立した確認)**。
- K1438 の q=16 標本観測 (hinf=0 混合で t=9 違反率 9.05%, t=8 max u=4) と
  整合: hinf=0 chart の完全列挙で t=9 違反 8,432/48,620 = 17.3% (regular・
  monomial8)、8,264/48,620 = 17.0% (LS)、t=8 max u = 4。

## hyperoval の取り扱い

- regular: {(t², t, 1)} ∪ {(1,0,0), (0,1,0)} (conic xz=y² と nucleus)。
  secant chart z=0 は H∩ℓ∞ = {(1,0,0),(0,1,0)} で hinf=2。external chart は
  全直線から機械選択 (最初に現れた external line)。
- monomial σ=8: {(t⁸, t, 1)} ∪ {(1,0,0),(0,1,0)}。GF(16) では
  Frobenius³ (x→x⁸) は conic xz=y² を保つ semilinear collineation を
  与えるため regular と projective 同値 ((t,t⁸) は xz=y² 上: x·1=t,
  y²=t¹⁶=t)。円錐テスト (conic 最大交点 17) でも regular。同型の統計値は
  この同値性の機械確認として機能する。
- Lunelli-Sce (PG(2,16) の唯一の非正則 hyperoval class — O'Keefe–Penttila–Royle
  による分類、Wikipedia "Oval (projective plane)" の記述に依存した文献事実
  (計画段階の導きとして使用、実験事実としては本 kit の機械検査のみを使用)):
  Brown (intensive course) の形 f(x)=x¹²+x¹⁰+η¹¹x⁸+x⁶+η²x⁴+η⁹x²
  (η⁴=η+1)、曲線 {(t, f(t), 1)} ∪ {(1,0,0),(0,1,0)}。D(f) の正確な
  慣習 (曲線形 × 2 extra point の 12 候補) は機械検証で解決 (これだけが
  18 点 hyperoval)。**非正則性は機械証明: どの円錐も H と最大 8 点しか
  共有しない (regular ⟺ 17)。**

## 限界・開放

- t ≤ t₀ での max_u(t) の一般式は未解決。実測 (q=16): hinf=0 chart では
  max_u(t) = min(q+1, 2(t₀+1−t)) が t ≥ 3 で観測されるが、q=8 の t=4 で
  反例気味のずれ (max 6 vs 2(6−4)=4) があり単純式ではなく、主張しない。
- q ≥ 32 の完全列挙は 2^(q+2) で実行不能。T6/T7 は全称証明なので不要だが、
  大 q での LS 以外の非正則 hyperoval (Subiaco/Adelaide 等) に対する
  witness 検証は未実施。
- monomial 形 {(t^a,t^b,1)}∪{(1,0,0),(0,1,0)} の q=16 全候補
  (24 組が hyperoval) はすべて円錐テストで regular。この観察の一般 q
  版 (Glynn の monomial 分類との関係) は未調査。
- 標準 11×11 空盤・19 roots・二石root {60,27}・第三手 {100,108}・S2・
  全 closure class は全時点 UNKNOWN・verdict 不消費 (本成果は有限幾何の
  bookkeeping のみ)。

## 開示 (開発バグ・経緯)

1. monomial hyperoval の初版を {(t,t^σ,1)}∪{(0,0,1),(1,0,0)} として実装し
   hyperoval 検査が失敗。σ=2,4,8 × 3 extra 組の 12 候補を機械検査し
   {(t^σ,t,1)}∪{(1,0,0),(0,1,0)} (σ=2,8 のみ成功) に修正。σ=4 の失敗は
   gcd(2,4)≠1 と整合。
2. T7 witness 構成の初版で line key に非正規化の三重句を使い、同一直線が
   スカラー倍違いで別 key になり witness が空退化 (u=q+1 という不可能値で
   発覚)。正規化 key に修正。sweep 本体 (histogram) は無影響。
3. LS の D(f) 慣習を 4 曲線形 × 3 extra 組 = 12 候補で機械解決
   (「ii: (t,f(t),1) + (1,0,0),(0,1,0)」のみ hyperoval)。
4. 実行順序の開示: 本実験は決定的 (乱数・seed 不使用、SEED=73003 は
   規約継続の名目のみ) であり、公式出力は宣言 push に先行して取得済み
   (K1437/K1438 と同じ開示形式)。
