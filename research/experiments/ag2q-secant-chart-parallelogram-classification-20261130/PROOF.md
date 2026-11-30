# K1443 — 正規形hyperovalの内部チャート（hinf=2）におけるチャート平行四辺形の完全分類（PROOF）

日付: 2026-11-30 / ステータス: PROVEN（一般部分は紙の上の証明、有限部分は機械完全列挙）
kit: `probe_k1443.js`（決定的 probe）、`verify_k1443.py`（独立検証器）、`out/probe_k1443.json`、`out/verify_k1443.json`。

## 0. 設定と記号

GF(q), q=2^h。PG(2,q) の正規形 hyperoval（K1442 と同一）

  H = { P(t) = (t², t, 1) : t ∈ GF(q) } ∪ { INF = (1,0,0), N = (0,1,0) }

（conic XZ=Y² + nucleus N。INF は conic の無限点。）

**チャート**: 直線 ℓ∞ を 1 つ選び、PG(2,q)∖ℓ∞ をアフィン平面とみなす。
hyperoval の性質上 |ℓ∞ ∩ H| ∈ {0, 2} なので、チャートは
external (hinf=0, K1441/K1442) と **secant (hinf=2, 本項)** のみ。
chart-parallelogram の定義は K1442 と同一: H∩チャートの 4 点部分集合で、
6 本の secant のチャート方向（ℓ∞ との交点）が 3 つの対に等しく入るもの
（K4 の辺の 1-因子分解。方向の等しい 2 辺は頂点を共有できない — 共有すれば同一の
直線になり 3 点が共線 — ので、u(S)=3 ⟺ 3 つの matching 方程式がすべて成立し、
頂点の並び順に依存しない）。

**補題 O（軌道分割）**: secant chart は ℓ∞ が H と交わる 2 点の種類でちょうど
2 つの軌道に分かれる。
- **(T) tangent chart**: ℓ∞ = conic 点 P(t₀) での接線。接線は nucleus N を含むので
  ℓ∞ ∩ H = {N, P(t₀)}。t₀ ∈ PG(1,q)（∞ を含む）。
- **(S) conic-secant chart**: ℓ∞ は 2 つの conic 点 P(t₁), P(t₂) を通る直線
  （N を含まない）。{t₁, t₂} ⊂ PG(1,q)。
conic の安定化群 PGL(2,q) は PG(1,q) 上 3-重推移的に作用し、各変換は
conic を保つ projectivity に持ち上がる。nucleus は conic から一意に定まる
（全接線の共有点）ので、この projectivity は N も保つ。よって H の安定化群は
tangent chart 全体を 1 軌道、conic-secant chart 全体を 1 軌道として移す。
したがって平行四辺形の計数は各軌道内でチャートに依存しない
（機械: probe P3/P4、verifier V9）。

## 1. (T) tangent chart — 定理 T

正規形 t₀=0: ℓ∞: X = 0（P(0) と N を含む）。チャートの H 点は
{P(t) : t ≠ 0} ∪ {INF}（q 点）。

**u-座標**: u(P(t)) = 1/(t+t₀)（有限 t≠t₀）、u(INF) = 0。
チャートの H 点は u ∈ GF(q) と全単射（t₀=∞ のときは u=t、u=0 の点は存在せず
チャート = {P(t)}、同一の結論）。

**補題 T1**: 任意のチャート点 x, y について dir(x,y)（= secant xy と ℓ∞ の交点）
は u_x + u_y のみに依存し、σ ↦ dir は単射。
t₀=0 での直接計算: secant P(s)P(t) は X + (s+t)Y + stZ = 0、ℓ∞ (X=0) との交点は
(0, st, s+t)、secant P(s)INF は Y+sZ=0、交点 (0, s, 1)。y/z で見ると
  dir(P(s),P(t)) の比 = st/(s+t) = 1/(1/s + 1/t) = Φ(u_s+u_t)、
  dir(P(s),INF) の比 = s = Φ(u_s)　（Φ(σ)=1/σ、u_INF=0）
で、どちらも Φ(u_x+u_y)。Φ は GF(q)* 上単射（t₀=∞ では Φ=id）。
一般 t₀ は補題 O の軌道で t₀=0 に帰着（機械: P6/V5 は t₀=0,1 と複数 t₀ で
全ペア照合）。

**定理 T [PROVEN・全称]**: tangent chart では chart-parallelogram ⟺
4 点の u 値の和が 0。
証明: 3 つの matching 方程式は T1 により
u_a+u_b = u_c+u_d ∧ u_a+u_c = u_b+u_d ∧ u_a+u_d = u_b+u_c
と同値で、これは各々 a+b+c+d = 0（u 値の総和、char 2 なので 3 式は同値）。
逆に総和 0 なら σ_ab = a+b, σ_ac = a+c, σ_ad = a+d は互いに異なる
（等しければ u の重複＝同一点）ので方向はちょうど 3 個。∎

