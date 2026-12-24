# 高速レーン 1308z (2026-12-24): S2-MASTER / ANCHOR-PHASE — S2-LAW の証明・閉形式・錨位相定理・PAR-CHAR

K3187 (1330z, ANCHOR-INVARIANTS) の残課題 §10-1（S2-LAW の形式的証明と
(α_q, β_q) の閉形式）と §10-3（parallel の特徴づけ）を閉鎖する。
表記・規約は 1100z ノート §0 を引き継ぐ:
K = GF(q²)、g2 の最小多項式 X² − Tg·X + η（既約、disc = Tg²−4η は GF(q) 非平方）、
Dg = g2 − g2^q = (−Tg, 2) ∈ K、Dg² = disc ∈ GF(q)、
θ = g2^{q−1}（トーラス Tor = μ_{q+1} の生成元）、h = (q+1)/2、τ_K = g2^h
（τ_K^q = −τ_K、τ_K² = η）、chN = χ(−1)。
行（デッキ）不変量（split 座標、census 規約）:
  A = −kdet(Nu, Nv), B = kdet(Nv, n), C = kdet(Nu, n)  ∈ GF(q)
  Y := n·n^q − 4·Nu·Nv^q ∈ K,  t := Tr(Y)/2 ∈ GF(q)
  W := n² − 4·Nu·Nv ∈ K,  s² := A² + B·C ∈ GF(q)
正規化（census・模型定数）: W = μ²、μ = τ·τ_K、τ は模型の GF(q⁴) 定数
（μ² ∈ K は K 非平方、§2）。cls(y) := dlog_θ(y^q/y) ∈ Z/(q+1)（y ∈ K*）。
φ(y) := y^q/y（PHI-EQV, K3187）。

## §1 定理 S2-MASTER（proved — ℤ 係数多項式恒等式）

**定理.** 任意の可換環上（特に任意の GF(q²) フレーム (Tg, η) と任意の
(Nu, Nv, n) ∈ K³ に対して）

  (M)  t² − 4·Dg²·(A² + B·C) = N(W)

が成立する。ただし N(x) = x·x^q（K ノルム）、Tr(x) = x + x^q。
（t = Tr(Y)/2 の分母 2 を避けた等価形: Tr(Y)² − 16·Dg²·(A²+BC) = 4·N(W)。）

**証明（3 ステップ、すべて純 K 代数）。**

**補題 ALT.** x·y^q − x^q·y = −kdet(x,y)·Dg。
（split 成分展開で一行: x·y^q − x^q·y = kdet(x,y)·(Tg,−2) で
(Tg,−2) = −Dg。）

**補題 SYM2.** kdet(x,n)·y − kdet(y,n)·x = kdet(x,y)·n。
（2 次元交代形式の標準恒等式: 双線形性で x, y を基底に帰着。）

(I) **Y − Y^q = −4·Dg·A**。
  nn^q − (nn^q)^q = n·n^q − n^q·n^{q²} = 0（n^{q²} = n）なので
  Y − Y^q = −4·(Nu·Nv^q − Nu^q·Nv)。ALT より
  Nu·Nv^q − Nu^q·Nv = −kdet(Nu,Nv)·Dg = A·Dg。ゆえに
  **Y − Y^q = −4·A·Dg**。∎

(II) **古典**: Tr(x)² − 4·N(x) = (x − x^q)²（任意の可換環で
  (x+x^q)² − 4·x·x^q = (x−x^q)²、展開そのもの）。∎

(III) **核心: N(Y) = N(W) + 4·Dg²·B·C**。
  Y^q = n^q·n − 4·Nu^q·Nv（n^{q²}=n, Nv^{q²}=Nv）に注意して
  N(Y) = (nn^q − 4NuNv^q)(n^qn − 4Nu^qNv)
       = (nn^q)² − 4·nn^q·(Nu^qNv + NuNv^q) + 16·N(Nu)·N(Nv)
  N(W) = (nn^q)² − 4·(n²·Nu^qNv^q + n^{2q}·NuNv) + 16·N(Nu)·N(Nv)
  差を Nv でまとめると:
  N(Y) − N(W) = 4·[Nu^q·n·(n·Nv^q − n^q·Nv) + Nu·n^q·(n^q·Nv − n·Nv^q)]
  ALT より n·Nv^q − n^q·Nv = −kdet(n,Nv)·Dg = B·Dg なので
  = 4·B·Dg·(n·Nu^q − n^q·Nu) = 4·B·Dg·(−kdet(n,Nu)·Dg)
  = 4·B·C·Dg²   [kdet(n,Nu) = −C]。∎

