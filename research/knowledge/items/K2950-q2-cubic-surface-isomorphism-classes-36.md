---
id: K2950
title: "q=2 の滑らかな三次曲面の同型類はちょうど 36 個 (GL4(F2)=PGL4(F2) 作用の軌道)。Aut 位数分布 1^9, 2^10, 4^4, 5, 6^2, 12^2, 16, 18^2, 24^2, 48^2, 720 (C16 の 1 軌道・28 形式)。類別は C20:6, C13:4, C7:3, C6/C11/C12/C16/C17/C19/C21:1 など。mass 公式 Σ_{orbits∈C} 1/|Aut| = |C|P_C(2)/51840 が全 25 類で厳密成立 (総和 16=2^4)。Burnside 独立検証 36、全形式の軌道は 142 (滑らか 36 + 特異 106)"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "36 isomorphism classes of smooth cubic surfaces over F_2"
- "isomorphism class census of cubic surfaces over F_2: 36 classes and their automorphism groups"
- "verification of the mass formula sum 1/Aut = |C|P_C(2)/51840 for all 25 classes"
- "q=2 の三次曲面の同型類 36 個と自己同型群"
relations:
- type: extends
  target: K2951
  note: "K2951 の全数走査が出した 322,560 個の滑らかな形式を GL4(F2) の作用で割った。滑らかな形式の集合と類別が exact formula と一致することは K2951"
- type: depends_on
  target: K2910
  note: "mass 公式は Das の exact formula (#forms in C = |PGL4|·|C|/51840·P_C(q)) と軌道分解 (#forms = |G|·Σ 1/|Aut|) から従う"
- type: depends_on
  target: K2948
  note: "|C|, P_C(2), trace などの類データ。q=2 で存在するのは 18 類 (C1-C5,C9,C10 は 0 形式)"
- type: related
  target: K2951
  note: "入力の滑らかな形式集合の完全性 (|S_our|=322,560=|S_smooth|) と singular mimic の注意"
