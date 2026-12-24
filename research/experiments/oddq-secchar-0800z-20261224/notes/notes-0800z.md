# 証明ノート: SEC-CHAR（secant half-bit の接線錨行列式による閉形式）— 0800z fastlane (2026-12-24)

前セッション（0630z、K3175 DECK-FACTOR）の残課題「secant側√Δ_c障害物」の解決。
接線側の構造（K3171 P5・K3175 CLASS-ELEM: deck→t値は「GF(q)平方根1個+有理演算」）
に対して、secant側のhalf-bit δ_{j,c}も同じ構造になることが示された:
**δ_{j,c} = χ(−1)·χ(det(Z₁, g_c))** — 類ごとの平方根は不要、必要な√は行の
s = √(A²+BC) のみ（接線錨 Z₁ = W−2sNu の計算と共有）。

## §0 記号と規約

- q は奇素数。K = GF(q²)、F = GF(q⁴) は odd-q norm model の実現体。
  点は F*/GF(q)* の元、類 c ∈ {0,…,q} は K*/GF(q)* の剰余類で
  ζ = g2^{q−1}（位数 q+1）、g_c = g2^c。
- チャート: x ∈ K を split(x) = (x₁, x₂)（x = x₁ + x₂·g2、x₁,x₂ ∈ GF(q)）で
  表し、**det(x,y) = x₁y₂ − x₂y₁** とする。モデルスクリプトの
  kdet_model = (xy^q − x^q y)/(g2−g2^q) は **この負**である
  （§4 注意）。本ノートはすべてチャート det で統一する。
- デッキ（asym rep line ℓ_j の正規化デッキ、cprime_chars 規約）:
  u0 = point_list[lp[0]]、v2 = v0_·inv(snorm)（snorm = m·inv(τ)·inv(τ_K)）、
  Nu = N(u0) = u0^{q²+1}、Nv = N(v2)、n = u0^{q²}v2 + u0·v2^{q²} ∈ K。
  A = −det(Nu,Nv)、B = det(Nv,n)、C = det(Nu,n) ∈ GF(q)。
- 行の s: s² = A² + BC。asym 行では s ∈ GF(q) が存在する
  （K3171/K3174 の非対称性判定と同じ √。s ∈ GF(q)\GF(q) は双璧行）。
