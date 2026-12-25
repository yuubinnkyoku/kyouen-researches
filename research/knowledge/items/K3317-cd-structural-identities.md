---
id: K3317
title: "構造恒等式 LEM-UV・LEM-NDINV・LEM-3PAIR・LEM-DBLSYM: 鏡映類の u/v 値対称性・nd の鏡映双対性・2 ペア+単点の 1 次元端点公式・倍化対称性ダイナミクス（全称・初等証明）。Lemma CD（c/d ⟹ slack ≥ 4）の 3 ペア端点経路への還元と両帯での到達率測定（奇数 99.08%・偶数 99.34%・残りハード類 1,796/1,124 の構造特定）。a/b との非対称の機構: a は u が鏡映自由・c/d は鏡映が u と v を束ねる・倍化で a の対称性は census 型付けに不可視"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- symmetry
aliases:
- LEM-UV (proved, universal): for a type c class (sigma(x,y)=(-x,y)) the map p->sigma(p) satisfies u(sigma p) = -v(p) and v(sigma p) = -u(p), so the multiset of v-values is the negated multiset of u-values and U_full = V_full; for type d (sigma(x,y)=(x,-y)) u(sigma p)=v(p) and the multisets coincide; for type a u is sigma-invariant (u(sigma p)=u(p), v(sigma p)=2-v(p)); for type b v is sigma-invariant (v(sigma p)=v(p), u(sigma p)=-u(p)).
- LEM-NDINV (proved, universal): for every 5-subset T of a mirror class, type c/d: V_T = U_{sigma(T)} and U_T = V_{sigma(T)}, hence nd(T) = max(U_T, U_{sigma(T)}) and nd(sigma(T)) = nd(T); type a/b: U_T = U_{sigma(T)}, V_T = V_{sigma(T)}. Corollary: for c/d classes ndiagMin(C) = min over 5-subsets T of max(U_T, U_{sigma(T)}).
- LEM-3PAIR (proved, universal, c/d only): let the sigma-orbits be pairs P={p,sigma p} with u-endpoint set E(P)={u(p),u(sigma p)} and fixed points with degenerate E={u(p*)}. For T = P_i union P_j (both full) plus one point p_m of a third orbit, with A = E(P_i) union E(P_j) and {a,b} = E(P_m): nd(T) = max(range(A union {a}), range(A union {b})), independent of which point of the third orbit is used. Corollary (3-pair route): ndiagMin(C) <= minTriple(C) := min over orbit triples of the u-endpoint range. Machine-checked exact equality on 634,600 f=2 subsets (0 failures).
- LEM-DBLSYM (proved, universal): under the doubling map S(x,y)=((x-y)/2,(x+y)/2), the conjugated reflection S sigma S^-1 is: type c -> (x,y)->(-y,-x) (anti-diagonal axis x+y=0, census type a at level 2q0), type d -> (x,y)->(y,x) (type b), type b -> (x,y)->(-x,y) (type c), type a -> (x,y)->(x,1-y) (horizontal half-integer axis y=1/2, INVISIBLE to the census typing since wpp_y = q0 is not 0 mod 2q0). For E-classes (w0x+w0y odd) S(C) is an integer translate of the census class of 2M at level 2q0 with wpp = (w0x-w0y, w0x+w0y) mod 2q0, tau = (wpp_exact - wpp_census)/(2q0) in Z^2; type b is always O (2w0x even). Machine-checked on 7,480 E-classes (0 failures).
- Route map (finite computation, both bands M<=4e6, q0=3..49): the 3-pair route (minTriple <= 2n-8) proves Lemma CD for 212,752/214,736 = 99.08% of odd-band and 185,716/186,952 = 99.34% of even-band c/d classes; the refined 2-pair+singleton bound (ndPair) saves 188/112 more; the remaining 1,796/1,124 hard classes need 5-singleton or 1-pair+3-singleton nd-argmins (e.g. M=106301, q0=5, slack 4, one-sided 5-point arc argmin) and have slack >= 4 with all but 4 classes at slack >= 6. The span-argmin route (some span-argmin with uv <= 2n-8) covers 214,232/214,736 odd (504 violators, all slack >= 6, rescued by near-axis full-pair subsets) and 186,716/186,952 even (236 violators). H2 (U_full <= 2n-8) is refuted (33,604 odd / 25,052 even violators), so no full-class-range proof of Lemma CD exists; subset selection is essential.
relations:
- type: depends_on
  target: K2563
  note: 類の定義・倍化写像 S と E/O 分岐・ncut5/ndiagMin の定義は K2563 の枠組みを使用
