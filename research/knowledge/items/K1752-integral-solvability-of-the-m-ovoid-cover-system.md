---
id: K1752
title: "W(3,7) の m-ovoid 被覆系は全ての m で整数解を持つ（Singer 16 軌道の {-1,0,1} 証人）— 合同・SNF・格子・LP 整数性からの排除は存在せず、障害は 0/1 条件に閉じる"
kind: proposition
status: proved
topics: [geometry, certificates, verification]
aliases:
- "the point-line incidence matrix of W(3,7) has m*1 in the image of its transpose over Z, for every integer m"
- "the m-ovoid cover system of W(3,7) is integrally solvable for every m on both sides"
- "no congruence obstruction to an m-ovoid of W(3,7) exists at any prime"
- "arithmetic blindness of the W(3,7) m-ovoid problem"
- "signed 1-ovoid of W(3,7) with values -1,0,1 and net weight 50"
relations:
- type: related
  target: K1746
  note: "K1746 はスペクトル・パラメータ・局所構造・クリーク数え上げが全て盲目であることを証明した。本項は同じ問いを整数格子側で閉じる。両者を合わせると、Q9.1 を決めうる残りの自由度は 0/1 条件そのものだけになる。"
- type: related
  target: K1745
  note: "K1745 の defect 恒等式は解析側の限界を与える（m-ovoid は expander mixing の等号の場合で、上界は改善できない）。本項はその算術側の双対で、合同側の限界を与える。"
- type: related
  target: K1739
  note: "直線側の 140 個の 3-cover は N t = 3·1 の {0,1} 解。本項は同じ系を Z 上で見れば m=3 だけでなく全ての m で可解であることを示す。つまり直線側と点側の差は整数可解性では現れない。"
- type: related
  target: K1610
  note: "PSp(4,7) での安定化群自明と個数が |PSp| の倍数という結論、および対称性路線の閉鎖。本項はその算術版を閉じる。K1610 (6) 末尾の「障害は mod 3/mod 7 の算術でのみ現れる」は K1753 が訂正する。"
- type: related
  target: K1753
  note: "同一手法のセル版。12 セル全ての整数緩和が可解であることの証人と、K1610 (6) への訂正。"
- type: related
  target: K1519
  note: "K1519 (7) は W(3,7) の接続行列の rank が mod p（p ≤ 71）でも 225 のままで mod p の障害がないことを既に記録している。本項は (a) 走査を p ≤ 293 に広げ、(b) rank の一致より強い「整数解そのもの」（{-1,0,1} 証人）を与え、(c) 12 セルの仕分けを K1753 に分離した。"
artifacts:
- path: research/experiments/w37-lattice-obstruction-20261207/integral_certificates.py
  role: certificate
  note: "Singer 軌道 16 変数の被覆系 M a = m·1 を作り、SNF(M) と SNF([M|1]) を比べて Z 可解性を厳密に判定し、{-1,0,1} 証人を MILP で見つけて 400 本の等式すべてで厳密検算する。点側と直線側の両方。"
- path: research/experiments/w37-lattice-obstruction-20261207/output/integral_certificates.json
  role: certificate
  note: "点側 a = [0,0,0,0,-1,1,1,0,-1,1,1,0,-1,0,1,0]、直線側 a = [1,0,1,0,0,-1,1,-1,1,0,-1,0,0,0,0,1]。どちらも 16 軌道の重みで、u は {-1,0,1}^400、400 本の和は全て 1、sum(u) = 50（+1 が 125、-1 が 75）。"
- path: research/experiments/w37-lattice-obstruction-20261207/structure.py
  role: proof
  note: "N N^T = A_W + 8I、N^T N = A_L + 8I、両グラフが SRG(400,56,6,8) であること、(A_W-56I)(A_W-6I)(A_W+8I) = 0、trace A_W = 0 を整数行列恒等式として検査し、スペクトル 56^1 6^224 (-8)^175 と rank_Q(N) = 225 を厳密に導く。"
- path: research/experiments/w37-lattice-obstruction-20261207/rank_scan.py
  role: data
  note: "p ≤ 300 の全ての素数（62 個）で rank_{F_p}(N) を計算。全て 225 で、N の不変因子に 293 以下の素因数はない。特に 2-part は自明。"
- path: research/experiments/w37-lattice-obstruction-20261207/output/rank_scan.json
  role: data
  note: "62 素数の rank 表と drop_primes = []（空）。決定的に再現可能。"
