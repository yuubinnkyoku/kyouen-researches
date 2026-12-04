---
id: K1663
title: "m-ovoid の点側 A x = m·1 と直線側 Aᵀy = m·1 は転置で別問題になる: q=3 では点側 m=3 が存在せず（K1661 の完全全列挙）直線側 m=3 は存在する（spread の補集合 30 本、各点 3 本）ので、双対対称な議論は Q9.1 を原理的に決められない。両側の国勢調査は q=3,5 で完了、q=7 は m=1 と m=4 のみ決着。spread が互いに交わることは文献定理（Ball–Storme–Govaerts）で、本項は q=3,5,7 で完全探索により確認した"
kind: proposition
status: proved
topics: [geometry, verification, search-methods, maximum-safe]
aliases:
- "the m-ovoid problem is not self-dual: point side and line side differ"
- W(3,3) has a 3-cover but no 3-ovoid
- Q(4,3) has a 3-ovoid while W(3,3) does not
- no duality-symmetric argument can decide Q9.1
- transposed m-ovoid system is a different problem
- spreads of W(3,q) pairwise intersect for prime q
- complement of a spread is a q-cover
- two-sided m-ovoid census for W(3,q)
- q=7 m=4 point side solved in 29 s, m=2 and m=3 undecided
- BLP Question 9.3 asks for both W(3,q) and Q(4,q) spectra
relations:
- type: depends_on
  target: K1661
  note: "q=3 の点側 m=3 が存在しないという UNSAT 側（spread 横断 4^10 = 1,048,576 の完全全列挙）を前提にする。本項はその転置側が存在することを示して非対称性を作る"
- type: depends_on
  target: K1515
  note: "D(W(3,q)) ≅ Q(4,q)（Klein 対応）と『自己双対は q 偶数のみ』を前提にする。直線側の (L_m) が Q(4,q) の m-ovoid であることはこの対応から従う"
- type: related
  target: K1658
  note: "K1658 は線形・整数・剰余の緩和が盲目であることを定理にした。本項はその理由を『転置対称性』として与える: それらの議論は A と Aᵀ を区別しないので両側が同じ答えになるはずだが、q=3 で実際に食い違う。よって盲目性は計算的事実ではなく構造的必然である"
- type: related
  target: K1660
  note: "rank A = rank Aᵀ = (q²+1)(q+2)/2、ker A = ker Aᵀ = V_s なので階数・核・ghost (m/(q+1))·1 は両側で完全に一致する。本項はその一致にもかかわらず 0/1 解の有無が食い違う例を与える"
- type: related
  target: K1652
  note: "点側の spread 分解（各 spread 直線とちょうど m 点）は直線側では意味が変わる。直線側の自然な分解は『直線集合を spread に分ける』ことで、定理（Ball–Storme–Govaerts）により q 素数では不可能である"
- type: related
  target: K1519
  note: "K1519 は『GQ(7,7) に 3-object が無い』と言ってはいけないというスコープ警告を記録した。本項はその警告を q=3 の決着済みの対で具体化し、証明戦略の除外則に変える"
artifacts:
- path: research/experiments/w37-dualside-census-20261205/geom.py
  role: source
  note: "W(3,q) の点と totally isotropic 直線（q 素数用）。hyperplane {w:B(p,w)=0} の基底から p を通る q+1 本を作り、1 次元に退化した候補を捨てる。q=3,5,7 で |Ω|=|Λ|=(q+1)(q²+1)、直線サイズ q+1、点あたり q+1 本を assert"
- path: research/experiments/w37-dualside-census-20261205/census.py
  role: solver
  note: "両側の m-ovoid 系を HiGHS で解く（0/1、bounds [0,1]、目的 0）。解は A@x または Aᵀ@y = m·1 を再計算して検証"
- path: research/experiments/w37-dualside-census-20261205/peel_only.py
  role: verifier
  note: "互いに素な spread を剥がす完全探索。q=7 で 1 個目の spread の後、残り 350 本に spread が無いことを 29,349 ノード・176 秒で完走（ノード上限 60,000 に当たらず）"
- path: research/experiments/w37-dualside-census-20261205/geom_gf.py
  role: source
  note: "GF(9) = F_3[x]/(x²+1) を含む W(3,q) 構成。体の公理（可換・分配・逆元）を全数検査した上で、q=9 で 820 点・820 直線・各直線 10 点・各点 10 本を assert"
