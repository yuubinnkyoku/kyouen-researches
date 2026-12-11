---
id: K2130
title: "余不変複体は錐である — C_H = Cone(B)（B: L → D[-1] は live→dead ブロック）であり、死んだ軌道の複体 D は台の複体 C には存在しない。よって捻れの torsion の次数台は C の台ではなく H_*(L) と H_*(D) で決まる"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "C_H is the mapping cone of a degree-(-1) chain map B: L -> D[-1], because the dead-to-live block C of the block decomposition vanishes and E B + B A = 0"
- "the cone gives 0 -> coker(b_(k+1)) -> H_k(C_H) -> ker(b_k) -> 0, so where b_* = 0 the complex splits and H_k(C_H) = H_k(L) (+) H_k(D)"
- "the dead complex D is a complex of F_2-vector spaces on the orbits whose stabiliser contains an odd permutation; its homology is an F_2-vector space and it has no counterpart in the untwisted complex C at all"
- "D's homology DIMENSIONS were already computed by round 88 as betti_f2_dead and agree with this round's computation on 32 of 32 rows; what is new is the dead differential's ranks, the bridge, and the use of D as a summand"
- "mod 2 the cone sequence is exact unconditionally because D already has exponent 2, giving dim H_k(C_H;F_2) = (d_k - r_(k+1)) + (dim H_k(L;F_2) - r_k)"
- "the mod-2 bridge rank r_k must not be read as the rank of the integral b_k: H_k(L;F_2) carries the Bockstein partner Tor(H_(k-1)(L)) on top of H_k(L) (x) F_2, and the partner can map nontrivially into H_(k-1)(D)"
- "a finite summand does not move a rank: rank H_k(C_H) = rank H_k(L) unconditionally, so the bridge rank must never be subtracted from the free rank"
- "H_k(D) = 0 forces H_k(C_H) = ker(b_k) to be a subgroup of H_k(L), hence its torsion is a subgroup of H_k(L)'s"
- "the test B(Z_k(L;F_2)) inside im(E_k) is SUFFICIENT for B_* = 0, not equivalent: Z_k(L;F_2) is H_k(L;F_2), which carries the Bockstein partner Tor(H_(k-1)(L)), so a split verdict is conservative and never optimistic"
- "on a SPLIT row H_*(D) can only contribute Z/2 summands, never Z/4, so every 2-exponent above 2 there is inherited from L; the restriction is not removable -- W(3,3)/delta/Sylow2 has H_3(L) = Z^3 (+) (Z/2)^3 but H_3(C_H) = Z^3 (+) Z/2 (+) (Z/4)^2, the Z/4s created by the non-split extension"
- "why torsion sits in degrees where the untwisted complex is acyclic: neither L nor D is C, and the degreewise support of C enters the cone nowhere"
- 余不変複体は錐
- 死んだ軌道の複体
- 捻れの台は台の複体ではない
- 錐の長完全列
- 2 次でしか出ない死んだ軌道の torsion
relations:
- type: depends_on
  target: K2118
  note: "死んだ軌道が Z/2 になること、C = 0 が定理であること、三つのブロック関係が本項の前提。本項はその第三の関係 E B + B A = 0 を『B は次数 -1 の鎖写像』と読み替えるだけ"
- type: depends_on
  target: K2123
  note: "24 行については K2123 の整ベクトルを予測として突き合わせる。本項の予測経路は Smith 標準形を一切使わない"
- type: supersedes
  target: K2127
  note: "K2127 は超ホモロジー・スペクトル列による次数帰属を撤回した項目。本項はその代わりで、しかも射影性の仮説を要さない（錐は C_H そのものであり、収束先ではない）"
- type: related
  target: K2126
  note: "K2126 は素数を |H| に制限した。本項は素数ではなく次数を、そして torsion の出所を L と D に分ける。両立する"
- type: related
  target: K2111
  note: "台の複体が自由であることを使わない。錐の分解は自由性と無関係に成り立つ"
