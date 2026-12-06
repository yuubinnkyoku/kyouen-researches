---
id: K1754
title: "共役類上の固定点和は m だけで決まる（class-averaging 盲目）ので群を平均する議論は Q9.1 を決めない。不変な S に対する非退化 2 空間の pin は |S∩Fix|=q+1 と P(V_±) の全包含を強制するが、不変性を落とすと偽で W(3,5) の実在 3-ovoid が明示的反例になる（奇数 m ⇒ 2m=q+1 という自然な推論は不成立）"
kind: proposition
status: proved
topics: [geometry, verification, search-methods]
aliases:
- "the sum of fixed point counts of an m-ovoid over a conjugacy class is m|C||Fix(g)|/(q+1), independent of S"
- "class averaging is blind: no Cauchy-Frobenius count over the automorphism group can decide existence of a 3-ovoid"
- "the invariant pin: a g-invariant odd m-ovoid contains a whole nondegenerate plane P(U)"
- "the non-invariant pin is false: the q=5 3-ovoid meets the fixed points of a hyperbolic involution in 6 points but not one per fixed line"
- "odd m implies 2m = q+1 is not proved and the natural proof fails"
relations:
- type: generalizes
  target: K1610
  note: "K1610 §6.1 は q=7、m=3、対合 σ について「σ-不変な直線は 64 本で各 2 固定点、パリティから S は P(V_+) か P(V_-) を丸ごと含む」と述べている。本項の定理 B はこれを任意の奇素数冪 q と任意の奇数 m に広げ、固定点集合との交わりの個数 |S∩Fix|=q+1 まで与える。K1610 の記述は不変性を仮定した文脈（対称性還元のセル）では正しく、本項はその仮定を明示する。"
- type: related
  target: K1746
  note: "K1746 はスペクトルが盲目であることを示した。本項の定理 A は別の盲目性（群の共役類上の固定点和は m だけで決まる）を与える。したがって Q9.1 に対する盲目性はスペクトル（K1746）、整数算術（K1752）、対称性還元（K1610）、群平均（本項）の 4 系統になった。"
- type: related
  target: K1752
  note: "K1752 は SNF と mod p の意味で線形算術が盲目であることを示した。定理 A はそれとは独立で、S の特性ベクトルについて線形ですらない量（固定点との交わり）を群で平均しても m しか出ない、という別種の盲目性である。"
- type: related
  target: K1716
  note: "q=3 の点側全数 0/432/0 と q=5 の点側 feasible 集合 {2,3,4} は、本項の定理 B とも反証 C とも矛盾しない（B は不変な S についてのみ語り、C は不変でない S の実例を与える）。q=5 で実在する 3-ovoid は反証 C の witness そのものである。"
- type: related
  target: K1741
  note: "K1741 の 12 セルは g-不変解の全数探索なので、定理 B の仮定が成り立つ場面である。B は「奇数 m の不変解は P(U) を丸ごと含む」という枝刈り条件を与えるが、各セルは既に 0 で尽きているので新しい排除は生まない。"
artifacts:
- path: research/experiments/w37-involution-pin-20261207/pin.py
  role: verifier
  note: "自己完結（外部依存なし、素数 q）。W(3,q) の点・直線を構成し、g=diag(-1,-1,1,1) が交代形式を保つ位数 2 の元であること、固定点が 2(q+1)、混合直線が (q+1)^2、固定点を通る直線がすべて混合であることを q=3,5,7 で assert する。保存済み q=5 m=3 witness が全 156 直線と 3 点で交わることも再検証する。"
- path: research/experiments/w37-involution-pin-20261207/class_pin.py
  role: verifier
  note: "非退化 2 次元部分空間を全数列挙し（退化なものがちょうど直線であることを assert）、個数が |Sp(4,q)|/|SL(2,q)|^2 に一致することを確認する。定理 A の両辺を実データで評価し、q=5 の m=3 で 3900 = 2*3*650、m=2 で 2600 = 2*2*650 を得る。両方が成り立つことが盲目性の実体である。"
- path: research/experiments/w37-involution-pin-20261207/invariant_pin.py
  role: verifier
  note: "各非退化 2 空間から実際の involution を行列として構成し、保存済み witness がそれを保つかを判定する。q=5 の m=2 と m=3 はどちらも 650 個の involution のどれにも保たれない（0 個）ので定理 B はここでは数値的に検査できない。反証 C のヒストグラムと |S∩Fix| を出力する。"
