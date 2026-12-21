---
id: K1692
title: "Q(4,7) の 3-ovoid を Feng–Momihara–Xiang の閉じた形から構成し、Klein 対応で W(3,7) の 3-cover に移して明示座標で得た。150 点・全 400 直線で交点 3（{3:400}）、軌道長は 48/48/24/6/24 で予測と一致、|A| = 96、補集合は 5-ovoid（{5:400}）。双対側は GF(7)⁴ の 150 本の totally isotropic 2-空間で、自前の GF(7) と形式 ⟨x,y⟩=x1y2−x2y1+x3y4−x4y3 で 400 点 400 直線を再構成して独立検証し、各 400 点がちょうど 3 本に載る（{3:400}）ことと補集合が {5:400} であることを確認した。これにより自前の q=7 両側国勢調査が limit で残していた直線側 m=3,5 が明示オブジェクトとして埋まり、同時に K1691(7) が要求する『Q9.1 探索の負の対照』が手に入った。これは Q9.1 の証拠ではない"
kind: verification
status: verified
topics: [geometry, verification, provenance]
aliases:
- explicit 3-ovoid of Q(4,7) built from the FMX closed form
- explicit 3-cover of W(3,7) with 150 lines and 3 through each point
- complement of the q=7 three-cover is a five-cover
- negative control for any Q9.1 search on the line side
- the two q=7 three-ovoid constructions are BLT Example 5 and FMX Theorem 3
- orbit lengths 48 48 24 6 24 confirm the FMX object
relations:
- type: depends_on
  target: K1691
  note: "K1691 が『Q(4,7) の 3-ovoid は BLT §8 Example 5 と Feng–Momihara–Xiang Thm 3 で出版済み』『q=7 では点側と直線側を必ず別々に検証せよ』と定めた。本項はその後半を実行して、明示オブジェクトを独立検証した記録である"
- type: supports
  target: K1663
  note: "K1663 の非自己双対性の主張を、q=7 で具体的なオブジェクトで裏づける: 直線側 m=3 は明示構成が存在する（本項）が、点側 m=3 は未決（Q9.1）。しかも W(3,7) は 400 点 400 直線で接続行列が正方形なので、転置の取り違えは次元では検出できない"
- type: related
  target: K1687
  note: "K1687 は q=9 の直線側（= Q(4,9)）を spread の合併で埋めた。本項は q=7 の直線側で、spread では作れない値 m=3,5 を外部構成で埋める。q=7 は素数なので Ball–Govaerts–Storme により互いに素な spread は 2 本も無く、K1687 の union 補題は q=7 では使えない"
- type: related
  target: K1690
  note: "K1690 は q=7 の規模で局所探索が壊れることを校正で示した。本項の 3-cover はその校正に対する『存在が既知の対照』を直線側にも与える: 同じコードを side=line で走らせて 3-cover を再発見できるかを試す形で、実装の転置バグを検出できる"
artifacts:
- path: research/experiments/q47-fmx-three-ovoid-20261205/scripts/fmx_q47.py
  role: solver
  note: "構成側。GF(49)=GF(7)[t]/(t²−3)、f = x1x2 + y⁸ − z²、400 点 400 直線、極形式が f(.+.)−f(.)−f(.) と一致することを確認、A=⟨H,σ,τ⟩ を閉じて |A|=96、各元が形式を保つことを検査。a=1, d=3, μ=3+t で S と 4 軌道の合併 M を作る。--selftest は 24/24、本走行は 42/42 assert"
- path: research/experiments/q47-fmx-three-ovoid-20261205/scripts/independent_verify.py
  role: verifier
  note: "構成側のコードと独立な検証（26/26 PASS）。GF(7)⁵ の 2-空間 140,050 個を rref で全列挙して 400 本の totally isotropic 直線を作り直し、閉じた形から A, S, M を再構成して JSON の 150 点との対称差が 0 であることを確認"
