---
id: K1780
title: "極線ペア恒等式: W(3,q) の m-ovoid S と PG(3,q) の任意の直線 M について |S∩M| + |S∩M^⊥| = 2m が成り立つ。非等方直線では |S∩M| ≤ 2m となり、この上界は m < (q+1)/2 のときだけ非自明、m = (q+1)/2 では純粋な相補性、m > (q+1)/2 では正の下界 2m−(q+1) になる。m=1 は古典的な ovoid 補題の特別な場合で、同じ計算で q=7, m=3 が決まらない理由（上界 6 は 8 点のうち 6 点を許す）も出る"
kind: proposition
status: proved
topics: [geometry, provenance, search-methods]
aliases:
- "for every line M of PG(3,q) and every m-ovoid S of W(3,q), |S cap M| + |S cap M^perp| = 2m"
- "a non-isotropic line meets an m-ovoid in at most 2m points"
- "the polar-pairing bound is vacuous exactly at the hemisystem value m = (q+1)/2"
- "the classical lemma that an ovoid of W(3,q) is an ovoid of PG(3,q) is the m=1 case of the polar-pairing identity"
- "the polarity pairing cannot decide Q9.1 because 2m = 6 leaves room for 6 of 8 points"
relations:
- type: related
  target: K1716
  note: "q=2,3,5 の両側 census。q=3 の m=2 と q=5 の m=3 はちょうど m=(q+1)/2 で、そこでは恒等式が相補性 k+k∘ι=q+1 になり上界を与えない。一方 q=5 の m=2 は非自明な上界 4<6 を持つ値で実際に存在する。つまり本項の 3 領域は存在・非存在を分けない（上界が非自明でも存在しうる）。"
- type: related
  target: K1781
  note: "本項の恒等式を q=5 の m=2,3 と q=7 の m=2,4 の明示的 m-ovoid（延べ 400+ 本の非等方直線）で全数検証し、副産物として非等方直線スペクトルを軌道不変量として取り出した項。本項の上界 2m が q=5,7 の m=2 で達成される（= 上界が改善できない）こともそこで示す。"
- type: related
  target: K1771
  note: "2-ovoid の軌道数。本項の上界 2m は m=2 で 4 点であり、K1781 が q=7 の 12 個の明示的 2-ovoid でこの値が達成されることを示す。したがって「非等方直線は 2m−1 点以下」という強化は偽である。"
- type: related
  target: K1745
  note: "defect 恒等式（直線との交点数を使う別の等式）。本項は直線 M とその極線 M^⊥ をペアにする点で別種で、defect 側が解析上界の等号条件だったのに対し、こちらは各直線ごとの代数的等式と上界を与える。"
- type: related
  target: K1519
  note: "障害の現状をまとめた項。本項は「古典的な m=1 の議論がどこで止まるか」を明示する: 上界 2m は m ≥ (q+1)/2 で自明になり、m=3 では 6/8 しか排除しない。したがって Q9.1 に対する5つ目の盲目性ではなく、古典的手法の適用範囲の確定である。"
- type: related
  target: K1663
  note: "点側と直線側の非対称性。本項の恒等式は点側の構造的な等式で、M と M^⊥ という PG(3,q) の極性（W の点集合を保存する）だけを使う。双対 GQ の直線側にはそのまま移らない。"
artifacts:
- path: research/experiments/w3q-polar-pairing-20261207/pg.py
  role: source
  note: "PG(3,q) の全直線（Gauss 二項係数と一致することを assert）、等方直線 (q+1)(q^2+1) 本、極性 M -> M^⊥ を再計算で構成し、M^⊥ が直線であること・対合であること・等方直線が不動であること・非等方直線では交わらないことを assert する自己完結の模型。"
- path: research/experiments/w3q-polar-pairing-20261207/output/q5.json
  role: data
  note: "q=5 の m=2,3 の明示的 m-ovoid と、806 本すべての直線での恒等式検査（違反 0）。"
- path: research/experiments/w3q-polar-pairing-20261207/output/q7_m2.json
  role: data
  note: "q=7 の m=2 の 12 個の m-ovoid と、2850 本すべての直線での検査（違反 0、非等方直線 2450 本）。"
- path: research/experiments/w3q-polar-pairing-20261207/output/q7_m4.json
  role: data
  note: "q=7 の m=4（= (q+1)/2、上界が自明になる値）の m-ovoid と、同じ検査（違反 0）。ここでは恒等式は上界ではなく k と k∘ι の相補性 k + k∘ι = 8 になる。"
---

## 主張

$q$ を奇数、$S$ を $W(3,q)$ の $m$-ovoid とする。$V=\mathbb{F}_q^4$ に非退化交代形式 $B$ を固定し、
$\langle\cdot\rangle^\perp$ を $B$ に関する極性とする。$M$ を $PG(3,q)$ の任意の直線（等方でも非等方でもよい）とすると

$$|S\cap M| + |S\cap M^\perp| = 2m.$$

$M$ が等方なら $M^\perp = M$ かつ $|S\cap M| = m$ なので、これは定義そのものである。
内容があるのは $M$ が非等方な場合で、そのとき $M^\perp$ は $M$ と交わらない別の直線になる。
以下の証明は $q$ の奇偶を使わない（交代形式と極性だけで閉じている）ので、恒等式自体は全ての $q$ で成り立つ。

## 証明

