---
id: K1658
title: "m-ovoid の線形・整数・剰余の全緩和は盲目である: A·1 = (q+1)·1 なので p ∤ q+1 なる任意の素数 p で定数ベクトル m(q+1)⁻¹·1 が解になり、q=7 では例外は p=2 だけ（計算で feasible）。よって Q9.1 の内容は x ∈ {0,1} だけであり、可換環・体・整数格子を使う議論は原理的に決定不能"
kind: proposition
status: proved
topics: [geometry, search-methods, verification]
aliases:
- modulus barrier for m-ovoids of W(3,q)
- the constant vector solves the mod-p relaxation
- no congruence argument can exclude an m-ovoid
- integer relaxation of the 3-ovoid system is feasible
- rank of the W(3,q) incidence matrix is (q^2+1)(q+2)/2 and prime independent
relations:
- type: extends
  target: K1655
  note: "K1655 は equitable partition・二重量符号の LP・2-ovoid 分割の計数が Q9.1 を決めないことを個別に示す。本項はその『盲目性』を個別の失敗ではなく定理にする: 線形包・整数格子・任意の剰余を経由する議論は、どんな m も排除できない"
- type: related
  target: K1652
  note: "K1652 は spread 分解で Q9.1 を有限 CSP にする。本項はその手前の緩和段階がすべて盲目であることを示すので、CSP の困難が 0/1 条件そのものに由来することを確定させる"
- type: related
  target: K1530
  note: "K1530 の F_p 路線（および K1524 の SNF 路線）の空振りは偶然ではなく、本項の定理の系である。個別の符号化を変えても同じ壁に当たる"
- type: related
  target: K1579
  note: "極ペア定理は冗長制約としてのみ働く。本項の整数解は |S∩L| = m を線形に満たすが 0/1 でないので、極ペアの等式も線形の側では自動的に満たされる"
artifacts:
- path: research/experiments/w37-3ovoid-parity-20261205/geom.py
  role: source
  note: "W(3,q) の点と totally isotropic 直線。直線は p^⊥/<p> の q+1 個の点として作る（点対の全列挙をしない）。v = b = (q+1)(q²+1)、line size q+1、1 点あたり q+1 本を assert"
- path: research/experiments/w37-3ovoid-parity-20261205/modular.py
  role: verifier
  note: "GF(p) 消去で A x = m·1 の可解性と rank を出し、p ∤ q+1 のときは定数ベクトル証明書も検証する。q=3,5,7 × p ≤ 13"
- path: research/experiments/w37-3ovoid-parity-20261205/output/modular.json
  role: data
  note: "各 (q,p) の rank・rank_augmented・m=1 の可解性・定数ベクトル証明書の成否"
- path: research/experiments/w37-3ovoid-parity-20261205/integer.py
  role: solver
  note: "0/1 を外した整数計画 A x = m·1。HiGHS。解は全 400 直線で再検査する"
- path: research/experiments/w37-3ovoid-parity-20261205/output/integer.json
  role: data
  note: "q=7 の m=1..4、q=5 の m=3、q=3 の m=2 の整数解と検証結果"
- path: research/experiments/w37-3ovoid-parity-20261205/parity.py
  role: verifier
  note: "mod 2 専用のビット演算版。q=7 で rank 225・1 ∈ colspan を独立に確認"