- path: research/experiments/w37-lattice-obstruction-20261207/probe_lattice.py
  role: verifier
  note: "mod 2 で N^T u = m·1 と N t = m·1 の両方が m=0..8 で可解、rank 225。証人つき。"
- path: research/experiments/w37-lattice-obstruction-20261207/verify.py
  role: verifier
  note: "保存済みの全証人を、ソルバを使わず厳密整数演算で再検算する（36 検査、ALL CHECKS PASS）。ソルバは発見にのみ使い、証明はこのスクリプトが担う。"
- path: research/experiments/w37-lattice-obstruction-20261207/README.md
  role: manifest
  note: "設定・4 つの結果・較正（m=1 は整数可解なので盲目）・再現手順・sha256。"
scope: "W(3,7) の点直線接続行列 N（400×400、各行・各列に 8 個の 1）と、m-ovoid 条件 N^T 1_S = m·1、およびその転置 N t = m·1。m は任意の整数。Singer 軌道は射影位数 25 の元による 16 個の点軌道・16 個の直線軌道。p ≤ 71 で rank 225 という観測は K1519 (7) に先行記録があり、本項はそれを p ≤ 293 に広げた上で整数解そのものを与える。本項が閉じるのは**線形系の算術**（合同・SNF・格子・LP 整数緩和）だけである。0/1 条件を非線形に使う議論、たとえば特性和で {0,1} 解の個数を法 p で評価する型の議論は本項の範囲外である（ただし非存在を示すには個数が法 p で 0 でないことを示す必要があり、それは数え上げそのものになる）。Q9.1 の存在判定そのものは含まない。"
evidence: "(1) **主定理（証明・機械検証）**：全ての整数 m について m·1 ∈ im_Z(N^T) かつ m·1 ∈ im_Z(N)。証人は 16 個の Singer 軌道重みで表される u ∈ {-1,0,1}^400 で、400 本の直線和（点側）／400 個の点和（直線側）がすべて 1、sum(u) = 50（+1 が 125、-1 が 75、0 が 200）。m·u が m·1 を像に持つ。検算は exact 整数（verify.py）で、ソルバの浮動小数点出力は整数に丸めた後に厳密検証するので証明はソルバに依存しない。(2) **較正（盲目性の証明）**：m=1 は ovoid のセルで、q=7 では解が存在しない（m=1,7 は q=7 で不在）。それでも m=1 は整数可解であり、解を持つ m=2 と区別できない。よってこの検査は証明可能に盲目で、合同・SNF・格子・整数性・LP 整数性のいずれの議論も Q9.1 を肯定にも否定にも決められない。(3) **Singer 格子の飽和（証明）**：16×16 の軌道行列 M（行和・列和とも 8）の SNF は diag(1,...,1,0,...,0)（1 が 9 個）、[M|1] の SNF も同一。よって M a = 1 は Z 可解で、飽和性から Z 可解性は Q 可解性と一致する（直線側 M^T も同様）。対称 ansatz の中でも障害は算術的でない。(4) **厳密な階数（証明）**：N N^T = A_W + 8I、N^T N = A_L + 8I で A_W, A_L はともに SRG(400,56,6,8)（全ペア検査）。(A_W-56I)(A_W-6I)(A_W+8I) = 0（最大成分 0）、A_W 1 = 56·1、trace A_W = 0 から固有値は 56^1 6^224 (-8)^175、よって rank_Q(A_W+8I) = 225、したがって rank_Q(N) = 225。数値 rank は使っていない。(5) **素数走査**：p ≤ 300 の 62 素数すべてで rank_{F_p}(N) = 225（drop なし）。N の不変因子は 293 以下の素因数を持たず、特に 2-part は自明なので mod 2 の像は整数像の reduction と一致する。mod 2 のコード議論は整数議論より強くなれない。(6) **含意**：Q9.1 の障害は 0/1 条件そのもの、すなわち 175 次元アフィン空間（400 変数・400 等式）の {0,1} 点の存在に閉じる。スペクトル側は K1746 が、対称性側は K1610 が閉じているので、残るのはこの 0/1 条件だけである。"
---

# 被覆系は全ての m で整数解を持つ

## 1. 設定