artifacts:
- path: research/experiments/w3q-cylinder-les-20261211/cone.py
  role: solver
  note: "ビットセット上の F_2 線形代数（echelon・核・span 判定）、ブロック取り出し、dead_homology、live_f2_dimensions、mod 2 の橋とその像の階数、canonical_factors（巡回位数の多重集合を単因子標準形へ）、split_prediction、cone_prediction（二層）、embedding_check"
- path: research/experiments/w3q-cylinder-les-20261211/run.py
  role: solver
  note: "32 行。四つのブロック関係を保存値からではなく直接再計算し、二層を計算し、39 の帰属を分類し、自明部分群の較正を回し、digest を出す"
- path: research/experiments/w3q-cylinder-les-20261211/verify.py
  role: verifier
  note: "29 の集計キーをすべて行データから再計算し、doily と GQ(2,4) の 16 行をセル模型から再構築して H_*(D)・死んだ微分の階数・H_*(L;F_2)・橋の階数・分裂判定を突き合わせ、digest を再計算する"
- path: research/experiments/w3q-cylinder-les-20261211/test_cone.py
  role: verifier
  note: "16 の制御。F_2 の階数を密消去と 200 回（種固定）比較、核 100 回（零化と次元）、単因子の算術、そして合成した錐 6 例を round 89 の厳密な整数エンジンで計算した H_* と比較する。B ≠ 0 で b_* = 0 の例と、分裂しない例を含む"
- path: research/experiments/w3q-cylinder-les-20261211/output/cone.json
  role: data
  note: "32 行の H_*(D)・橋・分裂判定・二層の予測・39 の帰属・較正。digest は elapsed_seconds を除いた内容の sha256"
---

# 設定

`C` を台の（符号つき）整鎖複体、`H` を有限群とし、`C_H = C (x)_{Z H} Z`（K2112）。
round 88 は `C_H` の微分を四つのブロックに分け（K2118）、`L_k = Z^(生存軌道)`、
`D_k = (Z/2)^(死んだ軌道)` として

    d_k = [[ A_k , 0   ]]     行 = L_(k-1) (+) D_(k-1)
           [[ B_k , E_k ]]     列 = L_k     (+) D_k

と書き、`C = 0` が**定理**であること（`Z/2 → Z` の準同型は零）、三つの関係

    A_(k-1) A_k = 0,   E_(k-1) E_k = 0,   E_(k-1) B_k + B_(k-1) A_k = 0

が成り立つことを確かめた。三つ目は `B` が次数 `-1` の鎖写像であることを言っている。
次数 `-1` の鎖写像のブロック行列は写像錐そのものである。よって

    C_H = Cone(B),        B: L → D[-1].

これは新しい仮説でもスペクトル列でもない。`C = 0` は `C_H` の実際の微分についての
定理なので、錐は `C_H` と**等しい**。K2127 が撤回した帰属は「超ホモロジー列が
`C_H` に収束する」と読んでいたため射影性の仮説を要したが、錐には仮説が無い。

# 二つの層を混ぜない

## 整層

錐の完全列は

    … → H_k(L) → H_(k-1)(D) → H_(k-1)(C_H) → H_(k-1)(L) → H_(k-2)(D) → …

`b_k: H_k(L) → H_(k-1)(D)` と書けば

    0 → coker(b_(k+1)) → H_k(C_H) → ker(b_k) → 0.

`b_* = 0` なら拡大は自明で `H_k(C_H) = H_k(L) (+) H_k(D)`（各次数で）。ここから
すぐ二つ出る。`rank H_k(C_H) = rank H_k(L)`（有限加群は階数を動かさない）、そして
`H_k(D) = 0` なら `H_k(C_H) = ker(b_k)` は `H_k(L)` の部分群。

## mod 2 層

`0 → D → C_H → L → 0` を `F_2` でテンソルすると**無条件に**完全である。理由は
構造的で、`D` は既に指数 2 なので `D (x) F_2 = D` が成り立つ。よって

    dim H_k(C_H;F_2) = (d_k − r_(k+1)) + (dim H_k(L;F_2) − r_k),

