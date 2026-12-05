---
id: K1697
title: "Singer 軌道（射影位数 25、点も直線も 16 軌道 × 25 点）での q=7 の完全な表: 点側は 2-ovoid が 4 個・4-ovoid が 6 個・1-ovoid と 3-ovoid は 0 個で、既知解と完全に一致する（orbits [3,6,9,10] は別実装の記録と同一）。ところが**直線側は 1≤m≤7 のすべてで 0 個**（補集合対称で m=5,6,7 も 0）。つまり K1692 が明示構成した 3-cover は Singer 不変ではなく、published hole である Q(4,7) の 2-ovoid はこの種の対称還元では原理的に見つからない。q=7 の 2 つの未決（点側 m=3 と直線側 m=2）は、どちらも対称還元が失敗する側で起きている"
kind: computation
status: computed
topics: [geometry, search-methods, verification]
aliases:
- Singer-invariant m-ovoid census at q=7 for both sides
- the line side has no Singer-invariant m-ovoid for any m at q=7
- point side gives 4 two-ovoids and 6 four-ovoids under the Singer group
- symmetry reduction cannot find a 2-ovoid of Q(4,7)
- the explicit 3-cover of W(3,7) is not Singer invariant
relations:
- type: verifies
  target: K1653
  note: "K1653 は位数 25 の軌道 16 個の族で 2-ovoid が各要素に 4 個、3-ovoid が 0 個と記録した。本項は同じ 16 軌道で 4 個・0 個を再現し、さらに m=4 が 6 個・m=1 が 0 個であることを加えた。K1695 の独立実装（0,4,0,6,0,4,0）とも一致する"
- type: related
  target: K1692
  note: "K1692 の 3-cover は直線側 m=3 の 3-cover だが、本項は Singer 不変な直線側 m=3 が 0 個であることを示す。よって K1692 のオブジェクトは Singer 不変ではない。K1692 のオブジェクトが存在することと本項の 0 個は矛盾しない"
- type: related
  target: K1691
  note: "K1691 が確定した 2 つの公開未決（点側 m=3 = Q9.1 と、Q(4,7) の m=2 = BLT Table 1 の q=7 の穴）に対して、本項は『Singer 型の対称還元ではどちらも解けない』という方法論的な答えを与える。直線側は全 m で 0 なので、直線側の穴は対称構成では埋まらない"
- type: related
  target: K1695
  note: "K1695 の lane は Sp(4,7) の巡回部分群 45 個を点側で全数解き、3-ovoid が 0 個と報告した。本項はその Singer 元（lane の singer.json の g）を借りて直線側も解き、点側の数値（m=2 が 4 個、m=4 が 6 個）を独立に再現した上で、直線側が全滅であることを示す"
artifacts:
- path: research/experiments/q47-two-ovoid-singer-20261205/singer_cells.py
  role: solver
  note: "本項の本体。lane の singer.json の g を読み、射影位数が 25 であること、点でも直線でも 16 軌道 × 25 であること、誘導写像が置換であることを assert。軌道の合併 C(16,j) を全数試して被覆条件を厳密に判定する。直線の像が直線であることを idx 引きで assert しているので、g が二次曲面を保つことも同時に確認される"
- path: research/experiments/q47-two-ovoid-singer-20261205/output/singer_cells_q7.json
  role: data
  note: "完全な表。point_m1 0/120、point_m2 4/1820（combos [0,4,8,11] [1,5,7,15] [2,12,13,14] [3,6,9,10]）、point_m3 0/8008、point_m4 6/12870、line_m1 0/120、line_m2 0/1820、line_m3 0/8008、line_m4 0/12870。射影位数 25、点軌道 16×25、直線軌道 16×25"
- path: research/experiments/q37-two-ovoid-verify-20261205/verify_two_ovoids.py
  role: verifier
  note: "点側 m=2 の実オブジェクト 4 個の独立検証。lane の JSON から coordinates だけを読み、自前の GF(7) と形式 B(x,y)=x0y2−x2y0+x1y3−x3y1 で 400 点 400 直線を作り直して、各 100 点が全 400 直線とちょうど 2 点で交わることを assert"
- path: research/experiments/q37-two-ovoid-verify-20261205/output/verify_two_ovoids.json
  role: data
  note: "4 個すべて {2:400}、size 100、all_are_2_ovoids = true。この 4 個が本項の校正の根拠である"
