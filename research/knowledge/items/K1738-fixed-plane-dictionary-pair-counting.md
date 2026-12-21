---
id: K1738
title: "固定平面辞書と直線対の二重数え上げ（証明）: 位数 7 の (2,1,1) 型の元 g では、固定平面 Pi の非スポーク 49 直線が非固定 49 軌道と全単射し、3-ovoid 条件が Pi 上の c_P = 3 - [P in T] になる。Pi 上で直線対を二重数え上げると r in T の両分岐で矛盾するので、(2,1,1) 型の 2 類（類 4・類 7、各 1200 元）は 3-ovoid を安定化しない"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- the non-fixed orbits of an order-7 (2,1,1) element of Sp(4,7) are the non-spoke lines of its fixed plane
- pair counting on the fixed plane excludes the (2,1,1) classes of Sp(4,7)
- no 3-ovoid of W(3,7) is invariant under an element of Jordan type (2,1,1)
- 24 times 1 plus 32 times 3 is not 153
- the fixed plane dictionary turns the 3-ovoid condition into c_P = 3 minus the indicator of P in T
relations:
- type: related
  target: K1736
  note: "K1736 の固定直線補題は (2,1,1) の 2 類を通す（8 本の固定直線はすべて全点固定なので補題は空でない条件を課さない）。本項はその 2 セルを、固定平面を射影平面とみなす別の構造で排除する。補題が使えないセルに別の手証明を与える関係"
- type: depends_on
  target: K1735
  note: "類 4 と類 7 が (2,1,1) 型で各 1200 元であることを与える。代表元 q7_211a が類 4、q7_211b が類 7。"
- type: related
  target: K1739
  note: "K1739 の軌道商で同じ 2 セルを解こうとすると探索が完走しなかった（数百分の CPU 時間で未決）。本項の証明は同じセルを有限計算 2 補題 + 手計算で決着させる。証明が見つかったので探索は不要になった"
- type: related
  target: K1714
  note: "K1714 の対合の排除と同じく、安定化群の位数に関する排除。本項で奇素数位数の類のうち 8 類までが閉じ、残るのは位数 3 の類 2 だけになる"
- type: related
  target: K1733
  note: "双対 W(3,q)^D = Q(4,q) により、点側の排除は Q(4,7) の 3-ovoid の安定化群についての主張になる。ただし本項の議論は W(3,7) の点側に固有で、直線側には移らない（直線側には位数 5 の不変 3-cover が実在する）"
artifacts:
- path: research/experiments/w37-quotient-exact-20261206/plane_dictionary.py
  role: proof
  note: "辞書の 2 補題を代表元 q7_211a と q7_211b の両方で検査する。(1) Pi の非スポーク 49 直線それぞれの X -> X^perp cap Pi による逆像がちょうど 7 点で、その 7 点が 1 つの <g> 軌道であること。(2) Pi の各点 P に対し |L cap Pi| = 1 の等方直線 L が 7 本あり、その 7 点の Pi 外の点が P を通る非スポーク 7 直線に全単射すること（392 本すべてで検査）。(3) 標本の C で sum_P C(c_P,2) = C(18,2) = 153 という対の等式が実際の平面で成り立つこと"
- path: research/experiments/w37-quotient-exact-20261206/tangent_plane_dictionary.py
  role: verifier
  note: "固定点 q における tangent plane q^perp で同じ辞書 (T1)-(T3) を検査する。q7_211a ではファイバーが g 不変であることを確認し、p3_01 では false になることを見て、論法が位数 7 固有であることを示す"
- path: research/experiments/w37-quotient-exact-20261206/output/tangent_plane_dictionary.json
  role: data
  note: "p3_01 の q2, q4 と q7_211a の radical について、spokes_fixed=true, T3_bijection=true, pair_identity=153, および fibres_g_invariant が p3_01 では false、q7_211a では true"
- path: research/experiments/w37-quotient-exact-20261206/output/plane_dictionary.json
  role: data
  note: "両類について fixed_plane=57, spokes=8, other_lines=49, fibres=49, fiber_sizes=[7], fibres_are_orbits=true, line_count_checked=392, bijection=true、および 2 分岐の数値（r not in T: |T|=24, |C|=18, 強制 120 対 必要 153、r in T: |T|=17, |C|=19, 強制 136 対 必要 171）と excluded=true"
---

## 設定

`g ∈ Sp(4,7)` を位数 7・Jordan 型 `(2,1,1)` の元とする。`N = g - 1` は `N^2 = 0`、`dim ker N = 3`、`dim im N = 1`。`g^T J g = J` から `N^T J + J N = 0`、すなわち `im N = (ker N)^perp`。したがって

- `Pi = P(ker N)` は 57 点の平面で、`Pi = r^perp`、`r = P(im N) ∈ Pi` は `Pi` に制限した形式の radical。
- `Pi` の 57 点はすべて `g` の固定点である（`ker(g-1)` 全体が固定）。`g` の固定点はちょうどこれで、57 個。
- `W(3,7)` の直線のうち `Pi` に含まれるのは `r` を通る 8 本だけで（「スポーク」）、これらは全点固定。`Pi` の残り 49 本の射影直線は `W(3,7)` の等方直線ではない。

## 辞書（有限計算で検査）

`X` を `Pi` の外の点とし、`l_X = X^perp cap Pi` とおくと `l_X` は `Pi` の射影直線（8 点）になる。

