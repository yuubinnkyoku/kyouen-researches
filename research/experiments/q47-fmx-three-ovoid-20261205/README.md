# Feng–Momihara–Xiang の 3-ovoid (Q(4,7)) と、その W(3,7) への 3-cover 双対 (2026-12-05)

要約: Feng–Momihara–Xiang (JCTA 140 (2016) 97–111, Theorem 3) の構成を q=7 で厳密に実装し、
**150 点からなる Q(4,7) の 3-ovoid を陽に構成・機械検証**した (全 400 直線がちょうど 3 点で交わる)。
さらに Klein 対応と明示的な線型写像によって **W(3,7) の 150 直線からなる 3-cover**
(400 点の各点がちょうど 3 直線上) に双対化した。総チェック数 42 (本体) + 24 (selftest) +
26 (独立再検証) がすべて PASS。

Verdict (数値):

| 項目 | 値 | 予測 |
|---|---|---|
| \|Q(4,7)\| (点) | 400 | 400 |
| Q(4,7) の直線数 | 400 | 400 |
| \|A\| = \|<H,σ,τ>\| | 96 | 96 |
| \|S\| | **48** | (q−5)(q²−1)/2 = 48 |
| orbit 長 (O.1,O.2,O.3,O.4) | **48, 24, 6, 24** | 48, 24, 6, 24 |
| \|M\| | **150** | 150 |
| 直線交点数ヒストグラム | **{3: 400}** | {3: 400} |
| 補集合 (5-ovoid) | {5: 400} | (自動) |
| W(3,7) の 3-cover ヒストグラム | **{3: 400}** | {3: 400} |

予測はすべて一致した (fudge なし)。以下は「何を検証し、何を検証していないか」の一次記録。

---

## 1. 何をしたか

1. `GF(7)`, `GF(49)=GF(7)[t]/(t²−3)` を整数演算のみで実装 (`--selftest` で体の公理を再導出)。
2. `V = GF(7)×GF(7)×GF(49)×GF(7)` 上の二次形式 `f(x1,x2,y,z) = x1·x2 + y⁸ − z²`
   (`y⁸ = Norm(u+vt) = u²−3v²`) で Q(4,7) を構成: **400 点 / 400 直線 / 各直線 8 点 / 各点 8 直線**。
3. 群 `A = <H, σ, τ>` を 5×5 行列で生成し closure を取り **位数 96** を確認
   (各元が `MᵀA_f M = A_f` を満たすことを全 96 元で検証)。
4. FMX (2.1) の集合 S (a=1, z=1) と 4 本の A-orbit の和として M を作り、直線交点数を全数検査。
5. Klein 対応で W(3,7) に双対化し、150 本の直線 (=  totally isotropic 2-space) を陽座標で出力。

## 2. モデルとエンコーディング (JSON と同一)

* `GF(7)`: 0..6 の整数 (mod 7)。
* `GF(49) = GF(7)[t]/(t²−3)`: 元 `u+v·t` を **ペア `[u,v]`** で表す。Frobenius は `(u,v) ↦ (u,−v)`,
  Norm は `u²−3v² ∈ GF(7)`。`t² = 3` で 3 は mod 7 の非平方なので体。
* 射影点: **5-tuple `[x1,x2,u,v,z]`** (`y = u+v·t`)。GF(7)\* 倍を除いた正規形として
  「最初の非零成分 (順序 x1,x2,u,v,z) を 1 にしたもの」を使う。
* 直線: 8 点の集合 (JSON では `point_list` への添字 8 個)。
* W(3,7): `W = GF(7)⁴`, 形式 `<x,y> = x1y2 − x2y1 + x3y4 − x4y3`。
  W の点 = 1 次元部分空間 (正規化 4-tuple)、W の直線 = **totally isotropic 2-space** を
  reduced row echelon 基底 `[u,v]` で表す (正準なので表現は一意)。
  Klein 座標 `(x12,x13,x14,x23,x24,x34)`, `x_ij = u_i v_j − u_j v_i`。