（本キットでは上の導出に加え、ℤ 係数多項式エンジン（prove_s2law.py,
§7）で (I)(III) が零多項式であることを独立に機械確認した。SYM2 は
C=0 ブロック（§4）の別ルートでも使える交代恒等式として録。）

(IV) **組み立て**: (II) を x = Y に適用し Tr(Y)² = (Y−Y^q)² + 4·N(Y)、
  (I) で (Y−Y^q)² = 16·Dg²·A²、(III) で N(Y) = N(W) + 4·Dg²·BC:
   Tr(Y)² = 16·Dg²·A² + 4·N(W) + 16·Dg²·BC = 16·Dg²·(A²+BC) + 4·N(W)。
  t = Tr(Y)/2 で割って (M)。∎

**系（S2-LAW、proved）.** W = μ²（正規化、W ≠ 0）の下で
  s² = A² + BC = α_q·t² + β_q、α_q := 1/(4·Dg²)、β_q := −N(μ²)/(4·Dg²)。
(M) を t² について解くだけ（4·Dg²·s² = t² − N(W) = t² − N(μ²)）。
K3187 §7 の verified のまま残っていた命題が **proved に昇格**。
census 7 素数の (α_q, β_q) フィットと閉形式が完全一致（§7 検証表）。

## §2 閉形式と χ-事実（proved）

- **α_q = 1/(4·Dg²) = 1/(4·disc)**: フレーム (Tg, η) のみで決まり
  （正規化 M に非依存）。χ(α_q) = χ(disc)^{-1} = χ(disc) = **−1**
  （X² − Tg·X + η が既約 ⟺ disc 非平方）。
- **β_q = −N(μ²)/(4·disc)**: 模型定数で決まる。
- **χ(β_q) = chN = χ(−1)**（正規化の下）。証明: χ(β) = χ(−N(μ²))·χ(4·disc)
  = −χ(−N(μ²))。補題（K-指標とノルム）: x ∈ K* に対し
  χ(N(x)) = x^{(q+1)(q−1)/2} = x^{(q²−1)/2} = χ_K(x)。μ = τ·τ_K は
  μ^{q²} = −μ（τ ∈ E⁻_4、τ_K^{q²} = τ_K）なので μ² ∈ K* は
  (μ²)^{(q²−1)/2} = μ^{q²−1} = −1、すなわち **K 非平方**。ゆえに
  χ(N(μ²)) = −1 で χ(β) = −χ(−1)·(−1) = χ(−1) = chN。∎
  （数値: q=5..31 の 12 素数で確認、verify_s2law part2。）
- **系 S-SIGN（proved に昇格）**: s² = αt² + β（proved）+ T-NEG t_{ρa} = −t_a
  （K3187 proved）⟹ s² は ρ-不変 ⟹ sqrt 規約（sqrt_fq）により
  s_{ρa} = s_a。K3187 の derived から proved へ。

## §3 定理 ANCHOR-PHASE（proved — s² = A²+BC を法とする多項式恒等式）

**定理.** s を s² = A² + B·C を満たす不定元（両分枝を許す）とし

  x± := t ± 2·Dg·s ∈ K,   Y± := C·n + 2·(A ± s)·Nu ∈ K

とおくと（Y± は C≠0 行の錨 Y₂^{gen}/Y₁^{gen} そのもの）:

  (V)  x₊·Y₊ = W·Y₊^q
  (VI) x₋·Y₋ = W·Y₋^q

ともに s² → A²+BC で簡約した後の ℤ 係数多項式恒等式である
（prove_s2law.py (V)(VI): 零多項式確認済み）。

