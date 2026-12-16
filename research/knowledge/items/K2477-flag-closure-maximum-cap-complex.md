---
id: K2477
title: "最大 cap 複体 M の flag 閉包は Δ そのもの。M が flag ⟺ 共線グラフが well-covered（すべての極大 cap が最大）で、4 盤すべてで skel₁(M)=skel₁(Δ)・F=Δ・M は非 flag。欠陥はちょうど「最大でない極大 cap」（doily 20 個の 3-cap、GQ(2,4) 216 個の 5-cap、W(3,3) 90 個の 4-cap、H(3,4) 216 個の 5-cap + 4,320 個の 7-cap）"
kind: proposition
status: computed
topics: [geometry, verification]
aliases:
- the flag closure of the maximum-cap complex is the cap complex
- M is flag if and only if the collinearity graph is well-covered
- every maximal cap is maximum
- the defect of M is the set of maximal caps that are not maximum
- 最大 cap 複体の flag 閉包
- M が flag でない理由
relations:
- type: depends_on
  target: K1890
  note: "『2 点の捕捉 cap が全盤で 0』= すべての非共線対がある最大 cap に入る、が本項の skel₁(M)=skel₁(Δ) の内容。本項はその言い換え（flag 閉包）と、そこから出る M の flag 判定・欠陥の同定を加える"
- type: depends_on
  target: K1899
  note: "Δ が Γ の independence complex であること（cap = 独立集合）。本項は M を Δ の部分複体として見て、その flag 閉包が Δ に戻ることを使う"
- type: verifies
  target: K2034
  note: "W(3,3) の欠陥 90 個が本項の『最大でない極大 cap』と集合として一致し、Δ のファセット数 2,880+90=2,970 も一致する（独立な経路での再現であって新しい証拠ではない）"
- type: related
  target: K2476
  note: "K2476 の主張 4『M は flag でない』は結論として正しいが、根拠が『ハイパーグラフの残差複体だからグラフの clique ではない』という論証で、証明になっていなかった。本項が判定基準（極大 clique が M の面か）と欠陥の同定・証人を与えて置き換える"
- type: related
  target: K2096
  note: "K2096 は M(W(3,3)) を PL 6 多様体と判定する。本項は M が flag でないことを示すので、Δ に対する頂点リンク還元（flag 性に依存する）は M には使えない。両立する"
artifacts:
- path: research/experiments/w3q-flag-closure-20261216/run.py
  role: solver
  note: "skel₁(M) の構成、Bron-Kerbosch による極大 clique 列挙、flag 閉包 F の構成、欠陥の同定、mod 2 Betti。levels[k] はサイズ k+1 の面（links.group_by_size）"
- path: research/experiments/w3q-flag-closure-20261216/test_flag.py
  role: verifier
  note: "14 tests。Bron-Kerbosch を総当たりと 60 個の乱グラフで照合、4 周期・K5 の手計算、levels の添字（levels[1] が辺）を pin、4 盤の census、証人が Δ の面で M の面でないこと、F と Δ の Betti 一致、M の CP³ Betti（外部ゲート）"
- path: research/experiments/w3q-flag-closure-20261216/mutate.py
  role: verifier
  note: "9 種の mutation（levels 添字・欠陥を空に・is_maximal_cap を常に真・極大 clique を空に・F=M・M_is_flag を真に・最大 cap の検査を偽に・F の面数を M から・M の Betti を Δ から）を別 module で再実行し、すべて少なくとも 1 テストを落とすことを確認。当初の 2 種（M の skel を Δ のものに差し替える／最大 cap は極大 clique と仮定する）は、前者は 4 盤で仮定そのものが成り立つため後者は命題として常に真なので **equivalent mutant** であり、テストの穴ではない。挙動を変える変異に差し替え、その 2 つは構造的な検査として README に記録した"
- path: research/experiments/w3q-flag-closure-20261216/output/flagclosure.json
  role: data
  note: "4 盤の census（面数・辺数・極大 clique 数・欠陥のサイズ別個数・sandwich の検査・Betti）。再実行で byte 一致"
- path: research/experiments/w3q-flag-closure-20261216/mutation.log
  role: verifier
  note: "mutation 8 種の判定と落ちたテスト名"
- path: research/experiments/w3q-flag-closure-20261216/output/oc-muse.txt
  role: data
  note: "muse-ember-1.1-free の監査。C1–C3 を正しいと判定し、C4 の仮定が本質的であることを C₆ の反例で示した（本項はその反例を独立に再計算してテストにした）。doily の欠陥 20 個を K₆ の三角形 duad と同定し、well-covered という用語も与えた"