`N` を `W(3,7)` の 400×400 点直線接続行列（点 `x` が等方直線 `L` に載るとき `N[x][L] = 1`）とする。各行・各列にちょうど 8 個の 1 がある。点集合 `S` が m-ovoid であるとは、400 本の等方直線すべてについて `|S ∩ L| = m` であること、すなわち

```
N^T 1_S = m · 1        (P_m)
```

が `1_S ∈ {0,1}^400` で成り立つことである。転置系

```
N t = m · 1            (L_m)
```

は直線側、すなわち m-cover であり、K1733 の双対により `Q(4,7)` の m-ovoid に対応する。

## 2. 主定理

**任意の整数 `m` について `m·1 ∈ im_Z(N^T)` かつ `m·1 ∈ im_Z(N)`。**

証人は両側とも `u ∈ {-1,0,1}^400` で、16 個の Singer 軌道（射影位数 25）の上で定数、400 本の和がすべて 1、`sum(u) = 50`。`m·u` が `m·1` を像に持つ。`sum(u) = q² + 1 = 50` は、符号付き ovoid の正味重みが本物の 1-ovoid と同じであることを言っている。各直線は `+` を `-` よりちょうど 1 個多く含む。

16 個の軌道重みは

```
点側    a = [0,0,0,0,-1,1,1,0,-1,1,1,0,-1,0,1,0]
直線側  a = [1,0,1,0,0,-1,1,-1,1,0,-1,0,0,0,0,1]
```

で、どちらも全 400 本の等式で厳密検算済み（`verify.py`）。

## 3. 較正 — この検査は証明可能に盲目である

`m = 1` は ovoid のセルで、`q = 7` では解が存在しない。それでも `m = 1` は整数可解である。つまりこの検査は「解を持つセル（m=2）」と「解を持たないセル（m=1）」を区別できない。したがって合同・SNF・格子・整数性・LP 整数性の議論は Q9.1 を肯定にも否定にも決められない。K1747 が局所探索の床について述べたことの、格子版である。

## 4. Singer 格子の飽和

16×16 の軌道行列 `M`（`M[Λ][i] = |O_i ∩ L_Λ|`、行和・列和とも 8）について

```
SNF(M) = diag(1,1,1,1,1,1,1,1,1, 0,0,0,0,0,0,0)
```

であり、`[M | 1]` の SNF も同一。よって `M a = 1` は `Z` 可解で、飽和性から `Z` 可解性は `Q` 可解性と一致する。直線側 `M^T` も同様。対称 ansatz の中でも奇数 m の障害は算術的でない。

## 5. 厳密な階数と素数走査

- `N N^T = A_W + 8I`、`N^T N = A_L + 8I`。`A_W`, `A_L` はともに `SRG(400,56,6,8)`（全ペアで λ=6, μ=8 を検査）。
- `(A_W - 56I)(A_W - 6I)(A_W + 8I) = 0`（整数行列として最大成分 0）、`A_W 1 = 56·1`、`trace A_W = 0`。よってスペクトルは `56^1 6^224 (-8)^175`、`rank_Q(A_W + 8I) = 225`、したがって `rank_Q(N) = 225`。数値 rank は一切使っていない。
- `p ≤ 300` の 62 素数すべてで `rank_{F_p}(N) = 225`（落ちる素数なし。p ≤ 71 は K1519 (7) が先行記録、本項で 293 まで拡張）。よって `N` の不変因子に 293 以下の素因数はなく、特に 2-part は自明。mod 2 の像は整数像の reduction と一致するので、mod 2 のコード議論は整数議論より強くなれない。

## 6. 含意

Q9.1 の障害は 0/1 条件そのものに閉じる。残っているのは 175 次元アフィン空間（400 変数・400 等式、`rank_Q = 225`）の `{0,1}` 点の存在だけである。スペクトル側は K1746、対称性側は K1610 が閉じている。

## 7. 本項が閉じないもの

閉じるのは線形系の算術だけである。合同 `mod p^k`、Smith 標準形、格子の飽和性、LP 整数緩和、`F_p` 上の符号理論はすべて「線形系が解を持つか」しか見ないので、系が全ての m で整数可解である以上どれも盲目である。0/1 条件を非線形に使う議論（たとえば {0,1} 解の個数を特性和で法 p に数える型）はこの枠の外にある。ただしその型の議論で非存在を示すには「個数 ≢ 0 (mod p)」を示す必要があり、それは数え上げそのものであって、Q9.1 の難しさを置き換えるだけである。