scope: "W(3,q)（q 奇数、p 任意）の点-直線接続行列 A。定理 A（p ∤ q+1）と定理 B（rank 上界）は全 q。p | q+1 の場合は q=3,5,7 で計算。Q9.1 の決定そのものではない。"
evidence: |
  (1) **定理 A（全 q、証明）**: `W(3,q)` では各点が `q+1` 本の totally isotropic
      直線上にあるので `A·1 = (q+1)·1`。したがって `p ∤ (q+1)` なら
      `x = m·(q+1)⁻¹·1` が `A x = m·1` を `F_p` 上で満たす。**全ての m について**。
      これは計算ではなく証明である。

  (2) **部分群論法（全 q、証明）**: `{m ∈ F_p : m·1 ∈ colspan(A)}` は `colspan(A)`
      が部分空間で `m ↦ m·1` が線形だから加法部分群。よって `{0}` か `F_p` 全体の
      いずれかで、**m = 1 を調べれば素数 p は片付く**。

  (3) **残るのは q+1 を割る素数だけ**: q が奇数なら q+1 は偶数なので p=2 は常に
      例外集合に入る。q=7 では q+1=8 で例外は p=2 **のみ**。よって q=7 は
      「奇数素数は定理 A、p=2 は計算」で完全に埋まる。

  (4) **rank は素数に依らない（計算、q=3,5,7 / p ≤ 13）**: `F_p` 上の rank は
      p によらず q=3 で 25、q=5 で 91、q=7 で 225。閉形式
      `(q²+1)(q+2)/2` に一致する（10·5/2, 26·7/2, 50·9/2）。q=7 の 225 は
      既に GF(2) で得ていた値と一致し、nullity 175 = 最小固有値 −8 の重複度。

  (5) **定理 B（全 q、証明）**: `(AᵀA)_{pq}` = p,q を通る直線の本数なので
      `AᵀA = (q+1)I + Adj`。`W(3,q)` の collinearity graph は
      `srg((q+1)(q²+1), q(q+1), q−1, q+1)` で最小固有値は `−(q+1)`、重複度は
      `q(q²+1)/2`。その固有空間の `v` は `vᵀAᵀAv = ‖Av‖² = 0` より `Av = 0`
      なので `ker A` に入る。よって `rank A ≤ (q²+1)(q+2)/2`。q=3,5,7 では
      (4) の mod p 計算が等号を与える。

  (6) **m = 1 は全ての (q,p) で可解（計算）**: q=3 の p=2、q=5 の p=2,3、
      q=7 の p=2 という `p | q+1` の例外もすべて `rank = rank_augmented`。
      `p ∤ q+1` の側は (1) の証明書を実行時に検証している（`constCert` が真）。

  (7) **整数解も存在する（計算＋証明）**: 全ての素数 p で mod p 可解なら
      `Z^n / L`（`L` = 列格子）が有限なので `m·1 ∈ L`、すなわち整数解がある。
      `integer.py` が q=7 の m=1,2,3,4 と q=5 の m=3、q=3 の m=2 で実際に
      整数解を出し、**全 400 直線で再検査して真**であることを確認した。
      `Σx = m(q²+1)` が線形系から強制されることも一致している（q=7,m=3 で 150）。

  (8) **結論**: `A x = m·1` は「実数・任意の F_p・整数格子」のいずれの側でも
      m を排除しない。Q9.1 の内容は `x ∈ {0,1}` という**組み合わせ的条件だけ**で
      あり、可換環・体・格子・LP・SNF を経由する議論は原理的に決定不能である。
      K1524・K1530 の空振りはこの定理の系であって、符号化の選び方の問題ではない。
---

# 線形・整数・剰余の全緩和は盲目である

`W(3,q)` の点-直線接続行列を `A`（行が totally isotropic 直線、列が点、
`n = (q+1)(q²+1)`）とすると、m-ovoid の条件は

```
A x = m·1,   x ∈ {0,1}^n
```

である。このうち `x ∈ {0,1}` を落とした緩和が、体・環・格子のどの側でも
**m を排除しない**ことを示す。結論として Q9.1 の困難は 0/1 条件に純粋に局在する。

## なぜ定数ベクトルが常に解になるか

各点は `q+1` 本の totally isotropic 直線に乗るので `A·1 = (q+1)·1`。したがって
`q+1` が可逆な世界では `m(q+1)⁻¹·1` が即座に解になる。`F_p` で `p ∤ (q+1)`
ならこれは生きた証明書で、**任意の m** に対して成り立つ。

残るのは `q+1` を割る素数だけであり、q が奇数なら `q+1` は偶数なので p=2 は
常に残る。q=7 では `q+1 = 8` なので例外は p=2 **だけ**で、そこも計算で
可解だった。つまり q=7 では全ての素数が埋まる。

## 整数側でも同じ

全ての素数 p で mod p 可解なら `Z^n/L` が有限であることから整数解が存在する。
実際に HiGHS で解き、得られた `x` を全 400 直線で再検査した（`integer.py`）。
`Σx = m(q²+1)` は線形系から自動的に出る（q=7, m=3 で 150）。

## 接続行列の rank

`AᵀA = (q+1)I + Adj` で、collinearity graph は
`srg((q+1)(q²+1), q(q+1), q−1, q+1)`。最小固有値 `−(q+1)` の固有空間は
`ker A` に入るので `rank A ≤ (q²+1)(q+2)/2`。`F_p` 上の rank が p に依らず
この値に一致することを q=3,5,7・p ≤ 13 で確認した（25 / 91 / 225）。
rank が p に依らないということは、剰余を変えても新しい情報が出ないという
ことでもある。

## 何が残るか

残るのは `x ∈ {0,1}` と、そこから来る整数性・組み合わせだけである。
したがって以後 Q9.1 に対して意味のあるのは
(a) 0/1 を直接使う完全探索、(b) 0/1 にしか効かない新しい構造定理、
(c) 構成、のいずれかに限られる。
