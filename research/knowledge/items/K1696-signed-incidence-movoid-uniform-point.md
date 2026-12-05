---
id: K1696
title: "符号付き接続行列（Ising）表示: y=2x−1 と置くと W(3,q) の m-ovoid はちょうど A y = (2m−q−1)·1, y∈{±1}^V であり、hemisystem 値 m=(q+1)/2 では右辺が 0 になって『±1 カーネルベクトル』に退化する（q=5 の 3-ovoid で 156 本すべての line sum が 0 になることを実オブジェクトで確認）。さらに一様点 x₀=(m/(q+1))·1 がすべての 0≤m≤q+1 で box 緩和 {0≤x≤1, Ax=m·1} の厳密な実行可能解であることを証明し、box と接続行列から導かれる任意の線形緩和が原理的にどの m も排除できないことを示す。これにより K1658 が実験で溜めた『線形・階数・LP は盲目』が定理になり、緩和が効き得る必要条件『一様点が実行不可能になるよう変数空間を変える』が確定する"
kind: proposition
status: proved
topics: [geometry, verification, search-methods]
aliases:
- signed incidence form of m-ovoids
- m-ovoid is a plus-minus vector with constant line sums
- hemisystem value is the zero-RHS case
- uniform point makes every box relaxation feasible
- proof that linear relaxations cannot decide Q9.1
- relaxations can only work if the uniform point is infeasible
- why rank LP spectral and mod-p routes are all blind
relations:
- type: proves
  target: K1658
  note: "K1658 は線形緩和・整数緩和・剰余緩和が全て盲目であることを実験で記録した。本項はそのうち『box と接続行列のみに由来する線形緩和』を全 q・全 m について証明する。剰余緩和（mod p）と SDP は本項の対象外で、それぞれ K1605 と K1582 が別に扱う"
- type: related
  target: K1652
  note: "K1652 の spread 分解は lossless な線形系である。本項の定理はその例外性を説明する: 変数空間が『点の 0/1 変数』から『spread 上の値』に変わるので一様点 x₀ がそもそも表現できず、盲点を回避している。つまり lossless な線形化は一様点を含まない線形化でなければならない"
- type: depends_on
  target: K1663
  note: "点側 A x = m·1 と直線側 Aᵀ y = m·1 は別問題だという非自己双対性を前提にする。本項の定理は両側に同じ形で適用される（A を Aᵀ に替えるだけ）ので、非自己双対性を弱めない"
- type: related
  target: K1659
  note: "K1659 は既知の奇数 m が hemisystem 値だけであることを記録した。本項は hemisystem 値を代数的に特徴づける: それがちょうど右辺 0、すなわち線形写像の核に入る唯一の m である"
- type: related
  target: K1687
  note: "K1687 の Q(4,9) で残った m=5 はちょうど (q+1)/2 = 5、つまり本項の右辺 0 の場合である。本項はその特殊性が偶発でないことを示す"
artifacts:
- path: research/experiments/w37-signed-incidence-ising-20261205/ising.py
  role: source
  note: "符号付き接続行列の実装。自前の交代形式（GF(9) では −1 が q−1 でないことに注意）から W(3,q) を構成し、|Ω|=|Λ|=(q+1)(q²+1)、各直線 q+1 点、各点 q+1 本を assert。q=3,4,5,7,9 で 4 体すべて構築を確認"
- path: research/experiments/w37-signed-incidence-ising-20261205/blindness.py
  role: verifier
  note: "本項の代数的主張の厳密検査。q=3,5,7,9 の両側 × m=0..q+1 の 64 ケースで、行和・列和が q+1、x₀ が box 内、y₀ が [−1,1] 内、算術が厳密であることを assert"
- path: research/experiments/w37-signed-incidence-ising-20261205/output/blindness.json
  role: data
  note: "all_uniform_feasible = true（64 ケース全部）。real_object_signing に q=5 m=3 の実オブジェクトの line sum ヒストグラム {0: 156} を保存"
- path: research/experiments/w37-signed-incidence-ising-20261205/output/ising_q5_m3_point.json
  role: data
  note: "符号化の検証に使った実オブジェクト。q=5 の 3-ovoid（78 点、全 156 直線で交点 3）を独立に再発見した解"