**計数 [PROVEN・全称]**: u 値空間 GF(q) の零和 4-部分集合の個数。
GF(q) の部分集合 {a,b}（a≠b）の和はペアを一意に決める（a+b=0 ⟺ a=b）ので、
同じ和を持つ 2 つのペアは頂点を共有しない。和 σ のペア数は m_σ = q/2（σ≠0）、
m_0 = 0。零和 4-集合は (ペア, 補ペア) の組として各 6 回数えられるので
  count = Σ_σ m_σ(m_σ−1)/6 = (q−1)·(q/2)(q/2−1)/6 = **q(q−1)(q−2)/24**。
（独立導出: partition-lattice Möbius で「順序つき・distinct・零和」= q(q−1)(q−2)、
/24。機械: P8/V7 ヒストグラム法 q≤2048。）
型内訳: 4 有限点（u ∈ GF(q)*）= (q−1)(q−2)(q−4)/24、
INF+3 有限点（u(INF)=0）= (q−1)(q−2)/6（GF(q)* の零和 3-部分集合:
順序つき (q−1)(q−2) を 3! で割る — a+b=c の解は自動的に distinct）。
h 偶奇に依存しない。

## 2. (S) conic-secant chart — 定理 S

正規形 {t₁,t₂}={0,1}: ℓ∞: X+Y=0（P(0), P(1) を含む）。チャートの H 点は
{P(t) : t ∉ {0,1}} ∪ {INF, N}（q 点）。

**A-座標**: A(P(t)) = (t+1)/t（t ∉ {0,1}）、A(INF) = 1。
（A=1 ⟺ INF、有限点は A ∈ GF(q)*∖{1}。）

**方向公式（補題 S0）**: ℓ∞ 上の点を u = z/x でラベルすると
  - D1: dir(P(s),P(t)) = A_sA_t + 1
    （secant P(s)P(t): X+(s+t)Y+stZ=0 と ℓ∞ の交点 (st,st,1+s+t)、
    u = (1+s+t)/st = (s+1)(t+1)/(st) + 1）
  - D2: dir(x,INF) = A_x + 1　（secant P(s)INF: Y+sZ=0、交点 (s,s,1)、u=1/s=A_s+1）
  - D3: dir(x,N) = (A_x+1)²　（secant P(s)N: X+s²Z=0、交点 (s²,s²,1)、u=1/s²;
    x=INF では dir(INF,N)=0=(A_INF+1)²）
  - D4: dir(INF,N) = 0
（機械: P6/V5 で全ペアを直接 PG 幾何と照合。）

**場合分類**（4 点の INF/N 含有で 4 ケース）:
- **(i) 4 有限点**: D1 の matching 方程式は A_aA_b = A_cA_d、A_aA_c = A_bA_d、
  A_aA_d = A_bA_c。第 1・2 式の積から A_a² = A_d²、Frobenius で A_a = A_d、
  distinct に矛盾。**解なし**。
- **(ii) INF+3 有限点**: A_aA_b = A_c、A_aA_c = A_b、A_a = A_bA_c。
  第 1・2 式の積から A_a² = 1、A_a = 1 は INF を意味し有限点と矛盾。**解なし**。
- **(iii) N+3 有限点 {P(a),P(b),P(c),N}**: 方程式は
  A_aA_b = A_c²、A_aA_c = A_b²、A_bA_c = A_a²（D1 と D3、+1 が落ちる）。
  第 1・2 式の商から (A_b/A_c)³ = 1。A_b = A_c は矛盾なので
  **原始 3 乗根 ω が必要（⟺ h 偶数）**、A_b = ωA_c、A_a = A_c²/A_b = ω²A_c。
  第 3 式は自動的に成立。よって解は (A_a,A_b,A_c) = λ·(ω²,ω,1)、
  すなわち **{A(a),A(b),A(c)} = λμ₃**（μ₃ = {1,ω,ω²} の乗法コセット）。
  有限点の制約 A ∉ {0,1} より λμ₃ ∌ 1、つまり λ ∉ μ₃。
  個数 = コセット総数 (q−1)/3 − 1 = **(q−4)/3**（h 偶数）。
- **(iv) {P(s),P(t),INF,N}**: D2 と D3 より A_s = A_t²、A_t = A_s²、
  D1 と D4 より A_sA_t = 1。A_s³ = 1 で A_s ≠ 1 なので A_s ∈ {ω,ω²}。
  **ちょうど 1 個**（h 偶数）: {P(ω), P(ω²), INF, N}
  （t = 1/(A−1)、ω+1 = ω² に注意）。

