---
id: K1687
title: "Q(4,9) の m-ovoid spectrum を明示構成で埋める: W(3,9) の互いに素な spread 4 本を MILP 連鎖で構成し、独立実装（自前 GF(9)）で 820 直線すべてが 10 点の totally isotropic PG(1,9) であること・各 spread が 820 点の分割であること・4 本が互いに素であることを検証。Union 補題で m=1,2,3,4、補集合で m=6,7,8,9 を厳密検証。m=5 だけが 5 本目の spread（pentac）を要し未構成。同じ q=9 で点側 W(3,9) は {3,7} が予想上の穴なので、両側の差は K1663 の非自己双対性の鋭い第二 witness になる"
kind: proposition
status: proved
topics: [geometry, verification, search-methods, maximum-safe]
aliases:
- four pairwise disjoint spreads of W(3,9) constructed and verified
- Q(4,9) has m-ovoids for every m except possibly 5
- union lemma gives j-covers from j disjoint spreads
- line side of W(3,9) is complete while the point side has conjectured holes
- spread packing governs Q(4,q) m-ovoids, not the point side
- pentac obstruction at q=9
- Ball-Govaerts-Storme forces the packing number to be 1 at prime q
relations:
- type: depends_on
  target: K1663
  note: "点側と直線側は q 奇数で別問題（転置で別問題になる）という主定理を前提にする。本項はその差を q=9 で数として出す: 直線側は m=1..4,6..9 を構成でき、点側は K1519 の予想で {3,7} が穴になる"
- type: depends_on
  target: K1515
  note: "q 素数のとき 2 つの spread は必ず交わる（Ball–Govaerts–Storme）ため、直線側の m-ovoid は spread packing 数で支配される。q=9 は素数でないので packing 数が 4 以上になり、これが q=9 で spectrum が埋まる理由である"
- type: related
  target: K1519
  note: "K1519 は『m-ovoid が存在するのは m 偶数、または m=(q+1)/2、または（q 偶数の）m=1』という一貫する予想と、W(3,q) に published な非存在定理が Thas の m=1 以外に無いことを記録した。本項はその予想を点側の話として尊重しつつ、直線側（= Q(4,q)）は別問題で、q=9 では実際に全 m が埋まることを示す"
artifacts:
- path: research/experiments/q9-knuth-union-20261205/geom.py
  role: source
  note: "GF(9) と W(3,9) の構成、Singer 探索。W_q9.pkl に 820 点・820 直線・接続・交代形式行列 A・Singer 多項式とその同伴行列を保存"
- path: research/experiments/q9-knuth-union-20261205/milp_spreads.py
  role: solver
  note: "spread を 1 本ずつ積む MILP 連鎖。各段で『既に選んだ spread の全直線と交わらない直線だけ』を使う。4 段目まで成功（1〜3 段目は 150 秒上限で limit だが weight 82 の実行可能解、4 段目は 114.3 秒で optimal）、5 段目は 59.2 秒で infeasible"
- path: research/experiments/q9-knuth-union-20261205/output/q9_milp_chain_chainA.json
  role: data
  note: "j=4 の 4 本の spread（各 82 本の直線番号）と各段の status/秒/ノード/weight"
- path: research/experiments/q9-knuth-union-20261205/verify_union.py
  role: verifier
  note: "本項の独立検証。lane のモジュールを import せず、自前の GF(9)（a+3b、x²=−1）を体の公理・逆元・分配則で自己検証し、A が交代かつ非退化（自前の 4x4 行列式）であることを確認した上で、820 直線すべてが 10 点・全ペアで B=0・2 点の張る射影直線と一致することを検査。さらに各 spread が 820 点の分割であること、4 本が互いに素であること、j=1..4 の和が次数 j の被覆（ヒストグラムが {j:820}）であること、補集合が次数 10−j の被覆であることを assert"
- path: research/experiments/q9-knuth-union-20261205/output/verify_union.json
  role: data
  note: "検証結果。m_values_verified = [1,2,3,4,6,7,8,9]、m_values_not_obtained = [0,5,10]（0 と 10 は自明、5 は pentac が必要）"
- path: research/experiments/q9-knuth-union-20261205/output/singer_pairs_q9.json
  role: data
  note: "lane の Singer 探索。射影位数 41、点軌道 20 個（41·20 = 820）、直線軌道 20 個、spread を作る軌道対は 1 組のみ（[1,11]）で、その族の中の最大互いに素本数は 1。よって本項の 4 本は Singer 軌道の族からは出てこない"
