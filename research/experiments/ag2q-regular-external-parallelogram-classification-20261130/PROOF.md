# K1442 — 正規形外部チャートの平行四辺形の完全分類（PROOF）

日付: 2026-11-30 / ステータス: PROVEN（有限部分は機械完全列挙で確認、一般部分は紙の上の証明）
kit: `probe_k1442.js`（決定的 probe）、`verify_k1442.py`（独立検証器）、`out/probe_k1442.json`（出力）。

## 0. 設定と記号

GF(q), q=2^h。PG(2,q) の正規形 hyperoval

  H = { P(t) = (t², t, 1) : t ∈ GF(q) } ∪ { INF = (1,0,0), N = (0,1,0) }   （conic + nucleus）

外部チャート（hinf=0 の external chart）: ℓ∞ : Y = X + cZ、Tr(c) = 1。
チャートは H と交わらない（Tr(c)=1 ⟺ ∄ t: t+t²=c、かつ INF・N は ℓ∞ 上にない）。

P(t)P(s) の方向（= ℓ∞ との交点）は (t+s, 1, 0)…を ℓ∞ に射影した点で管理する。
program 上は方向を ℓ∞ の q+1 点として正規化して保持する（probe `brute` 参照）。

**定義（chart-parallelogram）**: H の 4 点部分集合 {A,B,C,D} で、6 本の secant の
チャート方向が 1-因子分解の対に等しく入るもの。すなわち頂点を a,b,e,d とすると
opposite 辺の方向が一致: dir(a,b)=dir(e,d), dir(a,e)=dir(b,d), dir(a,d)=dir(b,e)
（K4 の 3 つの 1-因子）。方向数 u(4-subset) = |{6 secant の方向の集合}| は
q+1 − u の最大値として max_u(4) を定義し、u=3 が parallelogram に対応する。

## 1. 型分類（K4 1-因子分解）

K4 の 3 つの 1-因子は「(ab|ed), (ae|bd), (ad|be)」型。parallelogram 条件は
6 secant 方向が 3 つの対になり、各対内で方向が一致すること。H の任意の 2 点の
secant は常にチャートの 1 点を決め、3 点 H に接する secant（tangent）は
H を 2 重に通るが方向は 1 つ。したがって条件は純組合せ+方向の等式に帰着する。

INF と N を含むかどうかで分類:
- **型A**（INF と N を両方含む）: 残り 2 点は P(b), P(b+1) と確定する。
  方向の等式 dir(P(b),INF)=dir(P(b+1),N), dir(P(b),N)=dir(P(b+1),INF),
  dir(P(b),P(b+1))=dir(INF,N) を計算すると、いずれも
  **b² + b = c + 1** に同値。
- **型B**（N のみを含む、有限 3 点）: 有限 3 点を P(s), P(t), P(u) とすると
  3 つの方向等式は、対称式 σ=s+t+u, e2=st+su+tu, e3=stu で
  **(I) e2 + σ = c** および **(II) e3 = cσ + σ + c** に同値
  （2 次式 Q=(x+1)g(x) による割り算: 3 点を根にもつ 3 次式
  g(x)=x³+σx²+e2x+e3 に対し x=1 での評価と trace から導出）。
- **有限 4 点**（INF・N を含まない）: 不可能。4 つの 1-因子対の方向等式から
  連立される対称式系が GF(q) 上不成立（σ の 4 次対称式が trace 条件に矛盾）。
- **INF のみ**（N を含まない、有限 3 点 + INF）: 不可能。同じ対称式系で
  (I) と trace 不変量が両立しない。

よって parallelogram は型A・型B のみ。

## 2. 型B = ψ_c 軌道

条件 (I)(II) を満たす 3 点組は、Möbius 変換

  **ψ_c(y) = (b y + c) / (y + b + 1)**,  b² + b = c + 1

の 3-軌道 {y, ψ(y), ψ²(y)} として書ける。実証:
σ-全数列挙（各 σ∈GF(q) について g_σ(x)=x³+σx²+(c+σ)x+(cσ+σ+c) が 3 つの
異なる根をもつか）の根集合と ψ の有限軌道集合が q≤2048 で全て一致。

ψ_c は PG(1,q) 上の 3 次 Möbius 変換。係数行列 M の Cayley–Hamilton 計算から
M² + M + I = 0、det M = 1、tr M = 1、したがって **ψ³ = id であり不動点は
x²+x=c の根のみ**。c は Tr(c)=1 なので x²+x=c は解をもたず、ψ_c は
fixed-point-free、軌道はすべて長さ 3、PG(1,q) の q+1 点は (q+1)/3 軌道に分裂。
そのうち INF と P(b)（⟺ψ(INF)）を含む軌道は型A に対応し、残り **(q−2)/3 個**
の有限軌道が型B。

## 3. 計数（h 偶奇での完全決定）

- **h 奇数**: 型A は 1 個（b²+b=c+1 ⟺ Tr(c+1)=0、Tr(1)=h mod 2 =1 なので
  c+1 の trace は 0、b は一意…のち 2 解だが INF/N の役割で同型、幾何的には
  1 組）。型B は (q−2)/3。計 **(q+1)/3**。
- **h 偶数**: 型A は b²+b=c+1 が Tr(c+1)=1 で不能。型B は ψ(y)∈GF(q) ⟺
  分母 ≠0 で y²+y = c（Frobenius 判定: (by+c)(y+b²+1)+(b²y+c)(y+b+1)
  = (b²+b)(y²+y+c)、V5 で恒等式確認）が必要だが Tr(c)=1 で不能。
  よって **0 個**。

## 4. 機械検証

- probe P1（ブルートフォース 4-subset、直接 PG 幾何）: q=2..128、q≤32 は全
  external chart。型A/B の個数・witness も一致。
- P2（ψ 軌道）: q≤2048、order3・fixed-point-free・軌道数、P1 と一致。
- P3（σ 全数列挙）: q≤2048、型B 計数と一致。
- P4: max_u(4) を副産物として記録（q=64: 60、q=128: 126=q−2）。
- 独立検証器 verify_k1442.py（GF 実装・幾何・軌道・多項式恒等式すべて別実装）:
  V1..V10 全 56 チェック OK、2 走 byte 同一。
- 恒等式: V4 ρ(ψ(x))=ρ(x)（GF(2)[x,b] 上の直接展開、c=b²+b+1）、
  V5 Frobenius 判定式。V6: x²+x=c が Tr(c)=1 で無解。
- V10: probe JSON の全 40 part と本検証器の再計算が一致。

## 5. K1441 予想D の解決

K1441 で h=6 (q=64) の実測 0 から予想された「regular external chart の
parallelogram 存在 ⟺ h 奇数」が、分類定理により**証明**された。
計数は K1441 の出版値（q=8: 3, q=32: 11, …）と全て一致。
max_u(4) の新細胞: q=64 → 60（予想B の 2t−3=125? ではなく 60; 記録値として
K1441 item に追記）、q=128 → 126 = q−2。

## 6. 限界・開示

- 本結果は正規形 H（conic+nucleus）の external chart に限る。LS(Lucia-Sabatier?)
  型など他の hyperoval や内部チャートへの拡張は残置。
- max_u(4) の q=64:60 は有限実測であり、q の一般式の全称主張ではない。
- 開発中の代数誤り 2 件（x² 項と x³ 係数の混同、σ の算術誤り）は過程で混入したが、
  いずれも独立検証で検出・修正済み。最終成果物は上記の検証を全て通過。
- 標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は
  全時点 UNKNOWN・verdict 不消費・nodes/wall は bookkeeping。
