# ZPCI-UNIF ノート (1300z fastlane, 2026-12-24)

secant/tangent ラベル積の閉形式を場合分けなしで1本の行列式恒等式から導く。
secant側の内容は K3176 VIETA（+退化類・C=0行）と同値、tangent C≠0 は
K3181 UNIF-HALFBIT（y₀ = ∓s/α）と同値。**本ノートの新規部分**は
(1) 除法なし二元二次形式終結式（resultant）による統一証明、
(2) tangent C=0（case 3、κ = A_c）の z² 閉形式、
(3) twin 行への拡張（K3176/K3181 は asym 行のみ）、
(4) z_stored = a²·z̃ の exact 同一視（K3176 の「μ²-rescale」注意の精密化）、
(5) ALT1/ALT2 否定（§5）。

## §0 規約

K = GF(q²) ⊂ E = GF(q⁴)、g2 = K* の生成元、ζ = g2^{q−1}（位数 q+1）、
h = (q+1)/2（ζ^h = −1）。チャート det(x,y) = (xy^q − x^q y)/(g2 − g2^q)、
split(x) = (x₁,x₂)（x = x₁ + x₂ g2、xᵢ ∈ GF(q)）とすると
det(x,y) = x₂y₁ − x₁y₂（割り算なしの恒等式）。

行 ℓ、正規化デッキ基底 (u, v2)（v2 = v/s、s = m/(ττ_K)、
m = u^{q²}v − uv^{q²}）。**s ∈ GF(q)\* が全 rep 行（asym・twin 両方）で
成立することを数値確認**（q=5..29、全行、0 例外）。
デッキ係数 A = det(Nu,Nv)、B = det(n,Nv)、C = det(n,Nu)
（Nu = N(u)、Nv = N(v2)、n = u^{q²}v2 + uv2^{q²}）。
Q(a,b) = a²Nu + ab n + b²Nv = N(au + bv2)。

類 c ∈ Z/(q+1) に対し
F_c(a,b) = det(Q(a,b), g2^c) = A_c a² + B_c ab + C_c b²、
A_c = det(Nu,g2^c)、B_c = det(n,g2^c)、C_c = det(Nv,g2^c)。
**κ := (C_c, B_c, A_c) の最初の非零要素**（F_c ≢ 0、実測で全例非零）。

チャートラベル: 類 c の点 P = [a:b]（正規形 [1:t] または [0:1]）に対し
z̃(P) = Q(a,b)/g2^c ∈ GF(q)\*。
F_c(a,b) = 0 ⟺ Q(a,b) ∈ GF(q)\*·g2^c（det の非退化性）なので
類 c の軌跡 = F_c の射影根（重複度込み計 2 個）。

## §1 主定理 (ZPCI-UNIF)

**定理.** 任意の行 ℓ（asym/twin を問わない）・任意の類 c について、
類 c の軌跡（重複度込み、secant は z̃₁z̃₂、tangent は z̃²）に対し

    (∏ z̃) · κ² = A² + BC.

場合分け:
- case 1 (C_c ≠ 0): アフィン根 2 個 [1:t₁],[1:t₂]（異なれば secant、
  一致すれば tangent）。κ = C_c。
- case 2 (C_c = 0 ≠ B_c): 根 [1:t₁] と [0:1] = v2（c = class(v2)、
  g2^c = λNv）。κ = B_c = λB。
- case 3 (C_c = B_c = 0、A_c ≠ 0): 二重根 [0:1] = v2。デッキ
  B = det(n,Nv) = 0 の行（class(n) = class(Nv) = c*、class(Nu) ≠ c*）
  での v2 接線。κ = A_c。

## §2 統一証明（除法なし・場合分けなし）

H(a,b) := det(Q(a,b), g2^{c+h})、D' := det(g2^c, g2^{c+h}) ≠ 0
（g2^h ∉ GF(q) なので g2^{c+h} ∥ g2^c でない）。

**(i) 終結式の根積表示.** 類 c の根 P では Q(a,b) = z̃·g2^c（z̃ ∈ GF(q)\*）
より H(P) = z̃·D'。二元二次形式の終結式
Res(F_c, H) = (C_cA′−A_cC′)² − (C_cB′−B_cC′)(B_cA′−A_cB′)
（A′ = det(Nu,g2^{c+h}) 等）は根積表示
Res = κ²·∏_roots H(Pᵢ) を満たす（正規形 [1:t]/[0:1] で w=1、
H([0:1]) = C′ = z̃(v2)·D'（case 2 では g2^c = λNv から C′ = λ^{−1}D'）。
case 3 では Res = A_c²C′² = A_c²z̃²D′²）。
よって Res = κ²·D′²·∏z̃。

**(ii) 除法なし恒等式.** K-基底 (y₀,y₁) = (g2^c, g2^{c+h}) で
x ∈ {Nu, n, Nv} を x = α_x y₀ + β_x y₁ と展開すると
A_c = −β₀D′、B_c = −β₁D′、C_c = −β₂D′、
A′ = α₀D′、B′ = α₁D′、C′ = α₂D′、
A = (α₀β₂−β₀α₂)D′、B = (α₁β₂−β₁α₂)D′、C = (α₁β₀−β₀α₁)D′。
(ii) を (i) に代入して展開:

    Res = D′⁴[(β₀α₂−β₂α₀)² − (β₁α₂−β₂α₁)(β₀α₁−β₁α₀)]
        = D′²(A² + BC).

