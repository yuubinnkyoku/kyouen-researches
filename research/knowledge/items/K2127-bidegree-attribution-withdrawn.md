---
id: K2127
title: "撤回: 捻れホモロジーの bidegree 帰属 — C_H は次数ごとに自由だが Z[H] 上射影的ではないので超ホモロジーのスペクトル列 E^2_(p,q)=H_p(H;H_q(C)) ⇒ H_(p+q)(C_H) は C_H に収束せず、「b_k=0 の次数の torsion は群ホモロジーの正次数から来る」は反例を持つ（H=Z/2, C=[Z[H]--(1-g)-->Z[H]]）"
kind: proposition
status: withdrawn
topics: [geometry, verification]
aliases:
- "WITHDRAWN: a torsion class of C_H in a degree with b_k = 0 comes from group homology in positive homological degree"
- "the hyperhomology spectral sequence E^2_(p,q) = H_p(H; H_q(C)) => H_(p+q)(C_H) needs C degreewise PROJECTIVE over Z[H], and permutation modules on cells are not"
- "counterexample: H = Z/2 and C = [Z[H] --(1-g)--> Z[H]] has both chain modules free over Z and free homology, yet the strict C_H = [Z --0--> Z] has H_1 = Z while the alleged E^2 page carries Z/2 at (1,0) and (1,1)"
- "what survives: H_0(C_H) = H_0(C)_H = Z on all 30 computed rows, and H_0(C^H) carries torsion on 14 rows, which is evidence that the invariant functor is not the derived one"
- "what survives: of the 58 coinvariant degrees carrying torsion, 167 cyclic summands in all, 39 sit in a degree where the untwisted complex has no homology -- a measured fact and a target, not an attribution"
- "the two claimed sources (Z/5 from H_1(Z/5;Z) on H(3,4)/M under Sylow 5, Z/3 from H_2(G;Z) on W(3,3)/Delta under G) are not established"
- 撤回された bidegree 帰属
- 超ホモロジーのスペクトル列は C_H に収束しない
- C_H の torsion の出所は未解決
relations:
- type: depends_on
  target: K2126
  note: "捻れの素数が |H| を割ることは本項の撤回とは独立に成り立つ（補題 1 と台の自由性だけを使う）。本項が撤回したのは出所の主張であって消滅の主張ではない"
- type: depends_on
  target: K2111
  note: "台の H_*(C) が自由であることは E^2 頁の消滅にも b_q > 0 の判定にも使う。ただし頁が C_H に収束しないので、消滅は出所について何も言わない"
- type: related
  target: K2123
  note: "round 89 の 30 行の整表が入力。本項は当初その各 torsion 和因子を bidegree に割り当てたが、その割り当ては撤回した。表の数値自体は変わらない"
- type: related
  target: K2115
  note: "round 86 が「予測された出所がない」と記録した 2 件は、本項では解決していない。当初解決したと書いたが撤回した"
artifacts:
- path: research/experiments/w3q-localisation-filter-20261211/run.py
  role: solver
  note: "bidegree_observation が撤回の理由と反例を docstring に持ち、driver は算術的な事実（torsion を持つ次数のうち台の Betti が 0 のものの個数）だけを記録する。artifact には bidegree_retraction として status: withdrawn・理由・反例・残ったものが入る"
- path: research/experiments/w3q-localisation-filter-20261211/test_filter.py
  role: verifier
  note: "TestSpectralSequenceCounterexample が反例を固定する。C=[Z[H]--(1-g)-->Z[H]] の H_* が自由であること、C_H=[Z--0-->Z] が自由であること、1+g の像が Z 上で 2 倍になること（したがって E^2_(1,0)=Z/2）。撤回した主張が再侵入しないための回帰テスト"
- path: research/experiments/w3q-localisation-filter-20261211/output/filter.json
  role: data
  note: "bidegree_retraction（status: withdrawn）と bidegree_observations 58 行、degree_zero 30 行と 14 行。撤回が log ではなく成果物の中に残る"
- path: research/experiments/w3q-localisation-filter-20261211/verify.py
  role: verifier
  note: "撤回の記録があることを検査し、bidegree の一覧を台の Betti から、次数 0 の件数を台帳から再計算する。driver の真偽値は読まない"
---

# 撤回した主張

本項は当初、次の主張を `status: proved` で立てた。

> `C_H = C (x)_{ZH} Z` は左導来関手を自由複体に当てた全複体だから
> `E^2_(p,q) = H_p(H ; H_q(C)) ⇒ H_(p+q)(C_H)` が存在し、`b_k = 0` の次数の
> torsion 和因子は群ホモロジーの**正の次数**から来る。

