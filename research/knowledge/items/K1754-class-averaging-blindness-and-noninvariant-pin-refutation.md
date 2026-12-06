---
id: K1754
title: "共役類上の固定点和は m だけで決まる（class-averaging 盲目）ので群を平均する議論は Q9.1 を決めない。他方、K1610/K1714 の不変 pin から不変性を落とすと命題は偽で、W(3,5) の保存 3-ovoid が明示的反例になる（その総数は q+1 = 2m に見えるので総数だけの検査は誤りを見逃す）"
kind: proposition
status: proved
topics: [geometry, verification, search-methods]
aliases:
- "the sum of fixed point counts of an m-ovoid over a conjugacy class is m|C||Fix(g)|/(q+1), independent of the shape of S"
- "class averaging is blind: no count over a conjugacy class of the automorphism group can decide existence of a 3-ovoid"
- "the non-invariant involution pin is false: the stored q=5 3-ovoid meets the fixed points of a hyperbolic involution in 6 points but not one per fixed line"
- "a total-only check cannot detect the missing invariance hypothesis in the involution pin"
relations:
- type: related
  target: K1714
  note: "K1714 が不変版の正本である: σ-不変な m-ovoid は m = (α+β)(q+1)/2 を満たすので m ∈ {0, (q+1)/2, q+1}、m=(q+1)/2 なら α+β=1 で m は奇数。本項の「|S∩Fix(g)| = q+1（m 奇数、σ-不変）」はその閉形式の即座の系（α+β=1 より |S∩Fix| = (α+β)(q+1) = q+1）であって新規ではない。補題自体の帰属は K1610 (9)。本項の新規部分は定理 A と反証 C だけである。"
- type: related
  target: K1610
  note: "K1610 (9) が「非自明な対合の V± は双曲平面、σ-不変な直線はちょうど (q+1)^2 本で各 2 固定点、パリティから a,b のちょうど一方が S に入る」を与えている。これは σ-不変な S についての主張であり、本項の反証 C はその仮定を外すと偽になることを示す。K1610 の記述自体は正しい（同項の scope は不変解に限られている）。"
- type: related
  target: K1659
  note: "K1659 は q=5 の保存 witness を固定する対合が無いこと（安定化群の位数が奇数）を検査している。本項は 650 個の非退化 2 空間の対合すべてについて同じ結論（保存された m=2 と m=3 の witness はいずれも 0 個にしか保たれない）を独立に得る。K1714 が構成した σ-不変 3-ovoid は別の物体である。"
- type: related
  target: K1746
  note: "K1746 はスペクトルが盲目であることを示した。定理 A は別種の盲目性（共役類上の固定点和は m だけで決まる）を与える。Q9.1 に対する盲目性はスペクトル（K1746）、整数算術（K1752）、対称性還元（K1610）、群平均（本項）の 4 系統になった。"
- type: related
  target: K1752
  note: "K1752 は SNF と mod p の意味で線形算術が盲目であることを示した。定理 A はそれとは独立で、S の特性ベクトルについて線形ですらない量（固定点との交わり）を群で平均しても m しか出ない、という別種の盲目性である。"
- type: related
  target: K1716
  note: "q=3 の点側全数 0/432/0 と q=5 の点側 feasible 集合 {2,3,4} は、定理 A とも反証 C とも矛盾しない（A は恒等式、C は不変でない S の実例）。本項は q=5 の実在 3-ovoid を反例の witness として使う。"
- type: related
  target: K1741
  note: "K1741 の 12 セルは g-不変解の全数探索で、K1714 の閉形式が効く場面である。本項はそこで不変性を落とさないことの注意だけを与える（新しい排除は生まない）。"
artifacts:
- path: research/experiments/w37-involution-pin-20261207/pin.py
  role: verifier
  note: "自己完結（外部依存なし、素数 q）。W(3,q) の点・直線を構成し、g=diag(-1,-1,1,1) が交代形式を保つ位数 2 の元であること、固定点が 2(q+1)、混合直線が (q+1)^2、固定点を通る直線がすべて混合であることを q=3,5,7 で assert する。保存済み q=5 m=3 witness が全 156 直線と 3 点で交わることも再検証する。"