scope: "命題部分（同値性と一様点定理）は全 q・全 m に対する証明。計算で確認したのは q=3,5,7,9 の両側 64 ケースの代数と、q=5 m=3 の実オブジェクト 1 個での符号化。**非線形緩和（SDP・SOS）は本項の対象外**で、degree-2 SDP の盲目性は K1582 が別に記録している。本項は Q9.1 の真偽について何も主張しない。排除するのは『一様点を含む線形緩和』という方法クラスだけであり、厳密な整数探索・CP・分枝限定は影響を受けない。"
evidence: |
  記号: W(3,q) は Ω（|Ω| = (q+1)(q²+1) 点）と Λ（同じ本数の totally isotropic 直線、各 q+1 点、
  各点 q+1 本）。A を点 × 直線の 0/1 接続行列とすると

      A·1_Λ = (q+1)·1_Ω ,        1_Ωᵀ·A = (q+1)·1_Λᵀ .

  **(1) 同値性（証明）**: x ∈ {0,1}^Ω に対し y = 2x − 1 と置く。このとき
      ```
        A y = 2 A x − A 1 = 2 A x − (q+1)·1 .
      ```
      よって `A x = m·1` ⟺ `A y = (2m − q − 1)·1`。逆に y ∈ {±1}^Ω と
      `A y = c·1` から x = (y+1)/2 ∈ {0,1}^Ω が復元され `A x = (c + q+1)/2 · 1`
      なので m = (c+q+1)/2。すなわち **0/1 の m-ovoid と、すべての直線和が
      等しい ±1 ベクトルは、m を c = 2m − q − 1 で読み替えて完全に同値**。
      直線側（m-cover、K1663 の意味で Q(4,q) の m-ovoid）は A を Aᵀ に
      替えるだけで同じ議論が通る。

  **(2) hemisystem 値は右辺 0（系）**: c = 0 ⟺ m = (q+1)/2。つまり
      **hemisystem 値の m-ovoid はちょうど A の核に入る ±1 ベクトル**である。
      これは hemisystem が特別扱いされる理由の代数的な正体で、右辺が 0 に
      なる唯一の m である。q=5 では (q+1)/2 = 3 なので保存済み 3-ovoid が
      この場合に当たり、実際に 78 点の符号化 y で **全 156 直線の和が 0**
      になることを実行で確認した（`blindness.json` の
      `block_sum_histogram: {0: 156}`）。q=9 では (q+1)/2 = 5 で、K1687 の
      唯一の残り m=5 がまさにこの場合である。

  **(3) 一様点定理（証明）**: `x₀ = (m/(q+1))·1_Ω` と置くと
      ```
        A x₀ = (m/(q+1)) · (q+1)·1 = m·1 ,
      ```
      かつ `0 ≤ m/(q+1) ≤ 1` ⟺ `0 ≤ m ≤ q+1`。したがって
      **任意の m ∈ [0, q+1] に対して box 緩和 P_m = {x ∈ [0,1]^Ω : A x = m·1}
      は空でない**。P_m は全ての 0/1 m-ovoid を含む凸集合なので、
      **P_m に含まれる任意の緩和もまた空でない**。すなわち
      「box と接続行列から導かれる線形緩和」は、どの m についても
      『m-ovoid が無い』ことを導けない。これは m について一様で、
      q にも依存しない。
      符号付き側では同じ点が `y₀ = ((2m−q−1)/(q+1))·1` で、`y₀ ∈ [−1,1]^Ω`
      も同じ範囲で成り立つ。

  **(4) 厳密検査（実行）**: `blindness.py` が q=3,5,7,9 の両側 × m=0..q+1 の
      64 ケースで、行和・列和が q+1、x₀ の box 内性、y₀ の [−1,1] 内性、
      整数算術の厳密性をすべて assert し、`all_uniform_feasible = true`。
      幾何は自前の交代形式から構成し、|Ω| = |Λ| = (q+1)(q²+1)、各直線 q+1 点、
      各点 q+1 本を assert 済み。

  **(5) これが説明すること**: K1658 は階数（GF(2)・Q 上とも 225）・LP・
      スペクトル・mod p を順に試して全て盲目だったことを実験で記録した。
      本項 (3) はその理由を与える: **一様点はすべての m で同時に実行可能**
      なので、m を分離する情報は『box と接続行列』の外側にしかない。
      とくに「LP を解いて目的関数の値を見る」型のアプローチは、目的関数が
      何であれ実行可能解を返すので、原理的に無情報である。

  **(6) 緩和が効くための必要条件（設計原理）**: (3) の対偶として、緩和 R が
      m を排除し得るのは **y₀（または x₀）が R に入らないとき**だけである。
      一様点は接続構造だけから作られるので、これを排除するには
      **変数空間そのものを変える**しかない。K1652 の spread 分解が
      lossless なのはまさにこの理由で、変数が『点の 0/1』から
      『固定した spread 上の値』に変わり、x₀ がそもそも表現できない。
      逆に言えば、**一様点を含む線形化を lossless にすることはできない**。
      これは今後の緩和設計に対する明示的な判定条件になる。

  **(7) 限界**: 本項は方法クラスを閉じるだけで Q9.1 の真偽には触れない。
      非線形緩和は (3) の射程外である。実際 `Σ y_i² = n` は m-ovoid から
      従う非線形条件で、y₀ はこれを満たさない（‖y₀‖² = (c/(q+1))²·n < n）。
      ただしこれを SDP に持ち込むと rank 制約が落ちて K1582 の盲目性に
      戻る。厳密整数探索（分枝限定・CP）は本項の制約を受けない。
---

## 命題

`W(3,q)` の 0/1 m-ovoid と「全直線和が等しい ±1 ベクトル」は、`m` を
`c = 2m − q − 1` で読み替えて完全に同値である。hemisystem 値 `m = (q+1)/2`
だけが右辺 0 の場合で、そこでは m-ovoid は接続行列の核に入る ±1 ベクトルに
なる。さらに一様点 `x₀ = (m/(q+1))·1` が全ての `0 ≤ m ≤ q+1` で box 緩和の
実行可能解なので、box と接続行列に由来する線形緩和はどの `m` も排除できない。

## 範囲と限界

同値性と一様点定理は全 `q`・全 `m` の証明。計算で確認したのは `q=3,5,7,9` の
両側 64 ケースの代数と、`q=5` `m=3` の実オブジェクト 1 個での符号化。
非線形緩和（SDP・SOS）は対象外で、degree-2 SDP の盲目性は K1582 が別に扱う。
Q9.1 の真偽には触れない。
