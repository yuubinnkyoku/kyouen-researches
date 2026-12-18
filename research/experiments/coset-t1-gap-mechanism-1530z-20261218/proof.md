# コセット T-代数と T1 のコセット版（q0=2）: 手証明メモ

*fast lane 2026-12-18 1530z セッション。機械検証は `scripts/`（Python・有限区間）。
依存: K2572（W・D・failure の定義）、K2615（witness-window 定理・全称・円不要）、
K2622（type c/d 転置対定理）、K2623（補題 0・S5・向き二分法）。*

## 0. 設定

- $m$ は奇数。$C_m = \{(x,y)\in\mathbb{Z}^2 : x^2+y^2 = m^2\}$。
- **B（type c コセット）**: $B = \{(x,y)\in C_m : x \equiv 0 \pmod 4,\ y \text{ 奇}\}$。
  K2623 補題 0 より type c の点はすべて $x \equiv 0 \pmod 4$（$x$ 偶、$y$ 奇）。
- **A（type d コセット）**: $A = \{(x,y)\in C_m : x \text{ 奇},\ y \equiv 0 \pmod 4\}$。
- $W(X) = \min_{|Q|=5} \max(\mathrm{range}_x, \mathrm{range}_y)$、
  $D(X) = \min_{|Q|=5} \max(\mathrm{range}(x{-}y), \mathrm{range}(x{+}y))$、
  failure $\iff W = D$（K2572/K2615 と同じ定義）。
- $T(x,y) = (x{-}y,\, x{+}y)$（45° 回転・スケール付き）、$\rho(x,y) = (-y, x)$（90° 回転）。
- $|B| \ge 5$ のときのみ $W(B), D(B)$ が定義される（以下既定）。

## 1. コセット T-代数（補題 A1–A5、全て初等）

**A1** $\rho(B) = A$。
証明: $B \ni (x,y)$ のとき $(-y)^2 + x^2 = m^2$ なので $\rho(x,y) \in C_m$。
$x \equiv 0 \pmod 4$, $y$ 奇より $\rho(x,y)$ の第 1 座標 $-y$ は奇、第 2 座標 $x \equiv 0 \pmod 4$。
よって $\rho(B) \subseteq A$。 $\rho$ は全単射で $\rho^{-1} = \rho^3$ も同様の座標検査で
$A$ を $B$ に写すので $\rho(B) = A$。∎

**A2** $T^2(x,y) = (-2y, 2x)$、したがって $T^2(B) = 2\rho(B) = 2A$。∎（直接計算）

**A3** $W(T(B)) = D(B)$。
証明: $T: B \to T(B)$ は全単射で、5 点部分集合 $Q \subseteq B$ と $T(Q) \subseteq T(B)$ は
一対対応。$\mathrm{range}_u(T(Q)) = \mathrm{range}(x{-}y)(Q)$、
$\mathrm{range}_v(T(Q)) = \mathrm{range}(x{+}y)(Q)$。定義の min は同一の有限集合族にわたる。∎

**A4** $D(T(B)) = 2W(B)$。
証明: $D(T(B)) = W(T^2(B))$［A3 を集合 $T(B)$ に適用］$= W(2A)$［A2］
$= 2W(A)$［相似スケール］$= 2W(B)$［A1 と回転不変性〕。∎

**A5** $T^4(B) = 4B$。証明: $T^4 = -4\,\mathrm{id}$（点ごと）で、$B$ は中心対称
（$(x,y) \in B \iff (-x,-y) \in B$、$C_m$ の中心対称性と座標条件の保存）。∎

機械検証: $m \le 3000$ の奇数 953 クラスで A1–A5 全チェック 0 違反
（`outputs/talgebra-coset.json`）。

## 2. T(B) の弦パリティ（補題 C1）

$T(B)$ の点は $u = x{-}y,\ v = x{+}y$ と書くと $u, v$ は奇数で
$$u + v = 2x \equiv 0 \pmod 8. \tag{2.1}$$