**定理 S [PROVEN・全称]**: conic-secant chart では chart-parallelogram は
「A-値が μ₃ の乗法コセット λμ₃ をなす 3 点（A=1 は INF）に N を加えた 4 点」
ちょうどであり、h 偶数なら **(q−1)/3 個**（コセットごとに 1 個）、
h 奇数なら **0 個**（μ₃ が自明で場合 (iii)(iv) が空、(i)(ii) は常に空）。∎

補足: 場合 (i)(ii) が空であることは、平行四辺形がすべて N を含むこと
（external chart K1442 では逆にすべて N を含む型B または INF+N の型A だった
ことと対照的）を意味する。

## 3. 対応表（external との相補性）

| chart (hinf) | 軌道 | 平行四辺形の個数 | 条件 |
|---|---|---|---|
| 0 (external, K1442) | Y=X+cZ, Tr(c)=1 | (q+1)/3 | h 奇数 |
| 2 (tangent, 本項 T) | 接線 (N, P(t₀)) | q(q−1)(q−2)/24 | すべての h |
| 2 (conic-secant, 本項 S) | P(t₁)P(t₂) | (q−1)/3 | h 偶数 |

external が h 奇数で (q+1)/3、conic-secant が h 偶数で (q−1)/3 という
相補的な「3 で割る」構造は観察として記録する（全称的な説明は未提出）。

## 4. 機械検証

- probe P1/P2: 正規形 brute 全 4 部分集合（直接 PG 幾何）q=2..128。
  tangent 0/1/14/140/1240/10416/85344 = q(q−1)(q−2)/24、
  secant 0/1/0/5/0/21/0 = h 偶数 (q−1)/3。型内訳も公式と全一致
  （tangent: 4f=(q−1)(q−2)(q−4)/24, INF+3f=(q−1)(q−2)/6;
  secant: N+3f=(q−4)/3, INF+N+2f=1, 他 0）。
- P3/P4: 軌道不変性（tangent at INF・secant {∞,0} q≤64、全 tangent q≤16、
  全 secant q≤8、20 secant 抽出 q=16,32 — すべて同じ計数）。
- P5: 代数的特徴づけとの完全一致（tangent 零和集合・secant コセット集合が
  brute の集合と byte 同一、q≤4 は全集合照合）。
- P6/V5: 方向公式 D1..D4・T1 を全ペアで直接 PG 幾何と照合（q≤256/64）。
- P7/V6: コセット集合の構成的 PG 検証 h 偶数 q≤2048/512（全コセットが
  3 matching 方程式を満たす）。
- P8/V7: ヒストグラム計数 vs 閉形式 q≤2048/512。
- 独立検証器 verify_k1443.py（桁ごと多項式環 GF・行簡約による直線・交点計算・
  別実装 brute）: V1..V11 計 22+ checks ALL_OK、2 走 byte 同一。
- 新 bookkeeping: secant chart h 奇数では平行四辺形不在で min 決定方向数 = 5
  （q=8,32 で実測）→ max_u(4) = q−4。external h 偶数 (q=64) の K1441/K1442 観測
  60 = q−4 と同じ値。tangent chart は全 h（q≥4）で min=3 → max_u(4) = q−2。

## 5. K1441/K1442 の残務との接続

- K1442 残務「内部チャート (hinf≠0) の平行四辺形分類」を閉鎖（hinf=2 の
  両軌道を完全分類。hinf は 0/2 以外ありえないため内部チャートの分類は完結）。
- K1441 予想 B の前提（h 偶数 regular external の平行四辺形不在）は変わらず、
  内部チャート側に (q−1)/3 個の平行四辺形があることが新たに確定。

## 6. 限界・開発バグ開示

- 本結果は正規形 H（conic+nucleus）のチャートに限る。LS・monomial hyperoval
  のチャート分類は残務（K1441 の LS 観察と接続予定）。
- secant h 奇数の min 決定方向数 5 は有限実測（q=8,32）で、q の全称主張ではない。
- 開発バグ 2 件: (a) probe 初版の射影点正規化で GF 除法の代わりに実数除法を
  使い、GF-比例な同一射影点が別キーになる障害（brute 計数が閉形式と不一致
  になったことで検出し、GF 除法に修正）。(b) verifier V8 の h 奇数剰余チェック
  が (q−1)%3==2 と誤記（正しく 1）し初回 FAIL（fail-closed 検出で修正）。
- 宣言前実行（draft・probe・verifier とも決定的）は宣言ファイルに開示済み。
- 標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は
  全時点 UNKNOWN・verdict 不消費（本成果も有限幾何 bookkeeping のみ）。