**読み替え（位相形式）**: W = μ² の正規化の下、u± := x±/μ² は
  u± = φ(Y±) = θ^{cls(Y±)}
（φ(y) = y^q/y）。つまり **トーラス位相 u± は「x± とペアする錨」の
クラスそのもの**。これは census で観測されていた「k = 錨クラス」
（probe_torus: 49/51、例外 2 行は parallel 行）の完全な説明になる。

**系 u-積（proved）**: x₊·x₋ = t² − 4·Dg²·s² = N(W)（S2-MASTER より）
なので u₊·u₋ = N(μ²)/μ⁴ = (μ²)^q/μ² = φ(μ²) = θ^{cls(μ²)}:

  (VII)  u₊·u₋ = θ^{cls(μ²)},  すなわち cls(Y₊) + cls(Y₋) = cls(μ²)。

## §4 ペアリング表（proved）と C=0 構造

x± が「どの公開錨とペアするか」の完全表。C=0（kdet(Nu,n)=0）のとき
Nu, n は GF(q)-線形従属なので n = λ·Nu、λ ∈ GF(q)*（λ ∈ K なら
C = λ₁·N(Nu) から λ₁ = 0 を得る）。このとき:

  (C0-W)  W = Nu·Z,  Z := λ²·Nu − 4·Nv ∈ K
  (C0-Y)  Y = Nu·Z^q,  Y^q = Nu^q·Z   （Y = λ²N(Nu) − 4·Nu·Nv^q の因数分解）
  (I より)  t − 2·Dg·A = Y,  t + 2·Dg·A = Y^q   （C=0 に非依存の普遍恒等式!）

よって（C=0 では s = ±A、s² = A²）:

| 行タイプ | x₊ = t+2Dg·s のペア錨 | x₋ = t−2Dg·s のペア錨 |
|---|---|---|
| C ≠ 0 | Y₂ = Cn+2(A+s)Nu | Y₁ = Cn+2(A−s)Nu |
| C = 0, s = −A | x₊ = t−2DgA = Y → u₊ = φ(Z)（c₁ 側） | x₋ = t+2DgA = Y^q → u₋ = φ(Nu)（c₀ 側） |
| C = 0, s = +A | x₊ = t+2DgA = Y^q → u₊ = φ(Nu)（c₀ 側） | x₋ = t−2DgA = Y → u₋ = φ(Z)（c₁ 側） |

導出: (C0-Y) より Y/μ² = Nu·Z^q/(Nu·Z) = φ(Z)（μ² = W = Nu·Z）、
Y^q/μ² = Nu^q·Z/(Nu·Z) = φ(Nu)。公開錨 Y₁ = A·Nu（c₀ = cls(Nu)）、
Y₂ = A·Z（c₁ = cls(Z)）で、A ∈ GF(q)* は φ に寄与しない（PHI-EQV）。
C=0 の (V)(VI) は自明化（Y± の一方が 0）するが、上の因数分解が
位相情報を完全に運ぶ。**ペアリング表は全ケース proved**。
（prove_s2law.py (C0-C)(C0-W)(C0-Y)(C0-P1)(C0-P2) が対応する
ℤ 恒等式を確認。）

**系 CLASS-SUM（proved）**: u₊·u₋ = φ(μ²)（VII）とペアリング表より
  cls(Y₁) + cls(Y₂) = cls(W) = cls(μ²)  (mod q+1)
（C≠0: (V)(VI) から直接、C=0: c₀ + c₁ = cls(Nu) + cls(Z) = cls(W)）。

## §5 系 PHASE-RHO（proved）: k(a) + k(ρa) = cls(μ²) + h

ρ 作用（K3187: T-NEG proved、§2 で S-SIGN proved）:
t_{ρa} = −t_a、s_{ρa} = s_a ⟹
  u₊(ρa) = (−t_a + 2·Dg·s_a)/μ² = −u₋(a) = θ^h·u₋(a)
  u₋(ρa) = θ^h·u₊(a)
