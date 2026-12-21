# e2-quartet-master-20261209 — quartet master identity + Pell family theorem (K1952 kit)

s11 lane 2026-12-09. K1948追記8のquartet双線形恒等式の導出（次回課題①）を完了し、
その過程でPell族定理と3つの新quartetを発見した。成果はK1952として出版、K1948は更新。

## 何をするキットか

`scripts/quartet_master.js`（node、依存なし・BigIntのみ）を `scripts/` 内で実行すると
`output/quartet_master.log` を再生成する。入力は `scripts/branches_110.txt`
（K1947の110分岐表・repo正本 sha256 e9935149…）。2回実行でbyte-identical、
TOTAL_BAD=0 / QUARTET_MASTER_PASS で終わる。

## セクション

- **S1** τパラメータ公式（全称・初等証明付き）: τ(neg(p,q)) = −(p−q)/(p+q)、
  τ(pos(p,q)) = (p+q)/(p−q)（既約後）。σ₀/μ定義との110/110一致。
  証明: μ(neg) = −2(p+q)²/(pq)、μ(pos) = 2(p−q)²/(pq)、σ₀ = 2(p²−q²)/(pq)、
  すべてスケール不変なので既約化で不変。
- **S2** マスター恒等式（k=1版）: neg分岐対 N₁=neg(p₁,q₁), N₂=neg(p₂,q₂)、
  sᵢ=pᵢ+qᵢ, tᵢ=pᵢ−qᵢ, Gᵢ=gcd(sᵢ,tᵢ) に対し
  **18·p₁q₁·p₂q₂ − s₁²·s₂² = 9·G₁²**。Q1・Q2・退化例の3衝突すべてで成立（36 = 9·2²）。
- **S3** (A)/(B)チェーン: マスター恒等式 ⟺ 点(−d₁′m₂, d₁′t₂)がN₁上 かつ
  点(−d₁′m₂, n₁d₂′)がN₂上（d₁′=s₁/G₁, n₁=t₁/G₁, d₂′=s₂/G₂, m₂=s₂/3, 純代数・双方向）。
  ⟹ 共通w = −d₁′m₂ = −den(τ(N₁))·num(τ(P₂))、
  r(N₁) = den(τ(N₁))·num(τ(N₂))、r(N₂) = num(τ(N₁))·den(τ(N₂))。
  表最小点との一致（w厳密・|r|一致）3/3。
- **S4** 単項写像像 = pos衝突点: pair-1順像がP₁の点(n₁n₂, −n₁d₂′)、pair-2逆像がP₂の点
  (n₁n₂, −d₁′n₂)。共通pos w = n₁n₂。表一致2/2（退化例はP₁退化でskip）。
- **S5** span検証: E2 master equationのd2二次式（companion対合込み）からd1,d2を再構成し
  span = max(0,d1,d2,r)−min(0,d1,d2,r) を再計算。表spanと一致、neg側span共有
  （891686・1495001・3）、pos側交差 span(P₁)=r(N₂)・span(P₂)=r(N₁) すべて成立。
- **S6** 探索: 49 neg分岐の順序対2352対を両変種（k=1・k=0）両向きで走査。
  **ヒットはちょうど7**: 既知4（Q1・Q2・w=−3退化・span 3,394,466の第3衝突）+
  **新3**（neg(25,13)・neg(949,493)・neg(36037,18721)×neg(5,4)）。k=0ヒットなし。
  全ヒットで予測点on-branch・span一致。
- **S6b** Pell型書き換え: マスター恒等式 ⟺ **A₂s₁² − 9p₂q₂·t₁² = 18G₁²**
  （A₂ = N₂のraw a係数）。7/7。side条件 3|s₂・G₂=1 も7/7。
- **S7** Pell族定理（手証明付き・機械検証 n=0..6）: **s² − 10t² = 4**
  （(s+t√10)/2 = (19+6√10)ⁿ）の各解に対し4分岐quartet
  N₁=neg((s+t)/2,(s−t)/2), P₁=pos((s+3t)/2,(s−3t)/2), N₂=neg(5,4), P₂=pos(2,1) が
  4点 N₁:(−3s/2, s/2), N₂:(−3s/2, 9t/2), P₁:(t/2, −9t/2), P₂:(t/2, −s/2) を持ち、
  すべてon-branch・双線形恒等式成立。d2根の閉形式
  （N₁: s±2t、N₂: s+2tと(s+5t)/2、P₁: (s−5t)/2と−(s+5t)/2、P₂: (s−5t)/2と2t−s）、
  span公式（n≥1: N₁,N₂点 = s+2t、P₁点 = 9t/2、P₂点 = s/2、交差span(P₁)=r(N₂)・
  span(P₂)=r(N₁)。n=0: N₁,N₂ = 3、P₂ = 2で交差恒等式は退化例として不成立）。
  n=0..4はセンサス内でN₁・P₁の表最小点と厳密一致。n=5,6は**box外予測**:
  n=5: neg(51965329,26995669) 点(−118441497, 39480499) span 128,900,318、
  P₁=pos(76934989,2026009) 点(12484830, −112363470) span 112,363,470。
  n=6: neg(1973314045,1025124517) span 4,894,817,618。

## 証明と機械検証の区別

- 証明済み（本文記載の純代数）: τパラメータ公式、(A)/(B)⟺マスター恒等式、
  双線形恒等式の導出、Pell族の4点on-branch・d2閉形式根・span公式（n≥1のケース解析、
  n=0は直接計算）。
- 機械検証（有限インスタンス）: 表最小点一致、Q1/Q2のspan一致（一般証明は未完・open）、
  n=5,6のon-branchとspan、センサス内ヒット完全性（2352順序対）。
- 非主張: 族点の最小性（n≥5）、k=0変種の一般非存在、マスター恒等式自体の起源
  （Q1/Q2のpair-2がなぜ解を持つか。Pell型方程式 A₂s²−9p₂q₂t²=18G₁² は各pair-2に対して
  一般に無限解を持つと予想される→次回課題）。

## ファイル

- scripts/quartet_master.js — 検証・探索スクリプト（S1..S7）
- scripts/seed_search.js — 種完全走査スクリプト（K1952次回課題(c)・追加分）
- scripts/branches_110.txt — 入力（K1947正本・sha256 e9935149…）
- output/quartet_master.log — 実行ログ（2回実行byte-identical・TOTAL_BAD=0）
- output/seed_search.log — 種走査ログ（T_MAX=50000000・2回実行byte-identical・TOTAL_BAD=0）

## 種完全走査（seed_search.js・追加分）

各適格pair-2（k=1条件 3|s₂・G₂=1、110分岐中32個）のPell型方程式
**a₂s² − 9b₂t² = 18G₁²/g₀′**（primitive係数・G₁∈{1,2}・s≡t (mod 2)・gcd(p₁,q₁)=1）
を t ≤ 50,000,000 で総当たりし、各ヒットをK1952の全チェーン
（on-branch点・span等値）で検証する。結果（2回実行byte-identical）:

- ヒットは**既知7種 + 族n=5**（neg(51965329,26995669)・出版済みbox外予測の独立再発見）のみで、
  **新種なし**。
- Q1・Q2のpair-2（neg(33973,17876)・neg(46804,28013)）は第2種なし
  （次のquartet partnerは t > 5·10⁷・対応する単位群が巨大であることと整合）。
- 残り29個の適格pair-2はこの範囲に種なし（quartetの稀少性の定量的裏付け）。

スクリプトは T_MAX 環境変数で上限を変えられる（デフォルト300000）。決定論的
（乱数・日時不使用）。