`d_k = dim H_k(D)`、`r_k` は mod 2 の橋 `H_k(L;F_2) → H_(k-1)(D)` の像の次元。

**`r_k` は整係数の `b_k` の階数ではない。** `H_k(L;F_2)` は `H_k(L) (x) F_2` の上に
Bockstein の相方 `Tor(H_(k-1)(L))` を載せており、相方は `H_(k-1)(D)` へ非自明に写り
うる。だから `r_k` は `H_k(L)` の 2-primary 部分が支えられる量を超えうる。この区別は
最初に書いていなかった。区別を入れると都合の良い系が出る：mod 2 の判定は整係数の
主張に対して**保守的**である。`B` が大きい加群を消すなら `H_k(L) (x) F_2` も消すので、
「分裂」判定は悲観的にしか外れない。

# 死んだ軌道の複体 D

`D` は**死んだ軌道**（安定化群がその胞体に奇置換で作用する元を含む軌道）の上の
部分複体。`Z/2 → Z/2` の準同型は 0 か恒等写像なので成分は正直で、`D` は `F_2` ベクトル
空間の複体、そのホモロジーは各次数で `F_2` ベクトル空間である。

**`D` のホモロジーの次元は round 88 が既に計算している。** round 88 は
`betti_f2_dead` として保存しており、本項の `dead_homology` と 32 行すべてで一致する
（当初「初めて計算した」と書いたが誤りで、監査で指摘されて直した）。本項が足すのは
死んだ微分の階数、橋 `B` のホモロジーへの像、そして `D` を `C_H` の直和因子として
使うことである。

グリッド全体で **664 本の鎖**、**132 次元**のホモロジー。`D` は台の複体 `C` の
どんな部分商でもない。`D` が現れるのは 32 行のうち 14 行。とくに

- 死んだ軌道をもつ 16 行のうち **2 行**（どちらも doily の最大 cap 部分複体）は `D` が
  **可縮**。`doily/M/G` は死んだ鎖を 4 本もつが `H_*(D) = 0`、対して
  `doily/Delta/G` は `H_2(D) = Z/2` をもつ。鎖の本数だけでは何も決まらない。
- 死んだ軌道をもつ 4 行（`W(3,3)` の 4 行すべて）では死んだ微分が**恒等的に 0**。
  よって `H_*(D) = D` で、死んだ軌道はそれぞれ独立な類になる。グリッドの 2-torsion は
  そこに集中している（各面 `(Z/2)^9`、`(Z/2)^3`、`(Z/2)^11`）。

# 何を主張していないか

- **死んだ複体のホモロジー次元は新規ではない。** round 88 の `betti_f2_dead` が同じ数で、
  本項の貢献は微分の階数・橋・直和因子としての使用に限られる。
- **整係数の `b_k: H_k(L) → H_(k-1)(D)` は計算していない。** 計算したのはその mod 2 の
  影だけ。したがって分裂しない行の 2-primary 群は決めていない。`b_* = 0` の行だけが
  完全に決まる。
- `b_* = 0` の判定に使う `B(Z_k(L;F_2)) ⊆ im(E_k)` は、`Z_k(L;F_2)` が
  `Tor(H_(k-1)(L))` を含むぶん**十分条件**であって同値ではない。安全側にしか外れない。
  当初これを「同値」と書いていたのも監査で直した。
- **不変側 `H_*(C^H)` には死んだ複体が無い。** `C^H = Hom_{Z H}(Z, C)` は生存軌道の上で
  自由だが微分は重みつき（K2114 の round 87 の観測）で、錐でもその双対でもない。
  錐が不変側について言うことは無い。
- `D` のホモロジーに幾何的な意味づけは与えない。計算しただけで、解釈していない。
- `W(3,4)`、`H(3,9)`、`q ≥ 8` は触っていない。
- 錐の同定は 3 行の証明で、機械検証はしていない（ブロック関係の再計算は制御であって
  証明ではない）。
