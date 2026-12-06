---
id: K1729
title: "『Q(4,q) は m = 1..q の全ての m-ovoid を持つ』という完成予想を立てる。双対によりこれは『W(3,q) は全ての m で m-cover を持つ』と同値で、q = 2,3,4,5,7,9 の 6 値で検証済み（q=7 の m=2,6 は K1717、q=9 の m=2,8 は K1687、q=4 は K1688 の even-q 項目）。BLT Table 1 自身は q=7 に {2,6}・q=9 に {2,8} の穴を持っていたので、この予想は公開表が『穴がある』と記録した場所に穴が無いと主張する。点側は完成しない（奇数 q では BLT §9 の {偶数 m} ∪ {(q+1)/2} に絞られる）ので、完成するのは cover 側 = Q 側だけである。素数 q では互いに素な spread が 2 本も取れないので K1687 の spread 合併構成は m ∈ {0,1,q,q+1} しか出せず、残りは非二部 H を持つ非 spread 型オブジェクトを必要とする"
kind: question
status: open
topics: [geometry, search-methods]
aliases:
- the Q(4,q) m-ovoid spectrum is conjecturally complete for every q
- every W(3,q) has an m-cover for every m
- the completed Bamberg-Law-Penttila table has no holes for q at most 9
- the point side and the cover side are not symmetric
- disjoint spreads cannot reach m=2 at prime q
relations:
- type: related
  target: K1717
  note: "K1717 が q=7 の直線側 m=2,6 を明示構成し、双対辞書により Q(4,7) の 2-ovoid・6-ovoid の存在を与えた。本項の完成予想の q=7 の根拠がそれである。同時に K1717 の負の校正（直線側 m=3 も timeout）が、この予想の残りの値を MIP で埋めるのが難しいことを示している"
- type: related
  target: K1716
  note: "K1716 が q=2,3,5 の両側スペクトルを exact に決め、直線側が全 m・点側が BLT 予想どおりになることを示した。本項の完成予想はその『直線側だけが完成する』という観察を q について一般化したものである"
- type: related
  target: K1687
  note: "K1687 は Q(4,9) を 4 本の互いに素な spread の合併と補集合で埋め、未構成は m=5 だけとした（K1691 により m=5 は hemisystem として既知）。この構成は k 本の互いに素な spread から k-ovoid を作るので、spread が十分にあれば完成する。q=9 は素数でないので 4 本取れるが、素数 q では 2 本も取れない"
- type: related
  target: K1692
  note: "K1692 が q=7 の直線側 m=3,5 を明示構成した。本項の完成予想の q=7 の m=3,5 の根拠であり、同時に『素数 q でも非 spread 型の cover は存在する』ことの実例である"
- type: related
  target: K1691
  note: "K1691 は BLT Table 1 が Q(4,q) の m-ovoid の表であることを確定し、q=7 は既知 {1,3,4,5,7}・未決 {2,6}、q=9 は既知 {1,3,4,5,6,7,9}・未決 {2,8} と記録した。本項はその未決 4 値がすべて実現済み（q=7 は K1717、q=9 は K1687）であることを前提に、穴が常に無いという予想を立てる"
- type: related
  target: K1688
  note: "同じ id を持つ項目が 2 つあるのでファイル名で特定する: research/knowledge/items/K1688-even-q-census-refutes-conjecture.md。その項目は q=4 で点側と直線側が全 m で一致し m=0..5 の全てが存在することを示し、q=8 は m=2..7 が未決とした。本項の完成予想の q=4 の根拠と、q=8 が次の未検証値であることの根拠がそこにある"
- type: related
  target: K1708
  note: "K1708 は q=7 の Singer 不変 census が直線側 m=1,4,7 で非零・m=2,3,5,6 で零になることを示した。本項の予想では m=2,3,5,6 も存在するので、それらは全て対称還元の外側にある。K1692 (m=3) と K1717 (m=2,6) が実際に外側で見つかっている"
artifacts:
- path: research/experiments/w3q-both-sides-spectrum-20261206/spectrum_mip.py
  role: solver
  note: "本項の予想を q=2,3,5 で検証した実装。q を引数に取り、GQ(q,q) を assert してから Nx = m·1 を HiGHS で解く。点側と直線側を同じ行列の別の辺として扱う"
- path: research/experiments/w3q-both-sides-spectrum-20261206/output/spectrum_q2.json
  role: data
  note: "q=2 の両側。m=1,2 がすべて optimal（5/10）。W(3,2) ≅ Q(4,2) なので両側一致が必須で、予想の最小の検証値"
- path: research/experiments/w3q-both-sides-spectrum-20261206/output/spectrum_q3.json
  role: data
  note: "q=3 の両側。直線側 m=1,2,3 がすべて optimal（10/20/30 本）なので Q(4,3) のスペクトルは完成"
- path: research/experiments/w3q-both-sides-spectrum-20261206/output/spectrum_q5.json
  role: data
  note: "q=5 の両側。直線側 m=1..5 がすべて optimal（26/52/78/104/130 本）なので Q(4,5) のスペクトルは完成"