1. `X -> l_X` は `Pi` の外の 343 点を `r` を通らない 49 直線の上へ写し、各ファイバーはちょうど 7 点で、しかも 1 つの `<g>` 軌道である。
2. `P ∈ Pi` に対し、`L cap Pi = {P}` となる `W(3,7)` の等方直線 `L` はちょうど 7 本あり（`P != r` のとき。`P = r` では 0 本）、`L` の `Pi` 外の 7 点は `P` を通る非スポーク 7 直線の上へ全単射に写る。

どちらも `plane_dictionary.py` が `q7_211a`（類 4）と `q7_211b`（類 7）の両方で全数検査する。(1) は「非固定 49 軌道を選ぶ」ことが「`Pi` の非スポーク 49 直線を選ぶ」ことと同じであることを意味し、(2) が 3-ovoid 条件を `Pi` 上の条件に変える。

## 3-ovoid 条件の言い換え

`S` を `g` 不変な 3-ovoid、`T = S cap Pi`（すべて固定点）、`C = {l_X : X ∈ S \ Pi}` とする。(1) から `S \ Pi` は `C` のファイバーの合併で、`|S \ Pi| = 7|C|`。

スポークは `Pi \ {r}` を分割し、各スポークは `S` と 3 点で交わる。よって

```
24 = sum_{スポーク M} |S cap M| = |T| + 7 [r in T]
```

`|S| = 150` と合わせて

```
r not in T:  |T| = 24,  |C| = (150-24)/7 = 18
r in T:      |T| = 17,  |C| = (150-17)/7 = 19
```

`P != r` と、`Pi` と `{P}` でのみ交わる 7 本の等方直線 `L` について、`|S cap L| = 3` は (2) から

```
3 = [P in T] + #{l in C : P in l} = [P in T] + c_P
```

## 矛盾（直線対の二重数え上げ）

`C` の 2 直線は射影平面 `Pi` でちょうど 1 点で交わり、`C` の直線は `r` を通らないので交点は `r` ではない。したがって

```
sum_{P in Pi, P != r} C(c_P, 2) = C(|C|, 2)
```

左辺は「`C` の直線対」をその交点で数えたものである。一方 `c_P = 3 - [P in T]` なので `c_P in {2,3}`。

- `r not in T`: `|T| = 24` だから `c_P = 2` の点が 24 個、`c_P = 3` の点が 32 個。左辺は `24*1 + 32*3 = 120`。右辺は `C(18,2) = 153`。`120 != 153`。
- `r in T`: `|T| = 17` で `r` は `T` に入るから `c_P = 2` の点は 16 個、`c_P = 3` の点は 40 個。左辺は `16*1 + 40*3 = 136`。右辺は `C(19,2) = 171`。`136 != 171`。

どちらの分岐も不可能である。よって `g` 不変な 3-ovoid は存在しない。

## 検査

`plane_dictionary.py` は (1) と (2) を両類で全数検査し、さらに標本の `C`（49 直線のうち 18 本）で `sum_P C(c_P,2) = 153 = C(18,2)` を実際の平面で確かめる。数値の 120・136・153・171 は手計算で、`output/plane_dictionary.json` に両分岐が記録されている。

## 境界: なぜ位数 3 には移らないか

この議論を位数 3 の類 2（`p3_01`）に移せない理由は、固定平面ではなく**ファイバーの大きさと軌道の大きさが割り切れないこと**にある。`p3_01` の固定点は「`P(E_1)` の 8 点 + 孤立 2 点 `q2, q4`」で平面を作らないが、`q2^perp` は `p3_01` にとっても tangent plane で radical は `q2`、`q2` を通る 8 直線はすべて `g` 固定である。実際 `tangent_plane_dictionary.py` は `q = q2, q4` の両方で (T1)(T2)(T3) と対の等式 153 を検査し、すべて成り立つ。

しかし `p3_01` の位数は 3 で、ファイバーは 7 点、軌道は 3 点なので **7 は 3 で割り切れない**。したがってファイバーは `<g>` 軌道の合併にならず、`S \ Pi` が「選んだ直線の集合 `C` のファイバーの合併」という形にならない（`tangent_plane_dictionary.py` の `fibers_g_invariant` は `p3_01` で false、`q7_211a` で true）。3-ovoid 条件は「`C` の選び方」ではなく「343 点それぞれの選択」に依存し、`c_P` という 1 変数に潰れない。

位数 3 で残るのは、392 本の「`Pi` と 1 点で交わる直線」についての和

```
392 * 3 = 7 * |S cap Pi| + 8 * |S \ Pi|
```

だけで、`|S| = 150` を入れると `|S cap Pi| = 24` が出る。これは矛盾ではなく、既に 8 本のスポークから出していた値の再確認である。

同じ理由で (2,1,1) の議論も「位数 7 かつファイバーが 7 点」という偶然に依存している。一般の位数 p ではファイバーが p 点かどうかが分岐点になる。

## 限界

- 辞書 (1)(2) は有限計算である。証明は「2 つの有限計算補題 + 手計算」の合成で、補題自体を紙で証明してはいない。
- この議論は型 `(2,1,1)` に固有である。`(2,2)` 型の固定点は平面ではなく等方直線 8 点なので同じ形にならず、そちらは K1739 の全数探索で排除した。位数 3 の類 2 は固定点が「非等方直線 8 点 + 孤立 2 点」で、やはり平面ではない。
- 点側の主張である。直線側では位数 5 の類が不変 3-cover を持つ（K1734、K1739 の対照）ので、双対に移すと主張は変わる。