**(a) すべての弦の座標差は $\equiv 0 \pmod 8$。**
等 $v$ の 2 点 $(u_1, v), (u_2, v)$: (2.1) より $u_1 \equiv u_2 \equiv -v \pmod 8$ なので
$|u_1 - u_2| \equiv 0 \pmod 8$。等 $u$ の 2 点も同様。∎

**(b) $T(B)$ に軸点はない。** $u = 0 \iff x = -y$ は $x \equiv 0 \pmod 4$（偶）と $y$ 奇で
不可能。$v = 0 \iff x = y$ も同様。∎

**(c) $|T(B)| = |B|$ は偶数。** $B$ は鏡映対 $(x, \pm y)$ の合併で $y$ 奇ゆえ $y \ne 0$、
軸点なし。∎

## 3. 定理 T1（コセット版）

> **定理 T1**. $m$ 奇、$|B| \ge 5$ とする。このとき常に $D(B) \le 2W(B)$ であり、
> $D(B) \not\equiv 0 \pmod 8$ ならば $D(B) < 2W(B)$、すなわち $D(B) \le 2W(B) - 2$。

証明。K2615 補題 1（任意の有限集合で $W \le D$）を $T(B)$ に適用すると
$W(T(B)) \le D(T(B))$、A3・A4 より $D(B) \le 2W(B)$。
等号 $D(B) = 2W(B)$ は $W(T(B)) = D(T(B))$、すなわち $T(B)$ の failure と同値。
K2615 witness-window 定理（任意有限 $X \subset \mathbb{R}^2$・円不要）により、
failure ならば座標差 $= W(T(B)) = D(B)$ の witness 弦（等 $v$ または等 $u$ 対）が
$T(B)$ 内に存在する。補題 C1(a) よりその差は $\equiv 0 \pmod 8$。
ゆえに $D(B) = 2W(B) \Rightarrow D(B) \equiv 0 \pmod 8$。対偶が主張。
$D(B)$ は偶数（$u, v$ 奇なので range は偶）なので $D(B) \le 2W(B) - 2$。∎

> **系 T1'**. $D(B) \not\equiv 0 \pmod 8$ なら $T(B)$（$2m^2$ 円の type-a コセット）は
> failure しない。K2624 §5 が open として残したコセットレベル問題
> （$2m^2$ の type-a coset $T(B), T(A)$ の非 failure）は、$D \equiv 0 \pmod 8$ の
> 部分族にまで帰着された。

> **系（gap 双対性）**. $\mathrm{gap}(T(B)) = D(T(B)) - W(T(B)) = 2W(B) - D(B)$。
> 経験的両側境界 $W + 8 \le D \le 2W - 18$（$m \le 200000$、$\min(2W - D) = 18$、
> 違反 0）は「$B$ の gap 予想成立かつ $\mathrm{gap}(T(B)) \ge 18$」を意味する。

機械検証: $m \le 200000$・71141 クラス（全 W mod 4）で T1 違反 0、$D = 2W$ の
クラス 0（`outputs/t1-census-200000-summary.json`）。W ≡ 2 mod 4 の非 failure
12952 クラスの $(W \bmod 8, D \bmod 8)$ ヒストグラム:
$(2,2): 5624$, $(6,6): 5397$, $(6,0): 544$, $(2,0): 499$, $(2,6): 353$,
$(6,2): 341$, $(6,4): 99$, $(2,4): 95$。$D \equiv 2 \pmod 4$（T1 の適用外にならない
$D \not\equiv 0 \bmod 8$ そのもの）が 90.5%。

## 3.5 定理 T2（no-chord）: T(B) は決して failure しない

> **定理 T2**. $m$ 奇、$|B| \ge 5$ とする。$T(B)$ は等 $u$ 対も等 $v$ 対も含まない。
> したがって（K2615 witness-window 定理）$T(B)$ は failure しない。A3・A4 より
> これは $D(B) < 2W(B)$、すなわち **$D(B) \le 2W(B) - 2$（全称・無条件）**。

証明（2 通り・ともに初等）。