- path: research/experiments/w37-dualside-census-20261205/q9_spectrum.py
  role: solver
  note: "spread を j 個剥がして j-cover（= Q(4,q) の j-ovoid）と補集合を検証する枠組み。q=9 では最初の spread に互いに素な相手が無く 1 個で停止（73.9 秒）"
- path: research/experiments/w37-dualside-census-20261205/q9_clique.py
  role: solver
  note: "ランダムな spread を集めて disjoint グラフのクリークを貪欲に取る。q=9 で 407 個・202 秒、最大クリーク 2（5 個の Knuth ovoid には到達せず）"
- path: research/experiments/w37-dualside-census-20261205/localsearch.py
  role: solver
  note: "直線側の swap 局所探索（コスト Σ_p (d(p)−m)²、焼きなまし）。q=7 m=1 でも cost 24 で停滞し、存在が分かっている spread すら見つけられない。失敗した路線として記録"
- path: research/experiments/w37-dualside-census-20261205/output/census_q3.json
  role: data
  note: "q=3 の両側。点側 1 infeasible / 2 optimal 20 点 / 3 infeasible、直線側 1 optimal 10 本 / 2 optimal 20 本 / 3 optimal 30 本"
- path: research/experiments/w37-dualside-census-20261205/output/census_q5.json
  role: data
  note: "q=5 の両側。点側 1 infeasible / 2 52 点 / 3 78 点 / 4 104 点 / 5 infeasible、直線側 1..5 すべて optimal（26,52,78,104,130 本）"
- path: research/experiments/w37-dualside-census-20261205/output/census_q7.json
  role: data
  note: "q=7 の両側。点側 1 infeasible (14.9 s) / 2,3 limit / 4 optimal 200 点 (29.1 s) / 5 limit / 6 optimal 300 点 (62.8 s) / 7 limit、直線側 1 optimal 50 本 (4.0 s) / 2..6 limit / 7 optimal 350 本 (0.8 s)"
- path: research/experiments/w37-lineside-independent-20261205/
  role: verifier
  note: "別 lane の独立実装（他実験のモジュールを import しない自前 builder + 自前 MILP + 自前 exact cover）。30 個の (q,side,m) で status と weight が一致、LP 緩和は全 30 ケースで feasible。spread は q=3 で 36 個・q=5 で 300 個を完全列挙して互いに素ペア 0、Q(4,q) は PG(4,q) の超平面切断として構成して q=7 の楕円 ovoid 1,176 個・690,900 ペアで互いに素ペア 0。outputs/summary.md が表形式の報告"
