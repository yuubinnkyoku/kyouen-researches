---
id: K1899
title: "キャップ複体の骨格定理 — 最大 cap 複体 M は点星が生成する nerve にホモトピー同値（M ≃ N）で、H_i(Δ)=H_i(M) (i ≤ τ-3)、H_{τ-2}(Δ) は H_{τ-2}(M) の商。trapping depth τ は次数 τ-1 のホモロジー的閾値であり、単一サイズ trapping では相対ホモロジーが Z^{捕捉数} に一致する"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- the maximum-cap complex is homotopy equivalent to the nerve of the maximum-cap cover
- the point stars generate the nerve of the maximum-cap cover
- H_i(cap complex) = H_i(maximum-cap complex) for i <= tau-3
- the trapping depth is the homology threshold of the pair (Delta, M)
- single-size trapping forces relative homology Z^trapped
- キャップ複体の nerve 双対
- trapping 骨格定理
- 最大 cap 複体のホモトピー型は双対接続構造だけで決まる
relations:
- type: depends_on
  target: K1890
  note: "τ（trapping depth）の定義と、τ 未満の層が最大 cap で覆われるという事実をそのまま使う。本項の増分は、その被覆事実が鎖レベルの消滅 C_i(Δ,M)=0 (i ≤ τ-2) であり、したがってホモロジーの閾値でもあるという読み替え。被覆数そのものは再計算せず K1890 を引用し、実験側で 5 盤の τ と被覆数を独立に再現して一致を確認した"
- type: depends_on
  target: K1826
  note: "doily の最大 cap は 6 個でどの 2 個も 1 点で交わり、3 個の共通部分は空。この 2 事実だけで nerve が K_6 の 1-骨格になるので M ≃ K_6 ≃ ∨_10 S^1 が出る（証明）。また doily の共線グラフが Kneser グラフ K(6,2) であることも K1826 の観察で、これが Δ の同定（交差族の複体）を与える"
- type: related
  target: K1895
  note: "同じ最大層・同じ 5 盤を、K1895/K1896 は F_2 符号と整数格子として見る。本項は同じ対象を複体として見る。手法の重なりはなく、共有するのは「最大層だけを入力にする」という点"
- type: related
  target: K1896
  note: "K1896 の doily の同定（最大 cap 符号 = K_6 のカット空間）と本項の M ≃ K_6 は同じ K_6 が現れるが、対象が違う（符号 vs 複体）。本項の K_6 は nerve であって符号ではない"
- type: related
  target: K1660
  note: "直線符号は標数に依らないという K1660 の対照。本項の homology は F_2 と F_3 で一致する範囲でしか主張しない（2 盤のみ検査）"
- type: related
  target: K1891
  note: "同じ最大層の被覆データ。K1891 の非共線対の一様被覆は nerve の 1-骨格の正則性に対応するが、本項では使わない"
artifacts:
- path: research/experiments/cap-complex-homology-20261209/capcomplex.py
  role: source
  note: "複体の構成（Δ・M・nerve・相対複体）、F_2/F_p のランク、Betti 数、Euler ゲート、定理 B の検査。boundary_columns の F_p 符号は「除いた頂点の位置」による標準符号で、列挙順ではない（d^2=0 のため）"
- path: research/experiments/cap-complex-homology-20261209/output/complexes.json
  role: data
  note: "4 盤の f-vector・Betti 数（Δ/M/相対）・境界写像のランク・Euler 数・τ・被覆数・nerve。sha256 ccbaaabed29d5137e497ee9050394de049e71fa8941cce45f38020b69d4e450a"
- path: research/experiments/cap-complex-homology-20261209/test_capcomplex.py
  role: verifier
  note: "35 テスト。手計算複体（1 点・2 点・中空三角形・充填三角形・K_4・中空四面体・非連結和）、別実装の F_2 ランク（疎集合・最小ピボット）、F_p の密行列オラクル、Bron–Kerbosch による別経路の列挙、doily の数値固定"
- path: research/experiments/cap-complex-homology-20261209/README.md
  role: source
  note: "定理 A/B の証明、数表、ゲート、反例として記録した「ホモロジーは 1 次数に集中する」という誤った予想、round 中の修正 3 件"
---

## 設定

盤（GQ(s,t)）の点集合を `V`、共線グラフを `Γ`、最大 cap サイズを `α`、サイズ `α` の cap 全体を `MAX` とする。

    Δ := { C ⊆ V : C は cap }        キャップ複体（Γ の独立集合複体）
    M := MAX が生成する Δ の部分複体   最大 cap 複体

`Δ` は `Γ` の independence complex。`τ` は K1890 の trapping depth（どの最大 cap にも含まれない cap の最小サイズ、無ければ ∞）。