**(i) swap 引き戻し**。$T$ は単射。等 $v$ の相異なる 2 点
$T(x_1,y_1) = (u_1, v)$、$T(x_2,y_2) = (u_2, v)$ を引き戻すと
$x_1 + y_1 = x_2 + y_2 = v$ かつ $x_1^2 + y_1^2 = x_2^2 + y_2^2$。
$y_i = v - x_i$ を代入すると $(x_1 - x_2)(x_1 + x_2 - v) = 0$。
2 点は相異なり、$x_1 = x_2$ なら $y_1 = y_2$ で同一点になるので $x_1 \ne x_2$、
よって $x_2 = y_1$・$y_2 = x_1$、すなわち $(x_2, y_2) = (y_1, x_1)$（スワップ $\sigma$）。
しかし $B$（type c）の点は $x \equiv 0 \pmod 4$・$y$ 奇なので、
$\sigma(x,y) = (y,x)$ の $x$ 座標は奇で $B$ に属さない。等 $v$ 対は存在しない。
等 $u$ 対も同様: $x_i - y_i = u$ より $(x_1 - x_2)(x_1 + x_2 - u) = 0$ で
$(x_2, y_2) = (-y_1, -x_1)$（スワップ否定 $\iota$）、$\iota(x,y)$ の
$x$ 座標 $-y$ は奇で $B$ に属さない。$A$（type d）も同じ
（$\sigma(x,y)$・$\iota(x,y)$ の $x$ 座標は $y \equiv 0 \pmod 4$ で偶、
$A$ の $x$ 奇条件に反する）。∎

**(ii) コセット合同**。$T(B) = \{(u,v): u,v \text{ 奇},\ u+v \equiv 0 \pmod 8,\
u^2 + v^2 = 2m^2\}$（(2.1)）。等 $v$ の 2 点 $(u_1, v), (u_2, v)$ があれば
円より $u_2 = -u_1$、コセット条件より $u_1 \equiv u_2 \equiv -v \pmod 8$、
よって $2u_1 \equiv 0 \pmod 8$ で $u_1 \equiv 0 \pmod 4$。しかし
$u_1 = x - y$（$x \equiv 0 \pmod 4$・$y$ 奇）は奇。矛盾。等 $u$ も同様。∎

**K2624 §5 open の完全解決**。K2624 はコセットレベルの T1' 類似
（$D(B) < 2W(B)$）を open と記録し、「$\iota/\sigma$ 固有点がパリティ論法を
破る」と注記していた。T2 の論法は弦の差のパリティを使わず弦の非存在を
直接示す。$\sigma$・$\iota$ の不動点（$x = \pm y$、$2x^2 = m^2$）は
$C_m$ 上に整数解を持たず、仮に存在しても等 $v$/等 $u$ の 2 点の
相異なる性と矛盾する。よってこの障害は T2 には当たらない。系:

- **$D(B) \le 2W(B) - 2$（全称）**: T1 の「$D \not\equiv 0 \pmod 8$」の
  条件付けが不要になる。等号 $D = 2W$ は全 $m$ で不可能。
- **$T(B), T(A)$（$2m^2$ 円の type-a コセット）は全称で非 failure**。
  K2625 系 T1' が残した $D \equiv 0 \pmod 8$ の部分族（W ≡ 2 mod 4 gap
  クラスの 1043 クラスを含む）も含め、K2624 §5 のコセット open 問題は
  完全に閉じた。点集合レベル（$X_{2m^2}$、K2624 系 2）と対照的に、
  コセットレベルではスワップ排除だけで崩壊する。
- **境界は tight**: $m = 5$ で $D(B) = 14 = 2W(B) - 2$（$\mathrm{gap}(T(B)) = 2$）。
  W ≡ 2 mod 4 gap クラスでは経験的 $\min(2W - D) = 18$（§3 のセンサス）。

なお $m$ 奇では $C_m$ の type b（$x \equiv 2 \pmod 4$）と type b'
（$x$ 奇・$y \equiv 2 \pmod 4$）は常に空
（$x^2 + y^2 \equiv 4 + 1 \equiv 5 \pmod 8 \ne 1$）なので、
$C_m$ の真のコセットは type c・type d の 2 つであり、
$X_{2m^2} = T(B) \cup T(A)$ である。

