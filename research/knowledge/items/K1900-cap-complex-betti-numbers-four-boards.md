---
id: K1900
title: "キャップ複体の Betti 数（4 盤、F_2）— doily Δ=(1,0,10,0,0)/M=(1,10,0,0,0)、GQ(2,4) (1,0,0,0,26,0)/(1,0,0,190,0,0)、W(3,3) (1,0,0,89,1,0,1)/(1,0,1,0,1,0,1)、H(3,4) (1,0,0,0,387,24,1,0,0)/(1,0,0,1796,0,…)。単一サイズ trapping の 3 盤では相対ホモロジー = Z^{捕捉数}（20・216・90）、H(3,4) は 30,240 捕捉に対し相対次元 2,208 で捕捉 cap は境界に落ちる。『ホモロジーは 1 次数に集中する』という予想は W(3,3)・H(3,4) で反証"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- Betti numbers of the cap complex on four boards
- Betti numbers of the maximum-cap complex on four boards
- relative homology of the pair (cap complex, maximum-cap complex)
- the cap complex is never contractible on these four boards
- homology of the cap complex is not concentrated in one degree
- trapping caps are boundaries not cycles on H(3,4)
- キャップ複体の Betti 数
- 最大 cap 複体の Betti 数
- 相対ホモロジーと捕捉 cap のずれ
relations:
- type: depends_on
  target: K1899
  note: "Δ・M・相対複体の定義と定理 B（H_i(Δ)=H_i(M) for i ≤ τ-3、H_{τ-2}(Δ) は H_{τ-2}(M) の商）、単一サイズ trapping の系をそのまま使い、本項はその数値を与える。定理 B の予測は本項の 2 つの独立計算の一致として検査されている"
- type: depends_on
  target: K1890
  note: "τ・層被覆数・飽和スペクトルを引用し、実験側で独立に再現して一致を確認した（較正）。本項の uncovered_by_size は K1890 の per-layer uncovered と同じ値"
- type: depends_on
  target: K1826
  note: "doily の最大 cap 6 個（どの 2 個も 1 点で交わる）を引用。この値は実験側で再列挙して一致を確認した"
- type: depends_on
  target: K1827
  note: "W(3,3) の 7-cap 2,880 個を引用（実験側で再列挙）。GQ(2,4) の 72 は K1827 ではなく K1867 の直線側 {5:216, 6:72} が正本"
- type: depends_on
  target: K1867
  note: "H(3,4) の 9-cap 200 個、極大層 216/4,320/200、および直線側 GQ(2,4) の 6-cap 72 個（{5:216, 6:72}）を引用。本項の H(3,4) の uncovered_by_size（サイズ 4・5・6・7 に 1,080・11,880・12,960・4,320）は K1890 の層被覆と同値"
- type: depends_on
  target: K1463
  note: "W(3,3) の極大 cap サイズ 4 が 90 個・サイズ 7 が 2,880 個。本項の W(3,3) の相対ホモロジーが Z^90 になるのは、この 90 個（サイズ 4 = τ）が M の外の cap の全体だから"
- type: depends_on
  target: K1863
  note: "W(3,4) を計算しなかった根拠として、K1890 の層の全数（3-cap 2,720・4-cap 43,520・5-cap 388,960・6-cap 2,052,512）と K1863 の極大スペクトル（5:272・9:340,680・11:217,600・13:8,160・17:120）を引く。388,960 と 2,052,512 は K1863 ではなく K1890 の層の数"
- type: verifies
  target: K1899
  note: "定理 B の 2 つの主張（τ-2 未満の一致、τ-2 での商界）を 4 盤すべてで、Δ と M の別々の homology 計算の関係として検査した。単一サイズ trapping の系も 3 盤で数値一致。定理の証明自体を検証するものではなく、量化の各盤での成立を確認するもの"
- type: related
  target: K1895
  note: "同じ 4 盤 + W(3,4)・同じ最大層を符号/格子として見た K1895。本項は複体として見る。W(3,4) を落とした理由も共通（規模）"
- type: related
  target: K1896
  note: "K1896 の doily の同定は K_6 のカット空間。本項の doily の M ≃ K_6 は nerve 由来で、同じ K_6 が別の役割で現れる"
artifacts:
- path: research/experiments/cap-complex-homology-20261209/output/complexes.json
  role: data
  note: "4 盤の f-vector・境界ランク・Betti 数（Δ/M/相対）・Euler 数・τ・被覆数・nerve。sha256 253eb5cc360005e5f6d8c5ab94e58bbb1f0daa4e2dc8a8cd5d108fcd2d7c29db、再実行で byte 一致"
- path: research/experiments/cap-complex-homology-20261209/run.py
  role: solver
  note: "盤ごとに output/boards/<name>.json を書き、assemble が唯一の正本を組み立てる。payload に時刻・経路を入れないので artifact は決定的"
- path: research/experiments/cap-complex-homology-20261209/test_capcomplex.py
  role: verifier
  note: "35 テスト。独立オラクル（手計算複体・別実装ランク・Bron–Kerbosch 列挙）と doily/GQ(2,4) の数値固定"