- path: research/experiments/w37-involution-pin-20261207/class_pin.py
  role: verifier
  note: "非退化 2 次元部分空間を全数列挙し（退化なものがちょうど直線であることを assert）、個数が |Sp(4,q)|/|SL(2,q)|^2 に一致することを確認する。定理 A の両辺を実データで評価し、q=5 の m=3 で 3900 = 2*3*650、m=2 で 2600 = 2*2*650 を得る。両方が成り立つことが盲目性の実体である。"
- path: research/experiments/w37-involution-pin-20261207/invariant_pin.py
  role: verifier
  note: "各非退化 2 空間から実際の involution を行列として構成し、保存済み witness がそれを保つかを判定する。q=5 の m=2 と m=3 はどちらも 650 個の involution のどれにも保たれない。反証 C のヒストグラムと |S∩Fix| を出力する。"
- path: research/experiments/w37-involution-pin-20261207/output/pin.json
  role: data
  note: "q=3,5,7 の幾何検査。固定点 8/12/16、混合直線 16/36/64、固定点を通る直線がすべて混合であることは 3 つすべてで true。q=5 の対照（3-ovoid が全直線と 3 点で交わり |S∩Fix|=6）。"
- path: research/experiments/w37-involution-pin-20261207/output/class_pin.json
  role: data
  note: "類サイズ 650（q=5）・2450（q=7）が式と一致。定理 A の両辺は q=5 の m=3 で 3900、m=2 で 2600 でいずれも一致する（＝盲目）。q=7 の m=3 では pin を仮定した場合の 2450*8=19600 と推移側 14700 が食い違うが、この食い違いは反証 C により前提が偽なので何も排除しない。"
- path: research/experiments/w37-involution-pin-20261207/output/invariant_pin.json
  role: data
  note: "反証 C の明示データ。36 本の混合直線のうち、両端点とも S に無いものが 8 本、両方 S にあるものが 8 本、ちょうど 1 個が 20 本（ヒストグラム {0:8, 1:20, 2:8}）。|S∩Fix|=6=q+1=2m は q=5 で 2m=q+1 がたまたま成り立つためで機構ではない。"
- path: research/experiments/w3q-both-sides-spectrum-20261206/output/spectrum_q5.json
  role: data
  note: "反証 C に使う q=5 の点側 witness（m=2 が 52 点、m=3 が 78 点）。本項は座標を再検証したうえで使う。"
---

## 主張

`q` を素数冪、`G = Aut(W(3,q))`、`S` を `W(3,q)` の m-ovoid、`C` を `G` の共役類、`g ∈ C`、`P` を点集合とする。

**定理 A（class-averaging 盲目、本項の新規部分）**:

```
Σ_{g' ∈ C} |S ∩ Fix(g')| = |S| · |C| · |Fix(g)| / |P| = m |C| |Fix(g)| / (q+1).
```

右辺は `m` と群のデータだけで決まり、`S` の形にも Q9.1 の成否にも依存しない。非退化 2 空間 `U` の involution では `|Fix(g)| = 2(q+1)` なので右辺は `2m|C|`。**したがって「共役類ごとに固定点を数えて m を制約する」型の議論（Cauchy–Frobenius、群平均、指標和）はすべて盲目である。**

**系（K1714 の再導出、新規ではない）**: `S` が `g`-不変で `m` が奇数なら `|S ∩ Fix(g)| = q+1`、かつ `P(U) ⊆ S` または `P(U^⊥) ⊆ S`。K1714 の閉形式 `m = (α+β)(q+1)/2` で `m` 奇数なら `α+β = 1`（`m = (q+1)/2`）なので `|S ∩ Fix| = (α+β)(q+1) = q+1`、さらに `|S| = m(q²+1)` と両 cap の寄与から片方が丸ごと入る。補題の帰属は K1610 (9)、閉形式と系の帰属は K1714。

**命題 C（反証、本項の新規部分）**: 系から「`g`-不変」を落とすと**偽**。`W(3,5)` の保存 3-ovoid（78 点、全 156 直線とちょうど 3 点で交わる）を `g = diag(-1,-1,1,1)` で見ると、36 本の混合直線の内訳は「両端点とも `S` に無い」8 本、「両方 `S` にある」8 本、「ちょうど 1 個」20 本。