- path: research/experiments/w37-involution-pin-20261207/output/pin.json
  role: data
  note: "q=3,5,7 の幾何検査。固定点 8/12/16、混合直線 16/36/64、固定点を通る直線がすべて混合であることは 3 つすべてで true。q=5 の正の対照（3-ovoid が全直線と 3 点で交わり |S∩Fix|=6）。"
- path: research/experiments/w37-involution-pin-20261207/output/class_pin.json
  role: data
  note: "類サイズ 650（q=5）・2450（q=7）が式と一致。定理 A の両辺は q=5 の m=3 で 3900、m=2 で 2600 でいずれも一致する（＝盲目）。q=7 の m=3 では pin を仮定した場合の 2450*8=19600 と推移側 14700 が食い違うが、この食い違いは反証 C により前提が偽なので何も排除しない。"
- path: research/experiments/w37-involution-pin-20261207/output/invariant_pin.json
  role: data
  note: "反証 C の明示データ。36 本の混合直線のうち、両端点とも S に無いものが 8 本、両方 S にあるものが 8 本、ちょうど 1 個が 20 本（ヒストグラム {0:8, 1:20, 2:8}）。|S∩Fix|=6=q+1=2m は q=5 で 2m=q+1 がたまたま成り立つためで機構ではない。"
- path: research/experiments/w3q-both-sides-spectrum-20261206/output/spectrum_q5.json
  role: data
  note: "反証 C と正の対照に使う q=5 の点側 witness（m=2 が 52 点、m=3 が 78 点）。本項は座標を再検証したうえで使う。"
---

## 主張

`q` を素数冪、`G = Aut(W(3,q))`、`S` を `W(3,q)` の m-ovoid、`C` を `G` の共役類、`g ∈ C`、`P` を点集合とする。

**定理 A（class-averaging 盲目）**:

```
Σ_{g' ∈ C} |S ∩ Fix(g')| = |S| · |C| · |Fix(g)| / |P| = m |C| |Fix(g)| / (q+1).
```

右辺は `m` と群のデータだけで決まり、`S` の形にも Q9.1 の成否にも依存しない。非退化 2 空間 `U` の involution では `|Fix(g)| = 2(q+1)` なので右辺は `2m|C|`。**したがって「共役類ごとに固定点を数えて m を制約する」型の議論（Cauchy–Frobenius、群平均、指標和）はすべて盲目である。**

**定理 B（不変 pin）**: `S` がさらに `g`-不変で `m` が奇数、`g = g_U`（非退化 2 次元 `U` 上 `-1`、`U^⊥` 上 `+1`）なら

```
|S ∩ Fix(g)| = q + 1,   かつ  P(U) ⊆ S かつ S ∩ P(U^⊥) = ∅（またはその鏡像）.
```

**命題 C（反証）**: 定理 B から「`g`-不変」を落とすと**偽**。`W(3,5)` の実在 3-ovoid（78 点、全 156 直線とちょうど 3 点で交わる）を `g = diag(-1,-1,1,1)` で見ると、36 本の混合直線の内訳は「両端点とも `S` に無い」8 本、「両方 `S` にある」8 本、「ちょうど 1 個」20 本。

**系（記録すべき負の結果）**: 「奇数 `m` なら `2m = q+1`」は証明されていない。自然な証明（`S` が `g`-不変でないのに `S ∩ L` を `g`-不変とみなす）は C で潰れる。**Q9.1 は依然 open。**

## 証明

**A**: `G` は点に推移的に作用し `C` は `G`-不変なので、`#{g' ∈ C : p ∈ Fix(g')}` は `p` に依らない。その値は `|C| · |Fix(g)| / |P|`。`p` を `S` の元に限って足すと `|S| · |C| · |Fix(g)| / |P|`。`|S| = m(q^2+1)`、`|P| = (q+1)(q^2+1)` を入れて `m|C||Fix(g)|/(q+1)`。

**B**: `S` が `g`-不変なら、`g`-不変な直線 `L` に対して `S ∩ L` も `g`-不変。混合直線 `L = ⟨a,b⟩`（`a ∈ P(U)`、`b ∈ P(U^⊥)`）は `g`-不変で、`L` 上の固定点はちょうど `a, b`、残り `q-1` 点は `p + t b ↔ p - t b` で `(q-1)/2` 対（`q` 奇数だから `t ≠ -t`）。よって `m = a_L + 2b_L`、`a_L = |S ∩ {a,b}| ≤ 2`。`m` 奇数より `a_L` 奇数、したがって `a_L = 1`：**各混合直線はちょうど 1 個の固定点を `S` に持つ**。