- path: research/experiments/w3q-both-sides-spectrum-20261206/output/spectrum_q7_line_m2.json
  role: data
  note: "q=7 の直線側 m=2（100 本、{2:400}）。これと補集合で Q(4,7) の m=2,6 が埋まる"
scope: "予想であって定理ではない。検証済みは q = 2,3,4,5,7,9 の 6 値だけで、**q=8（m=2..7 が未決）、q ≥ 11、および全ての q にわたる証明は無い。**逆向きの主張（点側も完成する）は誤りで、奇数 q の点側は BLT §9 の {偶数 m} ∪ {(q+1)/2} に絞られる（q=3,5 で exact に一致、q=7 は m=3,5 が未決 = Q9.1）。双対辞書 m-cover of W(3,q) = m-ovoid of Q(4,q) は古典的で、本項の新規性は『完成』という主張の形と 6 値の検証にある。文献でこの完成が既に知られているかは offline では確認できない。"
evidence: |
  **(1) 主張**: 全ての素数冪 q と全ての m ∈ {0,1,...,q+1} について Q(4,q) は
      m-ovoid を持つ。m=0 と m=q+1 は自明なので本質は 1 ≤ m ≤ q。

  **(2) 同値な形**: W(3,q) と Q(4,q) は互いに双対な GQ なので m-cover of W(3,q)
      = m-ovoid of Q(4,q)（K1692 が m=3 で実物を両方向に検証）。よって主張は
      「W(3,q) は全ての m で m-cover を持つ」と同値。

  **(3) 検証済みの値**:

  | q | Q(4,q) の完成 | 根拠 |
  |---|---|---|
  | 2 | m=1,2 | K1716 の走行（自己双対なので両側一致）|
  | 3 | m=1,2,3 | K1716 の走行（直線側が全 m）|
  | 4 | m=1..4 | K1688 (even-q census) の項目（m=0..5 を確認、m=5 は全体で自明）|
  | 5 | m=1..5 | K1716 の走行（直線側が全 m）|
  | 7 | m=1..7 | m=1,7 は spread と補集合、m=3,5 は K1692、m=4 は K1708 の census、m=2,6 は K1717 |
  | 9 | m=1..9 | K1687（spread 4 本）と K1691（m=5 は hemisystem）|

  **(4) 公開表との関係**: BLT Table 1 はこの問いの公開された要約であり、q=7 に
      `{2,6}`、q=9 に `{2,8}` の穴を記録していた（K1691）。上の表はその 4 値を
      全て埋めるので、**q ≤ 9 では穴が無い**。予想は「穴は常に無い」と主張する。

  **(5) なぜ自明でないか**: 一番簡単な構成は「互いに素な spread の合併」で、
      k 本から k-cover が出る（K1687 が q=9 で使った筋）。q=9=3² は平方なので
      4 本取れるが、素数 q では Ball–Govaerts–Storme により 2 本も取れない
      （K1692 の記録）。この帰結は q=3（spread 36 個）と q=5（300 個）で全数確認済みで、
      どちらも互いに素な 2 本が存在しない（K1716 (7)）。よって素数 q ではこの構成は
      m ∈ {0,1,q,q+1} しか出さず、
      残りは非 spread 型で作るしかない。実在する q=3,5,7 の 2-cover は導出グラフ H が
      **非二部**で、H の二部性が 2 本の互いに素な spread への分解と同値なので、
      これらは確かに非 spread 型である（K1716, K1717）。

  **(6) 次の検証値**: q=8（585 点、m=2..7 が未決、K1688 の even-q 項目）、
      q=11 以上。q=7 の m=3 で MIP が 2400 秒 timeout し、存在が既知の直線側 m=3
      でも 900 秒 timeout した（K1717 の負の校正）ので、残りの値を機械で埋めるのは
      現行実装では難しい。
---

## 何を主張しているか

`Q(4,q)` は `m = 1..q` の全ての `m-ovoid` を持つ、という予想。`m-cover of W(3,q)` と
`m-ovoid of Q(4,q)` が双対で同値なので、「`W(3,q)` は全ての m で m-cover を持つ」と
同じことである。q = 2,3,4,5,7,9 の 6 値で検証済み。

## なぜこれが予想であって定理でないか

一般の q に対する構成が無い。最も簡単な構成は互いに素な spread の合併で k 本から
k-cover が出るが、素数 q では 2 本も取れないので m ∈ {0,1,q,q+1} しか出ない。
q=3,5,7 の 2-cover は実際に非 spread 型（導出グラフ H が非二部）で、この構成の外側に
ある。なぜ素数 q でも存在するのかは分かっていない。

## 範囲と限界

予想であって定理ではない。q=8（m=2..7）、q ≥ 11、全 q の証明は無い。逆（点側も
完成する）は誤りで、奇数 q の点側は BLT §9 の `{偶数 m} ∪ {(q+1)/2}` に絞られる。
q=7 の点側 m=3 は Q9.1 そのもので未決。文献でこの完成が既知かは offline では
確認できない。
