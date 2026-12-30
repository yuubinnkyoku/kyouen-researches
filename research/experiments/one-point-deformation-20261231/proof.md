# One-point line deformation bound (elementary, no priority claim)

固定された相異なる n≥3 点 F と固定直線 L。追加点 p∈L\F にラベル n を与える。禁止四組は共円または共線。固定点だけの辺は一定。任意の固定三点 T は一意の一般化円 C(T)（非共線なら外接円、共線ならその直線）を決め、追加点を含む辺が存在する必要十分条件は p∈C(T)。C(T)=L なら常時辺、その他では L との交点数が 0,1,2 のいずれかである。従って臨界位置集合 E はその合併から固定点を除いた有限集合で、|E|≤2 binom(n,3)。非臨界位置では、連結区間が異なってもラベル付き禁止四組族が同一なので合法手・ゲーム木・全合法局面のSGが等しい。C(T) が複数の三点に共通でも上界は成立する。臨界点におけるSGの変化は保証しない。独立例では実際にSGが変化する。

## Sharpness over arbitrary real boards
単位円上の n 個の相異なる点を選ぶ。各三点は非共線。各外接円の中心・半径は点座標の連続関数（非共線の範囲で線形方程式による）である。三点の組数は有限なので、十分小さい共通開近傍 U では各外接円の中心が原点に近く、半径が1に近い。例えば中心距離 <1/10、半径 >9/10 とできる。

U 内の点配置で三点共線、四点共円（または共線）になる条件はそれぞれ座標に関する非零行列式多項式の零集合。有限個の非零多項式の積は非零であり、その零集合は開球を含まない。従ってこれらを全て避けた配置が存在する。すると binom(n,3) 個の外接円は全て相異なる（同じなら少なくとも4点が共円）。中心距離 <1/10、半径 >9/10 なので、y=a, |a|<1/2 は全てに二点で横断的に交わる。異なる円同士の交点の y 座標と固定点の y 座標は有限集合なので、それを避ける a が選べる。そのとき全交点は相異なり固定点でもなく、ちょうど 2 binom(n,3) 個の臨界位置が実現する。開条件により固定点と a の座標は有理数にも選べる。

これは臨界位置数の厳密な上界であって、異なるラベル付きゲームの数の上界が同じ意味で鋭いとの主張ではない。この構成では各外接円に対応する二つの交点は同じ単一追加辺を作るため、ゲームのラベル付き禁止四組族は 1+binom(n,3) 種（固定点には禁止辺なし）。全ての実数点配置に対する、異なるゲーム数の鋭い上界は未検討。固定11×11格子の探索速度や臨界点の実際の格子上達成数についての主張ではない。

## Exact audit
verify.py uses Python Fraction and direct recursive determinant expansion, not floating points.
- For fixed integer 5 points (10,1),(1,11),(-10,2),(-3,-10),(7,-7), y=0, all ten circumcircles are distinct, all quadratics x²-u x+w have D>0, and no pair has a common root (subtract monic quadratics, compare exact rational possible root). Distinct roots = 20; no fixed points on trajectory; 11 game profiles. No fixed forbidden quadruples.
- For 6 fixed points and moving y=3, integers -24..24 reproduce 49 configurations. 43 have no edge and SG=1, six exceptional locations each have single edge and SG=0. Three distinct singleton edge labels plus empty.
- Four-point witness: p=(t,2) and fixed (0,0),(2,0),(0,2). t=1,3: SG0; t=2: SG1 from hypergraph recursive mex.

Elementary observation (circle-line intersection, rational formula); no priority/novelty claim. Repo searches at HEAD f071546e for moving point, one-point deformation, 移動点, 一点移動, 臨界位置, kinetic and circumcircle, etc. found no direct duplicate; this is a keyword screen, not exhaustive novelty audit.

## Polynomial-time trajectory corollary (parent suggestion)
Let p(t)=(x(t),y(t)) with both coordinates polynomial over R of degree ≤d, d≥1. The determinant with fixed three lifted rows (1,a,b,a²+b²) and moving row (1,x(t),y(t),x(t)²+y(t)²) is a polynomial of degree ≤2d. If identically zero then the edge involving the triple is permanent along the trajectory; otherwise there are at most 2d distinct real roots. Excluding fixed-point collisions, the total isolated *parameter times* for potential edge changes is ≤2d binom(n,3). This concerns parameter times and not distinct planar locations.

Sharpness: in the above sharp line construction translate the line to y=0 and choose L>0 so that the absolute x-coordinate of every circle intersection is <L. Set p(t)=(L T_d(t),0), t∈[-1,1], where T_d(cos θ)=cos(d θ) is the degree-d Chebyshev polynomial (standard recurrence T_0=1,T_1=z,T_{k+1}=2zT_k−T_{k−1}). Every value strictly between −1 and 1 has exactly d distinct preimages in (−1,1): solve cos(dθ)=c on d successive monotone half-periods, θ∈(0,π). Hence every sharp critical location is visited at d distinct times. Distinct locations give disjoint sets of times and there are exactly 2d binom(n,3) critical times. There are no fixed-point collisions since y=0 was chosen to avoid fixed points.

Parent located related kinetic geometry literature (different problem, Delaunay events): N. Rubin, "On Kinetic Delaunay Triangulations: A Near Quadratic Bound for Unit Speed Motions", https://arxiv.org/abs/1312.2194 ; not a citation claiming this game theorem or proving novelty.

## Sharp root win/loss exception count (parent suggestion)
In the above generic construction no fixed quadruple is forbidden. At a noncritical position the game is n+1 independent singleton moves, with SG=(n+1) mod 2. Every critical position introduces exactly one forbidden quadruple. The component on its four vertices is a game with exactly three moves remaining (until terminal), hence SG=1 by the elementary recursion alternating 0 and 1. The other n−3 vertices are independent singleton moves, giving total SG=1 xor ((n−3) mod 2) = n mod 2. Thus all 2 binom(n,3) exceptional locations reverse the empty-board win/loss outcome compared to the common noncritical outcome. The same applies to the polynomial-time sharpness construction at all 2d binom(n,3) exceptional times. This is an arbitrary real-board statement, not a fixed 11×11 grid result.

## Independent parent replay
A different exact integer fixed set n=6: (980,198),(317,943),(-661,750),(-981,-198),(-318,-944),(663,-752). Permutation-expanded determinant evaluated on y=0 yields 20 quadratics. All discriminants strictly positive, 190 pairwise Sylvester resultants nonzero, no fixed forbidden quadruples or fixed point on y=0. Exactly 40 distinct real intersections, 21 labeled forbidden families. `sharp.py` uses only integers. Independently compose with `x=2000*T_d(t)`; `polynomial.py` (SymPy 1.14.0) checks two roots of each original quadratic inside (-2000,2000), all 2d distinct real roots inside [-1,1] and exact pair gcd 1 for degrees d=1..6. Results: 40, 80, 120, 160, 200, 240 isolated times. This numerical witness concerns real coordinates, not all critical positions integer; the root outcome proof applies to each. Reproduction: `python verify.py | cmp - output.txt`, `python sharp.py | cmp - sharp.txt`, `python polynomial.py | cmp - polynomial.txt`. All three logs reproduced identically.