- type: related
  target: K2568
  note: slack = 2(ncut5(C)-ncut5(S(C))-1) と LEM-DBLSYM を合わせると Lemma CD は「c/d の倍化像（a/b 型対称類）の ncut5 が 3 以上下がる」と読み替えられる
- type: related
  target: K2569
  note: 残枝 Lemma CD（c/d ⟹ slack >= 4）の証明攻撃。K2569 自体は 1705z に反証済みだが c/d 分枝は生存
- type: related
  target: K3271
  note: 補題 AR（min(W,H) >= span-2-slack）と整合: 低 slack の span-argmin は正方形に近い
- type: related
  target: K3272
  note: 定理 2s^2 の slack=-2 構造と同じ「境界キル」の手法が 3 ペア経路の幾何で再出現する見込み
artifacts:
- path: research/experiments/cd-structural-2235z-20261225/README.md
  role: experiment-report
  note: 恒等式の証明方針・経路到達率・ハード類構造・検証構成
- path: research/experiments/cd-structural-2235z-20261225/scripts/verify_3pair.js
  role: verifier
  note: 恒等式の独立全列挙検証（両帯 0 失敗）
- path: research/experiments/cd-structural-2235z-20261225/scripts/analyze_3pair.js
  role: computation
  note: 3 ペア経路の両帯完全測定
- path: research/experiments/cd-structural-2235z-20261225/scripts/verify_dblsym.js
  role: verifier
  note: LEM-DBLSYM の機械検証（7,480 E 類・0 失敗）
- path: research/experiments/cd-structural-2235z-20261225/outputs/threepair-summary-odd.json
  role: data
  note: 奇数帯 3 ペア経路集計
- path: research/experiments/cd-structural-2235z-20261225/outputs/threepair-hard-odd.jsonl
  role: data
  note: 2 ペア経路でも届かないハード類 1,796 件の明細
scope: 全原始類（点数 >= 5）・奇数 q0 >= 3・4 恒等式は全称。経路到達率は M <= 4e6・q0 = 3..49 の有限計算
evidence: 恒等式は初等証明（本文）+ 独立実装による機械検証（LEM-UV/NDINV/3PAIR: 7,244,000 部分集合・634,600 f=2 で 0 失敗、LEM-DBLSYM: 7,480 類で 0 失敗）。経路測定は決定的センサス（奇数 41-57 秒・偶数 185-199 秒・出版帯キャリブレーション完全一致）
---

# K3317: 鏡映類の構造恒等式と Lemma CD の経路地図

## 命題（すべて全称・初等証明）

設定: 類 C（レベル q0・原始・点数 ≥ 5・格子点座標）、鏡映 σ
（a: (x,y)→(1−y,1−x)・b: (x,y)→(y,x)・c: (x,y)→(−x,y)・d: (x,y)→(x,−y)）、
u = x−y・v = x+y、U_T/V_T = T の u/v 値範囲、nd(T) = max(U_T, V_T)。

### LEM-UV（値対称性）〔証明〕

各型の σ の定義を直接計算するだけ:

- c: u(σp) = −x−y = −v(p)、v(σp) = −x+y = −u(p)。p ↦ σp は
  C 上の全単射なので v 値多重集合 = −u 値多重集合、U_full = V_full。
- d: u(σp) = x+y = v(p)、v(σp) = x−y = u(p)。v 多重集合 = u 多重集合。
- a: u(σp) = (1−y)−(1−x) = x−y = u(p)（u は σ 不変）、
  v(σp) = 2−(x+y) = 2−v(p)。
- b: v(σp) = y+x = v(p)（v は σ 不変）、u(σp) = y−x = −u(p)。∎

