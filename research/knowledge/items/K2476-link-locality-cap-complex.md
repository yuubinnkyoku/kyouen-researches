---
id: K2476
title: "キャップ複体は非共線グラフの clique 複体（flag 複体）なので位相はすべて局所に決まる — lk(lk σ)(v)=lk(σ∪{v}) と非空リンクの定義から「Z ホモロジー d 多様体 ⟺ 全頂点リンクが (d-1) 球面」が出る。リンクの完全な census で Δ は4盤すべて非多様体（doily の頂点リンクは H~_1=Z^3）、M がホモロジー多様体なのは W(3,3) だけで、しかもその頂点リンクのみ mod 2（他10軌道は整）、M(H(3,4))・M(GQ(2,4))・M(doily) は整ホモロジーの段で多様体でないと決まる。球面リンクを持つ面（6/72/39024/200 面）はすべて M の内側だが M より真に小さい"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- the cap complex is the clique complex of the non-collinearity graph
- the cap complex is a flag complex
- links of the cap complex are cap complexes of induced subgraphs
- links of links are links
- a flag complex is a Z-homology manifold if and only if every vertex link is a homology sphere
- the link census of the cap complexes
- only M(W(3,3)) is a homology manifold among the eight complexes
- the sphere-link locus is strictly inside the maximum cap span
- キャップ複体は clique 複体
- 局所構造が CP³ を判定する
relations:
- type: related
  target: K2033
  note: "K2033 は M(W(3,3)) の 39,964 面すべてのリンクが球面の mod 2 ホモロジーを持つことを示した。本項は (i) その理由が Δ の flag 性にあること、(ii) 11 軌道のうち 10 軌道は整 Smith 標準形で Z 球面だと決まること（頂点軌道だけが mod 2 のまま）、(iii) M 側で多様体になる盤が W(3,3) のみであることを加える。頂点リンクの f-vector (27,243,936,1728,1512,504) と 6-cap リンクの S⁰ は K2033 と一致する（ゲートであって結果ではない）"
- type: related
  target: K2090
  note: "K2090 は 37,084 リンクすべてについて整ホモロジー球面性・torsion 不在・π₁=1 を与え、M を閉位相 6 多様体と決めている。本項の W(3,3) 側はこれを**再現したに過ぎず**（しかも頂点軌道は mod 2 と弱い）、増分ではない。本項の増分は残り 3 盤の棄却と球面リンクの軌跡 R ⊊ M にある。当初この項目は K2090/K2096 を引いておらず、round 111 で監査して追記した"
- type: related
  target: K2096
  note: "K2096 は同じ 37,084 リンクを collapse 証明書で PL 球面と判定し、M を combinatorial（PL）6 多様体とする。本項の『頂点軌道だけ mod 2、奇数 torsion は排除できていない』という留保は K2096 が既に閉じている。限界の節を訂正した"
- type: related
  target: K1899
  note: "K1899 は Δ が Γ の independence complex であることを既に書いている。本項の flag 性の観察はその言い換えで、増分はリンク還元（頂点リンク 1 軌道で多様体性が決まる）と 4 盤の census にある"
- type: related
  target: K2477
  note: "K2477 が本項の主張 4（M は flag でない）の根拠を計算に置き換える。判定基準・証人・欠陥の同定（最大でない極大 cap）はそちらにある"
- type: extends
  target: K2034
  note: "K2034 は Δ(W(3,3)) の失敗が捕捉 90 個の 4-cap の閉包 1,030 面に閉じていることを mod 2 で示し、限界に『リンクの整ホモロジーは計算していない』と書いた。本項はその 540 辺のリンクを整で H=(Z,Z,0,0,Z) と決め（S⁴∨S¹ が整で成り立つ）、360 三角形は H_0=Z² で片方だけが H_3=Z を持つことを示す。40 頂点リンクだけは mod 2 のまま残る。1,030・サイズ別 40/540/360/90・945 対 936 は K2034 と一致する"
- type: related
  target: K2095
  note: "K2095 は M(W(3,3)) が CP³ と homotopy 同値であることだけを示し、同相かは開いたままにした。本項の局所判定は M を多様体として棄却しない（頂点リンクが F_2 ホモロジー 5 球面、他10軌道は整球面）ので、リンクからの障害は存在しない。ただし Z ホモロジー多様体であることは依然として頂点軌道の mod 2 読みに依存する"
- type: verifies
  target: K2011
  note: "8 複体の整ホモロジー（doily の Δ が (1,0,10,0,0)、M が (1,10,0,0,0)）を独立実装で再現し、f-vector の交代和が公表 Betti の交代和と全 8 複体で一致することをゲートにした"
