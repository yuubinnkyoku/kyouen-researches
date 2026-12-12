---
id: K1831
title: "W(3,q) の極大 partial ovoid の最小サイズは q+1 — 極小飽和は非等方 2-空間の点集合がちょうど q²(q²+1) 個で達成し、極大側の μ(q) と違って全 q で閉形式"
kind: proposition
status: proved
topics: [geometry, maximal-safe]
aliases:
- minimum size of a maximal partial ovoid of W(3,q)
- independent domination number of the collinearity graph of GQ(q,q)
- the minimal maximal caps are the non-degenerate 2-spaces
- q^2(q^2+1) minimal maximal caps
relations:
- type: related
  target: K1824
  note: "同じ盤の反対側の極値。K1824 は最大サイズ μ(q) = 5, 7, 18 を q=2,3,5 で決め q=7 を [33,43] に残した。本項は最小サイズで、こちらは全 q で閉形式 q+1 になる。両者は飽和スペクトルの両端である"
- type: related
  target: K1463
  note: "K1463 は q=3 の極大 partial ovoid を全数え、サイズ 4 が 90 個・サイズ 7 が 2880 個でサイズ 5,6 が無いこと、および 90 個が非等方 2-空間の点集合と一致することを記録した。本項の定理はその 90 = q²(q²+1) を q=3 の場合として含み、サイズ 4 = q+1 が最小である理由と、5,6 が存在しない理由を与える"
- type: related
  target: K1462
  note: "doily の極大 partial ovoid 20 個（サイズ 3）と 6 個（サイズ 5）も本項の q=2 の場合で、20 = q²(q²+1)。q=2 では最小 3 と最大 5 の 2 値しかない"
- type: related
  target: K1827
  note: "K1827 は最大サイズ側の全数（q=5 で 910,000）を数えた。本項は最小サイズ側の全数（q=5 で 650）を閉形式で与える。650 は K1827 の 910,000 と違い単一軌道の分割を論じる必要がない"
- type: related
  target: K1832
  note: "K1832 は同じ床 q+1 を直線側（Q(4,q) の点側）で検査し、q=3 で最小 5、q=5 で 6..9 が存在しないことを示した。床に届くのは点側だけであり、本項の法則が SRG の局所パラメータから出るものではないことを示す対照である"
- type: related
  target: K1834
  note: "K1834 が本項の主張を全階数に一般化した：i(W(2n-1,q)) = q+1 が全 n>=2・全素数冪 q で成り立ち、個数も q^(2n-2)(q^(2n)-1)/(q²-1) に一般化する。rank 2 ではこれが本項の q+1 と q²(q²+1) に退化する。本項の『非等方 2-空間』は rank 3 でも同じ対象で、非等方な (n-1)-空間と読むと n=3 で存在しなくなる（交代形式は奇数次元で退化）"
artifacts:
- path: research/experiments/w3q-saturation-20261208/sat.py
  role: solver
  note: "命題の機械検査。counting_floor は補題 1 の床、profile_identity は補題 2 の 3 恒等式、minimal_stratum は非等方 2-空間の全数と (i) 各点集合が極大 partial ovoid であること (ii) 極性パートナー C^⊥ も極大であること を座標から検査する"
- path: research/experiments/w3q-saturation-20261208/test_sat.py
  role: verifier
  note: "補題 2 の Diophantine 系を q=2,3,5,7 で全探索し解が一意（n_{q+1}=q+1、他は 0）であることを確認。さらに探索器をランダムグラフの全数えと突き合わせる 8 テスト"
- path: research/experiments/w3q-saturation-20261208/run_all.py
  role: solver
  note: "q=2,3,5 の全数を再計算し JSON に固定。witness は座標から is_cap と is_maximal を assert し、profile 恒等式も assert する。assert が落ちれば JSON を書かない"
- path: research/experiments/w3q-saturation-20261208/output/saturation.json
  role: data
  note: "minimal_stratum の節。q=2: 20/20、q=3: 90/90、q=5: 650/650、いずれも all_nondeg_are_maximal と perp_pair_is_maximal が真、counting_floor = q+1"