機械検証（`scripts/nochord_t2.py` → `outputs/nochord-t2.json`）:
$m \le 200000$ の type c・type d 計 142282 コセットで
(1) スワップ・スワップ否定対の非存在 0 違反、
(2) $T(X)$ の $u$・$v$ 座標の全 distinct 0 違反。
$m \le 3000$ の 1906 コセットで (3) T-恒等式
$W(T(X)) = D(X)$・$D(T(X)) = 2W(X)$ の直接検証 0 違反、
(4) 直接非 failure $W(T(X)) < D(T(X))$ 0 違反（min margin 2 は $m=5$）。

## 4. mod-8 補題（補題 M）

> **補題 M**. $B$ の各点 $(x,y)$ は $y \equiv \pm m \pmod 8$。

証明。$x \equiv 0 \pmod 4$ より $x^2 \equiv 0 \pmod{16}$。円の式から
$y^2 \equiv m^2 \pmod{16}$。奇数の平方 mod 16 は $1$（$\equiv \pm 1 \pmod 8$）か
$9$（$\equiv \pm 3 \pmod 8$）で、$y^2 \equiv m^2 \pmod{16} \iff y \equiv \pm m \pmod 8$。∎

> **系 M1**. rung の高さ $y_b, y_c$（正値）について、$y_b \equiv y_c \pmod 8$（同符号）
> $\iff y_b + y_c \equiv \pm 2m \equiv 2 \pmod 4$。異符号なら $y_b + y_c \equiv 0 \pmod 8$、
> $y_b - y_c \equiv \pm 2m \pmod 8$。

## 5. 隣接 rung の Pell 補題（補題 P）

> **補題 P**. $B$ が rung $x_b$ と $x_c = x_b + 4$（隣接 rung）に点を持ち、高さが
> 同符号（$y_c - y_b = 8k$, $k \ge 1$）とする。$W' = y_b + y_c$ とおくと:
> (i) $x_b + x_c = -2kW'$（左縁側。右縁側の鏡像は $+2kW'$）。
> (ii) $k$ は奇数、$W' \equiv 2 \pmod 4$、$4m^2 = (4k^2+1)(W'^2 + 16)$。
> (iii) 同値な形: $m^2 = (4k^2+1)(w^2 + 4)$、$w = W'/2$ は奇数。

証明。円の式の差 $(x_c^2 - x_b^2) = -(y_c^2 - y_b^2)$ より
$(x_c - x_b)(x_c + x_b) = -(y_c - y_b)(y_c + y_b) = -8kW'$。$x_c - x_b = 4$ より (i)。
(i) より $x_b = -kW' - 2$、$y_b = (W' - 8k)/2$。$m^2 = x_b^2 + y_b^2$ に代入:
$$4m^2 = (2kW' + 4)^2 + (W' - 8k)^2 = (4k^2 + 1)W'^2 + 16(4k^2 + 1) = (4k^2+1)(W'^2 + 16).$$
$W' \equiv 2 \pmod 4$ は系 M1（同符号）による。$W' = 2w$（$w$ 奇）とおくと
$4m^2 = (4k^2+1)\cdot 4(w^2 + 4)$ より (iii)。
$k$ 奇: (ii) を mod 32 で読む。$m$ 奇より $m^2 \equiv 1 \pmod 8$、$4m^2 \equiv 4 \pmod{32}$。
$W' \equiv 2 \pmod 4$ より $W'^2 = 16j(j+1) + 4 \equiv 4 \pmod{32}$（$j(j+1)$ 偶）で
$W'^2 + 16 \equiv 20 \pmod{32}$。ゆえに $20(4k^2+1) \equiv 4 \pmod{32}$、
両辺 4 倍まで割ると $5(4k^2+1) \equiv 1 \pmod 8$、$20k^2 \equiv -4 \equiv 4 \pmod 8$、
$4k^2 \equiv 4 \pmod 8$、$k$ 奇。∎

機械検証: $m \le 200000$ で同符号隣接 rung 対は 12 対のみ。弦等式 (i)・Pell 等式
(ii)・$k$ 奒・$W' \equiv 2 \bmod 4$ の違反はすべて 0。$k \in \{1, 9, 19\}$、
$m \in \{25, 65, 445, 1165, 7085, 7565, 7985, 19805, 20905, 77285, 135745, 143285\}$
（`outputs/adjacent-rungs-200000.json`）。