scope: "W(3,q) の点側 m-ovoid（A x = m·1）と直線側 m-cover（Aᵀy = m·1、= Q(4,q) の m-ovoid）。主定理（双対対称な議論の不能性）は q=3 の決着済みの対による証明で任意の q に有効。国勢調査は q=3,5 完了、q=7 は m=1,4 のみ決着。spread 交差は文献定理の q=3,5,7 での確認。Q9.1 自体は未決のまま。"
evidence: |
  記号：Ω（点、v=(q+1)(q²+1) 個）、Λ（直線、同じく v 本）、A を直線–点接続行列（v×v）。
  **(P_m)**: A x = m·1, x ∈ {0,1}^Ω  … 通常の m-ovoid。
  **(L_m)**: Aᵀ y = m·1, y ∈ {0,1}^Λ  … 各点をちょうど m 本が通る直線集合（m-cover）。

  **(1) 2 つの系は同じ行列の転置（証明）**: K1660 により
      rank A = rank Aᵀ = (q²+1)(q+2)/2、ker A = ker Aᵀ = V_s、A·1 = Aᵀ·1 = (q+1)·1。
      よって (m/(q+1))·1 は両方の実解（ghost）で、階数・核・法 p の像・整数格子は
      両側で完全に一致する。**転置で変わるのは 0/1 条件の当たり方だけである。**
      Klein 対応で D(W(3,q)) ≅ Q(4,q)、自己双対は q 偶数のみ（BGSR 2024 も
      "Since Q(4,q) is the dual of W(3,q), and self-dual for q even" と明記）なので、
      (L_m) は「Q(4,q) の m-ovoid」と同値である。BLP 2009 の Question 9.3 は
      (a) W(3,q) の m-ovoid の m、(b) Q(4,q) の m-ovoid の m を並べて問うており、
      この 2 つが独立であることを文献自身が認めている。

  **(2) 手で書ける自明族（証明、全 q）**: spread は q²+1 本で Ω を分割するから (L_1) の解。
      その補集合は q(q²+1) 本で、各点を通る q+1 本のうち 1 本が spread に属するので
      各点をちょうど q 回通る。すなわち **spread の補集合は (L_q) の解**。
      特に q=3 では 30 本の直線が各点を 3 回通る。これは補集合を作るだけの構成である。

  **(3) 主定理（証明）**: W(3,3) に 3-ovoid は存在しない（K1661: spread 横断 4^10 の
      完全全列挙、ILP、独立再帰の三者一致）。一方 (L_3) は (2) の spread の補集合として
      存在する。いま「点と直線を対等に扱う仮定だけを使う議論」で (P_3) の不能が示せたと
      すると、その議論を双対に移すことで「Q(4,3) に 3-ovoid が無い」が出る。しかし
      Q(4,3) の 3-ovoid は W(3,3) の 3-cover そのもの（(1) の双対）で、存在する。矛盾。
      ゆえに **Q9.1 の証明は W(3,q) を Q(4,q) から区別する情報（symplectic 極性そのもの）
      を使わなければならない。**
      系：本プロジェクトで失敗した路線（接続行列の階数・法 p・LP/SDP・スペクトル・
      二重量符号・equitable partition・2-ovoid 分割の計数・tight set 交差）はすべて
      転置対称なので、この定理の意味で原理的に盲目である。符号化を変えても通らない。

  **(4) spread は互いに交わる（文献定理 + q=3,5,7 での確認）**:
      Ball–Storme–Govaerts (Des. Codes Cryptogr. 38 (2006) 131–145) により
      **q 素数のとき Q(4,q) の ovoid はすべて楕円二次曲面**であり、2 つの楕円二次曲面
      ovoid は必ず交わる（交わりは平面 π = Π₁∩Π₂ 上の非退化形式の等方点で空でない）。
      よって BGSR 2024 の言い方で「**Q(4,p) の点を ovoid に分割することはできない**」。
      双対に読み替えると **W(3,p) に互いに素な 2 つの spread は存在しない**。
      本項はこれを q=3,5,7 で確認した:
      - 自前: spread Σ を取り、Σ のどの直線とも交わらない直線だけを使って Ω を分割する
        exact cover を完走させると解なし（q=7: 29,349 ノード・176 秒、上限 60,000 に
        当たらず完走）。
      - 独立実装（別 lane）: W(3,q) の spread を**全数**列挙して全ペアを検査。
        q=3 は 36 個・630 ペア、q=5 は 300 個・44,850 ペアで**互いに素なペアは 0**。
        q=7 は 268 個のサンプルで 0。spread の分割（resolution）も 0。
      - 双対側（独立実装）: Q(4,q) を PG(4,q) の超平面切断として構成し、楕円切断
        （= 古典的 ovoid）を全数えて全ペアを検査。q=7 で **1,176 個・690,900 ペア、
        互いに素なペアは 0**。q=3 で 36 個、q=5 で 300 個。
        **#ovoids(Q(4,3)) = 36 = #spreads(W(3,3))、q=5 も 300 = 300** で、
        双対辞書（spread ↔ ovoid）が数として一致する。
      **したがって「互いに素な spread を j 個合わせて (L_j) を作る」道は存在しない**
      （自然な反論を封じる: q=7 の (L_2) は 2 つの spread の合併では作れない）。

  **(5) 国勢調査（計算、実行済み）**: HiGHS（0/1、bounds [0,1]、目的 0、時間上限 90 秒）。
      解はすべて A@x または Aᵀ@y = m·1 を再計算して検証した。
      ```
        q=3 (v=40)   点側: m=1 infeasible / m=2 optimal 20 点 / m=3 infeasible
                     直線側: m=1 optimal 10 / m=2 optimal 20 / m=3 optimal 30
        q=5 (v=156)  点側: m=1 infeasible / 2 optimal 52 / 3 optimal 78 / 4 optimal 104 / 5 infeasible
                     直線側: m=1..5 すべて optimal (26, 52, 78, 104, 130)
        q=7 (v=400)  点側: m=1 infeasible (14.9 s) / 2,3 limit / 4 optimal 200 点 (29.1 s)
                           / 5 limit / 6 optimal 300 点 (62.8 s) / 7 limit
                     直線側: m=1 optimal 50 (4.0 s) / 2..6 limit / 7 optimal 350 本 (0.8 s)
      ```
      点側 q=5 の {1:×, 2:○, 3:○, 4:○, 5:×} は K1661・K1642 と一致（m ↦ q+1−m で
      1 と 5 が対、2 と 4 が対、3 が自己対）。q=3 の点側も K1661 と一致。
      **q=7 の点側 m=4 が 29 秒で 200 点解を出す**ので、同じ実装は q=7 の m=4 では
      正しく働く（hemisystem の独立再現）。m=2 が 90 秒で落ちるのは実装の非力ではなく
      K1661 が記録した q=7 の障壁と整合する。点側 q=7 の m=1 infeasible は Thas の
      独立再現である。
      q=7 の点側 m=6 は 300 点で解け、これは 2-ovoid の補集合（BLP Corollary 5.2）の
      独立再現である。直線側 m=7 は 350 本で 0.8 秒、これは spread の補集合（(2)）の
      独立確認である。**同じ相補対（(m=1)×(m=7)）でも、点側は 15 秒で infeasible と
      判定できるのに m=7 は 90 秒で判定できない**（ソルバは補集合対称を exploit しない）。
      実務的には m > (q+1)/2 を補集合で置き換える前処理が要る、という記録でもある。

  **(6) 補集合対称と文献の整合**: (L_m) と (L_{q+1−m}) は補集合で同値。よって q=7 の
      直線側で独立なのは m=2,3,4 だけで、5 は 3、6 は 2、7 は 1 に帰着する。
      文献（BLP 2009 Table 1 の Feng–Tao 2020 による再掲）は
      q=7 で Known {1,3,4,5,7}・Unknown {2,6} であり、この対称
      （(1,7),(3,5) が対、4 が自己対、{2,6} が対）と整合する。E1(N) の言う
      「2 は自明」という反論は (4) で封じられる。
      なお点側 W(3,q)（q 奇数）では BLP Corollary 5.2 が全偶数 m の存在を与え、
      m=1 は Thas により不可能、m=q は m=1 の補集合で不可能なので、
      **q=7 の未決は m ∈ {3,5} に限られる**（文献の「3,5,7 が open」は m=7 を
      補集合で落とせる点で不正確）。

  **(7) q=9 の標的（今段で到達せず、次段へ）**: BGSR 2024 は
      "There do exist 5 disjoint Knuth ovoids, but no bigger set of disjoint ovoids"（q=9）
      と計算結果を述べている。和集合補題（BLP 2007 が "if A and B are disjoint, then
      B ∪ A is an (n+m)-ovoid" と明記）を合わせると、Q(4,9) は m = 0..10 の**全て**の
      m-ovoid を持つはずで、BLP Table 1 が q=9 で Unknown とする {2,8} も埋まる。
      しかしこれは文献に書かれておらず、本項では**まだ構成していない**。
      今段で用意したもの: GF(9)（F_3[x]/(x²+1)、体の公理を全数検査）と W(3,9) の構成
      （820 点・820 直線・各直線 10 点・各点 10 本、assert 通過）、および互いに素な
      spread を剥がす exact cover と disjoint クリーク探索。
      実測（負）: 貪欲に取った最初の spread には**互いに素な spread が存在しない**
      （残り 738 本の完全探索、73.9 秒で解なし）。ランダムな spread を 407 個集めて
      disjoint グラフのクリークを見ても最大 2 であった。つまり q=9 の 5 個の
      Knuth ovoid はランダムには出てこない特殊な族で、Knuth ovoid の構成を
      知らないと到達できない。**この標的は未達である。**

  **(8) 独立検証（別実装、別 lane）**: 他実験のモジュールを import しない自前の
      W(3,q)・Q(4,q) builder と自前の MILP 呼び出しで (5) を再現した。結果は
      **30 個の (q, side, m) すべてで status と weight が一致**（q=7 点側 m=4 は
      0.066 秒で 200 点、m=6 は 55.7 秒で 300 点、q=7 直線側 m=1 は 7.4 秒で 50 本、
      m=7 は 7.0 秒で 350 本）。さらに LP 緩和が 30 ケースすべてで feasible である
      ことも記録しており、これは (1) の ghost の実測確認である（K1658/K1660 と整合）。
      独立実装はさらに spread の全数列挙と Q(4,q) の楕円切断全数（(4)）を行い、
      q=3 で 36、q=5 で 300 という一致した個数を与えた。

  **(9) 失敗した路線（記録）**: 直線側の swap 局所探索（コスト Σ_p(d(p)−m)²、焼きなまし）は
      q=7 m=1 でも cost 24 で停滞し、存在が分かっている spread すら見つけられなかった。
      点側で観測された障壁（K1650/K1651）と同じ平坦さが直線側にもある。
      さらに直線側 m=3 は BLP が存在を保証している対象だが、HiGHS は 120 秒を
      目的 0 とランダム目的で 2 回走らせても解を出さず status=limit で終わる
      （`try_m3.py`）。**q=7 の障壁は点側固有ではなく両側に共通で、
      「解が存在する」という知識はソルバの助けにならない。**
