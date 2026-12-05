---
id: K1707
title: "直線側の因子辞書 — 4 個の 2-ovoid から作る 100 頂点 8-regular グラフ G_i により『直線側 m-ovoid ⟺ 4 個全ての G_i の同時 m-factor』が成り立つ（実在 3-cover で検証）。副産物として 4 個の 2-ovoid はスペクトルが 2+2 に分かれ単一軌道でないこと、および Singer 不変な spread が実在することを示し、K1697 の直線側『全 m で 0 個』が一般には成り立たないことを訂正する"
kind: computation
status: computed
topics: [geometry, search-methods, verification]
aliases:
- graph dictionary for the line side of W(3,7)
- line side m-ovoid equals a simultaneous m-factor of the four 2-ovoid graphs
- the four 2-ovoid graphs split into two isomorphism classes of two
- a Singer-invariant spread exists in W(3,7)
- correction to the line-side census of K1697
- the point side has no factor dictionary because Q(4,7) m=2 is open
relations:
- type: related
  target: K1704
  note: "K1704 は同じ Singer 元の系列で軌道カウント緩和を閉じた。本項はその 4 個の 2-ovoid から別の構造（グラフ）を作る。K1704 の『Singer 不変 census は直線側全 m で 0』という K1697 の要約は、本項で m=1 について反例が出たので、そちらの記述も本項を参照する形に補った"
- type: refutes
  target: K1697
  note: "K1697 は直線側が 1≤m≤7 のすべてで 0 個と報告した。本項は同じ機何で別の Singer 元（位数 25）を用い、直線側 m=1 に g 不変な spread を明示構成した（50 本、各点ちょうど 1 回、g 不変を assert）。よって『直線側に Singer 不変な m-ovoid は存在しない』という一般形の主張は偽である。本項の時点では『彼らの g に固有の結果かもしれない』と留保したが、K1708 が位数 25 元は 5 類しかないことを示し、5 類すべてで直線側 m=1 が 1 個になることを確かめたので、その留保は解消済みである（類の違いでは 0 個は説明できない）"
- type: related
  target: K1663
  note: "K1663 は点側と直線側で答えが異なることを示した。本項はその理由の一つを構造的に与える。辞書は点の 4 分割（2-ovoid 分割）から作るので直線側にしか存在せず、点側の双対を作るには直線側 2-ovoid が 4 個必要で、その存在は BLP の未決 Q(4,7) m=2 そのものである"
- type: related
  target: K1692
  note: "K1692 の 3-cover（直線側 m=3、Singer 不変でない）を辞書の検証に使った。150 本が 4 個の G_i すべてで 3-factor になることを assert した。実在の非不変解が辞書で正しく写るので、辞書は定義の言い換えではなく作業する道具になっている"
- type: related
  target: K1691
  note: "K1691 が記録した BLP の未決 Q(4,7) m=2 は、本項の辞書では『4 個の G_i の同時 2-factor が存在するか』と言い換えられる。本項は存在も非存在も示さないが、Singer 軌道の合併に限ると 2-cover は 0 個（C(16,4)=1820 を全数）である"
- type: related
  target: K1653
  note: "K1653 の 4 分割（点の 2-ovoid 分割）を本項の辞書の入力にした。分割の存在自体は K1653/K1697/K1704 で三重に確認済みで、本項でも 1820 の合併から 4 個を再発見して分割を assert した"
artifacts:
- path: research/experiments/w37-line-side-factor-dictionary-20261205/geom.py
  role: solver
  note: "W(3,7) の幾何（400 点 400 等方直線、8/8）。symplectic 形式を form_std と form_fmx で切替可能"
