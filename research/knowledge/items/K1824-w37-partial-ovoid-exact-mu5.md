---
id: K1824
title: "W(3,q) の最大 partial ovoid（cap 数）: μ(2)=5・μ(3)=7・μ(5)=18 を厳密決定、μ(7) ∈ [33,43]。Tallini の q²−q+1 上界は q=5 で未達（21 対 18）で、厳密値は (q+1)²/2 の ±1 に入る"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- "the maximum partial ovoid of W(3,5) has exactly 18 points"
- "the maximum partial spread of Q(4,5) has exactly 18 lines"
- "Tallini's bound q^2-q+1 for partial ovoids of W(3,q), q odd, is not attained at q=5"
- "mu(W(3,q)) is 5, 7, 18 for q = 2, 3, 5 and lies in [33,43] for q = 7"
- "the exact values of mu(W(3,q)) sit within 1 of (q+1)^2/2, about half of Tallini's bound"
relations:
- type: related
  target: K1513
  note: "K1513 は W(3,7) の K(1) を 33 ≤ K(1) ≤ 43 とし、343 点の誘導グラフ上の MILP で下界 33・双対界 45 を得た。本項の独立実装（ILS と分枝限定）も 33 を出す。上界は Tallini の 43 のままで、改善していない。"
- type: related
  target: K1600
  note: "K1600 は W(3,5) のラダーで「最大 partial ovoid 18」と記しつつ、証拠としては 18 ≤ K(1) ≤ 25（Hoffman 26 から ovoid 非存在で 25）しか与えていなかった。本項は 18 を上界側からも確定させ、25 と 26 の緩さを実際の値で置き換える。"
- type: related
  target: K1518
  note: "K1518 の K(s) ラダーで未決なのは s=1,3,5,7 の 4 段。本項は s=1 段（K(1)、最大 partial ovoid）を q=3,5 で確定し、q=7 では [33,43] のまま据え置く。K(1)=50s の達成は s-ovoid の存在と同値という整理はそのまま。"
- type: related
  target: K1463
  note: "K1463 は W(3,3) の s=1 ゲームの全 40,055 局面を列挙し、最大 partial ovoid を 7 とした。本項の分枝限定も q=3 で 7 を返す。これは本項の較正（既知の全数え上げとの一致）にあたる。"
- type: related
  target: K1716
  note: "K1716 は W(3,q) と Q(4,q) の双対（m-cover ↔ m-ovoid）を扱う。本項は同じ双対を partial 版で使い、W(3,q) の partial ovoid を Q(4,q) の partial spread として独立に数え直して同じ値を得る。"
- type: related
  target: K1519
  note: "K1519 は m-ovoid の非存在・存在の文献状況をまとめ、Thas の m=1 非存在を含む。本項の μ(q) は m=1（ovoid）を含む「部分的」版の最大値で、Tallini の q²−q+1 がその上界。K1519 が「W(3,q) に published な非存在定理は Thas の m=1 以外に無い」と述べるのに対し、partial 版には Tallini の上界がある。"
artifacts:
- path: research/experiments/w3q-partial-ovoid-exact-20261208/w3q.py
  role: source
  note: "W(3,q) の模型（点 = PG(3,q) の全点、共線 ⟺ B(x,y)=0）と、座標からの独立検証。全直線を双線形形式とは別経路（2 点の張る等方 2-空間の全点列挙）で構成し、witness が全直線と高々 1 点で交わることを確認する。"
- path: research/experiments/w3q-partial-ovoid-exact-20261208/cap_exact.c
  role: solver
  note: "最大 clique の分枝限定（greedy colouring 上界、64 bit bitset 交差）。幾何モード（--q）と任意グラフモード（--graph）を持ち、--pin で p0 と非共線な点だけに制限、--nodes で打ち切り、--incumbent で下界を種付けする。打ち切った場合は complete=false を出力する。"
- path: research/experiments/w3q-partial-ovoid-exact-20261208/cap_ils.c
  role: solver
  note: "反復局所探索（貪欲 clique + (1,2)-swap）。乱択種と再起動回数を固定して決定的にした。最適性は主張せず、下界と witness だけを出す。"
- path: research/experiments/w3q-partial-ovoid-exact-20261208/q4_dual.py
  role: verifier
  note: "Q(4,q) を独立に構成する模型。Q(x)=x0²+x1x2+x3x4 の等方点と、β(x,y)=0 の 2 点が張る直線を列挙し、交わらない直線対のグラフの最大 clique = 最大 partial spread を出す。W(3,q) 側とは別のアフィン空間・別の形式なので、模型の取り違えを検出する。"
