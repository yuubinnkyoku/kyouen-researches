# T1'（square-M・点集合レベル）: D < 2W の全称定理と例外族の完全決着

*手証明メモ（fast lane, 2026-12-18 1506z）。機械検証は `scripts/squarem_even_fullset.js`（有限区間）と `scripts/xcheck.py`（独立実装）による。*

## 0. 定義

- $X_M = \{(x,y)\in\mathbb{Z}^2 : x^2+y^2 = M\}$（full lattice circle、$M\ge 1$）。
- $W(X) = \min_{Q\subseteq X,\ |Q|=5} \max(\mathrm{range}_x(Q), \mathrm{range}_y(Q))$: 5点を含む軸平行正方形の最小辺長。
- $T'(x,y) = (x+y,\ x-y)$ とし、$D(X) := W(T'(X))$（45°回転座標での最小辺長）。
- $\mathrm{failure}(X) :\Leftrightarrow W(X) = D(X)$。
- $\mathrm{range}(f(Q)) = \max_Q f - \min_Q f$。

## 1. T-代数（補題 A）

**A1（全単射）**: $T'(X_M) = X_{2M}$（集合として一致）。

証明: $(x+y)^2+(x-y)^2 = 2(x^2+y^2)$ なので $T'(X_M)\subseteq X_{2M}$。逆に $(u,v)\in X_{2M}$ のとき $u^2+v^2 = 2M$ より $u\equiv v\pmod 2$（$u,v$ の偶奇が食い違うと $u^2+v^2$ が奇数になる）。$x=(u+v)/2,\ y=(u-v)/2\in\mathbb{Z}$ とおくと $x^2+y^2 = (u^2+v^2)/2 = M$、かつ $T'(x,y) = (u,v)$。∎

**A2（合成）**: $T'\circ T' = 2\cdot\mathrm{id}$、すなわち $T'(T'(x,y)) = (2x,2y)$。よって $T'(X_{2M}) = 2X_M := \{2p : p\in X_M\}$。

**A3（スケーリング）**: $W(cX) = cW(X)$、$D(cX) = cD(X)$（$c\ge 1$ 整数）。定義から直ちに従う（$T'(cX) = cT'(X)$ にも注意）。

**A4（恒等式）**: 任意の $X_M$（$|X_M|\ge 5$）について
$$W(X_{2M}) = W(T'(X_M)) = D(X_M),\qquad D(X_{2M}) = W(T'(X_{2M})) = W(2X_M) = 2W(X_M).$$

## 2. 補題 B（上界 $D \le 2W$）

任意の 5点 $Q$ について $\mathrm{range}(x+y) \le \mathrm{range}_x + \mathrm{range}_y$、$\mathrm{range}(x-y) \le \mathrm{range}_x + \mathrm{range}_y$（三角不等式）。$\mathrm{span}(Q) := \max(\mathrm{range}_x,\mathrm{range}_y)$ とおけば
$$\mathrm{ndiag}(Q) := \max(\mathrm{range}(x+y),\ \mathrm{range}(x-y)) \le \mathrm{range}_x+\mathrm{range}_y \le 2\,\mathrm{span}(Q).$$
$W$ の達成子で最小化すれば $D(X) \le 2W(X)$。（任意の点集合で成立、整数性不要。）∎

## 3. 主定理 T1'

> **定理 T1'**. $|X_M|\ge 5$ とする。
> (i) $M \ne 2a^2$（任意の $a\in\mathbb{Z}_{>0}$）なら $D(X_M) < 2W(X_M)$。
> (ii) $M = 2a^2$ のとき $D(X_M) = 2W(X_M) \Leftrightarrow \mathrm{failure}(X_{a^2})$。例外は実在する（$M=50$, $X_{25}$ は failure）。

### 3.1 (ii) の証明（T-代数で即決）