---

# 点側と直線側は転置で別問題になる

## 1. 何が問題か

Q9.1 は「`W(3,q)` の**点集合**としての 3-ovoid」の存在問題である。同じ接続行列 `A` の
転置を取ると「各点をちょうど m 本が通る直線集合」（m-cover）という別の対象が出る。
Klein 対応で `D(W(3,q)) ≅ Q(4,q)`、自己双対は `q` 偶数のみなので、この 2 つは
`q` 奇数では**同値でない**。BLP 2009 の Question 9.3 自身が (a) `W(3,q)` と
(b) `Q(4,q)` を別々の問いとして並べている。

にもかかわらず、このプロジェクトが 10 ラウンド試した道具（階数・法 `p`・LP/SDP・
スペクトル・二重量符号・equitable partition・計数）はすべて `A` と `Aᵀ` を区別しない。
本項はその事実が**偶然の失敗ではなく構造的必然**であることを、決着済みの `q=3` で示す。

## 2. 主定理（双対対称な議論の不能性）

`W(3,3)` には 3-ovoid が存在しない（K1661: spread 横断 `4^10 = 1,048,576` の完全全列挙、
ILP、独立再帰の三者が一致）。一方、spread（10 本が 40 点を分割）の補集合は
30 本で各点をちょうど 3 回通るので、`W(3,3)` には **3-cover が存在する**。