scope: "q=7・1 つの Singer 部分群 ⟨g⟩（射影位数 25）に不変な m-ovoid だけを対象にした完全計算。**Q9.1 についても Q(4,7) の m=2 についても、存在も非存在も主張しない。**0 個という結果は『その群で不変な解が無い』ことだけを意味し、非不変な解の非存在を意味しない。実際 K1692 の 3-cover は存在するが Singer 不変ではない。1 つの部分群だけを見ており、Sp(4,7) の他の部分群（K1695 は点側で 45 個を見た）は対象外。"
evidence: |
  **(1) 設定**: lane の `singer.json` の `g` を借りた。射影位数は **25**（`g^25` が
      スカラー 6 倍になることを確認）、点の軌道は **16 個すべてサイズ 25**、
      直線の軌道も **16 個すべてサイズ 25**（16·25 = 400）。誘導写像は点・直線とも
      置換であることを assert。直線の像が直線の索引に載ることを assert しているので、
      `g` が二次曲面を保つことも同時に確認される。

  **(2) 校正（これが 0 個の意味を決める）**: 同じコードで点側を回すと、既知の答えを
      再現する。
      ```
        point m=1  j=2   120 通り   0 個     (Thas: 1-ovoid 無し)
        point m=2  j=4  1820 通り   4 個     ← 既知の 2-ovoid が 4 個
        point m=3  j=6  8008 通り   0 個     ← K1653 と一致
        point m=4  j=8 12870 通り   6 個     ← 既知の hemisystem が 6 個
      ```
      m=2 の 4 個の軌道の組は
      `[0,4,8,11] [1,5,7,15] [2,12,13,14] [3,6,9,10]` で、**`[3,6,9,10]` は
      lane が独立に出力した `source: "Singer cycle order 50, orbit subset
      [3, 6, 9, 10], m=2"` と一致する**。さらに 4 個の実オブジェクトは
      `q37-two-ovoid-verify` で座標から独立に検証済み（各 100 点、全 400 直線で
      交点ちょうど 2、ヒストグラム `{2: 400}`）。m=4 の 6 個も lane の 6 個と一致。

  **(3) 直線側（新しい結果）**:
      ```
        line m=1  j=2   120 通り   0 個
        line m=2  j=4  1820 通り   0 個
        line m=3  j=6  8008 通り   0 個
        line m=4  j=8 12870 通り   0 個
      ```
      補集合は同じ群で不変なので、`m ↔ 8−m` から m=5,6,7 も 0 個。よって
      **`1 ≤ m ≤ 7` のすべてで Singer 不変な m-ovoid of `Q(4,7)` は存在しない。**
      一方で点側は m=2,4 に存在する。同じ群、同じ 16 軌道、同じコードで、
      **点側は非空・直線側は空**という完全な非対称が出る。

  **(4) これが意味すること（方法論）**: K1695 が測った通り、q=7 の完全探索は
      10⁵ core-year の桁で、実用的なレバーは対称還元しかない。本項はその対称還元が
      **直線側では全 m で失敗する**ことを示す。したがって K1691 が記録した
      published hole「`Q(4,7)` の 2-ovoid」は、Singer 型の構成では埋まらない。
      同様に Q9.1（点側 m=3）も Singer 型では 0 個で、K1653・K1695 と合わせて
      「Singer 不変な 3-ovoid は存在しない」が 3 つの独立実装で確定した。

  **(5) 副産物**: K1692 の 3-cover は直線側 m=3 の実在例だが、本項の 0 個により
      **それは Singer 不変ではない**ことが従う（存在する 3-cover が全て
      非不変という意味ではなく、Singer 不変なものが 1 つも無いという意味）。

  **(6) 途中で踏んだバグ（記録）**: 最初の実装は軌道の点索引と直線の座標タプルを
      混ぜて交点数を数えており、全セルが 0 になった。**校正（点側 m=2 が 4 個に
      なるはず）が無ければ「直線側は全滅」という誤った結論を出していた。**
      索引形に直してから表を取り直している。
---

## 命題

`q=7` の `W(3,7)` とその双対 `Q(4,7)` について、射影位数 25 の Singer 元 `g` が
生成する群に不変な m-ovoid を両側で全数決定した。点側は `m=2` が 4 個、`m=4` が
6 個、`m=1,3` が 0 個。直線側は `1 ≤ m ≤ 7` のすべてで 0 個。点側の数値は既知解
（4 個の 2-ovoid と 6 個の hemisystem）と完全に一致し、校正が効いている。

## 範囲と限界

1 つの Singer 部分群に不変な解だけを見ている。0 個は「その群で不変な解が無い」
ことだけを意味し、非不変な解の非存在を意味しない（実際 `m=3` の直線側には
K1692 の非不変な 3-cover が存在する）。Q9.1 も `Q(4,7)` の `m=2` も未決のままで、
本項はどちらについても存在・非存在を主張しない。
