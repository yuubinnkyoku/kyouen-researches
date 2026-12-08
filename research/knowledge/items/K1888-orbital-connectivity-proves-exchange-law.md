---
id: K1888
title: "交換距離 = 最小分離の証明：最大交差 orbital の連結性という十分条件（原始性は不要）と 9 層での厳密検査 — K1880 の 10 層の観測はこの仮定の下で定理になる"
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
  note: "K1880 は ed = sep を 10 層の全数計算として記録し、原始性という十分条件を『検査していない』と明記していた。本項は仮定を弱めて（原始性は不要、最大交差 orbital が 1 つ連結なら十分）9 層で厳密に検査し、その範囲で法則を定理にする"
- type: depends_on
  target: K1879
  note: "H(3,4) の 216・4320 が単一軌道、200 が 40+160 であることを使う。本項の定理は単一軌道についてのもの"
- type: depends_on
  target: K1867
  note: "H(3,4) 点側 216/4320/200 と GQ(2,4) 線側 216/72 の cap 列挙を層の頂点集合として使う（再計算しない）"
- type: related
  target: K1881
  note: "K1881 は交差サイズが coherent でないことを fibre 数で測った。本項の orbital 数 r は fibre 数の上界であり、両者の関係は K1889 が扱う"
artifacts:
- path: research/experiments/cap-relation-algebra-20261209/algebra.py
  role: solver
  note: "盤と群（S6・PSp(4,3)・PΓU(4,2)）の構築、orbital 分解、最大交差 orbital の連結成分、transporter による近傍展開。自己整合性 assert を本文の各段に置く"
- path: research/experiments/cap-relation-algebra-20261209/run.py
  role: solver
  note: "9 層の決定論的ドライバ。生成系の closure 位数を群位数と突き合わせてから使う"
- path: research/experiments/cap-relation-algebra-20261209/output/algebra.json
  role: data
  note: "9 層の orbital 数・サイズ・交差・最大交差 orbital の成分・ed=sep の判定・可換性"
- path: research/experiments/cap-relation-algebra-20261209/test_algebra.py
  role: verifier
  note: "17 テスト。全群走査の素朴実装と orbital・成分を突き合わせ、K1880 の出力と min_separation を照合する"
- path: research/experiments/cap-relation-algebra-20261209/README.md
  role: source
  note: "定理・結果表・較正・限界"