- path: research/experiments/w3q-partial-ovoid-exact-20261208/stabiliser.py
  role: verifier
  note: "p0 を固定する transvection 群（v ∈ p0^⊥ に対する τ_v）を生成し、p0 と非共線な点集合（q=7 で 343 点）への軌道が全体になることを確認する。点推移性は --pin 還元の前提。"
- path: research/experiments/w3q-partial-ovoid-exact-20261208/test_exact.py
  role: verifier
  note: "分枝限定をランダムグラフ 240 例（n ≤ 18、5 種の密度、種 20261208）で全数え上げと比較する単体テスト。上界の取りこぼしが proof に見える事故を防ぐため。"
- path: research/experiments/w3q-partial-ovoid-exact-20261208/run_all.py
  role: solver
  note: "全出力を決定的に再生成する driver。q=7 の厳密探索は node 上限 2,000,000 で打ち切り、complete=false と node 数を記録する。"
- path: research/experiments/w3q-partial-ovoid-exact-20261208/output/summary.json
  role: data
  note: "q=2,3,5,7 の表。各値に exact / lower_bound / upper_bound と出所を付ける。"
- path: research/experiments/w3q-partial-ovoid-exact-20261208/output/unit_test.json
  role: data
  note: "240 例・不一致 0 の単体テスト結果。"
scope: "W(3,q)（素数 q）の partial ovoid（どの 2 点も共線でない点集合 = 全直線と高々 1 点で交わる集合）の最大サイズ μ(q)。双対により Q(4,q) の partial spread の最大個数に等しい。q=2,3,5 は厳密、q=7 は [33,43]（下界は計算、上界は Tallini）。一般の q については何も主張しない。"
evidence: "定義と模型: W(3,q) の点は F_q^4 の 1 次元部分空間（交代形式なので PG(3,q) の全点が等方）、x,y が共線 ⟺ B(x,y)=0、B(x,y)=x0y1−x1y0+x2y3−x3y2。よって partial ovoid は「非直交グラフ」の clique。方法: 最大 clique の分枝限定（彩色上界）で全数探索し、(1) 単体テスト — ランダムグラフ 240 例で全数え上げと一致（不一致 0）、(2) 較正 — q=2 で 5 = q²+1（ovoid、q 偶数）、q=3 で 7 = K1463 の全 40,055 局面の最大値、(3) 独立模型 — Q(4,q) を別に構成し、最大 partial spread が q=3 で 7、q=5 で 18 と一致、(4) pin 整合 — q=5 の 125 点模型（p0 と非共線な点）の最大 clique は 17 で 1+17 = 18。結果: **μ(2)=5, μ(3)=7, μ(5)=18（すべて厳密、complete=true）**、μ(7) ∈ [33,43]。μ(5)=18 は K1600 の下界 18 を上界側から確定させたもので、同項の上界 25・Hoffman 26・Tallini 21 がいずれも緩いことを示す。Tallini の上界 q²−q+1（q 奇数。Anil Kumar–Prajapati arXiv:1601.04133 Thm 4.9 が明示、原典は G. Tallini, Mitt. Math. Sem. Giessen 201 (1991) 141–147 と同定。原典は未見で二次情報）は q=3 で 7 = 2q+1 と一致して達成されるが、q=5 では 21 > 18 で未達。本項の文献調査（サブエージェントによる web 検索）では、q 奇数・q>3 の達成例は見つからず、確認できた構成は 2q+1（Tallini 1991）と、奇数平方 q に対する (q^{3/2}+3q−q^{1/2}+3)/3（Ceria–De Beule–Pavese–Smaldore, J. Combin. Des. 31 (2023) 5–22）だけだった。したがって「q 奇数の μ は q²−q+1」という形の主張は偽で、厳密値 3 個は (q+1)²/2 の ±1（7 対 8、18 対 18、33 対 32）に入り、Tallini 上界はその約 2 倍。限界: (a) q=7 は未決。343 点（p0 と非共線）に落とした厳密探索を incumbent 32 で回したが 2,000,001 node で閉じず、33 は下界（ILS 3000 再起動、byte 安定、witness は座標から全対 B≠0 と全 400 直線 ≤1 点を検証）であって proof ではない。上界 43 は Tallini のままで改善していない。(b) 素数 q のみ。(c) 有限計算であり、一般 q の定理ではない。失敗した近道: 「H が点推移的なら α(H)=1+α(H[N(v0)])」で 343→48 点に落とす試みは、clique 版では残りが近傍ではなく非近傍に入るため還元にならず、q=3 で 6（正解 7）を返して棄却した（two_level.py に保存）。手法上の事故: 分枝限定の彩色ループで選んだ頂点の bit を全 64 bit ワードから消していたため 156 点中 91 点が黙って消え、q=5 で 15（実行可能な 18 点 witness が存在）と誤答した。q=3 は 1 ワードなので露見せず、witness との矛盾で発見した。"