機械確認: c/d 類の U_full = V_full は奇数帯 214,736/214,736・
偶数帯 186,952/186,952 で違反 0（census 関数の逐語移植）。
さらに独立検証器（verify_3pair.js）が尺度 ≤ 18 の全対称類
44,000 類で多重集合レベルの一致を確認。

### LEM-NDINV（鏡映双対性）〔証明〕

T を 5 点部分集合とすると σ(T) も 5 点部分集合（σ は全単射）。

- c: V_T = range{v(p) : p ∈ T} = range{−u(σp) : p ∈ T}
  = range{u(q) : q ∈ σ(T)} = U_{σ(T)}。同様に U_T = V_{σ(T)}。
  よって nd(T) = max(U_T, V_T) = max(U_T, U_{σ(T)}) であり
  nd(σ(T)) = max(U_{σ(T)}, U_T) = nd(T)。
- d: v(p) = u(σp) なので V_T = U_{σ(T)}・U_T = V_{σ(T)}・結論同様。
- a: U_{σ(T)} = range{u(σp)} = range{u(p)} = U_T、
  V_{σ(T)} = range{2−v(p)} = V_T。nd(σT) = nd(T)。
- b: 同様に U_T = U_{σT}（符号反転は範囲を保つ）・V_T = V_{σT}。∎

系: c/d 類では **ndiagMin(C) = min_T max(U_T, U_{σ(T)})**。
これは ndiag の探索を「T とその鏡映の u 範囲の max の最小化」
に置き換える。機械確認: 両帯 7,244,000 部分集合で違反 0。

### LEM-3PAIR（ペア均衡恒等式）〔証明〕

σ 軌道: ペア P = {p, σp}（p ≠ σp）と不動点（p = σp: type c は
x = 0 上・type d は y = 0 上）。ペアの u 端点集合
E(P) = {u(p), u(σp)}、不動点は退化端点 E = {u(p*)}。

T = P_i ∪ P_j ∪ {p_m}（P_i, P_j はフルペア、p_m は第三軌道の点）
とする。A = E(P_i) ∪ E(P_j)、{a, b} = E(P_m) と置く。

- U_T: フルペアの 4 点の u 値はちょうど A、単点の u 値は
  u(p_m) ∈ {a, b}。よって U_T = range(A ∪ {u(p_m)})。
- V_T: LEM-NDINV により V_T = U_{σ(T)}。σ(T) = P_i ∪ P_j ∪ {σ(p_m)}
  （フルペアは σ 不変）なので U_{σ(T)} = range(A ∪ {u(σ(p_m))})。
- u(p_m) と u(σ(p_m)) は E(P_m) = {a, b} の 2 値（不動点なら
  a = b = u(p*)）。単点がどちら側でも
  **nd(T) = max(range(A∪{a}), range(A∪{b}))**。∎

type c では v(p) = −u(σp) の符号が挟まるが範囲は不変
（range(−X) = range(X)）なので同一の式になる。**この式は
u 端点だけの 1 次元量**で、T の候補（どのペアをフルに取るか・
単点をどちら側に取るか）に依存しない。

系（3 ペア経路）: nd(T) ≤ range(A ∪ {a, b}) = 3 軌道の u 端点範囲
なので、ndiagMin(C) ≤ minTriple(C) := min over 軌道三つ組 of
u 端点範囲。**Lemma CD（ndiagMin ≤ 2n−8）は「minTriple ≤ 2n−8」
によって十分**。

機械確認: 両帯の c/d 類すべて（401,688 類）でペア構造再構成が
点数と完全一致（pairCheckFail = 0）。f=2 部分集合 634,600 個で
恒等式の厳密等値を確認（0 失敗）。

### LEM-DBLSYM（倍化対称性ダイナミクス）〔証明〕

S⁻¹(x', y') = (x'+y', y'−x') で、共役 SσS⁻¹ を各型で計算:

- c: σ(x,y) = (−x,y) ⟹ SσS⁻¹(x',y') = (−y',−x')
  （反対角線鏡映・軸 x+y = 0）。
- d: σ(x,y) = (x,−y) ⟹ (y', x')（対角線鏡映・軸 x = y）。
- b: σ(x,y) = (y,x) ⟹ (−x', y')（縦鏡映・軸 x = 0）。
- a: σ(x,y) = (1−y,1−x) ⟹ (x', 1−y')
  （水平鏡映・軸 y = 1/2・半整数軸）。