**族の構造（系）**: (iii) より各奇数 $k$ ごとに Pell 型方程式が定まる。
$4k^2+1 = s t^2$（$s$ squarefree）とおくと $m^2 = s t^2 (w^2 + 4)$ より
$w^2 + 4 = s q^2$、$m = s t q$、すなわち $c^2 - s q^2 = -4$ 型（$k=1$: $s=5$、
$c^2 - 5m'^2 = -4$、$m = 5m'$）。

## 6. トップクラスターの gap 合同（命題 G1）

設定: $\{(\pm a, \pm b)\} \cup \{(0, m)\} \subseteq B$（$a \equiv 0 \pmod 4$、$b$ 奇、
$a^2 + b^2 = m^2$）を**トップクラスター構成**と呼ぶ。
$\mathrm{span} = \max(2a,\ m + b)$、$\mathrm{span\_rot} = 2a + 2b$
（$m < a + b$ なので $v$-range は $2a + 2b$）。

> **命題 G1**. トップクラスター構成が $W \equiv 2 \pmod 4$ のクラスで W-最適なら、
> $\mathrm{span} = m + b$ かつ $\delta = \mathrm{span\_rot} - \mathrm{span} = 2a + b - m \equiv 0 \pmod 8$。

証明。$\mathrm{span} = W \equiv 2 \pmod 4$。$\mathrm{span} = 2a$ だと $2a \equiv 0 \pmod 8$
で矛盾。ゆえ $\mathrm{span} = m + b \equiv 2 \pmod 4$。補題 M より $b \equiv \pm m \pmod 8$。
$b \equiv -m$ なら $m + b \equiv 0 \pmod 8$ で矛盾。ゆえ $b \equiv m \pmod 8$ で
$\delta = 2a + b - m \equiv 0 + 0 = 0 \pmod 8$（$2a \equiv 0 \pmod 8$）。∎

機械検証: 脅威ゾーン・センサス（$m \le 20000$）で W-最適トップクラスター 1006 構成、
すべて $\delta \equiv 0 \pmod 8$、$\min \delta = 32$。

## 6.5 命題 G2: top-cluster 脅威の構造的不可能性（全称）

> **命題 G2**. $W(B) \equiv 2 \pmod 4$ のクラスでは、いかなる top-cluster
> 5 点部分集合 $\{(\pm a, \pm b), (0, m)\}$ も $\mathrm{span\_rot} \le W + 6$
> を満たさない。すなわち **top-cluster 経由の gap-8 反例は全称で不可能**。

証明。top-cluster の $\mathrm{span\_rot} = 2a + 2b$（$m < a + b$（斜辺 < 直角和）
より $m + a + b < 2a + 2b$）、$\mathrm{span} = \max(2a,\ m + b)$。
脅威は $\mathrm{span\_rot} \le W + 6$ と $W \le \mathrm{span}$ を要求する。

**ケース B（$\mathrm{span} = 2a \ge m + b$）**: $2a + 2b \le W + 6 \le 2a + 6$
より $2b \le 6$、$b$ 奇より $b \in \{1, 3\}$。$b = 1$ は
$m^2 - a^2 = 1$、すなわち $(m-a)(m+a) = 1$ で退化のみ。$b = 3$ は
$(m-a)(m+a) = 9$ で $(m, a) = (5, 4)$ のみ。このクラスは $W = 8 \equiv 0 \pmod 4$
で予想のスコープ外。

**ケース A（$\mathrm{span} = m + b \ge 2a$）**: $2a + 2b \le W + 6 \le m + b + 6$
より $\delta := 2a + b - m \le 6$。$a \equiv 0 \pmod 4$（$2a \equiv 0 \pmod 8$）
と補題 M（$b \equiv \pm m \pmod 8$）より
$\delta \equiv b - m \equiv 0, 2, 6 \pmod 8$、よって $\delta \in \{0, 2, 6\}$
（$\delta \ge 0$ は K2615 補題 1）。各場合を $a^2 + b^2 = m^2$ に代入:
- $\delta = 0$（$m = 2a+b$）: $a^2 + b^2 = (2a+b)^2$ より $a(3a + 4b) = 0$:
  退化のみ。