## 定理 A（nerve 双対）

`MAX ≠ ∅` とする。単体 `σ_O`（`O ∈ MAX`）は `M` を覆う。空でない任意の族 `F ⊆ MAX` に対し `∩F` は空か cap である：共線な 2 点が `∩F` に入れば、その 2 点は各 `O ∈ F` の中で共線になり、`O` が cap であることに反する。よって空でない交叉は単体であり可縮。Borsuk の nerve lemma から

    M ≃ N,   N := { F ⊆ MAX : ∩F ≠ ∅ }.

`N` の極大面は点星 `S_p = { O ∈ MAX : p ∈ O }`（`p ∈ V`）である：`∩F ≠ ∅` なら `p ∈ ∩F` を取れば `F ⊆ S_p` で、極大性から `F = S_p`。

**帰結**：`M` のホモトピー型は双対接続構造 `(V, MAX)` だけで決まる。共線グラフが違っても `(V, MAX)` が同じなら `M` は同じホモトピー型を持つ。K1890 が測った二重計数データが、そのまま `M` の位相を決めるという読み方になる。

## 定理 B（trapping 骨格定理）

`τ` を上のように定める。`j ≤ τ-1` の任意の `j`-cap はある最大 cap に含まれるから、`Δ` と `M` はサイズ `τ-1` 以下の面を完全に共有する。すなわち次元 `τ-2` 以下の骨格が一致する。したがって相対鎖複体は

    C_i(Δ, M) = 0  (i ≤ τ-2)   ⇒   H_i(Δ, M) = 0  (i ≤ τ-2)

で、対の長完全列

    … → H_i(M) → H_i(Δ) → H_i(Δ,M) → H_{i-1}(M) → H_{i-1}(Δ) → …

から

    H_i(Δ) ≅ H_i(M)            (i ≤ τ-3),
    H_{τ-2}(M) ↠ H_{τ-2}(Δ)    （全射）.

端の場合：`τ = 1` は「どの最大 cap にも入らない点がある」場合で `M` が全点を張らず主張は空。`τ = ∞` は `Δ = M` で自明。`Δ` が有限複体であること以外の仮定は要らない。

読み方：次数 `τ-1` より下の homology は **すべて** 最大 cap が担い、trapping が付け加えるものは次数 `τ-1` 以上にしか現れない。trapping は数え上げの偶然ではなく、ホモロジーの閾値である。

## 系（単一サイズ trapping）

`M` の外にある cap のサイズがすべて `τ` に等しいとき、相対複体は次数 `τ-1` に集中し、そこでの微分は 0（上に鎖が無く、下は `C_{τ-2}(Δ,M)=0`）。よって

    H_{τ-1}(Δ, M) = Z^T,  T := 捕捉された cap の個数,  他の次数は 0.

この系は実験側で **仮定を毎盤検査した上で** 数値一致を assert している（doily 20、GQ(2,4) 216、W(3,3) 90）。`H(3,4)` は捕捉 cap がサイズ 4・5・6・7 に散るため系の適用外で、実際 相対 Betti 数は (2183, 24, 1) となり捕捉数 30,240 とは一致しない。

## 検証の範囲

* 定理 A・B は証明済み（Borsuk の nerve lemma を引用）。
* 定理 A の nerve 側は doily でしか列挙できていない（`GQ(2,4)` は `27·2^16` 部分集合、`W(3,3)` はサイズ 504 の星 40 個）。doily では nerve = K_6 の 1-骨格、`β(N) = (1,10)`、`β(M) = (1,10,0,0,0)` が独立 2 経路で一致する。
* 定理 B は 4 盤すべてで、別々に計算した 2 つの homology の関係として検査した（`τ-2` 未満の一致と `τ-2` での商界）。
* doily では `M ≃ K_6 ≃ ∨_10 S^1`、`β_1(M) = 15-6+1 = 10` が **証明** される（K1826 の 2 事実から nerve が K_6）。`Δ` 側は `β(Δ) = (1,0,10,0,0)` の計算のみで、`H_1 = 0` から `π_1 = 0` は出ない（4 次元なので）。
* Betti 数は `F_2`。`F_3` は doily と `GQ(2,4)` で一致を確認しただけで、整数 homology の主張はしない。

## 限界

* `W(3,4)` は複体が 130 万面を超え（4-cap 388,960・5-cap 2,052,512、K1863）計算していない。
* `M` の homotopy 型が証明されているのは doily のみ。他は homology の計算。
* 「どの次数に homology が立つか」の一般則は無い。単一次数に集中するという最初の予想は `W(3,3)`・`H(3,4)` で反証された（K1900 に記録）。
