# PROOF.md — K1440: regular secant chart における max_u(t) の閉形式

設定は K1437/K1439 と同一: PG(2,q), q 偶数, hyperoval H, チャート直線 ℓ∞,
hinf = |H∩ℓ∞| ∈ {0,2}, S ⊆ H∖ℓ∞, |S| = t,
u(S) = ℓ∞ の q+1 方向のうち S の secant が覆わない方向数。
max_u(t) := max{|u(S)| : S ⊆ H∖ℓ∞, |S| = t}。

## T1 (還元補題・全称 [PROVEN])

**主張.** regular hyperoval (conic ∪ nucleus) を正規形
H = {(t², t, 1) : t ∈ GF(q)} ∪ {(1,0,0), (0,1,0)},
チャート ℓ∞ = {z = 0} (secant, hinf = 2) で取るとき、
アフィン点は t ∈ GF(q) でパラメトライズされ、
S ↔ T ⊆ GF(q) (T = S のパラメータ集合) に対し

  u(S) = q + 2 − |T + T|,   T + T = {a + b : a, b ∈ T} (GF(q) の加法 = F₂^h)。

**証明.** 2 点 (a², a), (b², b) (a ≠ b) を通る直線の方向。
dy = a + b, dx = a² + b² = (a + b)² (char 2)。dx ≠ 0 なので方向は斜率
dy/dx = (a+b)/(a+b)² = 1/(a+b) で決まり、これは a + b ∈ GF(q)* の全単射
像 (s ↦ 1/s は GF(q)* の置換)。よって S の secant が覆う方向の集合は
{1/(a+b) : a, b ∈ T, a ≠ b} で、その個数は |(T+T)∖{0}| = |T+T| − 1
(a + b = 0 ⟺ a = b なので 0 ∈ T+T は a = a の自明和のみ)。
u(S) = (q+1) − (|T+T| − 1)。∎

垂直方向・水平方向は決して決定されない ((a²,a) は x 座標も y 座標も
パラメータの全単射像なので 2 点が dx = 0 または dy = 0 を共有しない)。
これは hinf = 2 (H∩ℓ∞ = {(1,0,0),(0,1,0)}) と整合する。

## T2 (F₂^h の最小 sumset・全称 [PROVEN])

**主張.** h ≥ 1, 1 ≤ t ≤ 2^h に対し

  min{|T+T| : T ⊆ F₂^h, |T| = t} = 2^⌈log₂ t⌉   (t = 1 のとき 1)。

**構成 (上界).** t = 2^k なら T = F₂^k 部分 (AIN F₂^h) で |T+T| = t。
t > 2^k (k = ⌊log₂ t⌋, r = t − 2^k ∈ [1, 2^k]) なら
T = A ∪ (x + B), A = span(e₁..e_k) (2^k 点), B ⊆ A, |B| = r, x ∉ A。
char 2 で (x+B)+(x+B) = B+B ⊆ A, A+(x+B) = x+A+B = x+A より
T+T = A ∪ (x+A), |T+T| = 2^{k+1} = 2^⌈log₂ t⌉。

**下界 (Kneser 帰納法).** h に関する帰納法。T ⊆ F₂^h, |T| = t ≥ 2,
U = T+T とする。f(t) := 2^⌈log₂ t⌉。
(i) U = 全空間: |U| = 2^h ≥ f(t) (t ≤ 2^h)。
(ii) H := Stab(U) = {g : U + g = U} が自明:
  Kneser の定理より |U| ≥ 2|T| − |H| = 2t − 1 ≥ f(t)
  (t = 2^k なら f(t) = t ≤ 2t−1; t ≠ 2^k なら f(t) ≤ 2t − 2 < 2t − 1)。
(iii) H が非自明かつ真部分群: 商群 Ḡ = F₂^h/H (次元 < h), Ū = U/H,
  T̄ = (T+H)/H。此のとき Ū = T̄+T̄ (U = T+T の像で両側包含)、
  Stab(Ū) = {0} (H は U の完全 stabilizer)。T̄ の各ファイバーは高々 |H| 点
  なので t ≤ |H|·|T̄|。
  (iii-a) |T̄| ≥ 2: Kneser より |Ū| ≥ 2|T̄| − 1。よって
    |U| = |H||Ū| ≥ |H|(2|T̄|−1) ≥ |H|·2^⌈log₂|T̄|⌉ ≥ 2^⌈log₂(|H||T̄|)⌉ ≥ f(t)
    (最後から 2 番目の不等式は 2c−1 ≥ 2^⌈log₂ c⌉ (c ≥ 2)、
    f の単調性と t ≤ |H||T̄| を使用)。
  (iii-b) |T̄| = 1: T は H の単一 coset x+H に含まれ、
    U = (T−x)+(T−x) ⊆ H。T−x ⊆ H ≅ F₂^{dim H}, dim H < h なので
    帰納法より |U| ≥ f(t)。∎

(Kneser の定理: 有限アーベル群で |A+B| ≥ |A+H| + |B+H| − |H|,
H = Stab(A+B)。標準的な結果として引用する。T2 は文献上古典的・folklore
である可能性があり、新規性は主張しない。)

