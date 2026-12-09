---
id: K1888
title: "交換距離 = 最小分離の証明：最大交差 orbital のうち 1 つが連結という十分条件（原始性は不要）を 9 層で厳密に検査 — K1880 の 10 層のうち単一軌道 7 層が定理になり、200 ovoid 層は 40+160 に割って各軌道で従う"
kind: proposition
status: proved
topics: [geometry, reconfiguration, verification]
aliases:
- orbital connectivity proves the exchange distance law
- exchange distance equals separation, proved
- primitivity is not needed for ed = sep
- one connected max-intersection orbital suffices
- 交換距離=最小分離の証明
relations:
- type: proves
  target: K1880
  note: "K1880 は ed = sep を 10 層の全数計算として記録し、原始性という十分条件を『検査していない』と明記していた。本項は仮定を弱めて（原始性は不要、最大交差 orbital が 1 つ連結なら十分）9 層で厳密に検査する。覆うのは K1880 の 10 層のうち単一軌道の 7 層（doily 3・doily 5・H(3,4) 5・H(3,4) 7・GQ(2,4) 5・GQ(2,4) 6・W(3,3) 7）。K1880 の H(3,4) 200 ovoid 層は 40+160 に割って各軌道で証明するが、層全体の ed = 3 は K1880 の全数計算に依存する。K1880 の W(3,4) 2 層（272・120）は本項の対象外（関係代数が未計算）"
- type: extends
  target: K1880
  note: "K1880 の『十分条件（原始性）』節は orbital による議論を既に書いている。本項の増分は (a) 仮定を『最大交差 orbital が 1 つ連結』まで弱めたこと、(b) 9 層での厳密な検査、(c) 判定が any であることが本質的な例（W(3,3)）"
- type: depends_on
  target: K1879
  note: "H(3,4) の 216・4320 が単一軌道、200 が 40+160 であることを使う。本項の定理は単一軌道についてのもの"
- type: related
  target: K1881
  note: "K1881 は交差サイズが coherent でないことを fibre 数で測った。本項の orbital 数 r は fibre 数の上界であり、両者の関係は K1889 が扱う"
artifacts:
- path: research/experiments/cap-relation-algebra-20261209/algebra.py
  role: solver
  note: "盤と群（S6・PSp(4,3)・PΓU(4,2)）の構築、orbital 分解、最大交差 orbital の連結成分、transporter による近傍展開。自己整合性 assert を本文の各段に置く。cap 列挙は round 58 の実装を import して呼ぶ（データを写しているのではない）"
- path: research/experiments/cap-relation-algebra-20261209/run.py
  role: solver
  note: "9 層の決定論的ドライバ。生成系の closure 位数を群位数と突き合わせてから使う"
- path: research/experiments/cap-relation-algebra-20261209/output/algebra.json
  role: data
  note: "9 層の orbital 数・サイズ・交差・最大交差 orbital の成分・ed=sep の判定・相棒数の直接数え上げ"
- path: research/experiments/cap-relation-algebra-20261209/test_algebra.py
  role: verifier
  note: "17 テスト。doily 2 層で素朴実装（全群走査）と orbital・成分を突き合わせ、7 層について K1880 の出力と min_separation を照合する"
- path: research/experiments/cap-relation-algebra-20261209/README.md
  role: source
  note: "定理・結果表・較正・限界"
