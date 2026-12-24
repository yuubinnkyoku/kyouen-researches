# 証明ノート: ANCHOR-INVARIANTS — ANCHOR-SWAP 存在部の証明・C2b の不変量簡約・S2-LAW — 1330z fastlane (2026-12-24)

K3181 ANCHOR-TRANSFER バンドルの残課題 §8-1（ANCHOR-SWAP の証明）に対して、
存在部を証明し、不変量積 χ(κ₁κ₂) = −1（C2b）を「行の不変量 s, t の χ-恒等式」
まで簡約した。さらに、行の2大不変量 s² = A²+BC と t を結ぶ普遍代数恒等式
S2-LAW（s² = α_q t² + β_q）を発見・検証した。記号・規約は全て 1100z
（K3181、notes-1100z.md §0）に従う: K = GF(q²)、F = GF(q⁴)、
kdet(x,y) = (x^q y − x y^q)/(g2 − g2^q) ∈ GF(q)（split 座標で GF(q)-双線形・
交代的）、g_c = g2^c、ncls = q+1、h = (q+1)/2、η = g2^{q+1} ∈ GF(q)*
（χ(η) = −1、τ_K² = η、τ_K^q = −τ_K）、chN = χ(−1)。

## 成果と status 一覧

| ID | 主張 | status |
|----|------|--------|
| PHI-EQV | ANCHOR-SWAP の存在部（κ_i ∈ GF(q)*）⟺ クラスシフト cls(Y_i^{ρa}) = cls(Y_{σ(i)}^a)+h | **proved**（初等） |
| C2-EXIST | κ_i(a) ∈ GF(q)* の存在 | **proved**（PHI-EQV + ρ のペアレベル定義 + F1/F2; F1/F2 は census 事実、q≤23 検証済み） |
| D-FORM | kdet(Y₁,Y₂) = −4sC² (C≠0) / 4A³ (C=0) | **proved**（初等）+ 検証 51/51 |
| KAP-PROD | κ₁κ₂ = −(−1)^{flip}·det^{ρa}/(η·det^a) | **proved**（C2 から; C2-EXIST 経由で mod F1/F2）+ 検証 51/51 |
| S-CHI | C2b ⟺ χ(det^a·det^{ρa}) = +1 (crossed) / chN (parallel) | **proved**（KAP-PROD から） |
| T-NEG | t_{ρa} = −t_a | **proved**（θ^h = −1 + クラスシフト; t(c) 閉形式は 0500z に依存）+ 検証 51/51 |
| FIXED-CHAR | ρa = a ⟹ 2τ_a ≡ d−h (mod ncls)、fixed 行は crossed、κ₁κ₂ = η^{-1}、t_a = 0 | **proved** + 検証 3/3 |
| S2-LAW | s² = A²+BC = α_q·t_a² + β_q、χ(α_q) = −1、χ(β_q) = chN | **verified**（51 行 + 416 乱数対、0 失敗; 普遍性確認済み、証明は open） |
| S-SIGN | s_{ρa} = s_a（値として） | S2-LAW + T-NEG から **derived**（sqrt 規約が一意なら）+ 検証 51/51 |
| C2B-NN | C2b は C≠0–C≠0 ペアで自動成立 | S2-LAW + S-SIGN + S-CHI から **derived**（q≡3 mod 4 では σ=swap も強制） |
| TAU0-C0 | tau=0 行は C=0 | verified 7/7 |
| PAR-MIX | parallel は混合ペア（C=0, C≠0）のみに出現; C≠0–C≠0 ペアは全て crossed | verified 43+4/43+4 |

## §1 PHI-EQV（存在部とクラスシフトの同値; proved）

**定義.** φ: K* → μ_{q+1}, φ(y) := y^q/y。（φ(y)^{q+1} = y^{q²−1}/y^{q+1} = 1
なので φ(y) ∈ μ_{q+1} = ⟨θ⟩, θ := g2^{q−1}。）

**補題.** (i) φ(κy) = φ(y)（κ ∈ GF(q)*）。
(ii) cls(y) = c（y ∈ GF(q)*·g_c）⟺ φ(y) = θ^c。特に φ は類の全単射。
(iii) φ(τ_K·y) = φ(τ_K)φ(y) = −φ(y)、なぜなら φ(τ_K) = τ_K^{q−1} = −1
（τ_K^q = −τ_K）。θ^h = θ^{(q+1)/2} = −1（μ_{q+1} の唯一の 2 位数 = −1）。

**定理 (PHI-EQV).** z, y ∈ K* に対し
  z = κ·τ_K·y となる κ ∈ GF(q)* が存在する ⟺ cls(z) = cls(y) + h (mod ncls)。

