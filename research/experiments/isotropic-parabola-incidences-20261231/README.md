# 等方放物線と外点の三点共円合同入射数（Phase61）

## Scope

奇素数 p≡1 mod4 (p≥5)。i²=−1 in F_p とし、u=x+iy, v=x−iy と置くと x²+y²=uv。対象は固定放物線 C={(t,t²):t∈F_p}（u,v 座標）と外点 P=(u,v), v≠u²。四点合同行列式 det[1,x,y,x²+y²] の零を数える。整数格子全体や、整数上の真円への持ち上げを意味しない。C 上の4点は Vandermonde で合同非零（K0096の既知構成）。

## 結果

χ は Legendre character (χ(0)=0)。δ=u²−v≠0, r=1+χ(v), s=1+χ(δ), e=1_{v=0}, h=# {z∈F_p:z³−3δz−2uδ=0} とする。外点Pと合同零となる C 上の相異なる3点の無順序集合数は

    N(P)=(p²−4p+1+pr+3s−3pe+2h)/6.

分子は整数で割る（mod p での除算ではない）。p≥13 では最小値 (p²−6p+11)/6 をちょうど v=0,u≠0 の p−1 点で達成。他の v≠0 は N≥(p²−4p+1)/6 で厳密に大きい。p=5 の最小は1だが v=0 以外にも達成例がある。従って全p個のCの点を残したまま合同非零性を保ち外点を加えることはできない。これはこの特定の集合の包含極大性であり、全アフィン平面の最大値ではない。

個数式は r,s を二乗剰余判定、h を gcd(z³−3δz−2uδ,z^p−z) の次数で計算できる。z^p の剰余は次数3未満で二進累乗するから、3点列挙 O(p³) ではなく O(log p) 有限体算術（固定次数の演算・剰余、ビット計算量は別）。入力 p は素数と仮定し素数判定コストを含めない。外点を列挙する計算量でも、勝敗判定の計算量でもない。

## Proof

相異なる a,b,c∈F_p の C 上三点を通る平面の方程式は (s1=a+b+c, s2=ab+ac+bc, s3=abc)

    H=(u−s1)v+s2u−s3=0,

なぜなら lift [1,t,t²,t³] に制限すると (t−a)(t−b)(t−c) となる。独立な三点ゆえこれが一意の平面。以下 H=0 の順序付き (a,b,c) を重複も含めて数え、最後に相等条件を除く。

1. a=u なら H=(u²−v)(b+c) なので p 組。a≠u なら
   (u−a)bc+(au−v)(b+c)+(u−a)v=0,
   両辺を整理し、B=(au−v)/(u−a) とすると
   (b+B)(c+B)=δ(a²−v)/(u−a)².
   a²=v の r 個は 2p−1 組、それ以外の p−1−r 個は p−1 組。従って全順序数 T=p²−p+1+pr。
2. a=b を課すと H= C0+E c, E=2au−a²−v=δ−(a−u)², C0=(u−2a)v+a²u。
   E≠0 の p−s 個に各1解。E=0 のとき v=2ua−a² なので C0=2a(u−a)²。a=u は δ≠0 で排除済。a=0 の場合だけ C0=0, これは v=0 と同値で、その場合のみ c が全p個。従って各相等条件の数は R=p−s+pe。
3. a=b=c の式は (u−3a)v+3a²u−a³=0。z=a−u で z³−3δz−2uδ=0 と同値なので h 個。
4. 包除で全て異なる順序数 T−3R+2h。6で割るとNの式。
5. v=0,u≠0 では r=1,s=2,e=1, cubic=(z−2u)(z+u)² で h=2 (p≥5)。代入し上記最小値。v≠0 は非負 r,s,h を用いると下界 (p²−4p+1)/6。p>5 で前者との差 (2p−10)/6>0。p=5 も下界1。

### 双対カウントの別式

三点固定で H=0 は (u−s1)(v+s2)=s3−s1s2=−(a+b)(a+c)(b+c)。
a,b,c が相異なるので、相反対の組 (a+b=0 等) は最多1対。反対対がなければ p−1 個のアフィン点、あれば2p−1個。C 上の解はいずれも丁度3個なので外点数は p−4 または 2p−4。反対対を含む無順序3点は (p−1)(p−2)/2 個。従って

    sum_{P outside C} N(P)=binom(p,3)(p−4)+p(p−1)(p−2)/2.

この全体加算は独立の整合検査にも使う。

## Reproduction and prior art

`python3 verify.py`。p=5,13,17,29 の全外点×全三点に対し、u,v から元の x,y に戻し、det[1,x,y,x²+y²] を行差による3×3整数行列式で個別に検査。二つの計数法と双対集計が一致。大素数1000000009は個数式の100例のみを評価し、全列挙検証ではない。結果 audit.json。

射影空間の twisted cubic（無限遠点を含む）における平面入射分布は既知である。Bartoli, Davydov, Marcugini, Pambianco, *On planes through points off the twisted cubic in PG(3,q) and multiple covering codes*, Finite Fields and Their Applications 67 (2020), 101710, DOI [10.1016/j.ffa.2020.101710](https://doi.org/10.1016/j.ffa.2020.101710), [arXiv:1909.00207](https://arxiv.org/abs/1909.00207) は射影の点・平面軌道別入射行列を計算している。ここでの式は無限遠点を除いた、quadric上の固定アフィン族に限定した直接包除の計算・最小値であり、射影入射理論の新規性を主張しない。

Independent reviewer: projected a plane determined by cross-products of the lifted chord vectors onto fixed-u rulings. Exhaustive fresh p=37,41,61 (and p=5 recheck), including all h root counts and the dual total, passed; see independent.py, independent-audit.json and independent-review.txt. A precise prior-art connection: the projective three-secant planes excluded when omitting O∞=[0:0:0:1] correspond to finite distinct a,b with (a−u)(b−u)=δ. There are exactly (p−1−s)/2 of them. Thus N_aff=N_projective−(p−1−s)/2; the projective orbit table together with this correction could in principle recover the affine counts after classifying the external point. The direct affine formula avoids orbit identification.