scope: "盤 Ω 上の極大 k-cap の族 F が群 G の単一軌道である場合の定理（(i)(ii)(iii) の証明は任意の q・任意の層で有効）。仮定 (iii) の検査は doily 点 2 層、H(3,4) 点 4 軌道、GQ(2,4) 線 2 層、W(3,3) 点 1 層の計 9 層（q=2,3 の 4 盤）。K1880 の 10 層との対応は 7 層が同一・H(3,4) の 200 層が 2 軌道への細分・W(3,4) 2 層は未計算。W(3,5) 以上も未計算。"
evidence: |
  記号：`F` をサイズ `k` の極大 cap の族、`G` をその上の推移群、`H = Stab_G(C0)`、
  `N = |F| ≥ 2`。`d ≥ 0` に対し

  ```
  Γ_d = (F, {{C, C'} : C ≠ C', |C ∩ C'| ≥ k − d})
  sep(F) = k − max{|C ∩ C'| : C ≠ C'}
  ed(F)  = Γ_d が連結になる最小の d
  ```

  **(i) 各 Γ_d は G-不変。** `|gC ∩ gC'| = |C ∩ C'|` だから辺は辺に写る。orbital は順序対の
  集合なので、正確には「`Γ_d` の辺集合（無順序対）は、orbital とその転置を対称化したものの
  和である」。`G` は置換群なので orbital の集合は転置で閉じる。

  **(ii) `ed ≥ sep`。** `d < sep` なら `|C ∩ C'| > k − sep` となる 2 元は存在しないので
  `E(Γ_d) = ∅`、`N ≥ 2` より非連結。

  **(iii) `ed ≤ sep` の十分条件（本項の中心）。** 交差が `k − sep` の orbital `O` について、
  その**無向化**（`O ∪ O^T` が定める無向グラフ）が連結なら、それは `Γ_sep` の全域的な
  連結部分グラフである（各頂点 `C` には transporter の像として必ず相棒が 1 つ以上あり、
  頂点集合は `F` 全体）。よって `Γ_sep` は連結で `ed ≤ sep`。以上から `ed = sep`。∎

  以下「orbital graph が連結」は常に無向化したグラフの連結性を指す。

  仮定は「最大交差の orbital の**うち少なくとも 1 つ**が連結」であって、全部である必要はない。
  この `any` が本質的なのは `W(3,3)` の 7-cap 層で、最大交差 `6` の orbital がサイズ 1, 3, 3 の
  3 つあり、サイズ 1 の orbital graph は 1440 本の辺からなる完全マッチング（非連結）だが、
  サイズ 3 の 2 つは連結である。

  **原始性との関係。** `G` が `F` に原始的ならすべての非対角 orbital graph は連結である
  （古典的な判定法）。したがって原始性は (iii) の十分条件のさらに十分条件であり、
  本項の仮定の方が弱い。`K1880` は原始性を挙げて「検査していない」と書いていたが、
  本項は原始性を経由せずに (iii) を直接検査する。

  **9 層の検査結果。** `|G| = N·|H|` も全層で成立。orbital 数と連結性は全数、可換性は 7 層が
  全数・2 層が反例による（`K1889`）。

  ```
  盤          k    N     |H|    r    sep  最大交差  相棒数  最大交差 orbital サイズ  連結
  doily 点    3    20    36     4    2       1        9            9                yes
  doily 点    5     6   120     2    4       1        5            5                yes
  H(3,4) 点   5   216   240     7    3       2       20           20                yes
  H(3,4) 点   7  4320    12   446    1       6        6            6                yes
  H(3,4) 点   9    40  1296     3    6       3       12           12                yes
  H(3,4) 点   9   160   324     8    5       4       27           27                yes
  GQ(2,4) 線  5   216   240    10    2       3       20           20                yes
  GQ(2,4) 線  6    72   720     5    3       3       20           20                yes
  W(3,3) 点   7  2880     9   392    1       6        7        1, 3, 3      no, yes, yes
  ```

  「相棒数」は交差が `k − sep` である cap の個数で、最大交差 orbital のサイズの和と一致する
  ことを直接数え上げとの assert で検査している（`W(3,3)` だけ 3 つの orbital の和）。

  **K1880 との対応。** `K1880` の 10 層のうち 7 層（doily 3・doily 5・`H(3,4)` 5・`H(3,4)` 7・
  `GQ(2,4)` 5・`GQ(2,4)` 6・`W(3,3)` 7）は本項と同一の層で、`min_separation` が一致する
  （テストで照合）。`H(3,4)` の 200 ovoid 層は 40 と 160 の 2 軌道に割れ、各軌道の `sep` は 6 と 5
  （層全体の `sep` は 3）なので、本項の 2 行は `K1880` の行の**細分**であって一致するものではない。
  層全体の `ed = 3` は `K1880` の全数計算が与える。`K1880` の `W(3,4)` 2 層（272・120）は
  群の位数が 979200（`PSp(4,4)`）で列挙できず、本項の対象外である（2026-12-09 訂正：旧文の 652800 は誤り。`|Sp(4,q)| = q^4(q^2-1)(q^4-1)` で q=4 は 979200、`|PΓSp(4,4)| = 1958400`。652800 = 4^4·255·10 は q^2-1 を 10 とした計算）

  **較正。** (a) `W(3,3)` の 7-cap の最大交差の相棒は 7 個で、`K1880` の 1-swap 次数 7 と一致。
  (b) `H(3,4)` の 7-cap は 6 個で同 6 と一致。(c) doily の triad は 9 個（サイズ 9 の orbital）で
  一致。(d) `W(3,4)` の 120 ovoid は不交差対 0 個・交差 `{1,5}` で `K1820` の双対の q=4 に一致
  （関係代数そのものは未計算）。(e) doily の 2 層では素朴実装（全群走査で stabiliser と
  transporter、0/1 行列の密な積）と一致を 17 テストのうち該当分で確認し、それ以外の層は
  内部 assert（orbital 上の交差の一定性、行和、相棒数の直接数え上げ、`p^k` 列の和）で担保する。

  **誤りの記録。** 最初、最大交差 orbital を「サイズ ≥ 2」で選んでいたため、`W(3,3)` の
  サイズ 1 orbital（対角ではない）を落として相棒を 6 個と数えた。直接数え上げとの assert を
  入れて 7 個に修正した。同種の誤りとして doily の triad の不交差相手を 1 個と書いたが、
  実際は 10 個（サイズ 9 + サイズ 1 の 2 orbital）で、1 個は相補三角形に限られる。
