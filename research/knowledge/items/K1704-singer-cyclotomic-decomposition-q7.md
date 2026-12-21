---
id: K1704
title: "Singer 群の 25 指標による W(3,7) の m-ovoid 系の完全分解 — 階数 225 は 9+36+180 に分かれ、nullity 175 は 25×7 で完全に一様。軌道カウント緩和の不変因子はすべて 1 なので m=3 を含む全ての m で整数解を持ち、数え上げ型の議論は原理的に Q9.1 を決められない（m=1 も feasible という対照つき）"
kind: computation
status: computed
topics: [geometry, search-methods, verification]
aliases:
- cyclotomic decomposition of the W(3,7) m-ovoid system by the 25 characters of a Singer group
- rank 225 splits as 9 plus 36 plus 180 over character orders 1, 5, 25
- the 175-dimensional ghost is 25 copies of a 7-dimensional kernel
- all invariant factors of the Singer orbit-count matrix are 1
- no counting argument on Singer orbits can exclude m=3
- the orbit-count relaxation is strictly weaker because m=1 is feasible
relations:
- type: related
  target: K1663
  note: "K1663 は点側と直線側で答えが異なることを示した。本項はその線形版の精密化で、行列の核が指標ごとに 7 次元ずつ完全に均等に分布していることを exact に示す。つまり『点と直線を対称に扱う議論が無力』である理由が、rank の偏りではなく rank の完全な一様性にあると分かる"
- type: verifies
  target: K1653
  note: "K1653 は位数 25 の 16 軌道で 2-ovoid が 4 個、3-ovoid が 0 個と記録した。本項は別の Singer 元と別の symplectic 基底で、C(16,4)=1820 の合併のうち 2-ovoid がちょうど 4 個で 16 軌道を分割することを独立に再現した。軌道ラベルは基底依存なので 4 部分集合の番号は K1653/K1697 と一致しない"
- type: related
  target: K1642
  note: "K1642 は 3-ovoid が加法的に到達不能（既知 m-ovoid の disjoint 合併にならない）ことを示した。本項は別種の到達不能で、Singer 軌道カウントという数え上げ緩和が整数解を持ってしまうため、合同式・パラメータ型の議論では m=3 を排除できないことを示す。両者は異なる主張であり、本項は K1642 を否定しない"
- type: related
  target: K1520
  note: "K1520 の ghost 定理は 4 分割から (m/8)·1 が全ての方程式を満たすことを使う。本項はその 175 次元核の位置を指標別に特定し、χ=1 のブロック（16×16 軌道カウント行列）の不変因子がすべて 1 であることを示す。緩和が弱いのは次元が大きいからだけでなく、整数格子が飽和しているからでもある"
- type: related
  target: K1524
  note: "K1524 は SNF による路線を閉じた。本項はその SNF を軌道カウント行列 N に対して実行し、非零不変因子が全て 1 であることを示す。これが『SNF で何も出ない』ことの構造的な理由である"
- type: related
  target: K1697
  note: "K1697 は Singer 不変な m-ovoid の国勢調査で、点側 m=3 が 0 個、直線側は全 m で 0 個と報告した。**ただし直線側のこの 0 個は K1697 の Singer 元に固有の結果である。**K1707 は別の Singer 元で直線側 m=1 に g 不変な spread を明示構成しており、直線側の一般形としては成り立たない。本項はその 0 個が対称還元の限界であるだけでなく、軌道カウント緩和という一段弱い条件ですら m=3 を排除できないことを示す。よって 0 個は『その群で不変な解が無い』以上の意味を持たないという K1697 の scope 記述を、より強い形で裏づける。なお軌道合併に限ると m=0,2,4,6,8 で個数 1,4,6,4,1 となり、K1697 の点側の値と一致する"