E 類（w0x+w0y 奇・K2563 L1）では S(C) は 2M のレベル 2q0 類の
点集合で、中心は S(w0/q0) = (w0x−w0y, w0x+w0y)/(2q0)（正確値）。
census の wpp はその mod 2q0 縮小で、両者は整数平行移動
τ = (wpp_exact − wpp_census)/(2q0) だけ異なる（ncut5・ndiag・
slack は平行移動不変）。型付け:

- c ⟹ wpp = (−w0y, w0y): wpp_x+wpp_y ≡ 0 mod 2q0 ⟹ **a 型**
- d ⟹ wpp = (w0x, w0x) ⟹ **b 型**
- b ⟹ wpp = (0, 2w0x) ⟹ **c 型**
- a ⟹ wpp = (w0x−w0y, q0): wpp_y = q0 ≢ 0 (mod 2q0) で
  w0x−w0y ∈ (−q0, q0) は 0 にも ±q0 にも一致しない（w0x ≠ w0y）
  ⟹ **4 型のどれにも該当しない**（半整数軸の対称性は census
  型付けに不可視）。type b は常に O 類（w0x+w0y = 2w0x 偶）で
  像は半整数格子。∎

機械確認: E 類 7,480 個（M ≤ 2e5・q0 = 3..9）で積分性・wpp 予言・
rep 像恒等式 (2q0·d − wpp_exact)² の和 = 2M・共役鏡映の閉包性・
census 型付けのすべてで 0 失敗。

## Lemma CD への経路地図（有限計算）

3 ペア経路の到達率（minTriple ≤ 2n−8 ⟹ Lemma CD）:

| 帯 | c/d 類 | 成立 | 率 | 違反 | ndPair 追加救済 | ハード |
|---|---|---|---|---|---|---|
| 奇数 | 214,736 | 212,752 | 99.08% | 1,984 | +188 | 1,796 |
| 偶数 | 186,952 | 185,716 | 99.34% | 1,236 | +112 | 1,124 |

ハード類（2 ペア+単点経路でも届かない）は 5 単体または 1 ペア+3 単体
の nd-argmin でしか境界に届かない。slack は最小 4（M=106301・q0=5・
4 類のみ・nd-argmin は片側 5 点弧）で、残りはすべて ≥ 6（分布の
大半は 50-500 台）: **Lemma CD の余白は広いが 3 ペア経路では届かない**。

補助測定: span-argmin 経路（ある span-argmin 自身が uv ≤ 2n−8）は
奇数帯 99.77%（違反 504・すべて slack ≥ 6・救済は近軸フルペア+片側
単点）・偶数帯 99.87%（違反 236）。tight slack-4 の 24 類（6 オービット）
はすべて span-argmin 自身が境界達成。H2（U_full ≤ 2n−8）は
33,604/25,052 類の違反で棄却（k = 3 の 6 点類では minTriple = U_full
が必然）: 全類範囲を経由する証明は存在しない。

## 残る課題（Lemma CD 全称証明に向けて）

1. ハード類の片側弧経路: 5 単体 nd-argmin の uv 境界の直接評価
   （円弧上の単峰性: 片側弧で u は弧座標として単調・v は単峰。
   a 型のスリバー構成（M=883745・u 飽和 456・v 62）が c/d で
   なぜ不可能かの幾何的論証が本丸）。
2. k = 3 類の完全解析（minTriple = U_full なので 3 ペア経路が
   H2 と同値になる。6 点類 56,224/56,892 個の別扱い）。
3. LEM-DBLSYM × K2568: 「倍化像が a/b 型対称 ⟹ ncut5 が 3 以上
   低下」の直接証明（Lemma CD の倍化言葉での同値命題）。

## エピステミック状態

4 恒等式は全称・初等証明（上記の各証明）。機械検証は独立実装に
よる数値確認で、証明の代替ではない。経路到達率・ハード類目録は
M ≤ 4e6・q0 = 3..49 の有限計算（決定的・キャリブレーション完全
一致）。**Lemma CD 自体は全称未証明のまま**。11×11 空盤は
UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。