- path: research/experiments/q9-knuth-union-20261205/output/m5_cover.json
  role: data
  note: "m=5 の直接 exact-5 cover（W(3,9) の 410 直線が 820 点を各ちょうど 5 回覆う 0/1 系、820 変数・820 行）を HiGHS で 1800 秒解いた記録。status=1（時間上限）、verified_m_cover=false、ノード数は報告されず。よって m=5 については何も判定していない（時間切れは非存在の証拠ではない、K1747 と同じ理由）。同じ JSON の encoding 検査は全 820 点が 10-cover であること ok=true で通っており、符号化自体は正しい。"
scope: "Q(4,9) の m-ovoid（= W(3,9) の m-cover）。構成と検証は m=1,2,3,4,6,7,8,9。m=5 は未構成、m=0,10 は自明。『4 本に互いに素な 5 本目が無い』は lane の MILP の結果で、本項では再現していない。文献の 5 個の互いに素な Knuth ovoid の記述は corpus（K1663 §7）経由の引用で、今段で文献の再確認はしていない。W(3,9) の点側は未決で、本項は何も主張しない。**文献の位置づけは K1691 で確定した**（本項の作成時点では未確認だった）。BLT の唯一の表 Table 1 は `Q(4,q)` のもので、q=9 の行は known {1,3,4,5,6,7,9} / unknown {2,8}。よって (i) m=5 は hemisystem 値として文献で既知であり、本項の『m=5 未構成』は**自分の構成の穴**であって文献の穴ではない。(ii) 一方 Table 1 が unknown としている q=9 の 2 値 **m=2 と m=8 は本項の明示構成が含む**ので、そこは表を実際に埋めている。(iii) m=3 は Table 1 で known であり本項も構成済み。本項が保証するのは「明示構成が存在し、それが厳密に検証された」ことである。"
evidence: |
  記号：W(3,9) は Ω（820 点）と Λ（820 本の totally isotropic 直線、各 10 点、各点 10 本）。
  Klein 対応で Λ は Q(4,9) の点集合なので、Λ の m-cover（各点がちょうど m 本に載る）は
  Q(4,9) の m-ovoid である。

  **(1) 構成（lane の計算）**: spread を 1 本ずつ積む MILP 連鎖を 5 段走らせた。
      ```
        stage 1: limit (150.1s, nodes=73,  weight=82, feasible)
        stage 2: limit (151.0s, nodes=101, weight=82, feasible)
        stage 3: limit (150.1s, nodes=2,   weight=82, feasible)
        stage 4: optimal (114.3s, nodes=47, weight=82)
        stage 5: infeasible (59.2s)
      ```
      すなわち **互いに素な spread が 4 本**取れ、この 4 本に互いに素な 5 本目は無い。
      4 本目が optimal で weight 82 = q²+1 なので、各段の解はちょうど spread である。

  **(2) 独立検証（本項）**: `verify_union.py` は lane のモジュールを一切 import しない。
      pickle は座標を取り出す復号器としてだけ使い、以下を自前で再計算した。
      - GF(9) = F_3[x]/(x²+1)：結合・可換・分配・単位元・逆元・x²=−1 を全数自己検査。
      - lane の交代形式行列 A が **交代（A[i][i]=0、A[i][j] = −A[j][i]）かつ非退化**
        （自前の 4×4 行列式 ≠ 0）であること。
      - 820 直線すべてが **10 点・全ペアで B=0・その 2 点が張る射影直線と点集合として一致**
        （= PG(1,9) 全体）。
      - 各 spread が 82 直線で **820 点をちょうど 1 回ずつ覆う**（重なりなし）。
      - 4 本が **直線集合として互いに素**。
      すべて assert を通過した。

  **(3) Union 補題（証明 + 検証）**: 互いに素な spread は直線集合として素なので、
      j 本の和は各点をちょうど j 回覆う。よって **j-cover = Q(4,9) の j-ovoid**。
      補集合は各点をちょうど 10−j 回覆うので (10−j)-cover。実測（assert 済み）:
      ```
        j=1 → 82 本,  被覆次数ヒストグラム {1: 820}
        j=2 → 164 本, {2: 820}
        j=3 → 246 本, {3: 820}
        j=4 → 328 本, {4: 820}
        補集合 j=1 → 738 本 {9: 820}
        補集合 j=2 → 656 本 {8: 820}
        補集合 j=3 → 574 本 {7: 820}
        補集合 j=4 → 492 本 {6: 820}
      ```
      よって **Q(4,9) は m = 1,2,3,4,6,7,8,9 の m-ovoid を持つ**（明示構成 + 厳密検証）。
      m=0 と m=10 は自明。**残るのは m=5 だけ**で、これは 10−5 = 5 なので補集合でも
      自分自身になり、5 本の互いに素な spread（pentac）を必要とする。

  **(4) m=5 の位置づけ**: 5 本目は「この 4 本に対して」存在しない（stage 5 infeasible）が、
      それは 5-clique が存在しないことを意味しない（greedy 連鎖は 4 で止まりうる）。
      corpus は K1663 §7 で文献の「q=9 に互いに素な Knuth ovoid が 5 個、それ以上は無い」
      という計算を引用しており、それが正しければ m=5 も存在して **Q(4,9) の spectrum は
      0..10 の全て**になる。本項は m=5 を構成していないので、そこは主張しない。

  **(5) なぜ q=9 で埋まるのか（構造）**: q 素数では 2 つの spread が必ず交わる
      （Ball–Govaerts–Storme: Q(4,p) の ovoid は全て楕円二次曲面で、2 つは必ず交わる。
      K1663 §4 が q=3,5 で完全探索により確認）。したがって素数 q では直線側の
      m-ovoid は m ∈ {0,1,q,q+1} しか作れない。**q=9 は素数でないので packing 数が
      4 以上になり、その差がそのまま spectrum の差になる。**
      **直線側の m-ovoid 問題は spread packing 問題であって、点側の m-ovoid 問題とは
      種類が違う。** これが K1663 の非自己双対性の、q=3 より鋭い第二 witness である:
      同じ q=9 で、直線側は（m=5 を除き）埋まるのに、点側は K1519 の一貫する予想
      （存在するのは m 偶数、または m=(q+1)/2）により {3,7} が穴になる。

  **(6) 4 本は Singer 軌道ではない**: q=9 の Singer 型巡回群の射影位数は 41 で、点軌道は
      41·20 = 820。直線軌道も 20 個。spread を作る軌道対は 1 組（[1,11]）だけで、その族の
      中の最大互いに素本数は 1（lane の `singer_pairs_q9.json`、5.5 秒）。よって本項の
      4 本は Singer 構造からは出てこない。**「Singer spread を並べれば済む」という
      自然な期待は q=9 では外れる**（これは前段で立てた作業仮説の反証である）。

  **(7) 限界**: m=5 未構成。(1) の stage 5 infeasible は lane の MILP の結果で本項では
      再現していない。(4) の文献記述は corpus 経由の引用。W(3,9) の点側については
      何も主張しない。