---

# W(3,q) の最大 partial ovoid（cap 数）

## 命題（有限計算）

`W(3,q)` の点は `F_q^4` の 1 次元部分空間（交代形式なので `PG(3,q)` の全点が等方）で、
2 点 `x,y` が共線なのは `B(x,y)=0` のとき
（`B(x,y)=x0y1−x1y0+x2y3−x3y2`）。**partial ovoid**（cap）はどの 2 点も共線でない
点集合で、全直線と高々 1 点で交わることと同値。最大サイズを `μ(q)` とする。

本項の厳密計算:

| q | μ(q) | 状態 |
|---|---|---|
| 2 | 5 | 厳密（`= q²+1`、ovoid） |
| 3 | 7 | 厳密（Tallini 上界と一致） |
| 5 | **18** | 厳密（上界 21 は未達） |
| 7 | 33–43 | 未決 |

`μ(5)=18` が本項の新しい厳密値である。`K1600` は 18 を下界としてしか持っておらず、
上界は 25（Hoffman 26 から ovoid 非存在を引いたもの）だった。`μ(7)` の下界 33 は
`K1513` の MILP の incumbent と独立に一致する。

## 何が新しいか

1. **`μ(5)=18` の確定**。これで「q 奇数の `μ` は `q²−q+1`」という形の主張が偽になる
   （q=5 では 21 対 18）。Tallini の上界が達成されるのは q=3 だけである。
2. **2 つの独立模型の一致**。`W(3,q)` の非直交グラフの最大 clique と、`Q(4,q)` の
   交わらない直線対のグラフの最大 clique が q=3,5 で同じ値（7, 18）を出す。双対の
   取り違えはこれで検出できる。
3. **形の観察**。厳密値は `(q+1)²/2` の ±1（7 対 8、18 対 18、33 対 32）に入り、
   Tallini 上界 `q²−q+1` はその約 2 倍。q が大きいほど差は開く向きである。
   これは 3 点の観察であって予想として定式化していない。

## 検証の階層

- **分枝限定の正しさ**は単体テストで担保する。ランダムグラフ 240 例（n ≤ 18、
  5 種の密度、種 20261208）で全数え上げと不一致 0（`output/unit_test.json`）。
- **較正**は既知の値。q=2 で 5（ovoid）、q=3 で 7（`K1463` の全 40,055 局面の最大）。
- **witness の検査**は座標から。全対で `B(x,y) ≠ 0` を確認し、さらに双線形形式とは
  別経路で構成した全直線との交わりを数える。実測のヒストグラムは
  q=3: `{0:12, 1:28}`（7 点）、q=5: `{0:48, 1:108}`（18 点）、
  q=7: `{0:136, 1:264}`（33 点）で、いずれも 2 点以上を持つ直線は 0 本、
  1 点を持つ直線の本数は `|S|(q+1)`（各点が `q+1` 本の直線に載るため強制）。
  q=7 の 33 点は `K1513` の witness と同じヒストグラムになる。
- **pin 還元の整合**。q=5 の 125 点模型（`p0` と非共線な点）の最大 clique は 17 で、
  `1+17 = 18` が全模型の値と一致する。還元の前提（`p0` の安定化群の推移性）は
  `stabiliser.py` が transvection の軌道で確認する。

## 限界

1. **`μ(7)` は未決**。343 点に落とした厳密探索を incumbent 32 で回したが
   2,000,001 node で閉じなかった。33 は下界であって proof ではない。上界 43 は
   Tallini のままで、本項は改善していない。
2. 素数 q のみを計算している。一般 q の定理ではない。
3. Tallini の原典（Giessen 1991）は未見で、上限の同定は二次情報（arXiv の明示と
   複数論文の引用）に依る。

## 記録しておく失敗

- **近傍 2 段還元は無効**。点推移的なグラフ `H` で `α(H)=1+α(H[N(v0)])` を使って
  343 点を 48 点に落とそうとしたが、clique 版では clique の残りは近傍ではなく
  **非近傍**に入る。得られるのは `--pin` の 1 段目そのもので、短縮にならない。
  `two_level.py` はこの誤った方向の実装で q=3 に 6（正解 7）を返す。既知値が即座に
  誤りを暴いた例。
- **bitset の取りこぼし**。彩色ループで選んだ頂点の bit を、その頂点が属する語ではなく
  全 64 bit ワードから消していたため、156 点中 91 点が黙って消えた。q=3 は 1 ワード
  なので露見せず、q=5 で 15（実行可能な 18 点 witness が存在する）と誤答して発覚。
  実行可能解との矛盾が唯一の検出器だった。