## C1 (閉形式・系 [PROVEN])

**主張.** regular hyperoval × secant chart (hinf = 2) に対し

  max_u(t) = q + 2 − 2^⌈log₂ t⌉   (1 ≤ t ≤ q)。

**証明.** T1 の還元で max_u(t) = q + 2 − min{|T+T| : |T| = t}、
T2 で min = 2^⌈log₂ t⌉。∎

## 帰結

- **C2 (相転移の完全な記述).** この設定で u(S) > hinf = 2 は可能 ⟺ t ≤ q/2。
  t ≥ q/2+1 では全 S が u = 2 (K1439 T6 の hinf=2 側を max レベルで回収)。
- **C3 (t₀ での最適値).** t₀ = q/2 で max_u = q + 2 − q/2 = q/2 + 2。
  q=16 で 10 — K1439 witness (u=10) は t₀ での最大値そのものであった。
- **C4 (連続性).** 閉形式は T6 領域 (t ≥ q/2+1) まで連続的に延び、
  max_u(t) = 2 ⟺ 2^⌈log₂ t⌉ = q ⟺ q/2 < t ≤ q。
- q=8: 9, 8, 6, 6, 2, 2, 2, 2 / q=16: 17, 16, 14, 14, 10, 10, 10, 10, 2… /
  q=32 (t≤7): 33, 32, 30, 30, 26, 26, 26 — 全て実測と一致 [EXHAUSTIVE]。

## 有限検証 [EXHAUSTIVE] (本 kit)

- 正規形パラメータ分解を機械解決し (normPoint 後の座標 (1, 1/t, 1/t²) から
  t を逆写像)、**T1 還元を q=4 (15), q=8 (255), q=16 (65,535) の全非空部分
  集合で直接検査 (0 不一致)**、q=32 は t ≤ 7 の各最大 witness で検査。
- max_u 表: q=4, 8, 16 secant は全部分集合列挙、q=32 secant は t ≤ 7 の
  全組合せ (C(32,7) = 3,365,856)。閉形式と全セル一致。
- T2: h=2,3,4 は 0 ∈ T として全列挙 (2^15 = 32,768 @ h=4)、
  h=5 は t ≤ 8 (C(31,7) = 2,629,575)。全て 2^⌈log₂ t⌉。
  構成 A ∪ (x+B) は F₂^4, F₂^5 の全 t で閉形式を達成 (機械検証)。
- **V7 較正**: K1439 出版 probe の 8 パートの max_u 表を本 probe が完全再現。
- 独立 Python 検証器 (桁ごと多項式環 GF・別ジオメトリ実装・frozenset sumset):
  **36 checks ALL_OK**。

## 新規観察 (有限・主張はデータのみ)

1. **閉形式は hyperoval 依存**: Lunelli-Sce (非正則) secant chart は
   t=7,8 で max_u = 6 (regular/monomial8 は 10)。monomial8 (σ=8) は
   regular と全チャートで表が一致 (projective 同値と整合)。
   max_u 表は (hyperoval, chart) の projective 不変量として利用可能。
2. **external chart (hinf=0) は別構造**: regular でも
   q=8 external は t ≤ 5 で secant と同じ値 (10−2^⌈log₂ t⌉) を取るが
   t ≥ 6 で 0、q=16 external は t=4 で 12 (secant は 14)。
   q=16 external の t ≥ 3 で min(q+1, 2(t₀+1−t)) が成立するが
   q=8/q=4 では成立しない (K1439 の観察と同様の q 依存性)。
   external chart の一般式は未解決 (開放事項へ)。
3. external chart では hinf=0 ゆえ u=0 (全方向決定) が t = t₀+1 で
   すでに達成されうる (q=4: t=4, q=8: t=6, q=16: t=10, 全 [EXHAUSTIVE])。

## 限界・開放事項

- C1 は regular (conic ∪ nucleus) × secant chart に限る。
  一般 hyperoval / external chart への拡張は未解決。非正則 hyperoval
  (LS) では閉形式が偽 (t=7,8 で 6 < 10)。
- T2 の等号の場合の分類 (どの T が 2^⌈log₂ t⌉ を達成するか) は本項目では
  扱わない。構成は達成性の証拠。
- q=32 secant は t ≤ 7 の全列挙のみ (t ≥ 8 は C1 の証明が全称を担保)。
- T2 は Kneser に基づく標準的結果の可能性があり、文献新規性は主張しない。
- 標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は
  全時点 UNKNOWN・verdict 不消費 (本成果は有限幾何 bookkeeping のみ)。

## 開発バグ開示

1. probe 初版: 正規形検査で normPoint 後の座標を生座標 (t², t, 1) と
   誤比較して q=4 で例外 (normPoint は x≠0 を 1 に正規化する)。
   パラメータの機械逆写像に修正。
2. verifier 初版: 比較リストに q4-regular-external を 2 重登録し、
   先頭誤エントリが secant チャートを検査して FAIL。リスト整列で修正。