## 3. 構成 (FMX, q=7)

```
a = 1, d = 3        (d² = 2 = a⁻² + 1 ✓)
mu = 3 + t          (mu⁸ = −1 ✓; y⁸ = −1 の解は 8 個, 例 (2,2)=(2+2t))
H(beta,w): (x1,x2,y,z) ↦ (beta·x1, beta⁻¹·x2, w·y, w⁴·z),  beta ∈ {1,2,4} = (GF(7)*)², w⁸ = 1
sigma   : (x1,x2,y,z) ↦ (x1, x2, −y⁷, z)
tau     : (x1,x2,y,z) ↦ (x2, x1, y, −z)
S       = { <(x1,x2,y,1)> : 1 + a²·x1·x2 ∈ (GF(7)*)², x1·x2·y ≠ 0 }      (FMX (2.1))
M       = S ∪ A·(1,0,1,1) ∪ A·(1,1,mu,0) ∪ A·(1,1,0,1) ∪ A·(−1,1,ad,a)
```

4 本の代表点はすべて Q(4,7) 上にある (f = 0 を個別に検証済み)。
orbit 長は **48, 24, 6, 24**、S は **48 点**、4 本の orbit は互いに交わらず S とも交わらない
(合計 102 + 48 = **150**)。追加事実として **S 自身が 1 本の A-orbit** であり、
**M は A 不変** (5 本の orbit の合併) であることも検証した。

## 4. 検証結果 (すべて機械検証・exit code 0)

`python scripts/fmx_q47.py` の 42 個の assert はすべて PASS (`output/console_main.txt`)。
主要なもの:

* `|Q(4,7)| = 400` / `直線数 = 400` / `各直線 8 点` / `各点 8 直線` / `直線上の点はすべて Q 上`
* `|A| = 96` (H は位数 24, 忠実) / `A の全元が f を保つ` / `A は Q の 400 点を置換する`
* `|S| = 48` / `S ⊂ Q` / **`S = { x1x2 = 3, Norm(y) = 5 = −2 }`**
* `d² = a⁻² + 1`, `mu⁸ = −1`, `4 代表点すべて f = 0`
* `orbit 長 = [48,24,6,24]` (予測一致) / 4 orbit は互いに素 / S と交わらない
* `|M| = 150` / `M ⊂ Q`
* **`直線交点数ヒストグラム = {3: 400}`** ← 3-ovoid の定義そのもの
* `M の各点は 8 直線上` / `補集合は 5-ovoid ({5: 400})` / `S は単一 A-orbit` / `M は A 不変`
* W(3,7) 側: `|PG(3,7)| = 400` / `|H ∩ Q_K| = 400` / `400 個の Lagrangian 2-space` /
  `各直線 8 点` / `各点 8 直線` / `T は相似写像 (c=3) で Q を H∩Q_K に写す` /
  `150 点すべてが W の直線に落ちる` / `150 直線は相異なる` / `すべて totally isotropic` /
  **`W の各点がちょうど 3 本の直線上 ({3: 400})`** /
  `400 本の Q 直線 ↔ 400 個の W 点` /
  **`160000 個の (点,直線) 対すべてで incidence が双対で保存される`**

`python scripts/fmx_q47.py --selftest` は 24 個の assert すべて PASS
(GF(7)/GF(49) の可換・結合・分配・逆元、`X²−3` の既約性、Frobenius、Norm の乗法性、
8 乗根がちょうど 8 個、`B = f(.+.)−f(.)−f(.)`、`det A_f ≠ 0`、`|PG(4,7)| = 2801`、`|Q(4,7)| = 400`)。

`python scripts/independent_verify.py` は **別実装**による再検証で 26 個すべて PASS
(`output/console_independent.txt`)。本体コードを import せず、
射影点を「GF(7)\* の 6 倍の frozenset」で表し、極形式を毎回 `f(x+y)−f(x)−f(y)` で再計算し、
**Q(4,7) の直線を「GF(7)⁵ の 2 次元部分空間 140050 個 (rref) を全数列挙して totally isotropic な
ものを選ぶ」** という別アルゴリズムで作り直した。さらに **群 A と M 自体も独立に再構成**した。
その結果:

* A を独立実装 (行列を list-of-rows で保持, BFS で closure) しても位数 **96**
* S を「指示された条件 + f=0」から独立に再計算しても **48 点**、orbit 長も **48, 24, 6, 24**、
  4 orbit は互いに素で S とも交わらない (102 + 48 = 150)
* **JSON の 150 点は、独立に再構成した FMX 集合と完全一致 (対称差 0)**
* 2-space の総数 = ガウス二項係数 [5 choose 2]₇ = **140050**、うち totally isotropic は **400**
* JSON の `line_list` は独立列挙した 400 直線と**集合として一致**
* 独立に作った 400 直線による交点ヒストグラム = **{3: 400}**
* `w37_dual.json` の 150 直線は相異なり totally isotropic、被覆ヒストグラム = **{3: 400}**

## 5. 途中で確定させた 2 つの解釈 (バグではない)

**(i) S の「48」の意味。** 指示された条件
`1 + a²x1x2 ∈ (GF(7)*)², x1x2y ≠ 0` を代数的に満たすベクトル `(x1,x2,y,1)` は **576 個**ある。
しかし S は M の部分集合、すなわち **Q(4,7) の点**でなければならない。f = 0 を課すと
ちょうど **48 点**が残り、予測 `(q−5)(q²−1)/2 = 48` と一致する。両方の数を report している
(`construction.S_count_without_the_quadric_condition = 576`, `S_size = 48`)。
48 点は次の閉形式で特徴づけられる (機械検証済み):

```
S = { <(x1,x2,y,1)> : x1x2 = 3, Norm(y) = −2 = 5 }
```

**導出 (q=7 の場合; a=1 で s := 1+a² = 2 が平方であることを使う)**: z=1 上で f=0 は
`x1x2 = 1 − N(y)`。条件は `2 − N(y) ∈ (GF(q)*)²` かつ `N(y) ≠ 1, 0`。c = a²N(y) と置くと
「`s − c ∈ (GF(q)*)²`, `c ≠ 0`, `c ≠ s = 1+a²`, `c ≠ a²`」を満たす c の個数が許される N(y) の個数で、
s が平方なので、これは **(q−1)/2 − 1（c=0 の分）− 1（c=a² の分）= (q−5)/2**。
各 N(y) に対して y は q+1 個（Norm は GF(q)\* への全射で各ファイバー q+1 個、機械検証済み）、
x1x2 = 1−N(y) (≠0) に対して (x1,x2) は q−1 個なので合計
`(q−5)/2·(q+1)(q−1) = (q−5)(q²−1)/2`。q=7 では許される N(y) は 1 個 (5) で、8·6 = **48**。
数値と一致。この一般 q の議論自体は紙上のもので、q=7 でしか数値確認していない。

**(ii) 相似 (similarity) であって等長 (isometry) ではない。** V の形式と Klein 断面の形式は
標準対角形がそれぞれ `[1,1,1,3,3]` と `[1,1,3,3,3]` で、**形式としては等長でない**
(det の平方類が 1 vs 3)。これは矛盾ではない: ベクトル次元 5 (奇) では形式を c 倍すると
判別式が c⁵ = c 倍されるため、判別式は「形式」の不変量だが「二次超曲面」の不変量ではない。
実際 c=3 で `Tᵀ(3A_g)T = A_f` となる明示的な T が存在し (JSON の `isometry_T_V_to_H`)、
`f(x)=0 ⟺ g(Tx)=0`、T は Q(4,7) の 400 点を H∩Q_K の 400 点に全単射する (検証済み)。
なので双対化は正当。

## 6. W(3,7) への双対化 (達成)