**証明.** (⟹): cls(τ_Ky) = cls(y)+h（τ_K = g2^h）で GF(q)* 倍は類を不変。
(⟸): cls(z) = cls(y)+h ⟹ φ(z) = θ^{cls(y)+h} = θ^h·φ(y) = −φ(y) =
φ(τ_Ky) ⟹ w := z/(τ_Ky) は φ(w) = 1 ⟹ w^q = w ⟹ w ∈ GF(q)*。∎

**系.** ANCHOR-SWAP の「κ_i ∈ GF(q)* が存在する」部分は、K レベルの情報を
1ビットも超えて持たない: 情報内容はクラスシフトそのもの。

## §2 C2-EXIST（存在部の証明; proved mod F1/F2）

**模型の事実（F1, F2）。**
- (F1) asym 行 a ↦ 接線ペア τ_a（= pair_of[接線類]）は全単射
  （#rows = #pairs = (q+1)/2、row_by_tau の衝突なし）。
- (F2) 行 a の接線類はちょうどペア τ_a の2類 {τ_a, d−τ_a}（n_tang = 2、
  両方が接線類）。UNIF-HALFBIT（K3181 §1、全ケース proved）により
  {cls(Y₁^a), cls(Y₂^a)} = 接線類の組。
- (F1), (F2) とも q = 5..23 の 51 行で機械検証（check_anchor_invariants.py
  の f1_collisions / biject / F2 チェック、0 失敗）。

**補題（ペアのシフト）。** ペア P の2類は {P, d−P}。s(P) = min((P+h) mod ncls,
(d−P−h) mod ncls) とおくと、ペア s(P) の2類は {c+h mod ncls : c ∈ {P, d−P}}
に等しい。なぜなら 2h = ncls ≡ 0 (mod ncls) より
{(P+h) mod ncls, (d−P−h) mod ncls} = {(P+h) mod ncls, (d−P+h) mod ncls}。∎

**定理 (C2-EXIST).** ρa :=「接線ペアが s(τ_a) の行」（F1 により well-defined）
とするとき、各行 a に σ(a) ∈ {id, swap} と κ₁(a), κ₂(a) ∈ GF(q)* が存在して
Y_i^{ρa} = κ_i·τ_K·Y_{σ(i)}^a（i = 1,2）。

**証明.** (F2) と補題より、行 ρa の接線類の組は
{c+h : c ∈ 行 a の接線類} = {cls(Y₁^a)+h, cls(Y₂^a)+h}。
UNIF-HALFBIT により行 ρa の接線類の組 = {cls(Y₁^{ρa}), cls(Y₂^{ρa})}。
det(Y₁^a, Y₂^a) ≠ 0（§3、または n_tang=2）により cls(Y₁^a) ≠ cls(Y₂^a)
なので、σ(a) := 行 a 側の類と行 ρa 側の類の一致で定まる置換として
cls(Y_i^{ρa}) = cls(Y_{σ(i)}^a) + h（i = 1,2）。PHI-EQV により κ_i ∈ GF(q)*
が存在。∎

（注意: parallel（σ = id）が τ_K ∈ GF(q)* を強制して矛盾する、という
ρ-不動行の議論は 1100z §2 の通り。ρ-不動行では類シフトがペア内の
2類を交換するため σ = swap が強制される、というのが本証明での見方。）

## §3 D-FORM（アンカー行列式の明示公式; proved）

**定理.** C ≠ 0 行（W := Cn + 2A·Nu、Y₁ = W − 2sNu、Y₂ = W + 2sNu）:
  kdet(Y₁, Y₂) = −4s·C²。
C = 0 行（Y₁ = A·Nu、Y₂ = A(λ²Nu − 4Nv)、n = λNu）:
  kdet(Y₁, Y₂) = 4A³。

**証明.** kdet は split 座標で GF(q)-双線形・交代式。s, C, A ∈ GF(q)。
C≠0: kdet(W−2sNu, W+2sNu) = 2s·kdet(W,Nu) + 2s·kdet(W,Nu) = 4s·kdet(Cn+2ANu, Nu)
= 4s·C·kdet(n, Nu) = 4s·C·(−C) = −4sC²。
C=0: kdet(ANu, A(λ²Nu−4Nv)) = A²·kdet(Nu, λ²Nu−4Nv) = −4A²·kdet(Nu,Nv) = 4A³。∎

検証: 51/51 行（D-FORM bad = 0、q = 5..23）。

## §4 KAP-PROD（不変量積の明示公式; proved from C2）

**定理.** det^a := kdet(Y₁^a, Y₂^a) とおくと
  det^{ρa} = κ₁κ₂·(−η)·(−1)^{flip(a)}·det^a、すなわち
  **κ₁κ₂ = −(−1)^{flip}·det^{ρa}/(η·det^a)**