scope: "盤 Ω 上の極大 k-cap の族 F が群 G の単一軌道である場合の定理（(i)(ii)(iii) の証明は任意の q・任意の層で有効）。仮定 (iii) の検査は doily 点 2 層、H(3,4) 点 4 軌道、GQ(2,4) 線 2 層、W(3,3) 点 1 層の計 9 層（q=2,3 の 4 盤）。W(3,4)（位数 652800）と W(3,5) 以上は未計算。"
evidence: |
  記号：`F` をサイズ `k` の極大 cap の族、`G` をその上の推移群、`H = Stab_G(C0)`、
  `N = |F| ≥ 2`。`d ≥ 0` に対し

  ```
  Γ_d = (F, {{C, C'} : C ≠ C', |C ∩ C'| ≥ k − d})
  sep(F) = k − max{|C ∩ C'| : C ≠ C'}
  ed(F)  = Γ_d が連結になる最小の d
  ```

  **(i) 各 Γ_d は G-不変。** `|gC ∩ gC'| = |C ∩ C'|` だから辺は辺に写る。よって `Γ_d` は
  orbital（`H` の `F` 上の軌道が定める関係）の和である。

  **(ii) `ed ≥ sep`。** `d < sep` なら `|C ∩ C'| > k − sep` となる 2 元は存在しないので
  `E(Γ_d) = ∅`、`N ≥ 2` より非連結。

  **(iii) `ed ≤ sep` の十分条件（本項の中心）。** 交差が `k − sep` の orbital `O` が
  連結な orbital graph を持つなら、`O ⊆ E(Γ_sep)` なので `Γ_sep` は連結な spanning
  subgraph を含む。よって `Γ_sep` は連結で `ed ≤ sep`。以上から `ed = sep`。∎

  仮定は「最大交差の orbital の**うち少なくとも 1 つ**が連結」であって、全部である必要はない。
  この `any` が本質的なのは `W(3,3)` の 7-cap 層で、最大交差 `6` の orbital がサイズ 1, 3, 3 の
  3 つあり、サイズ 1 の orbital graph は 1440 本の辺からなる完全マッチング（非連結）だが、
  サイズ 3 の 2 つは連結である。

  **原始性との関係。** `G` が `F` に原始的ならすべての非対角 orbital graph は連結である
  （古典的な判定法）。したがって原始性は (iii) の十分条件のさらに十分条件であり、
  本項の仮定の方が弱い。`K1880` は原始性を挙げて「検査していない」と書いていたが、
  本項は原始性を経由せずに (iii) を直接検査する。

  **9 層の検査結果（全数）。** `|G| = N·|H|` も全層で成立。

  ```
  盤          k    N     |H|    r    sep  最大交差の相棒  最大交差 orbital サイズ  連結  可換
  doily 点    3    20    36     4    2         1                  9                  yes   yes
  doily 点    5     6   120     2    4         1                  5                  yes   yes
  H(3,4) 点   5   216   240     7    3         2                 20                  yes   yes
  H(3,4) 点   7  4320    12   446    1         6                  6                  yes   no
  H(3,4) 点   9    40  1296     3    6         3                 12                  yes   yes
  H(3,4) 点   9   160   324     8    5         4                 27                  yes   no
  GQ(2,4) 線  5   216   240    10    2         3                 20                  yes   no
  GQ(2,4) 線  6    72   720     5    3         3                 20                  yes   yes
  W(3,3) 点   7  2880     9   392    1         6              1, 3, 3         no, yes, yes   no
  ```

  `ed` の値は `K1880` の全数計算と一致する（`min_separation` を両実装で照合）。したがって
  `K1880` が観測した 10 層の法則のうち、単一軌道である 9 層は本項で証明済みになる。
  `H(3,4)` の 200 ovoid（40 + 160 の 2 軌道）を 1 層として扱った `K1880` の `ed = 3` は
  本定理の適用外で、round 58 の全数計算に依存する。

  **較正。** (a) `W(3,3)` の 7-cap の最大交差の相棒は 7 個で、`K1880` の 1-swap 次数 7 と一致。
  (b) `H(3,4)` の 7-cap は 6 個で同 6 と一致。(c) doily の triad は 9 個（サイズ 9 の orbital）で
  一致。(d) `W(3,4)` の 120 ovoid は不交差対 0 個・交差 `{1,5}` で `K1820` の双対の q=4 に一致。
  (e) 素朴実装（全群走査で stabiliser と transporter、0/1 行列の密な積）との一致を 17 テストで確認。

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

`G` は交差サイズを保つので、`Γ_d` は `G`-不変、したがって orbital の和である。したがって
`Γ_sep` に含まれる orbital が 1 つ連結なら、`Γ_sep` は連結な spanning subgraph を持つ。
逆向き `ed ≥ sep` は「`d < sep` では辺が 1 本もない」ことから自明。

この 2 行がすべてで、計算は「その orbital が実際に連結か」の検査に集約される。
`K1880` の 1-swap 剛体性（8/9 層で次数 0）は、`sep > 1` の層では `Γ_1 = ∅` という
同じ事実の別表現になっている。

## 限界

* `W(3,4)`（点 85、`|PΓSp(4,4)| = 652800`）は群を列挙できず未計算。Schreier–Sims が要る。
* 定理は単一軌道の層についてのもの。2 軌道からなる `H(3,4)` の 200 ovoid は適用外。
* 連結性の検査は最大交差の orbital に限っている（定理に必要な分だけ）。層の全 orbital の
  連結性は `K1889` が小さい層について記録する。