* Klein 対応: W(3,7) の直線 (totally isotropic 2-space) ↔ Klein 二次超曲面 Q⁺(5,7) の点で、
  超平面 `H = {x12 + x34 = 0}` による断面 `H ∩ Q_K` は Q(4,7) (400 点, 非退化, det = 3)。
  逆向きは `x ↦ {w : w ∧ x = 0}` (2 次元核) で陽に計算。
* 明示的相似 `T` で M の 150 点を H∩Q_K に移し、対応する 150 本の W 直線を得る。
* 帰結: **W(3,7) の 400 点の各点がちょうど 3 本の直線上にある** (ヒストグラム {3: 400})。
* さらに duality の incidence 保存を **400×400 = 160000 対すべて**で確認:
  「Q で p ∈ L」⟺「W で W点(L) ∈ W直線(p)」。これにより「Q の直線が M と 3 点で交わる」と
  「W の点が 3 本の直線に載る」が同値であることが機械的に裏づけられた。

出力: `output/w37_dual.json` の `cover_lines` (150 個の `[u,v]`)、
`cover_lines_point_sets` (各 8 点)、`point_cover_counts` (400 点それぞれの被覆数)。

## 7. 検証していないこと (限界)

* **原論文の印刷された式そのものとの照合はしていない。** FMX Theorem 3 / Bamberg–Law–Penttila
  Section 8 Example 5 の原文は参照しておらず、指示された構成 (a=1, d=3, mu=3+t, 4 本の orbit) を
  そのまま実装し、予測不変量 (48, 48, 24, 6, 24, 150, {3:400}) と一致することを確認しただけ。
  「文献の例と PGO 同値である」ことは著者らの主張に依拠しており、本実験では
  明示的な群要素による変換を構成していない。
* **一般 q の主張は検証していない。** q=7 の有限計算のみ。(q−5)/2 の導出は紙上の議論で、
  q=7 で数値一致を確認しただけ。
* **3-ovoid の分類・一意性は主張しない。** M が (PGO(5,7) 作用で) 唯一の 3-ovoid であるとか、
  他の 3-ovoid と非同値であるとは言っていない。M の集合としての stabilizer も計算していない。
* **Lean 等の形式証明はない。** すべて有限体上の厳密整数計算 (Python, 浮動小数なし) による。
* W(3,7) のシンプレクティック形式は `<x,y> = x1y2−x2y1+x3y4−x4y3` を選んだ。別の形式を選べば
  等長変換で移るだけだが、その同値性の検証はしていない。
* `independent_verify.py` の「独立」は**実装の独立** (別表現・別アルゴリズム・コード共有なし)
  であって、数学的仮定の独立ではない (同じ f, 同じ定義を使う)。

## 8. ファイル

| パス | 内容 |
|---|---|
| `scripts/fmx_q47.py` | 本体 (自己完結, `--selftest` 付き, 依存なし) |
| `scripts/independent_verify.py` | 別実装による独立再検証 (JSON のみを入力) |
| `output/three_ovoid.json` | **150 点の射影代表** (`M`), 交点ヒストグラム, 400×400 incidence, S, orbit, 全 assert |
| `output/w37_dual.json` | **W(3,7) の 150 直線** (`[u,v]` の rref 基底), 各直線の 8 点, 400 点の被覆数, T |
| `output/console_main.txt` | 本体実行ログ (42 PASS) |
| `output/console_independent.txt` | 独立検証ログ (26 PASS) |
| `MANIFEST-sha256.txt` | 上記の sha256 |

## 9. 再現

```sh
cd research/experiments/q47-fmx-three-ovoid-20261205/scripts
python fmx_q47.py --selftest      # 体の公理 + |Q(4,7)| = 400  (24 asserts, ~0.9 s)
python fmx_q47.py                 # 本計算 + JSON 出力         (42 asserts, ~2.0 s)
python independent_verify.py      # 独立再検証                (26 asserts, ~1.0 s)
```