- path: research/experiments/q47-fmx-three-ovoid-20261205/output/three_ovoid.json
  role: data
  note: "Q(4,7) の 150 点と検証ヒストグラム。|M|=150、{3:400}、S=48・軌道 48/24/6/24、補集合は 5-ovoid"
- path: research/experiments/q47-fmx-three-ovoid-20261205/output/w37_dual.json
  role: data
  note: "Klein 対応で移した W(3,7) の 150 本。cover_lines は各直線の rref 基底 [u,v]（GF(7)⁴）、cover_lines_point_sets は各直線の 8 点。両リストは順序が違うが同一の 150 本族であることを本項で確認した"
- path: research/experiments/q37-three-cover-verify-20261205/verify_three_cover.py
  role: verifier
  note: "本項の独立検証。lane のコードを一切 import せず、JSON から座標だけを読み、自前の GF(7)・400 点・400 直線（等方対の張る 2-空間から列挙）を再構成。150 本が相異なり全て totally isotropic であること、各点がちょうど 3 本に載ること、補集合がちょうど 5 本であることを assert"
- path: research/experiments/q37-three-cover-verify-20261205/output/verify_three_cover.json
  role: data
  note: "検証結果。points 400、lines_of_W37 400、given_lines 150、given_lines_distinct 150、cover_histogram {3:400}、complement_histogram {5:400}、total_incidences 1200 = 3·400、point_set_list_is_same_family true"
