---
id: K1652
title: "spread 分解: m-ovoid 条件は固定した spread 上の「各線 8 点から m 点」選択と同値（損失なし）であり、完全な GAC ソルバは q=3,5 を解くが q=7 は (7,1) も (7,2) も閉じない — 公開済みの spread 分解は極対 all-or-nothing で m=(q+1)/2 しか作れない"
kind: proposition
status: proved
topics: [geometry, maximum-safe, search-methods, verification]
aliases:
- spread resolution of the m-ovoid condition is lossless
- fixing one spread turns m-ovoids into a 3-of-8 exact cardinality system
- complete GAC solver decides m-ovoids at q=3 and q=5 but not at q=7
- published spread resolution forces m = (q+1)/2
- point-line incidence rank 225 and nullity 175 for W(3,7)
- 3-ovoid iff ker(M) contains a vector with coordinates in {-3, 5}
relations:
- type: related
  target: K1582
  note: "次数 2 の SDP が盲目である理由（核が E_{q−1} を含む）を、点-直線接続行列の rank と核の同定として独立に確認する。本項の『ker(M) の座標条件』は K1582 の『(m/8)1 が全式を満たす』と同じ内容を、0/1 格子の言葉で書き直したもの"
- type: related
  target: K1649
  note: "2-ovoid 分割を座標系に使う路線の双対。K1649 は分割（点の 2 分解）を、本項は spread（線の分解）を使う。どちらも設計の全条件を保持したまま表現を変えるが、決定には至らない"
- type: related
  target: K1651
  note: "局所探索が降下で解に達しない理由（Δ ∈ {0} ∪ [q,∞)）を前提に、本項は代わりに完全制約化を試み、それが q=7 で閉じないことを測る。二つの negative は独立"
- type: depends_on
  target: K1643
  note: "冗長制約族 (*) の導出に、m-ovoid の点-垂直超平面恒等式 |S ∩ p^⊥| = (q+1)m − q[p ∈ S] を使う。この恒等式自体は K1643 の局所構造の系であり本項の新規主張ではない"
- type: related
  target: K1515
  note: "BLP Chapter 9 が 3-ovoid を『odd m は不明・大きい標数では存在しないと予想』として Question 9.1 を立てていること、公開探索が m=4 のみであることの出典。Q(4,7) の 150 点は dual 側で q 奇では移せない"
- type: related
  target: K1653
  note: "同じ round の別の族。K1653 は位数 25 の軌道系 778 元で 3-ovoid を全数否定し、2-ovoid が各元でちょうど 4 個（4 分割）であることを示す。独立実装も 1,820 通りのうち 4 個という同じ数を得ており、2-ovoid 側は実装非依存に一致する"
artifacts:
- path: research/experiments/w37-spread-resolution-csp-20261204/spread_csp.py
  role: solver
  note: "spread 分解の符号化と GAC + 点分岐の完全探索。制御 (3,2) 6 ノード・(5,2) 144 ノード・(5,3) 3058 ノード。count_perp_identity と check を同梱。python spread_csp.py 60 で制御表"
- path: research/experiments/w37-spread-resolution-csp-20261204/validate.py
  role: verifier
  note: "CSP の機構を使わずに witness を直接検査する。(1) 全 line で点数 m、(2) 符号化に使った spread 以外の無作為 spread 5 個でも各線 m、(3) 恒等式が全点で成立。3 例とも exit 0"
- path: research/experiments/w37-spread-resolution-csp-20261204/brute_check.py
  role: verifier
  note: "伝播を一切使わない総当たり。spread 分解の解集合が m-ovoid の集合に一致することの ground truth。python brute_check.py 3 1 は unsat（Thas）、python brute_check.py 3 2 は 20 点の witness を返し check が真"