- 類多項式: 点 x = r·u0 + s'·v2（r,s' ∈ GF(q)、斉次 (r:s')）の類は
  N(x) ∥ g_c ⟺ P_c(r,s') = α_c r² + β_c r s' + γ_c s'² = 0 で判定される。
  ここで α_c = det(Nu,g_c)、β_c = det(n,g_c)、γ_c = det(Nv,g_c) ∈ GF(q)
  （デッキ正規化により GF(q) に落ちる。検証済み）。
  N(r u0 + s' v2) = Nu r² + n r s' + Nv s'²（r,s' ∈ GF(q)、K 上の恒等式）。
- secant half-bit: 類 c が secant（P_c が GF(q) 上相異る2根をもつ）とき、
  2つの secant 点 x₁,x₂ のノルム乗数 y_k = N(x_k)/g_c ∈ GF(q)* に対し
  **δ_{j,c} := χ(y_k)**（well-defined: 系 HB で χ(y₁) = χ(y₂) が従う。
  モデルの half-bit（ラベル側 dl = ±1）と χ(y) の一致は数値検証済み、hb 全 PASS）。
- χ は GF(q) の平方指標、χ(−1) = (−1)^{(q−1)/2}。

## §1 補題 PLUECK（2次元Plücker恒等式）

**補題 (PLUECK).** 任意の u,v,w,z ∈ K²（チャートで det を取る）に対し
$$\det(u,v)\det(w,z) = \det(u,w)\det(v,z) - \det(u,z)\det(v,w).$$

証明: 2次元空間の交代形式のPlücker関係。u,v を基底とすると
w = det(w,v)/det(u,v)·u − det(w,u)/det(u,v)·v（Cramer）。
両辺と z の det を取り det(u,v)² を掛けて展開すればよい（1行）。∎

**系.** (Nu, Nv, n, g_c) に適用して
$$A\,\beta_c + C\,\gamma_c = B\,\alpha_c \qquad (\forall c).$$
（A·β = −det(Nu,Nv)det(n,g) = −[det(Nu,n)det(Nv,g) − det(Nu,g)det(Nv,n)]
= −Cγ − αB を移項。）検証: q ∈ {5,7,11,13,17,19} 全 rep 線全類で 0 失敗。

## §2 定理 TANSEC（接線錨の類多項式値の因数分解）

W := C·n + 2A·Nu、Z₁ := W − 2s·Nu、Z₂ := W + 2s·Nu とおく
（K3171 (P5): Z₁, Z₂ の類 c₁, c₂ が行 j の接線類対 τ_j であることは既知）。

**定理 (TANSEC).** C ≠ 0 のとき、任意の z ∈ K² に対し
$$\det(Z_1, z)\,\det(Z_2, z) = C^2\,\Delta_z, \qquad
\Delta_z := \det(n,z)^2 - 4\,\det(Nu,z)\,\det(Nv,z).$$
特に z = g_c とすると右辺は C²·Δ_c（類判別式）。

証明: det(Z_{1,2}, z) = det(W,z) ∓ 2s·det(Nu,z) = (Cβ_z + 2Aα_z) ∓ 2sα_z。
積 = (Cβ+2Aα)² − 4s²α² = C²β² + 4ACβα + 4A²α² − 4(A²+BC)α²
= C²β² + 4Cα(Aβ − Bα)（s² = A²+BC を使用）
= C²β² − 4C²αγ（PLUECK: Aβ − Bα = −Cγ）
= C²(β² − 4αγ) = C²Δ_z. ∎

**注意 (退化類 c₀).** c₀ := class(Nu)（α_{c₀} = 0）では Z₁ = Z₂ の
det 値は一致し、両辺 C²β_{c₀}² = C²Δ_{c₀} となる（Δ_{c₀} = β² − 0）。

**注意 (C = 0 行).** C = 0 ⟺ n ∥ Nu。n = λNu（λ ∈ GF(q)、数値確認済み。
λ = n/Nu の GF(q) 落ち込み）とすると β_c = λα_c（∀c）なので
$$\alpha_c\,\det(\lambda^2 Nu - 4Nv,\ g_c) = \alpha_c(\lambda^2\alpha_c - 4\gamma_c)
= \beta_c^2 - 4\alpha_c\gamma_c = \Delta_c \qquad (\forall c).$$
Z₁ = Nu、Z₂ = λ²Nu − 4Nv は K3173 (DEG)/K3175 (C=0系) の退化接線錨と一致。

**系 (EXTRA).** 類 c が exterior（P_c 既約）なら Δ_c 非平方。C ≠ 0 では
D₁D₂ = C²Δ_c より χ(D₁) = −χ(D₂)。C = 0 でも D₁D₂ = Δ_c より同じ。
**系 (TANG).** 類 c が tangent なら Δ_c = 0 より D₁D₂ = 0、即ち
det(Z₁,g_c) = 0 または det(Z₂,g_c) = 0（C ≠ 0）。
逆に Δ_c = 0 は tangent（重根）を特徴づける。

## §3 補題 VIETA（secant y値の対称関数、0500z S2 の確定）

α_c ≠ 0 の secant 類で、2根 r₁ ≠ r₂ ∈ GF(q)（P_c(r,1) = 0）、
y_k := N(r_k u0 + v2)/g_c とおく（s' = 1 のパラメータ化）。

**補題 (VIETA).**
$$y_1 + y_2 = -\frac{C\beta_c + 2A\alpha_c}{\alpha_c^2}, \qquad
y_1 y_2 = \frac{A^2 + BC}{\alpha_c^2} = \frac{s^2}{\alpha_c^2}.$$

証明: 4α²y(r)g_c = Nu(−β+e)² + 2αn(−β+e) + 4α²Nv（e := √Δ_c ∈ GF(q)*、
secant で Δ_c は非零平方）を e で整理すると
4α²y±g_c = R ± e·S、
R := Nu(β²+Δ) − 2αβ n + 4α² Nv、S := 2(α n − Nu β)。
- R ∥ g_c: det(R, g_c) = (β²+Δ)α − 2αβ² + 4α²γ = α(Δ−β²) + 4α²γ
  = −4α²γ + 4α²γ = 0。
- det(R, Nu) = 2αβC + 4Aα²、det(S, Nu) = −2αC より
  R = ρ g_c、S = σ g_c、ρ = −2(Cβ+2Aα)、σ = 2C
  （det(g_c, Nu) = −α で割る）。
よって 4α²(y₁+y₂)g_c = 2R = 2ρg_c、4α²y₁·4α²y₂·g_c² = R²−e²S² = (ρ²−Δσ²)g_c²。
ρ² − 4C²Δ = 4(Cβ+2Aα)² − 4C²(β²−4αγ) = 16α·C(Aβ + Cγ + A²α/C·…) を
丁寧にやると: (Cβ+2Aα)² − C²Δ = 4ACβα + 4A²α² + 4C²αγ
= 4α(A(Cβ + Cγ) + A²α) = 4α(C·Bα + A²α)（PLUECK）
= 4α²(A²+BC) = 4α²s²。
よって y₁y₂ = 16α²s²/(16α⁴) = s²/α²。∎

（0500z S2 の Vieta 主張の再導出・符号規約の確定。モデル点の y 値は
canon 正規化で点ごとに μ² 倍されるため、Vieta は s'=1 パラメータ化の
代数的 y 値に対して成立する。χ レベルは不変。）

## §4 主定理 SEC-CHAR（√Δ_c 障害物の除去）

**補題 (CHI-SQ、統一補題).** D₁, D₂ ∈ GF(q)* が χ(D₁) = χ(D₂) で
D₁ ≠ D₂ とする。u² = D₁、v² = D₂（u,v ∈ GF(q²)、任意の平方根の選択）とすると
$$\chi\big((u - v)^2\big) = \chi(D_1) = \chi(D_2), \qquad
\chi\big((u + v)^2\big) = \chi(D_1) = \chi(D_2).$$

証明: χ(D₁) = +1 のとき u,v ∈ GF(q) で (u∓v)² は平方。u = ±v なら
D₁ = D₂ に反し、u = −v も同様なので (u∓v)² は非零平方、χ = +1 = χ(D₁)。
χ(D₁) = −1 のとき u,v ∈ GF(q²)\GF(q) で u^q = −u =: 反不変（u^{q−1} = ±1 は
u² = D₁ ∈ GF(q) より (u^{q−1})² = D₁^{q−1} = 1、u ∉ GF(q) ゆえ −1）。
K の反不変元全体は1次元 GF(q) 空間 {t·h₀ : t ∈ GF(q)}（h₀² ∈ GF(q)*）。
u = t₁h₀、v = t₂h₀ とすると u ∓ v = (t₁ ∓ t₂)h₀、(u∓v)² = (t₁∓t₂)²h₀² ∈ GF(q)*、
χ((u∓v)²) = χ(h₀²)。一方 D₁ = t₁²h₀² より χ(D₁) = χ(h₀²)。両者一致。∎

**定理 (SEC-CHAR、主結果).** asym rep line ℓ_j（C ≠ 0）の secant 類 c
（α_c ≠ 0、Δ_c 非零平方）に対し
$$\boxed{\ \delta_{j,c} = \chi(-1)\cdot\chi\big(\det(Z_1, g_c)\big)
= \chi(-1)\cdot\chi\big(\det(Z_2, g_c)\big)\ }$$

証明: §3 の展開で y± = (ρ ± eσ)/(4α²) = −(Cβ+2Aα ∓ C√Δ)/(2α²)。
TANSEC で D₁D₂ = C²Δ より
√D₁ ∓ √D₂ の平方 = D₁ + D₂ ∓ 2√(D₁D₂) = 2(Cβ+2Aα) ∓ 2C√Δ なので
$$y_\pm = -\frac{(\sqrt{D_1} \mp \sqrt{D_2})^2}{4\alpha^2}.$$
（分子は GF(q) 値: (√D₁∓√D₂)² = 2(Cβ+2Aα) ∓ 2C√Δ ∈ GF(q)。）
ゆえ χ(y±) = χ(−1)·χ((√D₁∓√D₂)²)（4α² は平方）。
secant では χ(D₁D₂) = χ(C²Δ) = χ(Δ) = +1 で χ(D₁) = χ(D₂)、
また D₁ ≠ D₂（等しければ 4sα = 0、s ≠ 0 は y₁y₂ = s²/α² ≠ 0 から）
なので CHI-SQ が適用できて χ((√D₁∓√D₂)²) = χ(D₁) = χ(D₂)。
ゆえに χ(y₊) = χ(y₋) = χ(−1)χ(D₁) = χ(−1)χ(D₂)。∎

**系 (HB).** 同一 secant 類の両 secant 点の half-bit は一致する
（χ(y₊) = χ(y₋) が証明の副産物）。これまで数値的にのみ確認されていた
HB（half-bit consistency）が secant 類では証明された。

**系 (退化類 c₀、α = 0・C ≠ 0).** c₀ = class(Nu) が secant のとき
（P_{c₀} = s'(βr + γs') で β ≠ 0）、secant 点は u0（(1:0) 根）と
−(γ/β)u0 + v2 で
$$y_1 = -C/\beta_{c_0}, \qquad y_2 = -s^2/(C\beta_{c_0}), \qquad
\delta = \chi(-1)\,\chi(C\beta_{c_0}) = \chi(-1)\,\chi(D_1) = \chi(-1)\,\chi(D_2).$$
（D₁ = D₂ = Cβ_{c₀}（α_{c₀} = 0）。y₁: C = det(Nu,n) = y₁·det(g_{c₀},n)
= −y₁β。y₂: X₂ := γ²Nu − γβn + β²Nv ∥ g_{c₀}（det(X₂,g_{c₀}) = 0）、
det(X₂,n) = γ²C + β²B = −y₂β³·…、C(γ²C+β²B) = β²s²（PLUECK の α=0 特殊
Cγ = −Aβ と s² = A²+BC から）より y₂ = −s²/(Cβ)。χ(y₂) = χ(−1)χ(Cβ)
（χ(s²) = 1、s ≠ 0 は y₂ ≠ 0 から）。）

**系 (C = 0 行).** C = 0 行の secant 類はすべて α_c ≠ 0（c₀ は
P_{c₀} = γs'² で tangent）で
$$y_1 = y_2 = -A/\alpha_c, \qquad \delta = \chi(-A/\alpha_c).$$
（β_c = λα_c（n = λNu）より y₁ − y₂ = Nu(r₁−r₂)(r₁+r₂+λ)/g_c = 0
（r₁+r₂ = −β/α = −λ）、和は VIETA で 2y = −2A/α。）

**注意（規約の符号）.** モデルスクリプトの kdet_model = (xy^q − x^q y)/(g2−g2^q)
= −det_チャート なので、モデル規約で書くと
δ = χ(kdet_model(Z₁, g_c))（χ(−1) 因子が消える）。q ≡ 1 (mod 4) では
χ(−1) = +1 で両規約は一致する（q = 5,13,17 の検証がこれを拾う）。

## §5 意義と接続

1. **√Δ_c 障害物の除去**: secant half-bit の計算に類ごとの平方根 √Δ_c が
   不要になった。必要な √ は行の s = √(A²+BC) のみで、接線錨 Z₁, Z₂
   （K3171 P5）および deck→t 値（K3175 CLASS-ELEM）と共有。
   接線側・secant 側ともに「行あたり GF(q) 平方根 1 個 + 有理演算」で
   deck から計算可能になった。
2. **E 行列への帰結（route note、本項目では未証明）**: 錨の類を
   c₁ = class(Z₁) = class(W−2sNu)、乗数 λ₁（Z₁ = λ₁ g_{c₁}）とすると、
   det(g_a, g_b) = g2^{a+b}(ζ^a−ζ^b)/(g2−g2^q) 公式により
   δ_{j,c} = χ(−1)χ(λ₁)·χ(det(g_{c₁}, g_c)) と書ける。既知の
   E[j][P] 分解（U1 ルート）に行因子 χ(λ₁(j)) が現れる場合、
   G = E^T E では χ(λ₁)² = 1 でキャンセルし、G が class-geometric な
   文字和になる可能性がある。これは次回の検証課題（§6）。
3. **λ₁λ₂ = C²κ_j（接線錨乗数積）**: TANSEC を使うと
   λ₁λ₂·det(g_{c₁},g_c)·det(g_{c₂},g_c) = C²Δ_c（∀c）なので
   κ_j := Δ_c/(det(g_{c₁},g_c)det(g_{c₂},g_c)) は c 非依存で
   λ₁λ₂ = C²κ_j。c 非依存性は TANSEC の別言い換え（K3174 PN の
   Δ_c 閉形式との接続が次の課題）。

## §6 検証状況と残課題

検証（verify_secchar.py、独立実装・証明の一部ではない）:
q ∈ {5,7,11,13,17,19} の全 asym rep 線 39 本（うち C=0 行 9 本）× 全類。
PLUECK 582 / TANSEC 458 / TANSEC-DEG 124 / SEC-CHAR 169 / SEC-CHAR-deg 30 /
SEC-CHAR-C0 53 / VIETA 169 / EXTRA 252 / HB 252 / TANG 78、失敗 0。
チャート det とモデル kdet の符号関係は deckchk（A,B,C の2実装照合、
39/39）で固定。境界ケース（退化類 c₀・C=0 行）を含む。

残課題（次回):
(a) E[j][P] = χ(−1)χ(λ₁(j))·χ(det(g_{i₁(j)},g_{c_P(j)}))·u_P^{[sel]} 分解の
    検証と G の class-geometric 文字和化（U1 ルート）。
(b) κ_j の閉形式（K3174 PN の Δ_c = γ_q η^c(t−…) との合成）。
(c) q = 59 (h=30, 3|h) 抽出による dim ker B の 3|h テスト 6 例目。
(d) ker B 零和 3 分割の t 空間構造。