- type: related
  target: K1692
  note: "K1692 の 3-cover（直線側 m=3、Singer 不変でない）を本項の集約式の実在検証に使った。16 個の直線軌道カウントが全て 0 と 25 の間にあるという最悪ケースで、集約式が厳密に 75 になることを確認した"
artifacts:
- path: research/experiments/w37-cyclotomic-incidence-20261205/geom.py
  role: solver
  note: "W(3,7) の幾何。400 点 400 等方直線、8 点/直線、8 直線/点、垂直対 11200 = 400·C(8,2) が各々唯一の等方直線上にあることを assert。symplectic 形式は切替可能（form_std は座標 (0,2)/(1,3)、form_fmx は (0,1)/(2,3) で K1692 の座標系）"
- path: research/experiments/w37-cyclotomic-incidence-20261205/singer_fourier.py
  role: solver
  note: "位数 25 の Singer 元を探索（B を保ち、点も直線も 16 軌道 ×25、M と可換を assert）。Ramanujan 和による有理冪等元 P_1, P_5, P_25 を作り、rank(M P_d) を 400×400 の mod p 階数で求める。rank_p ≤ rank_Q で 3 成分の和が rank(M)=225 に一致するので各成分の mod p 階数は真の有理階数に等しい（自己証明）。冪等元の和が単位元であることも assert"
- path: research/experiments/w37-cyclotomic-incidence-20261205/orbit_counts.py
  role: solver
  note: "軌道カウント行列 N を作り、rank 9、N·1=8·1、C(16,4)=1820 から 2-ovoid を全数探索（4 個、16 軌道を分割）、非零不変因子が全て 1 であることを単模対角化で示し、N c = 25m·1 の整数可解性を厳密判定。0≤c≤25 の有界版は ILP で解き、各証人を整数として厳密に再検証"
- path: research/experiments/w37-cyclotomic-incidence-20261205/validate_three_cover.py
  role: verifier
  note: "K1692 の w37_dual.json から 150 本の座標だけを読み（構成コードは import しない）、各点がちょうど 3 本に載ること、直線軌道カウントが全て 0 と 25 の間であること、集約式が全 16 点軌道で厳密に 75 であることを assert"
- path: research/experiments/w37-cyclotomic-incidence-20261205/output/cyclotomic_rank.json
  role: data
  note: "form_std での分解。rank_M 225、d=1 は (rank 9, dim 16, kernel 7)、d=5 は (36, 64, 28)、d=25 は (180, 320, 140)、和 225、各 r_d = 9"
- path: research/experiments/w37-cyclotomic-incidence-20261205/output/cyclotomic_rank_fmx.json
  role: data
  note: "form_fmx での同一計算。9 / 36 / 180 / 和 225、r_d = 9 で完全一致。Singer 行列だけが異なる"
- path: research/experiments/w37-cyclotomic-incidence-20261205/output/orbit_counts.json
  role: data
  note: "form_std。rank_N 9、kernel 7、2-ovoid の軌道集合 [0,4,12,13] [1,3,14,15] [2,6,8,11] [5,7,9,10]、非零不変因子 9 個すべて 1、m=0..8 の整数可解性すべて true、有界証人 9 個すべて exactly verified"
- path: research/experiments/w37-cyclotomic-incidence-20261205/output/orbit_counts_fmx.json
  role: data
  note: "form_fmx。rank_N 9、2-ovoid の軌道集合 [0,5,11,14] [1,3,8,15] [2,4,6,12] [7,9,10,13]（ラベルは基底依存）、不変因子すべて 1、m=0..8 すべて可解、有界証人すべて exactly verified"
- path: research/experiments/w37-cyclotomic-incidence-20261205/output/validate_three_cover_fmx.json
  role: data
  note: "実在 3-cover の検証。150 本、被覆ヒストグラム {3:400}、直線軌道カウント [7,8,5,10,13,12,10,12,10,7,10,9,13,6,6,12]（16 個すべて 0 と 25 の間）、集約は全 16 点軌道で 75、aggregate_all_75 true"