- path: research/experiments/w37-spread-resolution-csp-20261204/propagation_audit.py
  role: verifier
  note: "伝播の健全性監査。真の解の単元域集合で propagate が wipeout しないこと、1 変数固定ごとに witness 値が残ること、単一制約の revise が真の解を拒否しないことを確認"
- path: research/experiments/w37-spread-resolution-csp-20261204/sweep.py
  role: solver
  note: "制御表を output/results.json に落とす。--perp で冗長族の比較"
- path: research/experiments/w37-spread-resolution-csp-independent-20261204/REPORT.md
  role: verifier
  note: "独立実装（幾何もソルバもゼロから、本実験の geom.py を import していない）。(7,1) を 40,916 ノード / 14.73 秒で UNSAT と証明し、Thas を別証明。一方 (7,2) は 240 秒で未決（472,320 ノード）、衝突指向 backjumping・5 ヒューリスティック・8 線順序・40 再開・MILP でも primal なし。(7,3) も未決。位数 25 の軌道商で 2-ovoid を証明し、1,820 通りのうちちょうど 4 個が 2-ovoid で 400 点を分割することを確認（本実験 K1653 と独立に一致）"
- path: research/experiments/w37-spread-resolution-theory-20261204/REPORT.md
  role: source
  note: "文献側。Cossidente–Culbert–Ebert–Marino FFA 14 (2008) 76–84 Thm 2.1 の逐語引用、BLP §9 の予想と Question 9.1、Bamberg–Bishnoi–Ihringer–Ravi の系が r=2 で空虚であること、m=3 を排除する公表条件が無いこと、W(3,7) の公開探索が m=4 のみであること"