- path: research/experiments/w3q-flag-closure-20261216/output/oc-deepseek.txt
  role: data
  note: "deepseek-v4.1-flash-free の監査。C1–C4 を正しいと判定し、被覆仮定が thick GQ では冗長であること（捕捉 2-cap が無ければ各点は最大 cap に入る）を指摘した。doily の 20 個をやはり K₆ の三角形と同定し、仮定を落としたときの抽象反例（三角形 + 孤立辺）も与えた"
- path: research/experiments/w3q-flag-closure-20261216/brief.md
  role: proof
  note: "監査に投げた 4 主張と測定値（そのまま両モデルに渡した本文）"
---

# 設定

盤の点集合 `P`、共線関係、cap（どの 2 点も共線でない集合）をとる。`Δ` は cap の
単体複体、`MAX` はサイズ `alpha` の cap（**最大** cap）全体、`M` は `MAX` が生成する
`Δ` の部分複体。**極大** cap は包含について極大な cap で、最大とは限らない。

複体は `levels[k]` がサイズ `k+1` の面、という約束で持つ（`links.group_by_size`）。
したがって 1-骨格の辺は `levels[1]` であって `levels[2]`（三角形）ではない。本項の
実装は最初この添字を取り違えて「M の 1-骨格」として三角形のグラフを使い、矛盾した
数値を出した。`test_skeleton_takes_edges_from_level_1` がその取り違えを pin する。

# 命題 1（sandwich）

`F := clique(skel_1(M))` とおくと `M ⊆ F ⊆ Δ` で、`F` は flag 複体。

**証明.** `MAX` の元は cap だから、その 2 点は共線でない。よって `skel_1(M)` の辺は
非共線対で、`skel_1(M)` の clique は pairwise 非共線、すなわち cap、すなわち `Δ` の面。
ゆえに `F ⊆ Δ`。`M` の面は自分自身の 1-骨格の clique だから `M ⊆ F`。`F` は clique
複体だから定義により flag。∎

# 命題 2（flag 閉包）

`Δ` は flag（cap は「すべての 2 点が非共線」で定義されるので、`Δ = clique(skel_1(Δ))`）。
`skel_1(clique(G)) = G` だから

    F = Δ  ⟺  skel_1(M) = skel_1(Δ).

`skel_1(M)` の辺は「ある最大 cap に入る非共線対」、`skel_1(Δ)` の辺は「すべての非共線対」
なので、両者の一致は**サイズ 2 の捕捉 cap が存在しない**ことと同値（捕捉 = どの最大 cap
にも入らない）。∎

**注意（被覆仮定は thick GQ では冗長）。** 「すべての点がある最大 cap に入る」という
仮定は、上の同値から出る。thick GQ では各点に非共線な相手が `s²t > 0` 個あるので、捕捉
2-cap が無ければその点はある最大 cap に入る（`deepseek-v4.1-flash-free` の指摘）。thin な
場合はその限りでないので、定理 4 では仮定として明記する。

# 命題 3（極大 clique は極大 cap）

`skel_1(M) = skel_1(Δ)` なら `skel_1(M)` の極大 clique はちょうど盤の極大 cap。

**証明.** `skel_1(M)` の極大 clique `C` は cap。`C` が極大 cap でないと `C ⊊ C'`（cap）
で、`skel_1(M) = skel_1(Δ)` より `C'` の 2 点も辺、つまり `C'` は clique で `C` の極大性に
反する。逆に極大 cap `C` はその 2 点が非共線だから clique、しかも極大。∎

# 定理 4（M が flag である条件）

`skel_1(M) = skel_1(Δ)` の下で、次は同値:

1. `M` は flag（`M = F`）、
2. `M = Δ`、
3. `Δ` は pure（すべての極大面がサイズ `alpha`）、
4. すべての極大 cap が最大 cap、
5. 共線グラフが **well-covered**（すべての極大独立集合が同じサイズ）.

**証明.** `M` の極大面は `MAX` の元で、`MAX` の相異なる元は同じサイズだから包含しない。
`Δ` の極大面は極大 cap。命題 2 より `F = Δ`。`M` が flag とは `M = clique(skel_1(M)) = F`
だから (1) ⟺ (2) ⟺ (3) ⟺ (4)。(3) ⟺ (5) は cap = 独立集合だから定義の言い換え。∎