$M = 2a^2$ とする。補題 A1–A4 で $X_M = T'(X_{a^2})$ なので
$$W(X_M) = D(X_{a^2}),\qquad D(X_M) = 2W(X_{a^2}).$$
（$D(T'(X)) = W(T'(T'(X))) = W(2X) = 2W(X)$ を使用。）よって
$$D(X_M) = 2W(X_M) \Leftrightarrow 2W(X_{a^2}) = 2D(X_{a^2}) \Leftrightarrow \mathrm{failure}(X_{a^2}).$$
$|X_{2a^2}| = |X_{a^2}| \ge 5$（A1 の全単射）なので $W,D$ は定義される。∎

### 3.2 (i) の証明

仮定: $M \ne 2a^2$, $|X_M|\ge 5$。$W := W(X_M)$ とし、達成子 $P\subseteq X_M$（$|P|=5$, $\max(\mathrm{range}_x(P),\mathrm{range}_y(P)) = W$）を取る。$X_M$ は座標交換 $(x,y)\mapsto(y,x)$ で不変、$W$ も不変、$D$ も不変（$x+y$ 不変、$x-y \mapsto -(x-y)$ で range 不変）なので、$\mathrm{range}_x(P) = W$ として一般性を失わない。$P$ の bounding box を $B = [x_1,x_2]\times[y_1,y_2]$ とする（$x_2-x_1 = W$、$y_2-y_1 =: H \le W$）。

**場合 A（$H < W$）**: $\mathrm{ndiag}(P) \le \mathrm{range}_x+\mathrm{range}_y = W+H \le 2W-1$（$H$ は整数）。よって $D \le \mathrm{ndiag}(P) \le 2W-1 < 2W$。∎（この場合）

**場合 B（$H = W$）**: box は一辺 $W$ の正方形。box の 4 隅のうち

- main ペア $c_1 = (x_1,y_1),\ c_2 = (x_2,y_2)$（$u = x+y$ の両極値を与える）
- anti ペア $(x_1,y_2),\ (x_2,y_1)$（$v = x-y$ の両極値を与える）

に注目する。box 内で $u = x_1+y_1$ は $c_1$ のみ、$u = x_2+y_2$ は $c_2$ のみで達成され（他の点は $x > x_1$ または $y > y_1$ なら $u > x_1+y_1$、等号は隅のみ）、$v$ についても同様。

**場合 B1（main ペアも anti ペアも $P$ に両方含まれない）**: 各ペアで少なくとも片方の隅が $P$ に欠ける。整数性より、欠けた側の極値は 1 だけ悪化する。よって $\mathrm{range}(u) \le 2W-1$ かつ $\mathrm{range}(v) \le 2W-1$、すなわち $\mathrm{ndiag}(P) \le 2W-1 < 2W$。∎（この場合）

**場合 B2（main ペア $c_1, c_2 \in P$）**: $c_1, c_2 \in X_M$ なので
$$x_1^2+y_1^2 = x_2^2+y_2^2 = M,\qquad x_2-x_1 = y_2-y_1 = W \ge 1.$$
2 式の差から $(x_1-x_2)(x_1+x_2) = (y_2-y_1)(y_2+y_1)$、すなわち $-W(x_1+x_2) = W(y_1+y_2)$、$W\ne 0$ より
$$x_1+x_2 = -(y_1+y_2) =: s.$$
これと $x_2-x_1 = W$, $y_2-y_1 = W$ を解くと
$$y_1 = -x_2,\qquad y_2 = -x_1.$$
（例えば $y_2 = (W-s)/2 = (x_2-x_1-x_1-x_2)/2 = -x_1$。）特に
$$M = x_1^2+y_1^2 = x_1^2+x_2^2\quad(\text{Pythagorean 条件})$$
であり、box は $B = [x_1,x_2]\times[-x_2,-x_1]$ と書ける。この box で

- $u = x+y \in [-W,\,W]$（$u = -W$ は $c_1 = (x_1,-x_2)$ のみ、$u = W$ は $c_2 = (x_2,-x_1)$ のみ）
- $v = x-y \in [2x_1,\,2x_2]$（$v = 2x_1$ は隅 $(x_1,-x_1)$ のみ、$v = 2x_2$ は隅 $(x_2,-x_2)$ のみ）

**パリティ論法**: 写像 $\iota(a,b) = (-b,-a)$（反対角鏡映）は $X_M$ を保ち（$(-b)^2+(-a)^2 = a^2+b^2$）、かつ $B$ を保つ（$b\in[-x_2,-x_1] \Rightarrow -b\in[x_1,x_2]$、$a\in[x_1,x_2] \Rightarrow -a\in[-x_2,-x_1]$）。よって $A := B\cap X_M$ は $\iota$ 不変。$\iota$ の不動点は $a = -b$、すなわち $(a,-a)$ 型で、これが $X_M$ に入るのは $2a^2 = M$ のときのみ、仮定で排除されている。よって $\iota$ は $A$ 上固定点なしの対合で $|A|$ は偶数。一方 $P \subseteq A$（$P$ の box が $B$）より $|A| \ge 5$、従って $|A| \ge 6$。

**核心補題（$u = 1-W$ は box 内の円周点で不可能）**: $(x,y)\in X_M\cap B$、$u := x+y = 1-W$ と仮定し $v := x-y$、$s := x_1+x_2$ とおく。$u^2+v^2 = 2M = s^2+W^2$（$2M = 2x_1^2+2x_2^2 = (x_1+x_2)^2+(x_1-x_2)^2$）より
$$v^2 - s^2 = 2M - (1-W)^2 - s^2 = W^2-(W-1)^2 = 2W-1. \tag{$\ast$}$$
box 条件 $x\ge x_1$ は $v \ge 2x_1 - u = s-1$、$y\ge y_1 = -x_2$ は $v \le u+2x_2 = s+1$ を与える。よって $v\in\{s-1,\ s,\ s+1\}$。
- $v = s$: $(\ast)$ より $0 = 2W-1$、矛盾。
- $v = s+1$: $(\ast)$ より $2s+1 = 2W-1$、$s = W-1$。このとき $x = (u+v)/2 = (1-W+W)/2 = 1/2 \notin\mathbb{Z}$、矛盾。
- $v = s-1$: $(\ast)$ より $-2s+1 = 2W-1$、$s = 1-W$。このとき $x = (u+v)/2 = (1-2W)/2 \notin\mathbb{Z}$、矛盾。∎

**Q の構成**: $|A| \ge 6$ かつ $c_1\in A$（$c_1\in P$）なので、$Q\subseteq A\setminus\{c_1\}$, $|Q| = 5$ を取れる。$A\setminus\{c_1\}$ の任意の点で:
- $\mathrm{range}(u) \le W - (2-W) = 2W-2$（$u = -W$ は $c_1$ のみ、$u = 1-W$ は核心補題で不可能、よって $\min u \ge 2-W$; $\max u \le W$）。
- $\mathrm{range}(v) \le (2x_2-1)-(2x_1+1) = 2W-2$（$v = 2x_1$ は隅 $(x_1,-x_1)$ のみだが $(x_1,-x_1)\in X_M \Leftrightarrow 2x_1^2 = M = x_1^2+x_2^2 \Leftrightarrow x_2 = -x_1 \Leftrightarrow M = 2x_1^2$、仮定で排除。$v = 2x_2$ も同様に $(x_2,-x_2)\in X_M \Leftrightarrow M = 2x_2^2$ で排除）。

よって $\mathrm{ndiag}(Q) \le 2W-2 < 2W$、$D(X_M) \le \mathrm{ndiag}(Q) < 2W$。∎（この場合）

**場合 B3（anti ペア $(x_1,y_2),(x_2,y_1)\in P$）**: 同様の代数から $x_1+x_2 = y_1+y_2 =: t$ となり、$x_1 = (t-W)/2 = y_1$、$x_2 = (t+W)/2 = y_2$、すなわち box は $S = [x_1,x_2]^2$（主対角正方形）、$M = x_1^2+x_2^2$。今度は座標交換 $\sigma(a,b) = (b,a)$ が $X_M$ と $S$ を保つ（$\sigma$ 不動点は $(a,a)$ 型で $2a^2 = M$ のときのみ存在、排除）。$A := S\cap X_M$ は偶数、$\ge 6$。$u = x+y \in [2x_1, 2x_2]$ で両極値は隅 $(x_1,x_1),(x_2,x_2)$ のみ、これらは $2x_1^2 = M$ or $2x_2^2 = M$ を要求し排除、よって任意の 5 点で $\mathrm{range}(u) \le 2W-2$。$v = x-y \in [-W, W]$ で $v = -W$ は隅 $(x_1,x_2) = c_1'$（円周上: $x_1^2+x_2^2 = M$ ✓）のみ、$v = W$ は $c_2' = (x_2,x_1)$ のみ。鏡映 $\rho(a,b) = (a,-b)$ は $X_M$ を保ち、$B$（B2 の box）と $S$ を対応させ、$v$-極値を $u$-極値に移す。よって核心補題は「$v = 1-W$（あるいは対称に $v = W-1$）は $S$ 内の円周点で不可能」に移植される。$c_1'$ を除外した 5 点 $Q$ で $\mathrm{range}(v) \le 2W-2$、$\mathrm{range}(u) \le 2W-2$、$\mathrm{ndiag}(Q) \le 2W-2 < 2W$。∎（この場合）

場合 A, B1, B2, B3 で尽くされ、すべて $D(X_M) < 2W(X_M)$。(i) 証明終。∎

**注意（B2 と B3 の排他）**: $M\ne 2a^2$ のとき B2 の box の anti 隅 $(x_1,-x_1),(x_2,-x_2)$ は円周上になく（上記の通り）、B3 の box の main 隅 $(x_1,x_1),(x_2,x_2)$ も同様。よって「4 隅すべて占有」は起きない。分類はきれいな二分法になる。

## 4. 系（even 側の完全決着）

> **系 1（偶数 failure の特徴づけ、点集合レベル）**. $N$ 偶数、$|X_N|\ge 5$ とすると
> $$\mathrm{failure}(X_N) \Leftrightarrow N = 4a^2 \text{ かつ } \mathrm{failure}(X_{a^2}).$$

証明: $N = 2M'$ とおく。A4 より $W(X_N) = D(X_{M'})$, $D(X_N) = 2W(X_{M'})$。failure は $D(X_{M'}) = 2W(X_{M'})$ と同値。T1'(i) の対偶で、$M' \ne 2a^2$ なら $D(X_{M'}) < 2W(X_{M'})$ で failure しない。よって failure には $M' = 2a^2$、すなわち $N = 4a^2$ が必要。そのとき系の主張は T1'(ii)（$M = M' = 2a^2$ で $D(X_{M'}) = 2W(X_{M'}) \Leftrightarrow \mathrm{failure}(X_{a^2})$）そのもの。逆向き（$N = 4a^2$ かつ failure($X_{a^2}$) ⟹ failure($X_N$)）も同様に T1'(ii) から従う。$|X_{4a^2}| = |X_{a^2}|$（A1 の全単射を 2 回）なので定義域の条件も保存される。∎

> **系 2（$2m^2$ フル集合は非 failure、元目標）**. 任意の $m$（$|X_{2m^2}|\ge 5$）で $\mathrm{failure}(X_{2m^2})$ は起きない。

証明: A4 + T1'(i) と同じ論法で $\mathrm{failure}(X_{2m^2}) \Leftrightarrow D(X_{m^2}) = 2W(X_{m^2})$。T1'(i) の対偶でこれは $m^2 = 2a^2$ を要求するが、$m^2/2$ が平方数になることはない（$m^2 = 2a^2 \Rightarrow \sqrt2 = m/a \in \mathbb{Q}$、矛盾）。∎

## 5. 主張の範囲と open 問題

- 本定理は**点集合（full lattice circle）レベル**の全称定理。センサスの「クラス」定義（部分集合族の同値類）への含意は本メモでは扱わない（逆向き推定が困難なため、別課題）。
- **コセットレベル（$2m^2$ の type-a coset $T(B), T(A)$）は open**。B2 の箱に $\iota$ の不動点 $(m,-m)$ 型が入り得る（$2m^2 = M$ なのでパリティ論法が機能しない）。有限実験（$m$ 奇数 $\le 5000$、3228 coset、404 個の case-3 構成、**すべて** boxCount $= 5$）はパリティギャップがコセットレベルでは常態であることを示すが、coset の非 failure は有限支持のみ（機械検証 (C)）。
- **奇数非平方側は open**: $M\le 50000$ の有限全列挙で failure は 41 個すべて平方数 $M = a^2$（奇数非平方 failure は 0）。これは「failure ⟹ $M$ 平方数」予想の強い有限支持だが、証明はない。
- 経験的観察（$M\le 50000$、有限事実として）: case B2/B3 型の $W$-achiever は例外族 $M = 2a^2$ にのみ出現（73 個、非例外では 0 個）。定理は非例外の B2/B3 も排除しないが、実例はまだ見つかっていない。

## 6. 機械検証との対応

| 主張 | 検証 | 範囲 |
|---|---|---|
| T1'(i) $M\ne 2a^2 \Rightarrow D < 2W$ | (A1) JS / (P1a) Python | $M\le 50000$ / $M\le 3000$ |
| T1'(ii) 例外族の同値 | (A2) JS / (P1b) Python | 例外族 $2a^2\le 50000$ / $\le 3000$ |
| A4 恒等式 | (A3) JS / (P2) Python | $M\le 50000$ / $M\le 1500$ |
| 系 1 | (A4) JS / (P5) Python | failures $N\le 50000$ / $\le 3000$ |
| 系 2 | failures リストに $2m^2$ なし | $M\le 50000$ |
| B2/B3 構造（derivedOk, Pythagorean, パリティ, Q-bound） | (S) JS | 出現した case-3 全 73 例（すべて例外族） |
| failure センサス | (A5) JS、(P4) Python 独立実装と完全一致 | $M\le 50000$ |
| アルゴリズム独立性 | (X1)(X2) JS brute 交差 / (P3) Python brute 第三意見 | n≤25 / n≤20 |

手証明が全称を担い、機械検証は有限区間での反例ハント・構造検証・実装独立性の確認を担う。