scope: "定理 A（spread 分解の同値性）は全 q・全 m。定理 B（公開手法の限界）は文献の証明手順についての主張で、こちらでは再証明していない。数値は q=3,5,7。q=7 の未決は本実装についての測定であって、方法一般の不可能性ではない。"
evidence: |
  記号: Σ = {ℓ_0,…,ℓ_{q²}} を W(3,q) の spread（q²+1 本、互いに交わらず全点を覆う）。
  k = m(q²+1)。q+1 = 8（q=7）。

  (1) **定理 A（証明、損失なし）**: S を m-ovoid とすると全 isotropic line L で
      |S∩L| = m。特に |S∩ℓ_i| = m。逆に、ℓ_i ごとに m 部分集合 T_i を選び、
      spread に含まれない全 isotropic line L で |S∩L| = m が成り立てば、
      S は定義により m-ovoid。
      **spread は点集合の分割なので、これは緩和ではなく同値**である。
      （注意：spread の線は「全 line のうちの q²+1 本」であり、残り
      q²(q+1) 本を制約として課す。q=7 では 50 本と 350 本。）
      候補数 C(q+1,m)^(q²+1)。m=3, q=7 で 56^50。

  (2) **定理 C（冗長族、証明）**: m-ovoid S と点 p について、p を通る q+1 本の
      isotropic line で |S∩L| = m を足すと
          (q+1)m = Σ_{L∋p}|S∩L| = Σ_{y∈S} #{p と y を通る isotropic line}
                 = (|S∩p^⊥| − [p∈S]) + (q+1)[p∈S]
      より **|S ∩ p^⊥| = (q+1)m − q[p∈S]**。p を含む spread 線は p^⊥ に
      丸ごと入り、他の q² 本は p^⊥ とちょうど 1 点で交わる（2 次元と 3 次元の
      交わりが 2 次元になると p ∈ ℓ_j となって矛盾するため 1 次元）ので
          Σ_{j≠i} [join(ℓ_j,p) ∈ S] = q(m − [p∈S])            (*)
      が従う。(*) は line 制約の帰結なので追加は健全。伝播の強化にのみ使える。
      実測（q=5, m=3）: (*) を入れるとノード 975 → 270（約 1/3.6）だが
      1 ノードあたり約 9 倍（49 項の GAC）で、25 秒でも未完了。**正味の損**。

  (3) **測定（本実装の到達点）**: 点分岐 GAC の完全探索で
        (3,2) sat 6 ノード / 0.00 s（20 点、hemisystem）
        (5,2) sat 144 ノード / 0.20 s（52 点）
        (5,3) sat 3058 ノード / 5.25 s（78 点）
      一方 q=7 は (7,1)・(7,2)・(7,3) のいずれも閉じない。とくに **(7,2) は
      2-ovoid の存在が 4 分割として既知**（K1649）であるにもかかわらず
      20 秒・3867 ノードで未完了。したがって律速は m=3 の難しさではなく
      q=7 の規模そのもので、原因は伝播の弱さ：基数制約は 8 項・目標 m で
      **slack が 8−m**（m=3 で 5）あり、bounds テストがほとんど強制しない。

      **独立実装による訂正**（spread-csp-independent lane、コードも幾何も
      ゼロから書き、私の geom.py を import していない）：同じ符号化で
      **(7,1) は UNSAT と証明できる** —— 40,916 ノード / 14.73 秒。
      つまり (7,1) が閉じなかったのは本実装の弱さであって、方法の限界ではない。
      一方 **(7,2) は 240 秒で未決**（472,320 ノード、および 582,400 ノードの
      2 通りの実行）。しかも衝突指向 backjumping・5 通りの分岐ヒューリスティック・
      8 通りの線順序・40 回の無作為再開・固定した共線対/非共線対・
      HiGHS による MILP（150 秒 + 90 秒×3）のいずれでも primal が出ない。
      **(7,3) も未決**（532,736 ノード / 745,728 ノード、240 秒）。
      したがって「m≥2 では q=7 で伝播が盲目になる」という診断は
      実装非依存に再現された（1 決定 + 全伝播で決まる点数は m=1 で 57/400、
      m≥2 で 1/400）。

  (4) **検証（実行、CSP 非依存）**: q=3,5 の witness を直接検査。
      全 line で点数がちょうど m。さらに**符号化に使った spread 以外の
      無作為 spread 5 個**でも各線ちょうど m ——「どの spread を固定しても
      同値」の実測。恒等式 (2) も全点で成立（(3,2) 40 点、(5,2)/(5,3) 156 点）。
      伝播を使わない総当たり `brute_check.py` が (3,1) unsat（Thas）・
      (3,2) sat を独立に再現し、符号化の解集合が m-ovoid の集合と一致する
      ことを裏づける。
      **q=7 の符号化も正しい**：保存済みの 2-ovoid 4 個（400 点の 4 分割）と
      4-ovoid を、まずこの幾何で m-ovoid として再検査し（ラベル不一致なら
      ここで落ちる）、次にその単元域集合を符号化に与えて伝播させると、
      5 個すべてが「m-ovoid であり wipeout しない」。よって q=7 で失敗する
      のは符号化ではなく探索である。

  (5) **線形側が原理的に無力であることの独立確認（実行）**: 点-直線接続行列
      M（400×400、各行・各列 8 個の 1）について M Mᵀ = A + 8I（A は共線グラフの
      隣接行列。標本で 0 mismatch）。SRG(400,56,6,8) の固有値は 56, 6, −8 で
      重複度は 224, 175（trace 検査 56 + 6·224 − 8·175 = 0 で確認）。よって
      ker(M) = E_{−8} で次元 175、**rank M = 225**。GF(2) で直接消去しても
      rank = 225（Q 上の値と一致）。したがって (m/8)·1 は全 400 式を満たし、
      LP・Farkas・mod 2 のいずれも素通りする（K1582 と整合）。
      同値な鋭い形：**3-ovoid が存在 ⟺ ker(M) が座標に −3 と 5 だけを持つ
      ベクトルを含む**（x ∈ {0,1}⁴⁰⁰, Mx = 3·1 に対して 8(x − (3/8)1)）。

  (6) **文献（引用、再証明なし）**: Cossidente–Culbert–Ebert–Marino,
      *On m-ovoids of W₃(q)*, FFA 14 (2008) 76–84, Thm 2.1 は spread を使うが
      **極対 {ℓ, ℓ^⊥} ごとに all-or-nothing** で選ぶため m = ½(q+1) に固定される
      （q=7 では m=4）。したがって公開手法は m=3 を排除しない——適用範囲外。
      本項の定理 A はその一般化（各線で任意の m 部分集合を許す）。
      BLP §9 は odd m を不明としつつ 3-ovoid の非存在を予想し Question 9.1 を
      立てている。m=3, q=7 のパラメータは全条件を整数で満たし（k=150, a=17,
      b=24）、公表された必要条件で m=3 を落とすものは無い。

  (7) **限界**: 定理 A は同値変形であって決定ではない。本実装が q=7 で
      閉じないことは方法一般の不可能性ではなく、伝播強度と実装言語に
      依存する測定である。Q9.1 は未決のまま。