- type: related
  target: K2021
  note: "K2021 は M(W(3,3)) が wedge でないことをカップ積で示した。本項は同じ M が局所的には球面であることを示す。大域的でない（wedge でない）ことと局所的に多様体であることは両立する"
artifacts:
- path: research/experiments/w3q-link-locality-20261216/output/links.json
  role: data
  note: "4 盤 × {Δ,M} の全リンク。軌道ごとに |σ|・軌道サイズ・M 内か・リンクの面数と次元・被約後の核サイズ・手法（exact / mod2 / trivial / dimension）・整ホモロジーまたは mod 2 Betti・球面欠陥。ゲート（clique 一致・スペクトル・M の f-vector・Euler・doily の密ホモロジー）も同梱"
- path: research/experiments/w3q-link-locality-20261216/links.py
  role: solver
  note: "clique 列挙、リンク構成、初等崩壊、整 Smith 標準形による H_k = ker d_k / im d_{k+1}、mod 2 ランクによる代替判定"
- path: research/experiments/w3q-link-locality-20261216/run.py
  role: solver
  note: "census ドライバ。外部ゲートをすべて課してから JSON を書く"
- path: research/experiments/w3q-link-locality-20261216/test_links.py
  role: verifier
  note: "24 テスト。手計算できる小複体（1 点・2 点・三角形の境界・埋めた三角形・空複体・RP² の Z/2）、mod 2 と整の一致、clique 一致、リンクのリンク、doily 頂点リンクの対照、census の判定"
- path: research/experiments/w3q-link-locality-20261216/mutate.py
  role: verifier
  note: "ゲートを1つずつ潰してテストが落ちることを確認する mutation 検査"
- path: research/experiments/w3q-link-locality-20261216/README.md
  role: proof
  note: "構造・命題・census の表・自己反論・限界"
---

## 命題

`GQ(s,t)` の点集合で、`u != w` かつ共線でないときに辺を張ったグラフを `G` とする。cap は「どの 2 点も共線でない」点集合だから、cap はちょうど `G` の clique である。したがって

```
Δ = G の clique 複体（= flag 複体）。
```

これは 4 盤すべてで、独立に列挙した cap リストと面単位で一致する（191 / 2,763 / 40,054 / 102,125 面）。系として:

1. **リンクは cap 複体。** `lk_Δ(σ) = {τ : σ∪τ ∈ Δ}` は `σ` の共通非隣接点が誘導するグラフの clique 複体である。リンクはまた cap 複体だが、一般には四辺形のものではない。
2. **リンクのリンクはリンク。** `lk_{lk_Δ(σ)}(v) = lk_Δ(σ∪{v})`。これは集合の等式で、flag 性を要さず任意の単体複体で成り立つ。
3. **多様体判定。** `X` が `Z` ホモロジー `d` 多様体とは `dim X = d` かつ**非空**の各 `σ` で `H~_i(lk_X σ) = 0`（`i < d-1-|σ|`）、`H~_{d-1-|σ|}(lk_X σ) = Z` となること（空面を含めるとトーラスで落ちる）。2 と合わせると、flag 複体については**全頂点リンクが `Z` ホモロジー `(d-1)` 球面であること**と同値になる。証明は 2 行で、`σ = {v}∪τ` に対し `lk_X(σ) = lk_{lk_X(v)}(τ)`、`lk_X(v)` は `(d-1)` ホモロジー球面だからその非空リンクが定義の球面を与える。

命題 3 は**定義の書き換えと 1 個の集合等式であって新しい定理ではない**。価値は、局所判定が面ごとではなく頂点軌道 1 個の計算になることにある。

4. **`M` は flag でない。** 判定は「`skel_1(M)` の極大 clique がすべて `M` の面か」で、`K2477` が 4 盤すべてで否を計算している（証人は `W(3,3)` の 4 点 `[0,4,5,6]`、doily の 3 点 `[0,1,5]`）。欠陥はちょうど「最大でない極大 cap」で、`skel_1(M) = skel_1(Δ)` が成り立つ盤では `M` が flag ⟺ 共線グラフが well-covered。よって頂点リンク還元は `M` には効かず、`M` の多様体性は軌道ごとに測るしかない。この結論は変わらないが、根拠は「ハイパーグラフの残差複体だから」という論証（証明になっていない）から計算に置き換わった。

## 対象範囲

4 盤（doily 15 点・`GQ(2,4)` 27 線・`W(3,3)` 40 点・`H(3,4)` 45 点）× {`Δ`, `M`} の全 `H` 軌道。`H` は各盤の全 collineation 群（`S_6`、`PΓU(4,2)`×2、`PSp(4,3)`）。リンクは初等崩壊で縮めてから、核が 1,000 面以下なら整 Smith 標準形、超えるなら mod 2 Betti で判定する。両者は別々に数え、`method` として記録する。