- path: research/experiments/w37-line-side-factor-dictionary-20261205/factor_dictionary.py
  role: solver
  note: "本体。Singer 元（位数 25、点も直線も 16×25 を assert）を探索し、1820 の点軌道合併から 2-ovoid を 4 個見つけて分割を assert。各 2-ovoid から G_i を作り（100 頂点 400 辺 8-regular、直線と辺の全単射を assert）、スペクトルと C_25 の 25 個の 4×4 Fourier ブロック分解を比較。実在 3-cover が 4 個すべてで 3-factor になることを assert"
- path: research/experiments/w37-line-side-factor-dictionary-20261205/singer_side_census.py
  role: solver
  note: "両側の Singer 不変 m-ovoid を全数。直線側は各点軌道 j について sum_{k in comb} N[k][j] = m、点側は各直線軌道 k について sum_{k in comb} N[k][j] = m と、和を取る添字が側で入れ替わる（ここを取り違えると直線側で点側の答えが出る）。m=1 で見つかった spread は実際の 50 本で被覆を数え直して検証"
- path: research/experiments/w37-line-side-factor-dictionary-20261205/output/factor_dictionary.json
  role: data
  note: "form_std。2-ovoid 軌道集合 [(0,10,12,14),(1,4,9,15),(2,5,7,13),(3,6,8,11)]、G_i は 100 頂点 400 辺 8-regular、スペクトルは 25 個の 4×4 ブロックの合体に一致、整数固有値 {−1,1,3,6,8}、二部でない、スペクトルは 2 種類（2+2）"
- path: research/experiments/w37-line-side-factor-dictionary-20261205/output/factor_dictionary_fmx.json
  role: data
  note: "form_fmx。同じ 2+2 分裂、同じ Fourier 一致、そして実在 3-cover が 4 個すべてで 3-factor（degree_set {3}、辺 150）"
- path: research/experiments/w37-line-side-factor-dictionary-20261205/output/singer_side_census.json
  role: data
  note: "form_std の完全表。点側 m=0..8 が 1,0,4,0,6,0,4,0,1、直線側が 1,1,0,0,12,0,0,1,1。explicit_spread_check に 50 本・各点 1 回・g 不変の記録"
- path: research/experiments/w37-line-side-factor-dictionary-20261205/output/singer_side_census_fmx.json
  role: data
  note: "form_fmx の同じ表。点側・直線側とも form_std と完全一致（直線側 1,1,0,0,12,0,0,1,1）"