- path: research/experiments/w37-cyclotomic-verify-20261205/src/verify_w37.py
  role: verifier
  note: "独立検証の本体（別実装）。自前の GF(7)、PG(3,7) の全 2850 直線の総当たり列挙、Bareiss による厳密階数。本項のコードは一切 import しない"
- path: research/experiments/w37-cyclotomic-verify-20261205/output/verify.json
  role: data
  note: "独立検証の結果。claim1 から claim5 まで全て PASS、geometry_hash 121c9e18。Bareiss と mod p 3 素数と SVD で rank 225、整数ゼロベクトル 175 本を厳密検証、成分次元 16/64/320 と制限階数 9/36/180 を Q 上 exact に再計算"
- path: research/experiments/w37-cyclotomic-verify-20261205/output/witness_pointlevel.json
  role: data
  note: "m=1 と m=3 の軌道カウント証人を N を経由せず点レベルで検証した記録。全 400 直線で 1 および 3 になることを確認"
scope: "q=7 の 1 つの Singer 部分群（位数 25）に関する exact な線形代数と、その軌道カウント緩和の整数可解性。2 つの非同値な symplectic 基底で同じ数値を確認したが、Singer 部分群は各基底で 1 個ずつ、独立検証を含めて 3 個を見ただけである。**Q9.1 は決定しない。**本項が示すのは (a) 175 次元核の指標別の位置と一様性、(b) 軌道カウント緩和が全ての m で整数解を持つこと、(c) その緩和が厳密に弱いこと（m=1 が feasible）であって、3-ovoid の非存在でも存在でもない。数え上げ・パラメータ・合同式・パリティ型の議論が無力であることの証明であり、非線形な議論の可能性は排除しない。"
evidence: |
  幾何の検証（form_std と form_fmx の両方で同一）
    num_points 400, num_lines 400, points_per_line 8, lines_per_point 8,
    all_lines_totally_isotropic true, perpendicular_pairs 11200,
    perp_pairs_equal_400_times_C8_2 true, perp_pair_on_unique_line true.
    独立検証では PG(3,7) の全 2850 直線を総当たりし、等方なものがちょうど 400 本で
    こちらの直線集合と一致することも確認した。

  階数の分解（両基底で完全一致、自己証明つき）
    rank(M) mod p = 225.
    d=1  rank 9   dim 16   r_d 9   kernel 7
    d=5  rank 36  dim 64   r_d 9   kernel 28
    d=25 rank 180 dim 320  r_d 9   kernel 140
    sum of component ranks = 225 = rank(M).
    各成分で rank が phi(d) で割り切れる（9, 9, 9）ことも理論と整合する。
    よって 25 指標すべてで 16×16 Fourier ブロックの階数は 9、核は 7 次元、
    合計 nullity = 7 + 28 + 140 = 175 = 25 × 7。

  軌道カウント行列 N
    rank N = 9（fractions による厳密消去と単模対角化の両方で一致）、kernel 7。
    N·1 = 8·1、1^T N = 8·1^T（行和も列和も 8）。
    単模行列 U, V による対角形 D = U N V の非零成分はすべて ±1（9 個）。
    SNF は同値不変量で、対角行列の不変因子は 1 の連続 gcd 商なので、これは
    N の非零不変因子がすべて 1 であることを意味する。よって N(Z^16) は飽和格子で、
    N c = b が整数解を持つのは b が実行空間に入るとき、かつそのときに限る。
    1 は行空間に入る（N·1 = 8·1）ので、全ての m で N c = 25m·1 は整数解を持つ。
    m=0..8 の有界版（0 ≤ c_j ≤ 25）も ILP で feasible で、証人を整数として
    厳密に再検証した（例 m=3 の form_std 証人
    [25,10,1,1,0,19,19,0,20,18,1,0,8,17,11,0]）。m=9 が不可なのは
    Σc = 50m = 450 > 400 という自明な理由である。

  対照
    m=1 は Thas により非存在（K1519/K1691 が記録）だが、緩和は feasible
    （form_std 証人 [12,7,1,2,0,2,0,1,1,3,0,0,5,7,0,9]、form_fmx 証人
    [9,12,1,5,1,0,0,0,7,3,1,7,0,2,2,0]）。よって緩和は真の問題より厳密に弱い。

  2-ovoid の独立再現
    C(16,4) = 1820 の軌道合併のうち、全ての直線軌道で Σ N[k][j] = 2 となるものは
    ちょうど 4 個で、16 軌道を分割する。form_std では
    [0,4,12,13] [1,3,14,15] [2,6,8,11] [5,7,9,10]、form_fmx では
    [0,5,11,14] [1,3,8,15] [2,4,6,12] [7,9,10,13]（ラベルは基底依存）。
    各 2-ovoid について N·1_{J_i} = 2·1 を assert した。独立検証は自前のラベルで
    [0,2,10,11] [1,7,13,15] [3,5,8,9] [4,6,12,14] を得ており、本項の form_std と
    同じ Singer 行列・同じ形式に合わせると本項の 4 集合と完全一致した。
    軌道合併に限った m-ovoid の個数は m=0,2,4,6,8 で 1,4,6,4,1（奇数 m は 0）。

  実在オブジェクトによる集約式の検証
    K1692 の 3-cover（直線側 m=3、Singer 不変でない）150 本を、座標だけから
    本項の幾何に写して検証した。被覆ヒストグラム {3:400}、直線軌道カウント
    [7,8,5,10,13,12,10,12,10,7,10,9,13,6,6,12]、16 個すべてが 0 と 25 の間、
    集約 Σ_k N[k][j] c_k は全 16 点軌道で厳密に 75。つまり実解は最大限に
    非不変でありながら集約式を厳密に満たす。

  限界
    1 つの Singer 部分群しか見ていない（Sp(4,7) には他にも位数 25 の元がある）。
    緩和の feasible は存在の証明ではなく、infeasible なら非存在の証明になるが
    infeasible にはならなかった。Q9.1 は未決のまま。
