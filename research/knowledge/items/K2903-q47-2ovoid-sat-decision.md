---
id: K2903
title: "Q(4,7) の 2-ovoid（W(3,7) の直線側 2-cover）を決着: cardinality SAT（CaDiCaL195）が 100 直線の解を 18.6 秒・73,202 衝突で発見し、全 400 点がちょうど 2 本の上に載ることを再計算で確認した。交差グラフは 8 正則かつ非二部なので 2 つの互いに素な spread に分解しない（素数位数の spread 交差定理と整合）。点側は直線行+極ペア行+x₀=1 で (7,2) 85 秒・(7,4) 3.0 秒、平面行の totalizer 符号化は 3.03M 節で (7,4) すら 140 秒で解けず MILP（1.39 秒）に大敗。(7,3) は点側・線側とも 900 秒で未決"
kind: proposition
status: proved
topics: [geometry, verification, search-methods, maximum-safe]
aliases:
- Q(4,7) has a 2-ovoid of size 100
- the line side of W(3,7) at m=2 is SAT
- W(3,7) has a 2-cover of 100 isotropic lines
- the q=7 line-side m=2 census entry is decided
- cardinality SAT encoding of m-ovoids with polar rows
- totalizer encoding of the plane rows is weak
- an indecomposable 2-cover of W(3,7)
relations:
- type: depends_on
  target: K1663
  note: "K1663 の両側国勢調査は直線側 q=7 の m=2..6 を time limit と記録した。本項は m=2 を決着させ（SAT、100 直線）、m=1,7 と m=3..6 の未決の境界を狭める。また K1663 の『point side と line side は別問題』の具体例になる"
- type: related
  target: K1680
  note: "K1680 の平面行・極ペア行を、MILP ではなく cardinality SAT として符号化した。MILP では平面行の LP 緩和が (7,4) を 1.39 s / 1 ノードで解くが、同じ行の totalizer CNF は 3.03M 節になり 140 s で解けない。冗長行の効き方は求解器の種類に強く依存する"
- type: related
  target: K1656
  note: "K1656 の極ペア行 + x₀=1 を pysat の cardinality 符号化で再現した。(7,2) は glucose4 で 85 s / 9,488 衝突。Minicard の 27.6 s より遅いが、決着はする"
- type: related
  target: K1661
  note: "点側の較正 (3,3) UNSAT 0.44 s、(3,2) SAT 20 点、(5,3) SAT 78 点を独立に再現。 (5,3) の解は K1661 と同じく 5 項目の独立検算に合格"
- type: related
  target: K1642
  note: "直線側 m と m' = q+1−m の補集合対称により、今回の (L_2) は (L_6) の存在も与える"
artifacts:
- path: research/experiments/w37-3ovoid-satcl-20261205/dual_cnf.py
  role: solver
  note: "直線側（変数 = 400 等方直線、各点を通る q+1 本のうちちょうど m 本、y_0=1）。cadical195。q=3 m=3 / q=5 m=2 / q=7 m=1 / q=7 m=2 を解く"
- path: research/experiments/w37-3ovoid-satcl-20261205/q91_cnf.py
  role: solver
  note: "点側。(L) 直線のちょうど m、 (P) 平面の条件付き cardinality、 (PP) 極ペア、 (SB) x_0=1。totalizer 符号化で pysat の CaDiCaL195 / Glucose4 を呼ぶ"
- path: research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json
  role: certificate
  note: "Q(4,7) の 2-ovoid の解（100 直線、18.56 s、73202 衝突、モデル検証済み: 全 400 点の荷重 = {2:400}）。同じディレクトリの dual_q7_m1.json（spread 50 本）と dual_q3_m3.json（30 本 = spread の補集合）が較正"
- path: research/experiments/w37-3ovoid-satcl-20261205/output/q7_m4_linepolar_glucose.json
  role: certificate
  note: "直線行 + 極ペア行 + x_0=1 の Glucose4 による (7,4) の 200 点解（2.97 s、216 衝突）。verify.py の 5 項目（検閲 c₃=19800 を含む）に合格"
- path: research/experiments/w37-3ovoid-satcl-20261205/README.md
  role: source
  note: "符号化・較正表・失敗の記録（平面行 totalizer の 3.03M 節、pysat の interrupt が効かない、900 s の未決 3 件）"