---

# 交換距離 = 最小分離の証明

## 何が新しいか

`K1880` は「交換距離 = 最小分離」を 10 層の全数計算として記録し、群が層に原始的なら
すべての非対角 orbital graph が連結だから `ed = sep` が従う、という十分条件を書いた上で
**「原始性は検査していない」**と限界に明記していた。

本項は原始性を経由しない。必要なのは「最大交差の orbital が 1 つ連結であること」だけで、
これは原始性より弱く、しかも層ごとに直接計算できる。9 層すべてで成立するので、
それらの層では `ed = sep` は観測ではなく**定理**になる。

## 証明の骨格

`G` は交差サイズを保つので `Γ_d` は `G`-不変で、orbital とその転置の和になる。したがって
`Γ_sep` に含まれる orbital の無向化が 1 つ連結なら、`Γ_sep` は連結な全域部分グラフを持つ。
逆向き `ed ≥ sep` は「`d < sep` では辺が 1 本もない」ことから自明。

この 2 行がすべてで、計算は「その orbital が実際に連結か」の検査に集約される。
`K1880` の 1-swap 剛体性（`K1880` は 8/10 層、本項は 7/9 層で次数 0）は、`sep ≥ 2` の層では
`Γ_1 = ∅` という同じ事実の別表現になっている。

## 限界

* `W(3,4)`（点 85、`|PSp(4,4)| = 979200`、`|PΓSp(4,4)| = 1958400`）は群を列挙できず関係代数は未計算。120 ovoid の
  交差が `{1,5}` である較正だけはテストで計算している。Schreier–Sims が要る。
* 定理は単一軌道の層についてのもの。2 軌道からなる `H(3,4)` の 200 ovoid 層全体の `ed = sep`
  は `K1880` の全数計算に依存する。
* 連結性の検査は最大交差の orbital に限っている（定理に必要な分だけ）。層の全 orbital の
  連結性は `K1889` が小さい層について記録する。