- path: research/experiments/cap-complex-homology-20261209/README.md
  role: source
  note: "数表と読み 5 点、ゲート一覧、round 中の修正 3 件、未確立の一覧"
---

## 数値（F_2、厳密）

`β(rel)` は商複体 `C_*(Δ)/C_*(M)` の上で直接計算した相対ホモロジーで、長完全列から読み取った値ではない。

| 盤 | n | α | \|MAX\| | τ | β(Δ) | β(M) | β(rel) | 捕捉数 | χ(Δ) | χ(M) |
|---|---:|---:|---:|---:|---|---|---|---:|---:|---:|
| doily | 15 | 5 | 6 | 3 | (1,0,10,0,0) | (1,10,0,0,0) | (0,0,20,0,0) | 20 | 11 | -9 |
| GQ(2,4) | 27 | 6 | 72 | 5 | (1,0,0,0,26,0) | (1,0,0,190,0,0) | (0,0,0,0,216,0) | 216 | 27 | -189 |
| W(3,3) | 40 | 7 | 2,880 | 4 | (1,0,0,89,1,0,1) | (1,0,1,0,1,0,1) | (0,0,0,90,0,0,0) | 90 | -86 | 4 |
| H(3,4) | 45 | 9 | 200 | 4 | (1,0,0,0,387,24,1,0,0) | (1,0,0,1796,0,0,0,0,0) | (0,0,0,0,2183,24,1,0,0) | 30,240 | 365 | -1,795 |

（`GQ(2,4)` は本 repo の慣行どおり `H(3,4)` の直線側の GQ。`β` の添字は 0 から。）

## 読み

1. **どの盤でも可縮でない**。`χ~(Δ) = 10, 26, -87, 364`、`χ~(M) = -10, -190, 3, -1,796` で 0 にならない。
2. **homology は 1 次数に集中しない**。doily と `GQ(2,4)` はそれぞれ次数 2・4 の 1 点だけが非零で、「盤ごとに 1 次数」という予想を支持してしまうが、`W(3,3)` は 3・4・6、`H(3,4)` は 4・5・6 に homology を持つ。**反証された予想として記録する**（きれいな法則に見えたが偽）。
3. **M の方が Δ より複雑なことがある**。`W(3,3)` の `β(M) = (1,0,1,0,1,0,1)` は次数の偶奇で交代するが、`β(Δ)` は次数 3 に 89 を持つ。
4. **捕捉数と相対次元のずれ**。単一サイズ trapping の 3 盤では一致（20/20、216/216、90/90）。`H(3,4)` は捕捉 30,240 に対して相対次元 2,208（2183+24+1）で、捕捉 cap のほとんどは **境界** であってサイクルではない。捕捉数をそのまま相対 homology と読むと 30,240 と誤る。
5. **定理 B の界は等号でないことがある**。`W(3,3)` は `β_2(M) = 1` に対し `β_2(Δ) = 0`。定理 B が与えるのは `β_{τ-2}(Δ) ≤ β_{τ-2}(M)` だけで、この盤では等号が破れる。

## 方法とゲート

複体を面のリスト（サイズ別）で持ち、境界行列のランクを `F_2` のビットマスク線形基底で厳密に求める（`β_i = dim C_i - rank d_i - rank d_{i+1}`）。ゲートは

* 面リストの下方閉性（複体であること）を Δ・M・nerve・相対複体すべてで検査；
* `f`-vector の交代和と Betti 数の交代和の一致（Δ・M・対の 3 通り）；
* 定理 B を「別々に計算した 2 つの homology の関係」として検査（τ-2 未満の一致・τ-2 での商界）；
* K1890 のスペクトル・層被覆数・τ を定数として引用し、独立に再現して一致を要求；
* doily の nerve（K_6）と M の Betti 数の一致（定理 A の 1 実例）；
* 面リストを **補グラフ上の Bron–Kerbosch** で作り直して一致を要求（別アルゴリズム・別グラフ。round 60 に列挙バグがあったため、列挙は homology と独立に検査する）；
* doily と `GQ(2,4)` の `F_3` 一致（2-・3-torsion が **検出されない** という範囲。ランクが一致しても torsion は消えないので、これは検出限界であって torsion-free の証明ではない）；
* doily と `GQ(2,4)` の nerve の Euler 数が `χ(M)` と一致（定理 A の 2 例目。`GQ(2,4)` の nerve は面 1,764,189 個、`χ(N) = -189`）；
* artifact の決定性（`assemble` 2 回で `cmp` 一致）。

## 限界

* `W(3,4)` は無い（最小 5 層だけで 2,487,797 面）。`M` の homotopy 型が証明されているのは doily のみ。
* Betti 数は `F_2`。`F_3` は 2 盤だけ。整数 homology の主張はしない。
* nerve を列挙できたのは doily と `GQ(2,4)`（Euler 数のみ）。`β(N)` を出せたのは doily のみ。
* どの次数に homology が立つかの一般則、および `H(3,4)` の相対 3 次数 (2183, 24, 1) の説明は無い。