仮定を落とすと **「(4) ⟹ M は flag」は無条件に成り立つ**（(4) なら `Δ` は `MAX` が生成
するので `M = Δ` で、`Δ` は flag）が、**逆向きは成り立たない**。反例は 6 点の共線グラフ
`C_6`: cap = 独立集合、`alpha = 3`、最大 cap は `{0,2,4}` と `{1,3,5}` の 2 個だけなので
`M` は 2 枚の三角形で flag。ところが `{0,3}` は極大 cap（他のどの点も `0` か `3` に隣接）
で最大でなく、しかも捕捉 2-cap なので `skel_1(M) ≠ skel_1(Δ)`。この反例は本項の実装で
再計算して確認した（`test_hypothesis_is_essential_c6`）。

# 4 盤の計算

`skel_1(M) = skel_1(Δ)`、`F = Δ`、`M` は flag でない。欠陥（`skel_1(M)` の極大 clique で
`M` の面でないもの）は命題 3・定理 4 により「最大でない極大 cap」と一致する。

| 盤 | `alpha` | 最大 cap | `\|M\|` | `\|Δ\|` | 極大 clique | 欠陥 |
|:--|--:|--:|--:|--:|--:|:--|
| doily | 5 | 6 | 171 | 191 | 26 | 20 個の 3-cap |
| `GQ(2,4)` | 6 | 72 | 2,547 | 2,763 | 288 | 216 個の 5-cap |
| `W(3,3)` | 7 | 2,880 | 39,964 | 40,054 | 2,970 | 90 個の 4-cap |
| `H(3,4)` | 9 | 200 | 71,885 | 102,125 | 4,736 | 216 個の 5-cap + 4,320 個の 7-cap |

証人（最小サイズ・最小ビット列）は doily `[0,1,5]`、`GQ(2,4)` `[0,4,8,10,12]`、
`W(3,3)` `[0,4,5,6]`、`H(3,4)` `[2,5,11,16,17]`。

**閉包はホモロジー的に無害ではない。** mod 2 Betti は `F` と `Δ` で全盤一致し、`M` とは
全盤で異なる（`W(3,3)` の `M` が `[1,0,1,0,1,0,1]` = `CP³`、`Δ` が `[1,0,0,89,1,0,1]`）。
つまり 90 個の 4-cap を足すだけで `CP³` の Betti が消える。

# 用語について

- 定理 4 の条件 5 は Plummer (1970) の **well-covered** である。本項の 4 盤はいずれも
  well-covered でない、と言い換えられる。
- **doily の欠陥は文字 3 個の三角形。** duad 模型（点 = `K_6` の辺 `{i,j}`、共線 = 交わらない）
  で、`{ab,ac,bc}` は pairwise 交わるので cap、しかも極大（`ab` と交わる新しい duad が
  `a` を含まないなら `ac` から `c`、`bc` から `b` を取り `bc` 自身になる）。star 最大 cap
  はすべての辺が 1 文字を共有するので、これは入らない。よって文字 3 個の三角形
  `C(6,3) = 20` 個がちょうど欠陥で、計算の 20 と一致する。∎（この同定は
  `muse-ember-1.1-free` と `deepseek-v4.1-flash-free` が独立に同じ答えを出した）
- **最大 cap を ovoid と呼んではいけない。** ovoid は `alpha = st+1` のときの名称で、
  `GQ(2,4)` は `6 < 9`、`W(3,3)` は `7 < 10` なので、ここでの最大 cap は最大な
  partial ovoid である（語の混同は `muse-ember-1.1-free` の指摘）。
- 「`MAX` が 2-Helly」という言い方をしてはならない。Helly 性は族 `MAX` に対する性質だが、
  本項の条件は「**任意の cap** について、その 2 点ずつがある `MAX` の元に入るなら、その
  cap がある `MAX` の元に入る」という cap 側の性質で、別物（両モデルが独立に指摘）。
  doily の 6 個の star は 2 個ずつ交わるが 3 個の共通部分は空で、それでも
  `skel_1(M) = skel_1(Δ)` が成り立つ。

# 限界

- 定理 4 の一般命題は証明だが、**4 盤の値は有限計算**であり、`skel_1(M) = skel_1(Δ)` を
  4 盤で測ったことに依存する。無条件の一般論ではない（`C_6` が反例）。
- 欠陥の「幾何学的な正体」は doily でしか分かっていない。duad 模型での 20 個の三角形は
  上の注意で証明したが、`GQ(2,4)`・`W(3,3)`・`H(3,4)` の欠陥（216 / 90 / 216+4,320）が
  何を意味するかは未同定。個数と「極大 cap である」ことだけが計算で確定している。
- `W(3,4)`（2.49M 面）は未計算。`H(3,9)` など他の盤も未計算。
- 命題 1–3 は一般の点グラフで成り立つが、定理 4 の (2) ⟺ (4) は `Δ` の極大面 = 極大 cap
  という性質を使う。一般のグラフでは「極大独立集合」で同語反復になる。