（flip = [σ(a) = swap]）。特に ρ-不動行（flip=1, det^{ρa} = det^a）では
κ₁κ₂ = η^{-1}。

**証明.** 随伴恒等式 kdet(μx, y) = kdet(x, μ^q y)（μ ∈ K）より
kdet(τ_Kx, τ_Ky) = kdet(x, τ_K^q·τ_K·y) = kdet(x, −η·y) = −η·kdet(x,y)。
ANCHOR-SWAP で Y_i^{ρa} を代入し、κ_i ∈ GF(q)* は双線形性で外に出すと
det^{ρa} = κ₁κ₂·(−η)·kdet(Y_{σ(1)}, Y_{σ(2)}) = κ₁κ₂·(−η)·(−1)^{flip}·det^a。∎

検証: 51/51 行（KAP-PROD bad = 0）。κ₁κ₂ の「値」が行の不変量
(s, C, A)^a, (s, C, A)^{ρa} の有理式で決まることを意味する。

## §5 S-CHI（C2b の不変量への簡約; proved）

**定理.** KAP-PROD の両辺の χ を取ると（χ(η) = −1、χ((−1)^{flip+1}) に注意）:
  **C2b: χ(κ₁κ₂) = −1 ⟺ χ(det^a·det^{ρa}) = +1 (crossed) / chN (parallel)。**
C≠0 行どうしでは χ(det) = chN·χ(s) なので
  **C2b ⟺ χ(s_a·s_{ρa}) = +1 (crossed) / chN (parallel)。**

**証明.** κ₁κ₂ = (−1)^{flip+1}·det^{ρa}·(η·det^a)^{-1} の χ:
χ(κ₁κ₂) = χ((−1)^{flip+1})·χ(det^{ρa})·χ(η)·χ(det^a)。
flip=1: χ(1)=1、flip=0: χ(−1)=chN。よって χ(κ₁κ₂) = chN^{1−flip}·(−1)·
χ(det^a)χ(det^{ρa})。= −1 ⟺ χ(det^a det^{ρa}) = chN^{1−flip}、すなわち
crossed では +1、parallel では chN。∎

これにより C2b の未証明内容は「行の不変量 s の χ-恒等式」に完全帰着した。

## §6 T-NEG（t の符号反転; proved）と ρ-不動行

大域類 t は t(c) = (q − tr(m2·θ^c))/2（θ = g2^{q−1} ∈ μ_{q+1}、m2 = τ²η、
0500z 系）。θ は μ_{q+1} を生成し θ^h = −1 なので
  t(c+h) = (q − tr(m2·(−θ^c)))/2 = (q + tr(m2θ^c))/2 ≡ −t(c) (mod q)。

**定理 (T-NEG).** t_{ρa} = −t_a。
**証明.** 行 ρa の接線類 = 行 a の接線類 + h（§2 の証明で確立）なので
t(行 ρa の接線類) = −t(行 a の接線類)、すなわち −t_{ρa} = t_a。∎

**系.** ρ-不動行は t_a = 0（t_{ρa} = t_a = −t_a、q 奇素数）。
検証: 51/51 行（T-NEG bad = 0）、不動行 3 行とも t = 0
（q=5 行0、q=13 行1、q=17 行31）。

**定理 (FIXED-CHAR).** ρa = a ⟹ 2τ_a ≡ d−h (mod ncls)。不動行は crossed、
κ₁κ₂ = η^{-1}（§4）。検証 3/3。
（⟸ は min 条件 (τ_a+h) mod ncls ≥ τ_a が付く; データでは全て成立。）

## §7 S2-LAW（s² と t の普遍代数恒等式; verified）

**主張 (S2-LAW).** 各奇素数 q に α_q, β_q ∈ GF(q)* が存在して、
正規化された対 (u0, v0)（v2 = v0·ττ_K/m、m = u0^{q²}v0 − u0v0^{q²}）から
作られる全てのデッキ不変量に対し
  **s² = A² + BC = α_q·t² + β_q**（t = tr(n·n^q − 4Nu·Nv^q)/2）。

**検証1（census 行）.** q = 5..23 の 51 asym 行: 2パラメータ（最初の2点で
α, β を決定）で残り全てが予測として的中（0 失敗）。

| q | α_q | β_q | rows | χ(α_q) | χ(β_q) | chN |
|---|-----|-----|------|--------|--------|-----|
| 5 | 3 | 1 | 3 | −1 | +1 | +1 |
| 7 | 3 | 3 | 4 | −1 | −1 | −1 |
| 11 | 6 | 10 | 6 | −1 | −1 | −1 |
| 13 | 2 | 4 | 7 | −1 | +1 | +1 |
| 17 | 3 | 1 | 9 | −1 | +1 | +1 |
| 19 | 12 | 13 | 10 | −1 | −1 | −1 |
| 23 | 19 | 20 | 12 | −1 | −1 | −1 |