混合直線は `(p,r)` の対と 1 対 1 で `(q+1)^2` 本。固定点 `p` を通る直線はすべて混合である（線形補題: `p = ⟨u⟩`、`u ∈ U` に対し `u^⊥ = ⟨u⟩ ⊕ U^⊥`、よって `⟨u,x⟩` が等方なら `x = αu + w`、`w ∈ U^⊥`、直線は `⟨u,w⟩`）。各固定点は `q+1` 本の混合直線を通るので

```
(q+1)^2 = (q+1) · |S ∩ Fix(g)|,  すなわち |S ∩ Fix(g)| = q+1.
```

さらに `a ∈ S ∩ P(U)` とすると、任意の `b ∈ P(U^⊥)` に対して直線 `⟨a,b⟩` は混合で `a_L = 1` だから `b ∉ S`。よって `S ∩ P(U^⊥) = ∅`、したがって `|S ∩ P(U)| = q+1 = |P(U)|`、すなわち `P(U) ⊆ S`。

**C**: `S` が `g`-不変でないので `g(S ∩ L) ≠ S ∩ L` であり、`m = a_L + 2b_L` の「対」の分解が使えない。明示データが反例（`output/invariant_pin.json`）。

## 反証のデータ

`W(3,5)`、`m = 3`、`|C| = 650`、`|Fix(g)| = 12`、`|S| = 78`:

- 36 本の混合直線の選択数ヒストグラム: `{0: 8, 1: 20, 2: 8}`。定理 B の機構（各直線ちょうど 1 個）は成立しない。
- しかし `|S ∩ Fix(g)| = 6 = q+1 = 2m`。q=5 では `2m = q+1` がたまたま成り立つので、**総数だけを見る検査は通ってしまう**。これが罠の正体である。
- 定理 A の両辺は m=3 で `3900 = 2·3·650`、m=2 で `2600 = 2·2·650` とどちらも一致する。つまり総数は何も検出しない。

## 検証

- 幾何の全数（q=3,5,7）: `|Fix(g)| = 2(q+1) = 8, 12, 16`、混合直線 `(q+1)^2 = 16, 36, 64`、固定点を通る直線がすべて混合であることは 3 つすべてで true。非退化 2 空間の個数は 650（q=5）、2450（q=7）で `|Sp(4,q)|/|SL(2,q)|^2` に一致し、退化な 2 空間はちょうど直線（156、400）。
- 定理 A の数値確認: 上記のとおり q=5 の 650 個すべてで両辺が一致（m=2,3 の両方）。
- 定理 B の数値確認は**できていない**: 保存済みの q=5 の m=2、m=3 はどちらも 650 個の involution のどれにも保たれない（`n_involutions_preserving_S = 0`）。B は証明のみで、独立な導出としては K1610 §6.1 の q=7、m=3 の記述がある。
- 反証 C は明示データで確認済み（上記ヒストグラム。`S` が全 156 直線とちょうど 3 点で交わることも再検証している）。

## 何が罠だったか

`|S ∩ Fix(g)|` の類上の和は、どんな m-ovoid でも `2m|C|` になる（定理 A）。したがって「総数を計算して `2m = q+1` を得る」ことはできず、必要条件を出すには 1 本ごとの機構（定理 B）が要る。そして B は `g`-不変性を要求する。この 2 点を混ぜると「奇数 m ⇒ `2m = q+1`」という誤った定理が出てくる。q=5 では `2m = q+1` が成り立つため数値検査も通ってしまい、さらに悪いことに q=3 の全数 `0/432/0` と q=5 の `{2,3,4}` とも矛盾しない（どちらも B の主張と整合するため）。**数値的な一致は機構の証明ではない。**

## 帰結

- Q9.1 に対する盲目性は 4 系統になった: スペクトル（K1746）、整数算術（K1752）、対称性還元（K1610）、群平均（本項の定理 A）。
- 生き残る道具は定理 B のような「不変な S に対する固定部分構造の剛性」だけで、これは商探索の枝刈りに使える（奇数 m の `g`-不変解は `P(U)` を丸ごと含む）。ただし K1741 の 12 セルは既に全数 0 で尽きているので、現時点で新しい排除は生まない。
- Q9.1 は依然 open。非対称な大域議論（`G`-集合としての非対称性、Hadamard 平方の非閉性 K1751、boolean 反駁）が残る道である。