## 根拠

`output/links.json`。ゲートはすべて外部の数に対して:

- `Δ` = clique 複体（4 盤、面単位）
- 面数が公表スペクトル（`K1900`/`K2011` 由来）と一致、`M` の f-vector も一致
- doily の `Δ`/`M` の整ホモロジーが `K2011` の公開値と一致（`(1,0,10,0,0)` / `(1,10,0,0,0)`）
- 8 複体すべてで f-vector の交代和 = 公表 Betti の交代和
- `W(3,3)` の `M` の頂点リンク f-vector と `Δ` 側の 90/540/360/40 の失敗構造が `K2033`/`K2034` と一致

| 盤 | `alpha` | `Δ` 軌道（欠陥） | `M` 軌道（欠陥） | 球面リンクの面 | `\|M\|` |
|:--|--:|--:|--:|--:|--:|
| doily | 5 | 6 (5) | 5 (4) | 6 | 171 |
| `GQ(2,4)` | 6 | 7 (6) | 6 (5) | 72 | 2,547 |
| `W(3,3)` | 7 | 12 (4) | 11 (**0**) | 39,024 | 39,964 |
| `H(3,4)` | 9 | 29 (27) | 23 (21) | 200 | 71,885 |

**(a) `Δ` は 4 盤すべてで `Z` ホモロジー多様体でない。** どの盤でも頂点軌道がすでに落ちる: doily の `lk_Δ(v)` は 8 頂点 34 面で `H~_1 = Z^3`（3 円の wedge）、`GQ(2,4)` は `H~_3 = Z^9`、`W(3,3)` は mod 2 で 2 次に 9 個、`H(3,4)` は mod 2 で 3 次 39・4 次 7・5 次 1。

**(b) `M` が `Z` ホモロジー多様体なのは `W(3,3)` だけ。** `W(3,3)` 側は `K2090`/`K2096` が既に（より強く）示しているので再現であって増分ではない。増分は残り 3 盤が整の段で棄却されることにある。11 軌道すべてが球面リンクで、うち 10 軌道は整（辺で `H~_4 = Z`、2 つの三角形軌道で `H~_3 = Z`、`H~_2 = Z`、`H~_1 = Z`、`H~_0 = Z`、ファセットで空）。頂点軌道だけが mod 2。他の 3 盤は整の段で多様体でないと決まる: `lk_M(v)` of `GQ(2,4)` は `H~_2 = Z^31`、`lk_M(辺)` of `H(3,4)` は `H~_1 = Z^9`、doily の `lk_M(v)` は 3 球面を要求される所で 2 点。`K2034` はここを必要条件 `β_d = 1, β_i = β_{d-i}` でしか見ていなかった。

**(c) 球面リンクの軌跡は極大 cap の張る範囲の真部分。** `Δ` のリンクが `Z` ホモロジー球面である面は 6 / 72 / 39,024 / 200 面で、4 盤すべてで `M` の外に 0 面。逆は大きく成り立たず `R ⊊ M`。

## 限界

- `W(3,3)` の頂点リンクは本項では mod 2 しか読んでいない。これは**未解決の隙間ではない**: `K2090` が 37,084 リンクすべてを整で球面（torsion なし、`π₁ = 1`）と決め、`K2096` が collapse 証明書で PL 球面と判定している。本項の mod 2 読みは先行知識より弱く、`W(3,3)` 側に増分はない。
- 整 Smith の上限は崩壊後の核 1,000 面。超えたリンクは `method: mod2` として別に数えてある。
- `R ⊆ M` は 4 盤での測定であって証明ではない。球面リンクの面がなぜ極大 cap に入るのかの機構は与えていない。
- `W(3,4)`（2.49M 面）は未着手。頂点リンクだけなら安い可能性があるが、本項の予算外。
- 素数 2 より上の torsion はどこでも検査していない。整で計算したリンクは torsion-free だが、mod 2 で読んだリンクは `p >= 3` について何も言わない。
- この round の brief は doily を「15 点の `GQ(2,4)`」と書いたが 15 点は `GQ(2,2)`。`muse-ember-1.1-free` が指摘した。`deepseek-v4.1-flash-free` は doily 頂点リンクの対照（34 面、`f=(1,8,16,8,2)`、`H~_1=3`）を独立に再現したが、4-cap 30 面を球面リンクと報告したのは誤りで、各 4-cap の拡張がちょうど 1 個であることを直接数えて棄却した（点の被約ホモロジーは消えるので `S^0` でない）。