（最初の項は A²/D′²、第二項は +BC/D′²。全て多項式なので
A_c = 0 や B_c = 0 の退化を含む全場合で成立。）

(i)+(ii) から ∏z̃·κ² = A²+BC。∎

K3176 の証明連鎖（PLUECK→TANSEC→VIETA→CHI-SQ）が χ レベルの δ を
扱うのに対し、本証明は z̃ 積レベル（より強い）を1本の恒等式で出す。
secant case 1 は VIETA の y₁y₂ = (A²+BC)/α² と同値（(r,1)-chart では
κ = α_c、(1,t)-chart では κ = C_c）。tangent case 1 は K3181 の
y₀ = ∓s/α と同値。**case 3（κ = A_c）は本ノートが初出**。

## §3 保存ラベルとの関係（a² 同一視）

point_list の正準代表 p は行上では p = a·u + b·v2（(a,b) ∈ GF(q)²、
一意）と書ける。チャートベクトルは u + (b/a)v2 = p/a なので

    z_stored(p) = a²·z̃(p)  （有限点; a = 0 の点 v2 では z_stored = b²z̃）

**数値確認: q=5..29、全 asym+twin rep 行、全点 870/870 で
z_stored = (a² or b²)·z̃ が厳密成立**（zpci_verify3.py の stored=a²z̃ 検査）。
K3176 の「μ²-rescale」注意の exact 版。系として χ レベルでは
χ(z₁z₂) = χ(A²+BC) が保存ラベルでも成立し、Thm SZ（asym ⟺ χ(A²+BC)=+1、
twin ⟺ −1）と合わせて「asym 行の secant ラベル積は平方・twin 行では
非平方」という χ 構造が ZPCI から再導出できる。ラベルの完全一致
（equal-labels）はこれより強い別事実で、ZPCI からは直接出ない。

## §4 検証 (zpci_verify3.py)

q ∈ {5,7,11,13,17,19,23,29}、全 asym + twin rep 行、全類:

| 検査 | 範囲 | 結果 |
|---|---|---|
| secant case 1 (κ=C_c) | 391 ペア (q=29 だけでなく全 q 計) | ALL PASS |
| secant case 2 (κ=B_c) | 29+... 全 degenerate 類 | ALL PASS |
| tangent (κ=first nonzero、case 3 含む) | 30+... 全 tangent 類 | ALL PASS |
| z_stored = a²z̃ | 870 点 | ALL PASS |
| s ∈ GF(q)\* | 全 rep 行 | ALL PASS |
| χ(z₁z₂) = +1 (asym) / −1 (twin) | 全 secant ペア | 0 失敗 |
| full-label eq (asym) / opp (twin) | 全 secant ペア | 0 例外 |

（正確な件数は outputs/zpci_verify3.json。検証は独立実装による照合で
あり証明の一部ではない。）

## §5 ALT1/ALT2 否定 (alt_probe.py)

τ 同一視（列 P ↔ 行 j(P) = tangent pair が P の行）した
接線ゼロ E 行列 A[j][j′] = E[j][τ_{j′}] の交代性:
- ALT1 (A[j][j′] = −A[j′][j]): q=5..61 全 17 素数で ~50% 失敗。
- ALT2 (u 因子で再スケール後の交代性): 同様に ~50% 失敗。
ランダムレベルの失敗率で**否定確定**。A[j][j′]+A[j′][j] の値分布と
積分布は outputs/alt_probe.json に記録（再探索防止のため残す）。

## §6 残課題・次のリード

- (a) κ の行レベル閉形式: κ² = (A²+BC)/∏z̃ なので、twin 行の
  ∏z̃ 構造（swapcol: z₂ = −z₁ ⟹ ∏z̃ = −z₁²）と組み合わせると
  twin 行では κ² = −(A²+BC)/z₁²。tangent 類対 {cls(Y₁),cls(Y₂)}
  （K3171 P5）との接続。
- (b) K3181 UNIF-HALFBIT の tangent C=0（verified only）は、本チャートでは
  case 1 tangent（二重アフィン根 t=0、κ = C_{c₀} = det(Nv,g_{c₀})）に
  相当し、本恒等式から z̃(u0)² = (A²+BC)/C_{c₀}² = (A/γ_{c₀})²
  （C=0 行なので A²+BC = A²）が即座に出る。z̃ = ±A/γ_{c₀} は
  K3176 系C=0 の y₁ = y₂ = −A/α_c パターンの接線類への延長で、
  χ レベルの δ を proved に昇格する直接ルート（K3181 の錨規約
  δ = χ(−1)χ(det(Y_i,g_c)) との符号合わせが残作業）。
- (c) q=71/73 抽出（Lite3/fast3 スタックの C3 q=61 'rows' 不一致の
  デバッグが先決。check_q71prep.log 参照）。