scope: "W(3,q)（q 素数冪）の点側 m-ovoid と直線側 m-cover の cardinality SAT。証明したのは Q(4,7) の 2-ovoid の存在（明示解 + 独立検算）。点側 (7,3) と直線側 (7,3) は未決（900 s 打ち切り）。"
evidence: |
  符号化（すべて厳密な 0/1 cardinality。緩和なし）
    点側（変数 x_p, 400 点）: (L) 各等方直線のちょうど m 点、(P) p^⊥ の行を
      条件付きで（x_p → 和 = (q+1)m−q−1、¬x_p → 和 = (q+1)m）、(PP) 極ペア
      |S∩M|+|S∩M^⊥| = 2m、(SB) x_0 = 1（点推移性より無損失）。
    直線側（変数 y_L, 400 直線）: 各点を通る q+1 本のうちちょうど m 本（Aᵀy = m·1）、
      y_0 = 1（直線推移性より無損失）。
  実装は pysat 1.9.dev27（python -m pip install python-sat）。

  **(1) 直線側の較正（すべて既知の答えと一致）**
      ```
        (q,m)    status  size   time      conflicts  備考
        (3,3)    SAT       30   0.01 s    0          spread の補集合（K1663）
        (5,2)    SAT       52   0.04 s    10
        (7,1)    SAT       50   0.09 s    0          spread（K1663 の m=1 と一致）
      ```
      荷重ヒストグラムをモデルから再計算し、{3:40} / {2:156} / {1:400} を確認。

  **(2) 新結果: 直線側 (7,2) は SAT（K1663 の census では time limit）**
      ```
        (7,2)  SAT  100 直線  18.56 s  73,202 衝突  19,600 変数 / 42,401 節（cadical195）
      ```
      モデルの 100 直線について全 400 点の荷重を再計算 → `{2: 400}`（全点ちょうど 2 本）。
      すなわち **Q(4,7) に 2-ovoid（サイズ 100）が存在する**。補集合対称（K1642）より
      (L_6) も存在する。
      構造: 100 直線の交差グラフ（2 点を共有する直線を隣接とする）は **8 正則**
      （各直線は 8 点のそれぞれで他 1 本と交わる）で、**非二部**。したがってこの
      2-cover は 2 つの互いに素な spread に分解しない（素数位数の spread は互いに
      交わるという K1663 の文献定理と整合的で、分解可能性の判定が定理の数値的な
      現れになっている）。

  **(3) 点側の較正**
      ```
        (3,3) UNSAT  0.44 s    47 衝突          （K1661 の完全全列挙と一致）
        (3,2) SAT    0.27 s     4 衝突   20 点
        (5,3) SAT    1.93 s   153 衝突   78 点（verify.py 5 項目合格、c₃=1976）
        (7,4) SAT    2.97 s   216 衝突  200 点（L+PP、glucose4、c₃=19800 も一致）
        (7,2) SAT   85.17 s  9488 衝突  100 点（L+PP、glucose4）
      ```
      (7,4), (7,2) はともに無損失な x_0=1 を入れた符号化。

  **(4) 平面行の totalizer 符号化は CDCL に弱い（失敗の記録）**
      q=7 で 544,400 変数 / 3,032,801 節。**既知の** (7,4) を Glucose4 が 140 秒
      （約 15,000 衝突）で解けない。同じ行の MILP（K1680）は 1.39 s / 1 ノード。
      行を LP として扱うか cardinality CNF にするかで強さが全く違う。

  **(5) Q9.1 (7,3) は動かない（実測）**
      ```
        点側 (L)+(PP), glucose4:  900 s 打ち切り、最後の計測 126,680 衝突、解なし
        点側 (L) のみ, cadical195: 900 s 打ち切り、出力なし
        直線側 (dual CNF), cadical195: 900 s 打ち切り、出力なし
      ```
      pysat の `interrupt()` はこのビルドでは CaDiCaL も Glucose も止めなかった
      ので、時間制限は外側の `timeout` で行った（stats は監視スレッドから）。
---
# Q(4,7) の 2-ovoid と、SAT 符号化の較正

## 新しい事実

K1663 の両側国勢調査は、直線側（Q(4,q) の m-ovoid）で q=7 の m=1 と m=7 だけを
決着させ、m=2..6 を「時間制限」と記録した。今回 cardinality SAT（CaDiCaL195）で
**m=2 が SAT** と分かった：100 本の等方直線で、全 400 点がちょうど 2 本の上に載る
（18.6 秒、73,202 衝突）。補集合対称から m=6 も存在する。

しかもこの 2-cover は、直線の交差グラフが 8 正則かつ非二部なので、2 つの互いに素な
spread に分解しない。「素数位数では spread が互いに交わる」という定理（K1663 が
引用）の数値的な現れになっている。

## 方法

`K1656`/`K1680` の冗長行（極ペア、平面）を pysat の cardinality 符号化で書き直し、
無損失な対称破り x_0 = 1 を入れた。較正は決着済みの 7 例すべて既知の答えと一致。

分かったこと：

* 直線行 + 極ペア行 + x_0=1 は CDCL でも実用的（(7,4) 3.0 秒、216 衝突）。
* 平面行を totalizer にすると q=7 で 303 万節になり、**既知の (7,4) すら** 140 秒で
  解けない。同じ行を MILP の LP にすると 1.39 秒。冗長行の効き方は求解器の種類に
  強く依存する。
* 点側 (7,3)、直線側 (7,3) は 900 秒では決まらない（点側は 126,680 衝突まで進んで
  解なし）。

## 限界

pysat の `interrupt()` がこのビルドで効かず、時間制限は外側の `timeout` で行った。
UNSAT 証明のログ（DRAT）検証はしていない（今回 UNSAT を出したのは小さな較正のみ）。
Q9.1 は未決のまま。