scope: "q=7 に固有の明示オブジェクト 1 対（Q(4,7) の 3-ovoid とその双対である W(3,7) の 3-cover）の構成と検証。**Q9.1（W(3,7) の点側 m=3）については何も主張しない。**構成は出版済み（BLT §8 Example 5、FMX Thm 3）であり、本項の貢献は新規性ではなく『明示座標で存在させ、二系統で検証し、自前の国勢調査の limit を埋め、Q9.1 探索の負の対照として使える形にした』ことである。FMX の一般 q への主張、一意性・分類、BLT の原文との数値照合は行っていない。"
evidence: |
  **(1) 構成（FMX Thm 3, q=7）**: `V = F₇ × F₇ × F₄₉ × F₇`、
      `f(x1,x2,y,z) = x1x2 + y⁸ − z²`、`Q(4,7) = {⟨v⟩ : f(v)=0}`。極形式は
      `x1'y2 + x1x2' + y⁷y' + y'⁷y − 2zz'`。`GF(49) = GF(7)[t]/(t²−3)`
      （3 は mod 7 の非平方なので体）。群は
      `H = {(x1,x2,y,z) ↦ (x1β, x2/β, wy, w⁴z) : β ∈ □₇, w⁸ = 1}`（位数 24）、
      `σ: (x1,x2,y,z) ↦ (x1,x2,−y⁷,z)`、`τ: (x1,x2,y,z) ↦ (x2,x1,y,−z)` で
      `A = ⟨H,σ,τ⟩`、閉包の位数は **96**（assert）。`a=1`（`1+1 = 2 = 3²`）、
      `d=3`（`d² = 2 = a⁻²+1`）、`μ = 3+t`（`μ⁸ = −1`）として
      ```
        S = { ⟨(x1,x2,y,1)⟩ : 1 + x1x2 ∈ □₇, x1x2y ≠ 0 }
        M = S ∪ O(1,0,1,1) ∪ O(1,1,μ,0) ∪ O(1,1,0,1) ∪ O(−1,1,a·d,a)
      ```
      を作る（`O(P)` は `A`-軌道）。

  **(2) 検証（構成側、42/42 assert）**: `|M| = 150`、全て `Q(4,7)` の点、
      **全 400 直線で交点がちょうど 3（`{3: 400}`）**。内訳は
      `S = 48`、軌道 `48 / 24 / 6 / 24` で合計 `48 + 48 + 24 + 6 + 24 = 150`、
      予測 `(q−5)(q²−1)/2 = 48` と一致。`S` は単一の `A`-軌道、`M` は `A` 不変、
      **補集合は 5-ovoid（`{5: 400}`）**。

  **(3) 独立検証（構成側と別コード、26/26 PASS）**: `GF(7)⁵` の 2-空間
      140,050 個を rref で全列挙して 400 本の totally isotropic 直線を
      作り直し、閉じた形から `A, S, M` を再構成して JSON の 150 点との
      **対称差が 0** であることを確認。

  **(4) 双対化（Klein）**: 直線 `L ⊆ PG(3,7)` に Klein 座標
      `(x12,x13,x14,x23,x24,x34)`（`x_ij = u_i v_j − u_j v_i`）を与えると
      `W(3,7)` の直線は Klein 二次曲面の超平面切断 `H ∩ Q_K`
      （`H = {x12 + x34 = 0}`）の点になる。明示的な相似 `T`（`Tᵀ(3A_g)T = A_f`、
      `c = 3`）で `M` を移すと `GF(7)⁴` の 150 個の Lagrangian 2-空間になり、
      **400 個の W 点それぞれがちょうど 3 本に載る**。さらに 160,000 個の
      点-直線対すべてで双対の接続が保たれることを確認。
      注意: 相似であって等長ではない（奇数次元では判別式が `c⁵ = c` で倍される）。

  **(5) 本項の独立検証（座標だけを読む）**: `q37-three-cover-verify-20261205`
      が lane のコードを一切 import せず、`w37_dual.json` から 150 本の
      rref 基底だけを読んで、自前の `GF(7)` と形式
      `⟨x,y⟩ = x1y2 − x2y1 + x3y4 − x4y3` で 400 点・400 直線を再構成した。
      結果:
      ```
        points 400, lines_of_W37 400
        given_lines 150, given_lines_distinct 150
        all totally isotropic and orthogonal bases: True
        cover_histogram      {3: 400}   -> 3-cover
        complement_histogram {5: 400}   -> 5-cover
        total_incidences 1200 = 3 * 400
        point_set_list_is_same_family: True
      ```
      `cover_lines` と `cover_lines_point_sets` は**順序が違うが同一の 150 本族**
      である（lane の出力の並びを同一視してはいけない、という小さな注意点）。

  **(6) 何を埋めたか**: 自前の q=7 両側国勢調査は直線側 `m=3` と `m=5` を
      90 秒上限の `limit` として残していた。本項はその 2 値を明示オブジェクトで
      埋める。**ただし文献では既知**（BLT Table 1 の `Q(4,7)` 行は
      known `{1,3,4,5,7}`、unknown `{2,6}`。K1691(3)）なので、新規性は無い。

  **(7) 何の証拠でもないか**: これは `Q(4,7)` の 3-ovoid と `W(3,7)` の
      3-cover であって、**`W(3,7)` の 3-ovoid ではない**。Q9.1 の証拠として
      引用してはならない（K1691(8)）。逆に、K1691(7) が要求する
      **負の対照**としての価値がある: 今後 Q9.1 を解くコードは、
      `side=line` でこの 3-cover を再発見できなければ転置バグか実装不足を
      疑うべきで、点側の負の結果を出す前にこれを通す必要がある。
---

## 何を検証したか

Feng–Momihara–Xiang Thm 3 の閉じた形で `Q(4,7)` の 3-ovoid（150 点、全 400 直線で
交点 3）を構成し、Klein 対応で `W(3,7)` の 3-cover（150 本、各点 3 本）に移して、
座標だけを読む自前の実装で独立に再検証した。

## 範囲と限界

`Q(4,7)` の 3-ovoid と `W(3,7)` の 3-cover であって、**`W(3,7)` の 3-ovoid では
ない**。Q9.1 の証拠にはならない。構成は出版済みで新規性は無く、本項の貢献は
「明示座標で存在させ、二系統で検証し、自前の国勢調査が `limit` で残した 2 値を
埋め、Q9.1 探索の負の対照として使える形にした」ことである。