ここで「点と直線を対等に扱う仮定だけを使う議論」で 3-ovoid の不在が示せたとする。
その議論を双対に移せば `Q(4,3)` の 3-ovoid の不在が出るが、`Q(4,3)` の 3-ovoid は
`W(3,3)` の 3-cover そのもので、存在する。矛盾。

> **Q9.1 の証明は `W(3,q)` を `Q(4,q)` から区別する情報（symplectic 極性）を必ず使う。**

この除外則は、失敗した路線を列挙するより強い。符号化を替えても、`A` と `Aᵀ` を
区別しない限り同じ壁に当たる。

## 3. 自明族と、その限界

- spread は `(L_1)` の解、その補集合は `(L_q)` の解（全 `q`、証明）。
- 「互いに素な spread を j 個合わせる」と `(L_j)` ができる——**が、この道は空である。**
  `q` 素数では `Q(4,q)` の ovoid はすべて楕円二次曲面で、2 つは必ず交わる
  （Ball–Storme–Govaerts 2006、BGSR 2024 の「`Q(4,p)` の点は ovoid に分割できない」）。
  `q=3,5,7` で完全探索により確認した（`q=7` で 29,349 ノード・176 秒、完走）。

したがって `(L_2)` や `(L_3)` は、存在するとしても spread の合併ではない非自明な対象である。

## 4. 国勢調査（両側）

| q | 側 | m=1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| 3 | 点 | × | ○ 20 | **×** | — | — | — | — |
| 3 | 直線 | ○ 10 | ○ 20 | **○ 30** | — | — | — | — |
| 5 | 点 | × | ○ 52 | ○ 78 | ○ 104 | × | — | — |
| 5 | 直線 | ○ 26 | ○ 52 | ○ 78 | ○ 104 | ○ 130 | — | — |
| 7 | 点 | × | limit | limit | ○ 200 | limit | ○ 300 | limit |
| 7 | 直線 | ○ 50 | limit | limit | limit | limit | limit | ○ 350 |

`q=3` の太字が主定理の witness である。`q=7` の点側 `m=4` が 29 秒で 200 点解を出すので、
同じ実装は `q=7` でも `m=4` では正しく働く（hemisystem の独立再現）。`m=2` が 90 秒で
落ちるのは K1661 が記録した `q=7` の障壁と整合する。

## 5. 限界

- `q=7` の `m=2,3`（直線側は `2,3,4`）は未決。ILP は 90 秒で limit、局所探索は停滞した。
- spread の交差は文献定理で、`q=3,5,7` の計算はその確認である（新発見ではない）。
- `Q(4,9)` の全 spectrum（§7 の推理）はまだ構成していない。
- Q9.1 自体は未決のままである。本項は証明戦略の除外則と両側の国勢調査を与える。