**系（記録すべき負の結果）**: 「奇数 `m` なら `2m = q+1`」は証明されていない。その自然な証明（`S` が `g`-不変でないのに `S ∩ L` を `g`-不変とみなす）は C で潰れる。**Q9.1 は依然 open。**

## 証明

**A**: `G` は点に推移的に作用し `C` は `G`-不変なので、`#{g' ∈ C : p ∈ Fix(g')}` は `p` に依らない。その値は `|C| · |Fix(g)| / |P|`。`p` を `S` の元に限って足すと `|S| · |C| · |Fix(g)| / |P|`。`|S| = m(q^2+1)`、`|P| = (q+1)(q^2+1)` を入れて `m|C||Fix(g)|/(q+1)`。

**C**: `S` が `g`-不変でないので `g(S ∩ L) ≠ S ∩ L` であり、`m = a_L + 2b_L` の「残り `q-1` 点が対になる」分解が使えない。明示データが反例（`output/invariant_pin.json`）。

## 反証のデータ

`W(3,5)`、`m = 3`、`|C| = 650`、`|Fix(g)| = 12`、`|S| = 78`:

- 36 本の混合直線の選択数ヒストグラム: `{0: 8, 1: 20, 2: 8}`。K1714 の機構（各直線ちょうど 1 個）は成立しない。
- しかし `|S ∩ Fix(g)| = 6 = q+1 = 2m`。q=5 では `2m = q+1` がたまたま成り立つので、**総数だけを見る検査は通ってしまう**。これが罠の正体である。
- 定理 A の両辺は m=3 で `3900 = 2·3·650`、m=2 で `2600 = 2·2·650` とどちらも一致する。つまり総数は何も検出しない。
- この `S` は 650 個の非退化 2 空間の対合のどれにも保たれない（0 個）。K1659 の「保存 witness を固定する対合が無い」の独立確認であり、K1714 が構成した σ-不変 3-ovoid とは別の物体である。

## 検証

- 幾何の全数（q=3,5,7）: `|Fix(g)| = 2(q+1) = 8, 12, 16`、混合直線 `(q+1)^2 = 16, 36, 64`、固定点を通る直線がすべて混合であることは 3 つすべてで true。非退化 2 空間の個数は 650（q=5）、2450（q=7）で `|Sp(4,q)|/|SL(2,q)|^2` に一致し、退化な 2 空間はちょうど直線（156、400）。
- 定理 A の数値確認: 上記のとおり q=5 の 650 個すべてで両辺が一致（m=2,3 の両方）。
- 反証 C は明示データで確認済み（上記ヒストグラム。`S` が全 156 直線とちょうど 3 点で交わることも再検証している）。
- 系（K1714 由来）の数値確認は q=5 では**できない**: 保存された m=2、m=3 はどちらも 650 個の対合のどれにも保たれない（`n_involutions_preserving_S = 0`）。K1714 が q=5 で構成した σ-不変 3-ovoid は本項のデータとは別の物体で、その存在は K1714 の artifact が持つ。

## 何が罠だったか

`|S ∩ Fix(g)|` の類上の和は、どんな m-ovoid でも `2m|C|` になる（定理 A）。したがって「総数を計算して `2m = q+1` を得る」ことはできず、必要条件を出すには 1 本ごとの機構が要る。そしてその機構（K1610 (9) / K1714）は `g`-不変性を要求する。この 2 点を混ぜると「奇数 m ⇒ `2m = q+1`」という誤った定理が出てくる。q=5 では `2m = q+1` が成り立つため数値検査も通り、さらに q=3 の全数 `0/432/0` と q=5 の `{2,3,4}` とも矛盾しない（どちらも不変版の主張と整合するため）。**数値的な一致は機構の証明ではない。**

## 帰結

- Q9.1 に対する盲目性は 4 系統になった: スペクトル（K1746）、整数算術（K1752）、対称性還元（K1610）、群平均（本項の定理 A）。
- 不変版（K1610 (9)、K1714）は引用時に「`g`-不変」を落とさないこと。落とすと本項の反証 C が示すとおり偽になる。K1714 の m ∈ {0, (q+1)/2, q+1} は**対合で不変な** m-ovoid についての主張であり、一般の m-ovoid には適用できない。
- Q9.1 は依然 open。非対称な大域議論（`G`-集合としての非対称性、Hadamard 平方の非閉性 K1751、boolean 反駁）が残る道である。