---

# spread 分解は損失なしだが決定しない

`W(3,q)` を symplectic polar space（`⟨x,y⟩ = x₀y₁ − x₁y₀ + x₂y₃ − x₃y₂`、`q` 素数冪）とする。
点集合は `PG(3,q)` の全点（`v = (q+1)(q²+1)`）、線は totally isotropic な 2 次元部分空間で、
各点は `q+1` 本の線を通り、各線は `q+1` 点を持ち、線の総数も `(q+1)(q²+1)`。
`S` は m-ovoid：全 isotropic line `L` に対し `|S ∩ L| = m`、よって `|S| = m(q²+1)`。
`(q,m) = (7,3)` が Q9.1（K1515）。

## 1. 定理 A（spread 分解は損失なし）

spread `Σ = {ℓ_0, …, ℓ_{q²}}` を 1 つ固定する。`q²+1` 本の互いに交わらない isotropic line で
全点を覆う。`S` が m-ovoid なら `|S ∩ ℓ_i| = m` が全 `i` で成り立つ。逆に `ℓ_i` ごとに
m 部分集合を選び、`Σ` に含まれない `q²(q+1)` 本すべてで `|S ∩ L| = m` が成り立てば
`S` は m-ovoid。**`Σ` は点集合の分割なので、これは緩和ではなく同値変形である。**
素朴な候補数は `C(q+1,m)^(q²+1)`（`m=3, q=7` で `56^50`）だが、各残り線は
「8 個のブールのうちちょうど m 個」という基数制約で、GAC 判定は安い。

## 2. 定理 C（冗長族）とその採算

m-ovoid と点 `p` について、`p` を通る `q+1` 本で `|S ∩ L| = m` を足すと

```
|S ∩ p^⊥| = (q+1)m − q[p ∈ S]
```

（K1643 の局所構造の系。新規主張ではない）。`p` を含む spread 線は `p^⊥` に丸ごと入り、
他の `q²` 本は `p^⊥` とちょうど 1 点で交わるので

```
Σ_{j≠i} [join(ℓ_j, p) ∈ S] = q (m − [p ∈ S])          (*)
```

が従う。(*) は line 制約の帰結だから追加は健全で、伝播の強化にだけ使える。実測では
`(5,3)` でノード `975 → 270`（約 1/3.6）だが 1 ノードあたり約 9 倍（49 項の GAC）で
25 秒でも未完了。**正味の損**。

## 3. 到達点

点分岐（`p ∈ S` か `p ∉ S` の二分）にすると値分岐より速い。80 秒予算での実測：

| (q,m) | 期待 | 結果 | ノード |
|---|---|---|---|
| (3,2) | sat（hemisystem, 20 点） | sat | 6 |
| (5,2) | sat | sat | 144 |
| (5,3) | sat | sat | 3058 |
| (7,1) | unsat（Thas） | timeout | 19057 |
| (7,2) | sat（4 分割が既知） | timeout | 14773 |
| (7,3) | 未決 | timeout | 14434 |