- type: related
  target: K2943
  note: "F2 witness 18 個 (witness_table) はこの 36 軌道のうち 18 軌道の代表として含まれる"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/iso_classes_f2.py
  role: solver
  note: "GL4(F2) の作用 (M: 4 行 tuple)・2 生成元 BFS で軌道 36 個、Aut・mass・Burnside・stabilizer 検証 → f2_isomorphism_classes.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f2_isomorphism_classes.json
  role: data
  note: "n_iso_classes=36, aut_order_histogram, orbit_size_histogram, per_class 25 行 (n_iso, aut_orders, mass, mass_expected, forms, rational_lines), orbits 36 行 (rep, rep_coefficients, size, aut_order, class), form_enumeration, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f2_smooth_forms.txt
  role: data
  note: "322,560 個の滑らかな形式 (20-bit) と類ラベル (K2951 の走査出力)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "ISO2/* 10 ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_f2_iso.json
  role: verifier
  note: "subagent による独立再計算 (別生成元・別実装) — K2950 の検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/f2_iso_aut_structures.py
  role: solver
  note: "36 軌道の stabilizer H = Stab_{GL4(F2)}(rep) の構造 (位数分布・中心・導来群・アーベル化・共役類数) を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f2_iso_aut_structures.json
  role: data
  note: "summary_by_aut_order (S6: 1; C2×S4: 1; A4:C4: 1; SL(2,3): 2; C3×S3: 2; (C4×C2):C2: 1; D12: 2; C6: 2; C5: 1; C4: 2; V4: 2; C2: 10; 1: 9)、rep_720_polynomial、checks"
---

## 主張

`F_2` 上の滑らかな三次曲面 (三次形式の零点として `P^3` に埋め込まれた曲面) の
**同型類はちょうど 36 個**ある。

- `GL_4(F_2) = PGL_4(F_2)` (位数 20160) が 20 次元の三次形式空間に `x ↦ M x` で作用し、
  その**軌道が同型類**。滑らかな三次曲面の同型は反標準埋め込みを通じて `PGL_4` 由来である
  こと、`F_2` では `GL_4(F_2)=PGL_4(F_2)` (スカラーは 1 のみ) による。
- 軌道は 322,560 個の滑らかな形式 (K2951) を分割する: `322,560 = Σ |orbit|`。

### Aut 位数と軌道

`Aut(S)` = 形式の `GL_4(F_2)` 安定化群 (位数 = 20160 / 軌道サイズ)。

| |Aut| | 1 | 2 | 4 | 5 | 6 | 12 | 16 | 18 | 24 | 48 | 720 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 軌道数 | 9 | 10 | 4 | 1 | 2 | 2 | 1 | 2 | 2 | 2 | 1 |

- 軌道サイズと個数: 20160×9, 10080×10, 5040×4, 4032×1, 3360×2, 1680×2, 1260×1,
  1120×2, 840×2, 420×2, 28×1。和 = 322,560。
- 最大の Aut は **720** で、**C16 類 (order 2, trace 5, 15 個の F2 有理点,
  27 直線型 2^6 1^15) の唯一の軌道** (軌道サイズ 28 = 20160/720)。
- すべての |Aut| は 51840 = |W(E6)| を割り切る (Aut は 27 直線への作用で W(E6) に
  忠実に埋め込まれる)。Aut の位数分布の平均などは下の mass 参照。

### 類別 (Frobenius 類ごとの同型類の数)

存在する 18 類について (C1–C5, C9, C10 は q=2 に存在しない; K2948):

| 類 | 同型類数 | Aut 位数 | 類 | 同型類数 | Aut 位数 |
|---|---|---|---|---|---|
| C6 | 1 | [12] | C18 | 2 | [2, 16] |
| C7 | 3 | [2, 4, 12] | C19 | 1 | [48] |
| C8 | 2 | [2, 4] | C20 | 6 | [1, 1, 2, 2, 2, 4] |
| C11 | 1 | [24] | C21 | 1 | [18] |
| C12 | 1 | [24] | C22 | 2 | [2, 18] |
| C13 | 4 | [1, 2, 2, 4] | C23 | 2 | [2, 6] |
| C14 | 2 | [1, 1] | C24 | 2 | [1, 6] |
| C15 | 2 | [1, 1] | C25 | 2 | [1, 5] |
| C16 | 1 | [720] | C17 | 1 | [48] |

和 = 36。同型類の数と Frobenius 類の確率 (mass) は同じではなく、たとえば C20 は
6 類 (mass 15/4) と多い一方、C16 は 1 類 (mass 1/720) である。

### Aut 群の構造 (位数分布ベースの同定; 大半は tentative)

| aut | 構造 (tentative) | 軌道数 | 代表 class |
|---|---|---|---|
| 720 | **S6** — 位数分布 {1:1,2:75,3:80,4:180,5:144,6:240} = S6、導来群 A6、共役類 11、中心 1 | 1 | C16 |
| 48 | **C2×S4** — {1:1,2:19,3:8,4:12,6:8} | 1 | C17 (Fermat) |
| 48 | **A4:C4** (outer action) — {1:1,2:7,3:8,4:24,6:8} | 1 | C19 |
| 24 | **SL(2,3)=Q8:C3** — {1:1,2:1,3:8,4:6,6:8}, 中心 2 | 2 | C11, C12 |
| 18 | **C3×S3** — {1:1,2:3,3:8,6:6} | 2 | C21, C22 |
| 16 | **(C4×C2):C2** — {1:1,2:7,4:8} | 1 | C18 |
| 12 | **D12 ≅ C2×S3** — {1:1,2:7,3:2,6:2} | 2 | C6, C7 |
| 6 | **C6** | 2 | C23, C24 |
| 5 | **C5** | 1 | C25 |
| 4 | **C4** {1:1,2:1,4:2} / **C2×C2** {1:1,2:3} | 2 / 2 | C13,C20 / C7,C8 |
| 2 | **C2** | 10 | C7, C8, C13, C18, C20, C22, C23 (重複あり) |
| 1 | trivial | 9 | C13, C14, C15, C20, C24, C25 |

同定は位数分布・中心・導来群・アーベル化・共役類数による invariant match (tentative)。
C1,C2,C4,V4,C5,C6,C2 の小さい群は exact。とくに 720 は S6 の位数分布と完全一致
(導来群 A6, 11 共役類, 中心 1) で、SL(2,9) (中心 2) ではない。

- **Aut=720 の曲面**: rep 66880 = `x0²x3 + x0x3² + x1²x2 + x1x2²` (4 項)、#X(F2)=15
  (PG(3,2) の全 15 点を通る)。15 点で消える三次形式の空間は 6 次元 (63 個の非零形式) で、
  そのうち滑らかな 28 個がちょうどこの 1 軌道 (orbit size 28)。Vikulova の式 (1.1) と一致。
- **48 (C17) は Fermat の Aut = C2×S4** (Vikulova Prop 1.6; Fermat 形式 `x³+y³+z³+w³`
  (form 524809) は C17 に属する)。

### mass 公式の完全検証

各類 C について、軌道分解と exact formula (`#forms in C = |GL4|·|C|/51840·P_C(2)`) から

```
Σ_{orbits in C} 1/|Aut(S)|  =  |C| · P_C(2) / 51840 .
```

この等式が**全 25 類で厳密に成立**することを、36 個の軌道の Aut 位数の分数和で確認した
(例: C20 [1,1,2,2,2,4] → 15/4 = 6480·30/51840; C16 [720] → 1/720 = 36·2/51840)。
総和は `16 = 2^4` (= q=2 の和則)。また類ごとの形式数 `Σ|orbit|` は `(7/18)|C|P_C(2)` に一致
(K2951 の表)。

### 独立検証

- **stabilizer 直接数え上げ**: 各軌道の代表 `rep` について
  `|{g ∈ GL4(F2) : g·rep = rep}|` を全 20160 元で数え、`20160/軌道サイズ` と全 36 軌道で一致。
- **Burnside の別ルート**: 全 20160 元 g の固定部分空間 (`Sym^3`, 20 次元) を列挙し、
  `(1/20160) Σ_g #(滑らかな形式で g 固定) = 36` (固定される滑らかな形式の延べ数 725,760)。
  固定部分空間の次元分布: 0:2688, 2:5760, 4:3024, 5:5880, 7:1260, 8:1232, 10:210,
  13:105, 20:1; `Σ_g 2^{dim}=2,862,720`。
- **全形式の Burnside**: すべての三次形式 (特異含む) への作用の軌道数は
  `2,862,720/20,160 = 142`。よって滑らか 36 + 特異 106 (0 形式の軌道を含む)。
- 軌道内の Frobenius 類は一定 (全ての軌道で確認)、`form_enumeration` のクラス別形式数は
  exact 予測と一致。
- F2 witness 18 個 (K2943/K2949) は滑らかな集合に含まれ、それぞれの類ラベルも一致。

## 文献との関係 (外部・一部のみ確認)

- muse-ember-1.1-free の調査によれば、PG(3,2) の非特異三次曲面の射影分類は Dickson
  (Ann. of Math. 1914/15) に遡り、「F_2 上 36 個」は Karaoğlu (Turkish J. Math. 45, 2021)
  Thm 3.1 にも引用されているという (原典は本項では未確認)。本項の 36 はその独立な再計算。
- Vikulova, arXiv:2312.17032 (Finite Fields Appl. 98, 2024) の Thm 1.3:
  F_2 上 |Aut(S)| ≤ 720、等号は Aut ≅ S6 かつ `x²t + y²z + z²y + t²x = 0` のときのみ。
  本項の Aut=720 軌道の代表 rep 66880 はちょうど `x²t + xt² + y²z + yz²`
  (MONO の変数 x0,x1,x2,x3 = x,y,z,t; 係数ベクトル [0,0,0,0,0,0,1,0,1,0,1,0,0,0,0,0,1,0,0,0])
  で、この式 (1.1) と一致する。同論文 Prop 1.6: F_{2^{2k+1}} 上の Fermat の Aut は
  Z/2 × S4 (位数 48)。本項では Fermat 形式 `x³+y³+z³+w³` (form 524809) が
  C17 の唯一の Aut-48 軌道に属することを確認した (C17: n_iso=1, aut [48])。
  同論文 Cor 1.7: F_{4^k} では (1.1) と Fermat は同型。
  (arXiv の abs と HTML を取得して確認: <https://arxiv.org/abs/2312.17032>)

## 検証

- ゲート `ISO2/*` (10 個, `run.py`)、テスト `F2IsoClassesTests` (3 個)。
- 独立再計算 (`verify_f2_iso.py`, subagent): **107/107 チェック通過**。別生成元
  (12 基本 transvection + 4-cycle; closure=20160) で 36 軌道・全 322,560 形式被覆・
  軌道 multiset 一致・各 BFS 軌道 = 全 GL4 軌道を確認。mass 25 類一致、Burnside
  725,760→36、固定部分空間次元分布一致、stabilizer 一致。25 標本 + 36 reps + 500 random の
  smooth 形式が exact_smooth の 3 エンジン (buchberger/grevlex/linear) で smooth、
  candidate-singular 12 個に F2 特異点証人、F8 特異点の構成 2 件。
- 厳密な滑らかさ: 全 322,560 形式を Buchberger で検証 (K2951, `EXSMOOTH2F/*`)。
- 文献: Vikulova の Aut=720 の式 (1.1) と rep 66880 が一致、Fermat は C17 の Aut-48 軌道。

## 限界

- q=2 のみ。q=3 では 3^20 形式で同様の全数は非現実的。
- 「同型類」は F2-同型類。Aut は F2-有理自己同型 (GL4(F2) 安定化群) であり、
  拡大体上の自己同型群ではない。
- 36 個の同型類の「名前」や幾何的分類 (特異点型・線配置の型など) は付けていない。
  Aut 群の構造の同定は invariant match で tentative (小さい群を除く)。
- 36 という数は Dickson/Karaoğlu の文献値 (muse の指摘, 原典未確認) と一致するが、
  原典の照合はしていない。Vikulova の Aut=720 の式 (1.1) は arXiv HTML で確認した。