（−1 = θ^h）。k := cls(x₊-ペア錨)、k' := cls(x₋-ペア錨) とすると
  k(ρa) = k'(a) + h,  k'(ρa) = k(a) + h
で、(VII) k + k' = cls(μ²) と合わせて

  **k(a) + k(ρa) = cls(μ²) + h  (mod q+1)**

census 7 素数すべてで一致（q=5: 2, 7: 1, 11: 11, 13: 2, 17: 4, 19: 7,
23: 17 = cls(μ²)+h と完全一致、check_c0_law/probe_torus で確認済み）。
K3187 が観測していた行不変量の和の定数性がここで証明される。

## §6 定理 PAR-CHAR（proved, C2-EXIST フレーム内）: parallel の完全特徴づけ

K3187 §10-3（PAR-MIX を超える parallel の特徴づけ）の解決。

**定理.** σ(a) ∈ {id, swap}（ANCHOR-SWAP、K3187 C2-EXIST）に対し

  **σ(a) = id（parallel）⟺ ρ-ペア {a, ρa} のうちちょうど一方が
  「C = 0 かつ s = +A」の行（C0+ 型）である。**

（両方 C0+、または両方非 C0+ のときは swap。）

**証明.** 位相関係 §5（cls(x₊-ペア錨(ρa)) = cls(x₋-ペア錨(a)) + h、
cls(x₋-ペア錨(ρa)) = cls(x₊-ペア錨(a)) + h）とペアリング表 §4 で
場合分け（P₊(r) = r の x₊-ペア錨、P₋(r) = x₋-ペア錨:

- 両方非 C0+（ケース A）: P₊(ρa) = Y₂^{ρa}, P₋(a) = Y₁^a なので
  cls(Y₂^{ρa}) = cls(Y₁^a) + h —— swap のクラスシフト。
- a が C0+、ρa が非 C0+（ケース B）: P₋(a) = Y₂^a（C0+ は錨が
  入れ替わる）なので cls(Y₂^{ρa}) = cls(Y₂^a)+h、同様に
  cls(Y₁^{ρa}) = cls(Y₁^a)+h —— **id**。
- ρa が C0+、a が非 C0+（ケース C）: 対称に id。
- 両方 C0+（ケース D）: P₊(ρa) = Y₁^{ρa}, P₋(a) = Y₂^a なので
  cls(Y₁^{ρa}) = cls(Y₂^a)+h —— swap。

PHI-EQV（K3187: クラスシフト ⟺ κ ∈ GF(q)* の比例）により、
これらのクラスシフトが σ を完全に決定する。∎

**census 検証（51/51）**: C0+ 行は 2 行（q=17 row13, q=23 row6）で、
いずれも σ = id（parallel）、相手（C≠0 側）も id。C0+ を含まないペアは
すべて swap（C0−–Cn 5 ペア、C0−–C0− 1 ペア（q=13）、Cn–Cn 20 ペア、
C0 行同士の C0+–C0+ ペアは census に非出現）。check_full51.py が
k 法則（各行で k = x₊-ペア錨クラス）と sig 予測を 51 行すべて検証、
0 不一致。

**帰結（K3187 §10-2 への接続）**: PAR-CHAR + D-FORM により、混合ペア
（C=0, C≠0）の C2b は単一の符号法則 χ(A_{C0}) · χ(s_{Cn}) = chN^{[parallel]}
（crossed で χ(−1)、parallel で 1）に簡約される（det 積の χ:
χ(4A³)·χ(−4sC²) = χ(A)·chN·χ(s)）。このクロス行符号法則は未解決
（K3187 §10-2 の継続）。

## §7 検証アーキテクチャ（証明と検証の分離）