scope: "q=7 の 1 つの Singer 部分群（位数 25、点も直線も 16 軌道 ×25 という条件を満たすもの）と、そこから定まる 4 個の 2-ovoid、および実在 3-cover 1 個に対する計算。2 つの非同値な symplectic 基底で同じ表が出ることを確認したが、Singer 元は各基底で 1 個ずつしか見ておらず、Sp(4,7) の位数 25 元の類を分類してはいない。**Q9.1 も Q(4,7) の m=2 も決定しない。**辞書は言い換えであり、そこから出る必要条件（各 G_i が m-factor を持つ）は、2k-regular グラフが必ず 2-factor を持つ（Petersen）ので空である。K1697 への訂正は『一般形の主張が偽』という范围に限られ、彼らの g に対する計算の再現・反証はしていない。"
evidence: |
  4 分割（入力）
    C(16,4) = 1820 の点軌道合併のうち、全 400 直線とちょうど 2 点で交わるものは
    ちょうど 4 個で、400 点を分割する。form_std では
    (0,10,12,14) (1,4,9,15) (2,5,7,13) (3,6,8,11)。各直線の 8 点は 4 個の
    2-ovoid に 2 点ずつに分かれる（この assert が辞書の前提）。

  辞書（構成と全単射）
    各 2-ovoid P_i について、直線 L を L ∩ P_i（2 点）に対応させると
    100 頂点 400 辺 8-regular のグラフ G_i ができる。400 直線 → 400 辺は
    単射（同じ辺を与える 2 直線は無い）で、辺の総数も 400 なので全単射。
    Y を直線集合とすると、点 p ∈ P_i を通る Y の本数は p の F_i(Y) における次数。
    よって Y が直線側 m-ovoid ⟺ 全ての i で F_i(Y) が G_i の m-factor。

  辞書の実在検証（非自明な対象で確認）
    K1692 の 3-cover 150 本を座標から本項の幾何に写すと、4 個の G_i すべてで
    選ばれた辺が 150 本、全 100 頂点の次数がちょうど 3（degree_set {3}）。
    つまり同時 3-factor になっており、辞書が実在の非 Singer 不変解を正しく写す。

  G_i の構造
    スペクトルは C_25 の 25 個の 4×4 Fourier ブロックの固有値の合併に一致
    （数値的に一致を確認）。整数固有値は {−1,1,3,6,8}、最小固有値 −5.873784
    （別の 2 個は −5.556278）で、−8 が無いので二部でない。

  4 個の 2-ovoid は 2+2 に分かれる
    4 個の G_i のスペクトルは全て等しくはなく、ちょうど 2 種類（2 個ずつ）。
    スペクトルは同型不変量なので、4 個の 2-ovoid は Sp(4,7) の単一軌道には
    入らない（少なくとも 2 類）。両基底で同じ 2+2 分裂。

  Singer 不変 census（両側、同じ g）
    点側 m=0..8: 1, 0, 4, 0, 6, 0, 4, 0, 1（K1653/K1697 と一致）
    直線側 m=0..8: 1, 1, 0, 0, 12, 0, 0, 1, 1
    直線側 m=1 の 1 個は実際の 50 本で、各点ちょうど 1 回、g 不変を assert。
    補集合対称（m と 8−m の個数が一致）が両側で成立。
    両基底で同一の表。

  限界
    必要条件（各 G_i が m-factor を持つ）は Petersen により空。
    Q9.1 も Q(4,7) m=2 も未決。Singer 元は 2 個しか見ておらず類の分類は無い。
---

## 何が新しいか

**(1) 直線側だけに存在する辞書。** 点の 4 分割（2-ovoid 分割）を使うと、直線側の
m-ovoid が「4 個のグラフの同時 m-factor」になる。spread は同時完全マッチング、
3-cover は同時 3-factor。実在の 3-cover で検証したので、定義の言い換えではなく
作業する道具になっている。

**(2) 点側に双対が無いことの構造的な理由。** 辞書の入力は点の 2-ovoid 分割である。
点側に同じことをするには直線を 2-ovoid に 4 分割する必要があり、それは直線側
2-ovoid を 4 個並べること、つまり BLP の未決 Q(4,7) m=2 そのものである。したがって
K1663 の点直線非対称は手法の偶然ではなく、片側だけが分割由来のグラフ構造を持つ。

**(3) 4 個の 2-ovoid は 2+2 に分かれる。** 4 個の G_i のスペクトルはちょうど 2 種類。
よって 4 個は単一軌道ではない。これは今回の 4 分割を「同質な 4 つ組」として
扱ってよいかの判断に効く。

**(4) K1697 の直線側の一般形は偽。** Singer 不変な spread が実在する。これは
古典的にも予想される（位数 q²+1 = 50 の Singer 周期は spread の 50 本に正則に
作用し、その 2 乗は位数 25 で 2 軌道になる）。K1697 の 0 個は彼らの g に
ついての事実であって、直線側の性質ではない。本項の同じ g では直線側 m=4 が 12 個。

## 途中で踏んだ罠（記録）

直線側の条件は「各点軌道 j について sum_{k in comb} N[k][j] = m」で、点側は
「各直線軌道 k について sum_{j in comb} N[k][j] = m」。和を取る添字が側で
入れ替わる。最初これを取り違えて、直線側で点側の答え（4 個）が出た。危うく
「Q(4,7) m=2 を構成した」と記録するところだった。修正後は 0 個で、K1697 の
直線側 m=2 が 0 個であることと整合する。