scope: "W(3,q) の点側、すべての素冪 q。極大 partial ovoid のサイズの最小値とその達成個数。最大サイズ μ(q) には触れない。"
evidence: "補題 1: 極大 cap C は |N(C)| = v − |C| を満たす（外の点はすべて C のどれかと共線）。一方 |N(C)| ≤ |C|·q(q+1)（1 点は q(q+1) 点と共線）。よって |C| ≥ v/(q²+q+1) = q + 1/(q²+q+1) なので |C| ≥ q+1。補題 2: n_t を C の外で C のちょうど t 点と共線な点の数とすると (i) Σ n_t = v−k (ii) Σ t n_t = k·q(q+1)（各点の次数 q(q+1)）(iii) Σ C(t,2) n_t = (q+1)C(k,2)（非共線対の共通近傍はちょうど q+1）。t ≤ q+1 は 1 点を通る q+1 本の直線が cap と高々 1 点で交わることから。(ii)−(i) は Σ_{t≥2}(t−1)n_t = k(q²+q+1) − (q+1)(q²+1)、(iii) から Σ_{t≥3}(t−1)(t−2)/2·n_t が定まり、k = q+1 では両者が (q−1)/2·Σ_{t≥3}(t−1)n_t に一致する。重み付き平均が最大値 (q−1)/2 に等しいので質量はすべて t = q+1 に乗り、n_{q+1} = q+1、他は 0。定理: |C| = q+1 とすると C の全点と共線な点がちょうど q+1 個ある。それは (span C)^⊥ の等方点全体なので、dim span C = 4 なら 0 個、3 なら 1 個しかなく矛盾。よって dim span C = 2 で C は 2-空間の点集合であり、C が cap なのでその 2-空間は非等方（相異なる 2 点 c_i, c_j に B(c_i,c_j) ≠ 0）。逆に非等方 2-空間 W の点集合は cap で、外の点 x は B(x,·)|_W ≠ 0 なら ker の 1 次元部分空間の点と、≡ 0 なら W^⊥ の点として W の全点と共線なので極大。個数は [4 choose 2]_q − (q+1)(q²+1) = (q²+1)(q²+q+1) − (q+1)(q²+1) = q²(q²+1)。W ↦ W^⊥ は非等方 2-空間の固定点なし対合なので 650 = 2·325 のように偶数個。機械検査は q=2,3,5 で全数一致（20, 90, 650）、q=2,3 は極大 cap の全数えとも一致（K1462, K1463 と同値）。"
---

## 命題

`W(3,q)` の点側で、極大 partial ovoid（これ以上点を加えられない pairwise 非共線集合）
のサイズの最小値を `i(q)` とすると、すべての素冪 `q` で

```
i(q) = q + 1
```

であり、サイズ `q+1` の極大 partial ovoid はちょうど **非等方 2-空間の点集合**、
その個数はちょうど

```
q²(q²+1)
```

である。極性 `W ↦ W^⊥` はこの族の固定点のない対合なので、個数は偶数で、
`q+1` 点の集合 `C` に対して `C^⊥` もまたサイズ `q+1` の極大 partial ovoid になる。

| `q` | `v` | 床 `q+1` | 最小 `i(q)` | 最小を達成する集合 | `q²(q²+1)` |
|---:|---:|---:|---:|---:|---:|
| 2 | 15 | 3 | 3 | 20（三角形） | 20 |
| 3 | 40 | 4 | 4 | 90（非等方 2-空間） | 90 |
| 5 | 156 | 6 | 6 | 650 | 650 |
| 7 | 400 | 8 | 8 | 2450（予測） | 2450 |

`q=2,3` の 20 と 90 は K1462 と K1463 が独立に全数えした値と一致する。
`q=5` の 650 と `q=7` の 2450 はこの閉形式の予測で、`q=5` は機械で確認した
（`output/saturation.json` の `minimal_stratum`）。`q=7` は未検査の予測である。

## なぜこれが「反対側」なのか

K1824 は同じ盤の **最大** サイズ `μ(q)` を `q=2,3,5` で決め、`q=7` を
`33 ≤ μ(7) ≤ 43` に残した。`μ` は 3 つの `q` でしか分かっていない。
最小側は逆に、全 `q` で閉形式が出て、しかも達成個数まで閉形式になる。
飽和スペクトル `Σ(q) = {|C| : C は極大 partial ovoid}` の両端は

```
min Σ(q) = q+1  (証明済み、達成個数 q²(q²+1))
max Σ(q) = μ(q)  (q=7 で未解決)
```

という非対称な状態にある。

## 限界

- これは `μ(q)` に何も与えない。補題 1 の床 `q+1` は最大側の上界ではない。
- 補題 1 の二重数えは GQ 一般の folklore だと考えられる。本項が加えるのは
  (i) 極小飽和の**全数**が閉形式 `q²(q²+1)` になること、(ii) 極小族が
  「非等方 2-空間」という幾何的对象で完全に記述できること、(iii) その法則が
  直線側では成立しないこと（K1832）である。folkore の帰属は未確認なので
  `status: proved` は本文の証明に対してであり、新規性の主張ではない。
- `q ≥ 4` は機械検査していない（`q=2,3,5` のみ）。`q=5` の 650 は全数えではなく
  (a) 非等方 2-空間 650 個がすべて極大であること、(b) 極性パートナーも極大で
  あること、(c) サイズ 7 以上の cap が超平面に含まれないことの 3 点で支えており、
  サイズ 6 の極大 cap の全数え（650 を超える tree になる）は行っていない。