---


# Q(4,9) は m=5 を除いて埋まる

## 1. 結果

`W(3,9)` の互いに素な spread 4 本を MILP 連鎖で構成し、**別実装で厳密に検証**した。
Union 補題から直ちに

```
Q(4,9) は m = 1,2,3,4,6,7,8,9 の m-ovoid を持つ（明示構成、被覆次数を全点で確認）
残るのは m = 5 だけ（pentac = 互いに素な spread 5 本が必要）
```

が出る。`m=0` と `m=10` は自明なので、**Q(4,9) の spectrum は m=5 を除いて完成**した。

## 2. なぜ効くのか

`W(3,q)` の直線側の m-ovoid は、Klein 対応で `Q(4,q)` の点側の m-ovoid になる。
`q` 素数では 2 つの spread が必ず交わる（Ball–Govaerts–Storme）ので、素数 `q` では
`m ∈ {0,1,q,q+1}` しか作れない。`q=9` は素数でないから packing 数が 4 以上になり、
その差がそのまま spectrum の差になる。

**つまり直線側は「spread を何本詰められるか」という packing 問題で、点側の
m-ovoid 問題とは種類が違う。** これが K1663 の非自己双対性の第二 witness である。

## 3. 外れた作業仮説

前段では「5 個の Knuth ovoid は Singer spread の族だろう」と予想して Singer 解析を
走らせたが、`q=9` の Singer 型巡回群は射影位数 41 で、spread を作る軌道対は 1 組だけ、
その族の中の最大互いに素本数は 1 だった。**Singer 構造からは出てこない。**
4 本は MILP 連鎖で取れた。

## 4. 限界

- `m=5` は未構成。「この 4 本に互いに素な 5 本目が無い」は lane の MILP の結果で、
  本項では再現していない。5-clique の非存在は意味しない。
- `m=5` の存在は corpus が引用する文献の「5 個の互いに素な Knuth ovoid」に依存する。
  今段で文献の再確認はしていない。
- `W(3,9)` の**点側**については何も主張しない。K1519 の予想では `{3,7}` が穴になる。
- **文献に対する新規性は未確定**。q=9 でどの m が既知かという表を今段で確認して
  いないので、「`m=2` と `m=8` が未解決だったところを埋めた」とは言わない。
  言えるのは「明示構成が存在し、別実装で厳密に検証された」ことだけである。
  `Q(4,9)` の `m=2` は 2 本の互いに素な spread の和なので、既知であった可能性が高い。