環境: Windows / Git Bash, Python 3.12.13, 外部パッケージなし (numpy も不使用), 乱数不使用
(完全に決定的)。


---

## 付録 A: 本体 42 assert の全リスト (JSON から自動生成)

 1. `PASS` — |Q(4,7)| = 400  (400)
 2. `PASS` — the number of lines of Q(4,7) is 400  (400)
 3. `PASS` — every line carries q+1 = 8 points  ([8])
 4. `PASS` — 8 lines pass through every point  ([8])
 5. `PASS` — every point of every line lies on the quadric
 6. `PASS` — |H| = 3 * 8 = 24 (the action on V is faithful)  (24)
 7. `PASS` — |A| = |<H, sigma, tau>| = 96  (96)
 8. `PASS` — every element of A preserves f (M^T A_f M = A_f), hence acts on Q(4,7)
 9. `PASS` — A permutes the 400 points of Q(4,7)
10. `PASS` — |S| = (q-5)(q^2-1)/2 = 48 at q = 7  (48)
11. `PASS` — S consists of points of Q(4,7)
12. `PASS` — S has z = 1 and x1 x2 != 0 in the z = 1 chart
13. `PASS` — S = { x1 x2 = 3, Norm(y) = -2 = 5 } (forced by f = 0 together with the square condition)
14. `PASS` — d^2 = a^{-2} + 1 = 2  (d = 3, d^2 = 2)
15. `PASS` — mu = 3 + t has mu^8 = -1  (mu^8 = (6, 0); 8 solutions of y^8 = -1, first = (2, 2))
16. `PASS` — all four listed representatives are points of Q(4,7) (f = 0)
17. `PASS` — the orbit lengths are 48, 24, 6, 24 as predicted at q = 7  ([48, 24, 6, 24])
18. `PASS` — the four orbits are pairwise disjoint  (102)
19. `PASS` — the four orbits are disjoint from S
20. `PASS` — |M| = 48 + 48 + 24 + 6 + 24 = 150  (150)
21. `PASS` — every point of M is a point of Q(4,7)
22. `PASS` — histogram = {3: 400}: M is a 3-ovoid of Q(4,7)  ({3: 400})
23. `PASS` — each point of M lies on 8 lines of Q(4,7) (consistency)
24. `PASS` — the complement is a 5-ovoid (histogram {5: 400}), as it must be  ({5: 400})
25. `PASS` — S is a single A-orbit of size 48  (48)
26. `PASS` — M is invariant under A (so M is a union of five A-orbits)
27. `PASS` — |points of W(3,7)| = |PG(3,7)| = 400  (400)
28. `PASS` — |H cap Q_K| = |Q(4,7)| = 400 (Klein images of the lines of W(3,7))  (400)
29. `PASS` — the 400 Klein images give 400 distinct Lagrangian 2-spaces, i.e. 400 lines of W(3,7)  (400)
30. `PASS` — every line of W(3,7) carries q+1 = 8 points
31. `PASS` — 8 lines of W(3,7) pass through every point  ([8])
32. `PASS` — the hyperplane section H cap Q_K is a non-degenerate Q(4,7) in PG(4,7)  (det = 3)
33. `PASS` — an explicit linear map T: V -> H with T^T (c A_g) T = A_f exists (a similarity)  (c = 3)
34. `PASS` — T maps the 400 points of Q(4,7) onto the 400 points of H cap Q_K (f(x) = 0 <=> g(Tx) = 0)
35. `PASS` — all 150 points of M land on lines of W(3,7)  (missing = 0)
36. `PASS` — the 150 W-lines are distinct  (150)
37. `PASS` — the 150 W-lines are totally isotropic
38. `PASS` — every one of the 400 points of W(3,7) lies on exactly 3 of the 150 lines (histogram {3: 400})  ({3: 400})
39. `PASS` — the 150 lines cover 3 * 400 / 8 = 150 lines worth of incidences  (1200 = 1200)
40. `PASS` — the 400 lines of Q(4,7) give 400 distinct points of W(3,7)  (400)
41. `PASS` — the duality preserves the full incidence: p on L in Q(4,7) <=> W-point(L) on W-line(p) in W(3,7)  (160000 point-line pairs)
42. `PASS` — the 3-cover is exactly the dual image of M  (150 lines)