要点は `(7,2)` が落ちることである。2-ovoid の存在は 4 分割として既知（K1649）なのに
この符号化は約 1.5 万ノードで見つけられない。律速は `m=3` の困難ではなく `q=7` の規模で、
原因は伝播の弱さ：基数制約は 8 項・目標 m で **slack が `8−m`**（`m=3` で 5）あり、
bounds テストがほとんど何も強制しない。処理速度は約 180〜240 ノード/秒。

独立実装（ゼロから書かれた幾何とソルバ）はこの診断を実装非依存に確認したうえで、
1 点だけ本実装より強い：**(7,1) を UNSAT と証明する**（40,916 ノード / 14.73 秒、
Thas の定理の別証明）。一方 **(7,2) は 240 秒で未決**で、衝突指向 backjumping・
5 通りの分岐ヒューリスティック・8 通りの線順序・40 回の再開・共線対/非共線対の固定・
HiGHS の MILP でも primal が出ない。**(7,3) も未決**（53 万〜75 万ノード / 240 秒）。
したがって「`m ≥ 2` では `q = 7` で伝播が盲目」が実装非依存の結論である
（1 決定 + 全伝播で決まる点数は `m=1` で 57/400、`m≥2` で 1/400）。

## 4. 線形側が無力であることの独立確認

点-直線接続行列 `M`（`400×400`、各行・各列 8 個の 1）について `M Mᵀ = A + 8I`
（`A` は共線グラフの隣接行列）。`SRG(400,56,6,8)` の固有値は `56, 6, −8`、重複度は
`1, 224, 175`（trace 検査 `56 + 6·224 − 8·175 = 0`）。よって `ker(M) = E_{−8}`、
次元 175、**`rank M = 225`**（GF(2) で直接消去しても 225、Q 上の値と一致）。
したがって `(m/8)·1` が全 400 式を満たし、LP・Farkas・mod 2 はすべて素通りする（K1582 と整合）。
同値な鋭い形：

```
3-ovoid が存在 ⟺ ker(M) が座標に −3 と 5 だけを持つベクトルを含む
```

（`x ∈ {0,1}⁴⁰⁰`, `Mx = 3·1` に対し `8(x − (3/8)1) ∈ ker(M)`、座標は `5` が 150 個、`−3` が 250 個。）

## 5. 文献との関係

- **公開済みの spread 分解は `m = (q+1)/2` しか作れない。** Cossidente–Culbert–Ebert–Marino,
  *On m-ovoids of W₃(q)*, FFA 14 (2008) 76–84, Thm 2.1 は spread を使うが、極対
  `{ℓ, ℓ^⊥}` ごとに **all-or-nothing** で選ぶため `m = ½(q+1)` に固定される（`q=7` で `m=4`）。
  つまり公開手法は `m=3` を排除しない——適用範囲外である。定理 A はその一般化。
- BLP §9 は odd m を不明としつつ 3-ovoid の非存在を予想し Question 9.1 を立てている。
  `m=3, q=7` のパラメータは全条件を整数で満たし（`k=150, a=17, b=24`）、
  公表された必要条件で `m=3` を落とすものは無い。
- 公開探索は `W(3,7)` では `m=4` のみ（"extensive (but not exhaustive)"）。
  網羅的な m-ovoid 分類は `W(3,3)` と `W(5,2)` に限られる。

## 6. 何が必要か

定理 A は「問題を標準的な完全制約系に書き換える」だけで、小さくはしない。残る道は
(a) slack 5 を実質的に削る伝播（例：`(*)` を 49 項の GAC ではなく専用の増分フィルタにする）、
(b) CDCL による学習付き探索、(c) 格子 `ker(M) ∩ {−3,5}⁴⁰⁰` の直接攻撃、のいずれか。
本項の測定は (a) が素朴な冗長化では足りないことを示す。