**(1) 平面の公式。** 平面 $\pi$ に対し $\pi^\perp = \langle r\rangle$ をその radical 点とする。
$r$ を通る等方直線は $q+1$ 本あり、それらは $\pi$ の点集合を分割する（$1 + (q+1)q = q^2+q+1$）。
各直線は $S$ と $m$ 点で交わるので、$r$ が $q+1$ 回余分に数えられることに注意して

$$|S\cap\pi| = (q+1)m - q\,[r\in S]. $$

**(2) $M$ を通る平面を 2 通りに数える。** $M$ を含む平面は $q+1$ 個あり、その radical 点はちょうど
$M^\perp$ の $q+1$ 個の点である（$x\in M^\perp \iff M\subseteq x^\perp$）。したがって (1) から

$$\sum_{\pi\supset M} |S\cap\pi| = (q+1)^2 m - q\,|S\cap M^\perp|.$$

一方 $s\in S$ が $M$ を含む平面に含まれる個数は、$s\in M$ なら $q+1$、$s\notin M$ なら
1（平面 $\langle M,s\rangle$）なので

$$\sum_{\pi\supset M} |S\cap\pi| = (q+1)|S\cap M| + \bigl(|S|-|S\cap M|\bigr)
= |S| + q\,|S\cap M| = m(q^2+1) + q\,|S\cap M|.$$

両者を等置すると $(q+1)^2m - q|S\cap M^\perp| = m(q^2+1) + q|S\cap M|$、すなわち
$2qm = q\bigl(|S\cap M| + |S\cap M^\perp|\bigr)$。$q\neq 0$ で割って結論を得る。$\square$

## 系と 3 つの領域

非等方直線 $M$ では $|S\cap M|\le 2m$。極性は非等方直線の集合上の固定点のない対合なので、
非等方直線を $M\leftrightarrow M^\perp$ でペアにすると、ペアの 2 つの値は $k$ と $2m-k$ である。
3 つの領域が生じる。

| 領域 | 恒等式の意味 |
|---|---|
| $m < (q+1)/2$ | 非自明な上界 $|S\cap M| \le 2m < q+1$。$S$ は「長い PG 直線」を持てない |
| $m = (q+1)/2$ | 上界は $q+1$ で自明。恒等式は純粋な相補性 $k + k\circ\iota = q+1$ になる |
| $m > (q+1)/2$ | 正の下界 $|S\cap M| \ge 2m-(q+1) > 0$。非等方直線は必ず $S$ と $S^c$ の両方と交わる |

補集合 $S^c$ は $(q+1-m)$-ovoid で、上の 3 領域は $m\leftrightarrow q+1-m$ で入れ替わる。
$m>(q+1)/2$ の下界は $m'=q+1-m < (q+1)/2$ の上界の言い換えである。
$m=q+1$（$S$ が全点）では両辺とも $2(q+1)$ で自明。

## m=1 は古典的

$m=1$ のとき系は「非等方直線は $S$ と高々 2 点で交わる」なので、$S$ は $PG(3,q)$ の cap になる
（$S$ の 3 点がどの PG 直線にも載らない）。$|S| = q^2+1$ と合わせると、これは
「$W(3,q)$ の ovoid は $PG(3,q)$ の ovoid でもある」という古典的な補題である。
文献では $m=1$ の場合は既知である。次の主張が [15, Corollary 1 of Theorem 16.1.8] として
「$O$ の secant でない直線 $m$ に対し、$m$ かその極線 $m^	au$ の一方が $O$ と 2 点を共有し、
他方は交わらない」という形で引用されているのを確認した（本項の $m=1$ の場合に一致する。[15] の書誌は特定していない）。
$q$ 奇数では $PG(3,q)$ の ovoid は楕円 quadric に限る（Bose）ので、$S$ は楕円 quadric になる。
楕円 quadric が $W(3,q)$ の 1-ovoid になれないこと（symplectic 極性と quadric の極性が
$S$ 上で一致すると仮定すると、$S$ が空間を張ることから両者が比例し、交代形式が対称形式に
比例する矛盾が出る）と合わせて、奇数 $q$ で $W(3,q)$ が ovoid を持たないという古典的定理になる。

**本項の寄与はこの古典的事実の発見ではなく、$m=1$ の場合が一般の $m$ の恒等式の特別な場合で
あること、および下の限界の確定である。**

## この手法の限界（Q9.1 への含意）

$q=7$, $m=3$ では上界は $2m = 6$ で、非等方直線 8 点のうち 6 点まで許す。
$m=3$ は $m<(q+1)/2=4$ の領域に入るので上界は非自明だが、6/8 は矛盾を出さない。
さらに K1781 が示すように $m=2$（$q=5,7$）で上界 $2m$ は実際に達成されるので、
「$2m-1$ 点以下」への一様な強化は偽である。したがってこの手法は Q9.1 を決定できない。
これは 5 つ目の盲目性ではなく、**古典的な m=1 の議論がどこで止まるかの確定**である:
議論の実質は「cap の分類」であり、それは $m=1$ でしか使えない。

## 検証

`research/experiments/w3q-polar-pairing-20261207/` の自己完結模型で、$PG(3,q)$ の全直線を
Gauss 二項係数と突き合わせ、極性 $M\mapsto M^\perp$ を再計算で構成して対合性・等方直線の
不動性・非等方直線との非交差を assert した。その上で明示的な $m$-ovoid（$q=5$ の $m=2,3$、
$q=7$ の $m=2,4$）について全直線で両辺を数え、違反 0 を確認した（詳細は K1781）。