all_checks_passed = `True`

## 付録 B: 独立検証 26 assert の全リスト (output/console_independent.txt より)

- [PASS] the group A rebuilt independently has order 96   -> 96
- [PASS] |S| recomputed independently from the stated conditions (with f = 0) is 48   -> 48
- [PASS] the four independently rebuilt orbit lengths are 48, 24, 6, 24   -> [48, 24, 6, 24]
- [PASS] the four orbits are pairwise disjoint and disjoint from S
- [PASS] the independently rebuilt set M (S + 4 orbits) has 150 points   -> 150
- [PASS] the 150 points in the JSON are EXACTLY the independently rebuilt FMX set   -> 0 symmetric difference
- [PASS] the JSON lists 150 points   -> 150
- [PASS] all 150 are distinct projective points
- [PASS] all 150 satisfy f = 0, recomputed independently from the definition of f
- [PASS] the number of 2-spaces of GF(7)^5 is the Gaussian binomial [5 choose 2]_7 = 140050   -> 140050
- [PASS] exactly 140050 2-spaces were enumerated   -> 140050
- [PASS] exactly 400 of them are totally isotropic, i.e. |lines of Q(4,7)| = 400   -> 400
- [PASS] each such line consists of 8 points
- [PASS] the JSON point_list has 400 entries   -> 400
- [PASS] the JSON point_list is exactly the set of points lying on the 400 independent lines   -> 400
- [PASS] the JSON line_list agrees with the independently enumerated 400 lines   -> 400 vs 400
- [PASS] every one of the 400 lines meets the 150 points in exactly 3 points   -> {3: 400}
- [PASS] the JSON histogram agrees   -> {'3': 400}
- [PASS] 150 * 8 = 400 * 3 incidences
- [PASS] |PG(3,7)| = 400   -> 400
- [PASS] the dual file lists 150 lines   -> 150
- [PASS] they are all totally isotropic for <x,y> = x1y2-x2y1+x3y4-x4y3
- [PASS] they are pairwise distinct
- [PASS] every one of the 150 W-lines carries q+1 = 8 points
- [PASS] every point of W(3,7) lies on exactly 3 of the 150 lines (a 3-cover)   -> {3: 400}
- [PASS] the point sets recorded in the dual file agree with the recomputation

## 付録 C: 主要データの先頭

```
M[0:5]            = [[0, 1, 0, 1, 5], [0, 1, 0, 2, 3], [0, 1, 0, 3, 6], [0, 1, 0, 4, 6], [0, 1, 0, 5, 3]]
S[0:5]            = [[1, 3, 1, 1, 1], [1, 3, 1, 1, 6], [1, 3, 1, 6, 1], [1, 3, 1, 6, 6], [1, 3, 2, 3, 1]]
orbit reps        = [[1, 0, 1, 0, 1], [1, 1, 3, 1, 0], [1, 1, 0, 0, 1], [6, 1, 3, 0, 1]]
orbit sizes       = [48, 24, 6, 24]
T (V -> H)        = [[0, 0, 3, 0, 0], [0, 0, 0, 1, 3], [0, 4, 0, 0, 0], [3, 0, 0, 0, 0], [0, 0, 0, 1, 4]]
cover_lines[0]    = [[0, 0, 1, 2], [1, 0, 0, 0]]
that line's 8 pts = [[0, 0, 0, 1], [1, 3, 0, 0], [1, 3, 0, 1], [1, 3, 0, 2], [1, 3, 0, 3], [1, 3, 0, 4], [1, 3, 0, 5], [1, 3, 0, 6]]
line_list[0]      = [0, 8, 9, 12, 14, 15, 17, 20]
```