- $\delta = 2$（$m = 2a+b-2$）: $4b(a-1) = -3a^2 + 8a - 4$。$a \ge 4$ で
  右辺 < 0（$a = 4$ で $-20$）、$b > 0$ と矛盾。$a = 0$ は $m = -1$ で無効。
- $\delta = 6$（$m = 2a+b-6$）: $4b(a-3) = -3a^2 + 24a - 36$。
  $a = 4$ のみ正で $b = 3$、$m = 5$（スコープ外）。$a \ge 8$ で右辺 < 0。

いずれの場合もスコープ内の解は存在しない。∎

**帰結**: K2626 が open として残した top-cluster の窄間
（異符号 $b$ で span = W+2・$\delta = 2$）は**未観測ではなく構造的に不可能**。
W-最適に限定した G1 の脅威排除を、非最適（span = W+2, W+4, W+6）まで含む
全 top-cluster に拡張する。これにより gap-8 反例の候補構造は
edge-cluster（+arc/other）に限定される。

機械検証（`scripts/g2_verify.py` → `outputs/g2-topcluster-200000.json`）:
$m \le 200000$・W ≡ 2 mod 4 gap クラス 12952 件の top-cluster 61570 構成で
$\mathrm{span\_rot} \le W + 6$ は 0 個。$\min(\mathrm{span\_rot} - W) = 32$
（$m = 29$, $a = 20$, $b = 21$）。脅威ゾーン・センサス（§7）の min top δ = 32
と一致。

## 7. gap-8 予想の脅威分析（条件付き帰着）

**gap-8 予想（K2623 で open として記録）**: $W \equiv 2 \pmod 4 \Rightarrow D \ge W + 8$。
反例は $\mathrm{span\_rot} \le W + 6$ の 5 点部分集合を要求し、そのとき
$\mathrm{span} \le W + 6$（$\mathrm{span} \le \mathrm{span\_rot}$、K2615 補題 1）。

**脅威ゾーン・センサス（$m \le 20000$、W ≡ 2 mod 4 の 1207 クラス）**:
$\mathrm{span} \le W + 6$ の 5 点部分集合は 1358 個（span = W が 1350、W+2 が 4、
W+6 が 4）。$\mathrm{span\_rot} \le W + 6$ のものは **0 個**。
タイプ別 $\delta = \mathrm{span\_rot} - \mathrm{span}$ の最小値:
edge-cluster 8、top-cluster 32、arc 184、other 342
（`outputs/threatzone-20000.json`、全構成一覧 `outputs/threatzone-configs-20000.csv`）。

タイプ別の帰着:

- **top-cluster（W-最適）**: G1 より $\delta \equiv 0 \pmod 8$。脅威（$\delta \le 6$）は
  W-最適では不可能。span > W の top-cluster は観測範囲では脅威ゾーンに出現しない
  （異符号 $b$ で span = W+2・$\delta = 2$ の可能性は G1 では排除されない: 未解決の窄間）。
- **edge-cluster（2 鏡映対 + シングル、rung 間隔 4 のシングル = Type E）**:
  rung の x 間隔は $\equiv 0 \pmod 4$ なので $\delta \equiv 0 \pmod 4$。
  $\delta = 4$ かつ span = W なら、$\mathrm{span} = y_{p_2} + y_s \equiv 2 \pmod 4$ から
  同符号（系 M1）→ 補題 P → クラスは Pell 族上にあり $W' = W$。
  $\delta = 4$ かつ span = W+2（異符号）は Pell 崩壊なし: 未解決の窄間。
- **arc / other**: 理論なし。有限観測では $\delta \ge 184$。

**「最下位 rung」予想の反例（有限・決定的）**: 同符号隣接 rung 対の外側 rung が
常に最下位 rung であるという自然な予想は偽。$m = 20905$（$k=1$）と
$m = 77285$（$k=9$）では対の下に rung が存在し、Type E 構成が実在する
（span = $W'$、span_rot = $W' + 4$、両者機械検証済み）。特に $m = 77285$ では
**D-達成構成がまさにこの Type E 構成**（$D = 8578 = W' + 4$）だが、
$W' - W = 2454$ のため予想は成立（gap = 2458 ≥ 8）。