**χ(α_q) = −1（α_q は非平方）、χ(β_q) = chN（−β_q は平方）が 7/7 で成立。**

**検証2（普遍性）.** census と無関係の乱数対 (u0, v0) ∈ GF(q⁴)²（seed 固定・
再現可能）に対しても同じ (α_q, β_q) で恒等式が成立: 416/416（0 失敗、
probe_s2_law.py）。よって S2-LAW は**正規化写像の代数恒等式**であり、
census・行構造に依存しない。形式的証明は (u0, v0) の 8 個の GF(q) 座標の
多項式恒等式に帰着する。自然なパラメータ化: s := v0/u0、
σ := s/(s−s^{q²}) とおくと z := v2/u0 = ττ_K·σ/Nu、したがって
n = Nu(z+z^{q²}) = ττ_K(σ+σ^{q²}) は u0 非依存、
Nv = Nu·z^{q²+1} = (ττ_K)²Σ/Nu（Σ = σ^{q²+1}）。

**系 (S-SIGN).** S2-LAW + T-NEG により s² は ρ-不変（t_{ρa}² = t_a²）。
sqrt_fq の規約（q≡3 mod 4: x^{(q+1)/4} = 平方根のうち平方数の方、
q≡1 mod 4: 小さい方）は s² のみから決まるので **s_{ρa} = s_a（値として）**。
検証: 51/51 行。

**系 (C2B-NN).** C≠0–C≠0 ペアでは χ(det^a·det^{ρa}) = chN²·χ(s_a s_{ρa}) =
χ(s_a²) = +1。S-CHI により、crossed なら C2b 成立。q ≡ 3 mod 4 では
parallel の場合は χ = chN = −1 が必要となるため C2b と両立せず、
**C≠0–C≠0 ペアは crossed が強制され C2b も自動成立**。q ≡ 1 mod 4 では
C2b ⟺ C≠0–C≠0 ペアが crossed（データ: 43/43 crossed）。

## §8 構造観察（verified）

- **TAU0-C0**: 接線ペア τ = 0 の行は C = 0（= kdet(Nu, n) = 0、つまり
  n は Nu の GF(q) 倍）: 7/7 素数。逆は不成立（q=13 は τ=2,10 の C=0 行も
  持つ、q=17 は τ=3、q=23 は τ=14）。
- **PAR-MIX**: parallel（σ = id）は混合ペア（片方 C=0、片方 C≠0）のみに
  出現（q=17: {13,17}、q=23: {6,16}）。C≠0–C≠0 ペア 43/43 は crossed。
- ρ-不動行は t = 0・crossed・κ₁κ₂ = η^{-1}・2τ ≡ d−h。
- parallel の出現条件の完全な特徴づけは依然 open（τ=0 ペアが q=17, 23 で
  parallel、q=5,7,11,13,19 では crossed、というのが現在の全データ）。

## §9 検証まとめ（check_anchor_invariants.py、全 0 失敗）

| q | rows | D-FORM | KAP-PROD | S-CHI | PHI | T-NEG | FIXED | F1/F2 |
|---|------|--------|----------|-------|-----|-------|-------|-------|
| 5 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | ok |
| 7 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | ok |
| 11 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | ok |
| 13 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | ok |
| 17 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | ok |
| 19 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | ok |
| 23 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | ok |

S2-LAW 普遍性: probe_s2_law.py、416/416（q=5..23、seed 1234+q、60 試行/q）。

## §10 残課題

1. **S2-LAW の形式的証明と (α_q, β_q) の閉形式**。単純な候補
   （N(τ)、tr(τ^{q²+1})、η の多項式）は不一致（1330z にテスト済み）。
   §7 のパラメータ化で展開すれば機械的。α_q, β_q は模型定数 (g2, τ) の
   明示関数のはず。
2. **混合ペア（C=0 を含む）での C2b**: D-FORM の C=0 側 det = 4A³ を
   使った S-CHI の C=0 版: χ(A_a·s_{ρa}) = ±1 の符号法則。
3. **parallel の特徴づけ**: PAR-MIX を超える条件（τ=0 ペアの
   crossed/parallel 分岐の支配要因）。q=29..47 への検証拡大が有効。
4. **κ₁ の値の公式**: RHO-TRANSFER の χ(κ₁) 因子。KAP-PROD は積のみを
   決める。κ₁ 単独は Y₁^{ρa}/(τ_KY_{σ(1)}^a) の GF(q) 成分で、クラスシフト
   を超える情報を持つ（存在部と違い、こちらは本物の K レベル情報）。