**これは偽である。** そのスペクトル列が収束するのは超ホモロジー
`C (x)^L_{ZH} Z` であって、厳密な商 `C_H` ではない。両者の比較写像が同型になるのは
`C` が `Z[H]` 上**次数ごとに射影的**なときで、`Z` 上自由なだけでは足りない。ここに
現れる鎖加群は胞体上の置換加群であり、各 stabiliser が自明なときしか射影的でない。
非自明な作用をもつ盤ではすべて仮定が破れる。

# 反例（最小）

`H = Z/2`、`C = [ Z[H] --(1-g)--> Z[H] ]` とする。鎖加群は両次数とも `Z` 上自由で、

    H_0(C) = coker(1-g) = Z,     H_1(C) = ker(1-g) = Z·N   （作用は自明）

なので `H_*(C) = Z (+) Z` は自由。ところが `Z[H] (x)_{Z H} Z = Z` で `1 - g` は `0` に
写るから、厳密な複体は

    C_H = [ Z --0--> Z ],     H_0(C_H) = Z,  H_1(C_H) = Z

で 2-torsion はどこにも無い。一方、主張された頁は

    E^2_(0,1) = H_0(H ; H_1(C)) = Z,        E^2_(1,0) = H_1(H ; Z) = Z/2,
    E^2_(1,1) = H_1(H ; H_1(C)) = Z/2

で、`E^2_(1,0)` の `Z/2` を消せる微分は `E^2_(0,1) = Z` への微分しかなく、
`Z` は torsion free なので消えない。よって頁は `H_*(C_H)` に収束しえない。

この反例は `test_filter.py` の `TestSpectralSequenceCounterexample` に固定してある。
`C` の `H_*` が自由であること、`C_H` が自由であること、`1 + g` の像が `Z` 上で 2 倍に
なること（したがって `E^2_(1,0) = Z/2`）を別々に検査する。

# 何が残るか

出所の主張は消えたが、測定量は残る。**帰属ではなく会計として読む。**

- `H_0(C_H) = H_0(C)_H = Z`（`- (x)_{ZH} Z` の右完全性）。30 行すべてで 0 次が自由で
  あることを確かめた。round 89 のブロック模型に対する構造的な検査になる。
- `H_0(C^H)` にはその理由がなく、**14 行**で torsion をもつ：Sylow-2 の 8 行すべて、
  Sylow-3 の 8 行のうち 6 行、Sylow-5 は 0、`G` 行も 0。超ホモロジー群の `H_0` は
  加群の余不変加群なので自由加群の商であり、厳密な不変側に 0 次の torsion が出るのは
  この関手が導来でないことの証拠である。ただし「この構成では出ない」までで、
  ありとあらゆる構成を排除するものではない。
- 余不変側で torsion をもつ次数は 58 個、cyclic 和因子にして 167 個。うち **39 個の
  次数**は台の複体がその次数にホモロジーをもたない。これは機構を欠いた観測であり、
  攻撃すべき的であって出所ではない。

当初「出所」と書いた 2 件は**未解決に戻った**：

- `H(3,4)/M` の Sylow-5 行の `H_1` の `Z/5`。
- `W(3,3)/Δ` の `G` 行の 2 次の `Z/6` の奇部分。

後者を `H_2(G; Z)` とする主張は、`G` の位数 25920 に対する Schur 乗数を本ラウンドが
一度も計算していないので、そもそも検証不能だった。前者も `H_1(Z/5;Z)` という正しい
加群を挙げてはいるが、頁が収束しない以上それは出所の証明ではない。

# 何を主張していないか

- 超ホモロジーと `C_H` の差を測る量（比較写像の余核・核）は計算していない。
- `C` を射影加群の複体に取り替えれば頁は収束するが、取り替えは `H_*(C_H)` を変える。
  どの取り替えが「正しい」かは本項では論じない。
- 不変側については、正しいスペクトル列は `Ext^p_{ZH}(Z, H^q(C)) ⇒ H^{p+q}(RHom_{ZH}(Z,C))`
  の形で `RHom` に収束し、`C^H` への比較写像は `C` が次数ごとに `Hom`-非輪状なとき
  しか同型でない。「収束するスペクトル列が存在しない」という当初の言い方も強すぎた。
  正しくは「この構成では出ない」である。
- 39 という数は機構ではない。`b_k = 0` の次数に torsion が寄る理由は未解明である。