**キリング構成による上界（手論法・両実例で機械検証）**: rung $a < x_b$ が対の下に
存在するとき、5 点構成 $\{(a, \pm y_a), (b, y_b), (c, y_c)\}$ は
$\mathrm{span} = \max(c - a,\ y_a + y_c) \le \max(c - a,\ W' - (y_b - y_a))$ を持ち、
$W$ はこれ以下。同じ rung $a$ が同符号なら $y_b - y_a \equiv 0 \pmod 8$、$\ge 8$ なので
$c - a \le y_a + y_c$ の限り $W \le W' - 8$ で脅威は消える。異符号でも
$y_b - y_a \equiv \pm 2m \pmod 8$、$\ge 2$ なので $W \le W' - 2$。
$m = 20905$: 直下 rung $a = -19888$（同符号）、$W \le 15794$（実際 $W = 5566$）。
$m = 77285$: 直下 rung $a = -77256$（異符号、$y_b - y_a = 2134$）、$W \le 6440$
（実際 $W = 6120$）。

**残存脅威の局在化（条件付き命題）**: Type E（間隔 4）経由の反例は、
(a) $m$ が補題 P の Pell 族上、(b) 対の下に rung が存在、
(c) すべての下側 rung で $y_b - y_a \le 2$ を要するキリング上界との整合、
(d) $W' - W \in \{0, 2\}$、を同時に満たす必要がある。
$m \le 200000$ では (b) を満たすのは 2 クラスのみで、いずれも $W' - W \ge 2454$。
脅威ゾーン・センサス（$m \le 20000$）でも span ≤ W+2 の Type E 構成は 0 個。

## 7.5 Type E 構成の完全不在（$m \le 200000$）と高さ差 2 の訂正

**補題 E1（全称・初等）**: $B$ の 5 点部分集合 $Q$ が垂直鏡映対
$\{(r, \pm y_r)\}$ を rung $r$ に含み、シングルを隣接 rung $r'$（$|r| - |r'| = 4$）
に含むなら、$\mathrm{range}_y(Q) \ge y(r) + y(r')$。特に
$\mathrm{span}(Q) \le W + 2$ なら $y(r) + y(r') \le W + 2$。

証明: $a < b$ を隣接 rung 2 つ（$b = a + 4$、高さ $A = y(a) > B_y = y(b)$）、
第 2 ペアの rung を任意（高さ $h$）、シングルの符号を任意とする。
(i) ペアが $b$・シングルが $a$ のとき $y$ 座標は
$\{A, \pm B_y, \pm h\}$（シングル上向き）または $\{-A, \pm B_y, \pm h\}$（下向き）。
上向き: $\max = \max(A, h)$、$\min = -\max(B_y, h)$ なので
$\mathrm{range}_y = \max(A,h) + \max(B_y,h) \ge A + B_y$。
下向き: $\max = \max(B_y, h)$、$\min = -\max(A, h)$ なので
$\mathrm{range}_y = \max(B_y,h) + \max(A,h) \ge A + B_y$。
(ii) ペアが $a$・シングルが $b$ のとき $y$ 座標は $\{\pm A, sB_y, \pm h\}$
（$s = \pm 1$）。$\max = \max(A, h)$、$\min = -\max(A, h)$（$A > B_y$）なので
$\mathrm{range}_y = 2\max(A,h) \ge 2A > A + B_y$。∎

（垂直対の高さ $h$ の位置は問わない: $h > A$ でも $2h > 2A > A + B_y$。
よって single-adjacent-to-pair 構成で span ≤ W+2 のものはすべて、
隣接 rung 対の高さ和 ≤ W+2 という必要条件を満たす。）

**S2 センサス（有限・決定的、`outputs/typee-adjacent-200000.json`）**:
W ≡ 2 mod 4 の gap クラス $m \le 200000$ のうち、隣接 rung 対
（間隔 4・符号任意）で高さ和 ≤ W+2 を満たすものは**ちょうど 5 対**:
$m = 425$（高さ 87/65）、$1105$（105/47）、$19805$（597/445・同符号 = Pell 対 $k=19$）、
$19825$（1393/1335）、$25877$（3435/3405）。いずれも外側 rung が最外 rung
（下に rung なし）。さらにこの 5 クラスで span ≤ W+6 の 5 点部分集合を
**全列挙**すると、single-adjacent-to-pair 構成は 0 個
（span ≤ W+6 の構成自体が各クラス 1–3 個しかなく、いずれも別タイプ）。
補題 E1 + センサス + 全列挙により、**$m \le 200000$ の W ≡ 2 mod 4 gap クラスに
single-adjacent-to-pair（Type E を含む）構成で span ≤ W+2 のものは
両符号合わせて 1 つも存在しない**。

**高さ差 2 の訂正（自己修正の記録）**: 本セッションで一時仮説とした
「同じ円の 2 rung の高さ差は 2 にならない」は検索バグ（$|x|$ 順で $j > i$ の
対のみチェック）による誤りであり、**反例により廃棄**。
$m = 85$ は隣接 rung $|x| = 36/40$ に高さ 77/75 を持つ。さらに**無限族**:
$t$ 偶数のとき $m = t^2 + 1$ は rung $0$（高さ $m$）と rung $2t$
（高さ $m - 2$）を持ち、高さ差 2 が常に存在する
（$(2t)^2 + (t^2-1)^2 = (t^2+1)^2$、$2t \equiv 0 \bmod 4$、$t^2 - 1$ 奇）。
帰結: キリング上界の最悪ケース $W \le W' - 2$（異符号・$y_b - y_a = 2$ の
rung 下）は構造的には排除されない。ただし Pell 族 + rung 下存在の 2 実例
（$m = 20905, 77285$）では $y_b - y_a = 2904, 2134$ であり、
Pell 対の直下に高さ差 2 の rung が来る組合せは $m \le 200000$ で未観測。

**補題 E1′（E1 の強化・全称）**: E1 の場合分けで隣接性は使われていない。
垂直対を rung $r$、シングルを rung $s$（**間隔任意**）に含む 5 点構成も
$\mathrm{range}_y \ge y(r) + y(s)$。よって span ≤ W+2 の任意の edge 構成は
ペア rung とシングル rung の高さ和 ≤ W+2 を要求する（非隣接も含む）。
ただし上の S2 センサスは隣接対のみを数えたため、非隣接シングルの
span ≤ W+2 edge 構成の不在は $m \le 20000$ の全列挙でのみ確認済み
（$m \le 200000$ では open）。

## 8. エピステミック状態

- 証明済み（全称・初等）: A1–A5、C1、定理 T1 と系、**定理 T2（no-chord・
  $D(B) \le 2W(B) - 2$ 無条件・T(B)/T(A) は全称で非 failure・K2624 §5 完全解決）**、
  補題 M・M1、補題 P、命題 G1、**命題 G2（top-cluster 脅威の全称不可能性）**、
  補題 E1・**E1′（隣接性不要の強化）**。
- 有限機械結果（全称の一部ではない）: T1 センサス 0 違反、$D = 2W$ 不在、
  両側境界、隣接 rung 12 対、脅威ゾーン 1358 構成 0 脅威、最下位 rung 反例 2 件、
  キリング構成上界 2 実例、S2 センサス 5 対 + 5 クラス全列挙 0 構成
  （Type E 完全不在 $m \le 200000$）、高さ差 2 対の存在（$m = 85$・無限族
  $m = t^2 + 1$）。
- open のまま: gap-8 予想そのもの（$W \equiv 2 \pmod 4 \Rightarrow D \ge W + 8$）、
  非隣接シングルの edge 構成（span ≤ W+2・m > 20000）、arc/other の一般理論。
  （top-cluster 窄間は命題 G2 で閉鎖、$D \equiv 0 \pmod 8$ コセットの $T(B)$
  非 failure は定理 T2 で解決済み。）
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。check.py/build.py は未実施
  （repo checkout なし。慣例開示）。実行環境は scheduled task のため PC 非到達。