- **prove_s2law.py（記号証明器）**: ℤ 係数多項式エンジン
  （dict 単項式、変数 nu0..n1, Tg, eta, s, lam）。K = GF(q)[g]/(g²−Tg·g+η)
  を多項式対 (a,b) = a + b·g で実装（kmul, kconj = q-冪、kdet、Tr、N）。
  検証した零多項式（すべて PASS）:
  (I) Y−Y^q+4·Dg·A = 0
  (II) Tr(Y)²−4N(Y)−(Y−Y^q)² = 0
  (III) N(Y)−N(W)−4·disc·B·C = 0
  (IV) Tr(Y)²−16·disc·(A²+BC)−4·N(W) = 0
  (V) (Tr(Y)+4Dg·s)(Cn+2(A+s)Nu) − 2W·(Cn+2(A+s)Nu)^q = 0  [mod s²=A²+BC]
  (VI) (Tr(Y)−4Dg·s)(Cn+2(A−s)Nu) − 2W·(Cn+2(A−s)Nu)^q = 0  [mod s²=A²+BC]
  (C0-C)(C0-W)(C0-Y)(C0-P1)(C0-P2): n = λ·Nu 代入の C=0 ブロック。
  ℤ 上の零多項式 ⟹ 任意の可換環（任意の q、任意のフレーム、
  GF(q⁴) デッキレベルを含む）で成立。**これが証明そのもの**。
- **verify_s2law.py（数値検証）**: (1) K レベル乱数デッキ 960 個
  （q=5..29、ランダムフレーム + C=0 強制 25%）で (I)–(VI)・C0 ブロック
  全確認。(2) 模型定数（oddq_norm_model）で閉形式 α/β が 2 パラメータ
  フィットと一致、census FITS 7/7 一致、χ(α)=−1、χ(β)=chN=χ(−1)、
  μ² が K 非平方、を q=5..31 の 12 素数で確認。(3) census 51 行の
  ペア則 0 不一致。
- **check_full51.py**: 51 行すべてで (a) k(a) = x₊-ペア錨クラス
  （ペアリング表どおり）、(b) sig = PAR-CHAR 予測、を検証。
- **check_pair_law.py**: ペアタイプ構造（C0+ は常に Cn と混合、
  C0−–C0− ペアの存在（q=13）、C0+–C0+ の非出現）の集計。

## §8 エピステミック区分

| 命題 | status |
|---|---|
| S2-MASTER (M)、(I)(II)(III)(IV) | **proved**（ℤ 零多項式、prove_s2law.py） |
| S2-LAW + 閉形式 α=1/(4disc), β=−N(μ²)/(4disc) | **proved**（M の系） |
| χ(α)=−1、χ(β)=chN、μ² K 非平方 | **proved**（§2、数値 q≤31 で確認） |
| S-SIGN | **proved に昇格**（S2-MASTER + T-NEG） |
| ANCHOR-PHASE (V)(VI)(VII) | **proved**（ℤ 零多項式 mod s²=A²+BC） |
| ペアリング表（C≠0 / C0− / C0+） | **proved**（(V)(VI) + C0 因数分解） |
| CLASS-SUM | **proved** |
| PHASE-RHO k(a)+k(ρa)=cls(μ²)+h | **proved**（census 7/7 一致） |
| PAR-CHAR | **proved（C2-EXIST フレーム内）**（F1/F2 census 仮定は K3187 と同様に残る） |
| census 照合（51 行、FITS、和の定数性） | verified（検証は証明の一部ではない） |

## §9 残課題（次の一手）

1. **κ₁ 単独の値公式**（K3187 §10-4、RHO-TRANSFER の最後の未証明因子）。
   ANCHOR-PHASE により κ₁ の自由度は「GF(q)* 内のスケール」に純化した
   （クラスシフトは位相定理で完全に決定済み）。κ₁ = ? の閉形式は
   ペアリング表の K レベル（比例定数）に帰着。
2. **混合ペア C2b の符号法則** χ(A_{C0})·χ(s_{Cn})（§6 帰結参照、
   K3187 §10-2）。PAR-CHAR で必要な値の組は確定した。
3. **q=29..47 拡大**: PAR-CHAR・ペアリング表の census 拡大
   （q=29, 31 の模型定数は本キットで既に閉形式検証済み）。
4. **u± の離散対数の閉形式**: k = cls(Y₂) は錨クラスで決まるが、
   cls(Y_i) 自身の行不変量による公式（Y_i は (A,B,C,s,n,Nu,Nv) の
   顕式式なので、torus_dlog なしで k を予測する式）は未整備。