---

## 独立検証

`research/experiments/w37-cyclotomic-verify-20261205/` に、本項のコードを一切
import しない別実装がある（自前の GF(7)・自前の PG(3,7) 直線列挙・Bareiss による
厳密階数）。5 項目すべて PASS。

| 項目 | 結果 | 独立に得た数値 |
| --- | --- | --- |
| 幾何 | PASS | 400 点 400 直線、8/8、垂直対 11200 が各々唯一の等方直線上。PG(3,7) の全 2850 直線のうち等方は 400 |
| rank M | PASS | Bareiss 225、mod p（3 素数）225、SVD 225、整数ゼロベクトル 175 本を厳密検証 |
| Singer と指標分解 | PASS | 第 3 の Singer 元（最小多項式 x⁴+5x³+5x²+5x+1、自己相反）で点も直線も 16×25、成分次元 16/64/320、制限階数 9/36/180（Q 上 exact）、和 225 |
| 2-ovoid | PASS | 1820 の合併のうちちょうど 4 個、各 100 点が全 400 直線と 2 点で交わり、16 軌道を分割 |
| 軌道カウント緩和 | PASS | m=0..8 すべて feasible。m=3 の証人を N を経由せず点レベル（各直線で 3）でも確認 |

指摘を受けて 2 点を直した。

1. `diagonal_of_N` というキー名は誤解を招く。中身は単模変換後の対角形の対角成分で
   あり、N 自身の対角成分ではない。`diagonal_form_of_N` に改名し、非零成分が
   すべて 1 であることから不変因子がすべて 1 になる理由を JSON に明記した。
2. 上記の改名に伴い JSON を再生成した（数値は不変）。
