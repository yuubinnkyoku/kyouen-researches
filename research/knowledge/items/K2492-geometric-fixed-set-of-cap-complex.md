---
id: K2492
title: "キャップ複体の幾何的固定点集合は軌道空間のキャップ複体になる（|Δ|^G の単体は点軌道の集合 S で ∪S が cap であるもの、dim は #orbits−1）。系として corpus の ψ(g)=−F(g) は χ(|Δ|^g)−1 であり、p 巾位数の g について χ(|Δ|^g) ≡ χ(Δ) (mod p) — Lefschetz の合同式が、境界行列を再実行しない χ(Δ) の mod 2・3・5 の検証になる"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- the geometric fixed set of a cap complex is the cap complex of the orbit space
- a cell of |Delta|^G is a set of point orbits whose union is a cap, of dimension #orbits - 1
- an orbit contributes a vertex of the fixed set iff it is itself a cap
- psi(g) is the Euler characteristic of the fixed set minus one
- chi(|Delta|^g) is congruent to chi(Delta) modulo p for |g| a power of p
- 固定点集合は軌道空間のキャップ複体
- ψ は固定点集合のオイラー標数
- Lefschetz 合同式で χ(Δ) を mod p で検証できる
relations:
- type: depends_on
  target: K2112
  note: "本項が扱うのは C^G（不変鎖複体）ではなく |Δ|^G（空間の固定点集合）で、両者は別物である。C^G の作り方と rank H_*(C^G)=自明重複度 は K2112。本項の構成は鎖複体を一切使わない"
- type: related
  target: K2113
  note: "同じ 4 盤・同じ群で、C^G は W(3,3)/Δ の 2 次に Z/3、H(3,4)/Δ の 4 次に Z/30 と Z/6 を持つ。本項の幾何的固定点集合は W(3,3) の全群 PSp(4,3) で空である（推移的で、推移的な軌道は cap でない）。同じ『固定』でも別の対象を見ていることの最短の証拠"
- type: depends_on
  target: K1900
  note: "χ(Δ) の公表値 11・27・−86・365 と F_2 Betti 数。合同式の右辺はこれで、本項の左辺（固定複体）とは独立に計算される"
- type: extends
  target: K2100
  note: "round 82 の ψ は『固定単体の符号付き数え上げ』として指標計算に使われた。本項は同じ量が χ(|Δ|^g)−1 という位相的なオイラー標数であることを示す。K2100 の指標公式 tr(g|H_d)=(−1)^d(L_K(g)−1) の L_K は本項の ψ+1 の系列にあたる"
- type: related
  target: K1965
  note: "K1965 の ψ も同じ固定 cap の和。本項の同定によりその値は固定点集合のオイラー標数として読める"
- type: depends_on
  target: K2470
  note: "Δ が非共線グラフの clique 複体（flag 複体）であることを使う。固定点集合が再び cap 複体になるのは flag 性の帰結で、鎖複体の言葉に戻す必要がない"
artifacts:
- path: research/experiments/w3q-smith-fixed-20261216/fixedpoint.py
  role: solver
  note: "軌道分割、軌道グラフ（cap である軌道だけを頂点にし、和が cap になる対を辺にする）、clique 列挙、Euler 数、mod p 階数、Lefschetz 総当たり和、psi の DP、共役類 BFS"
- path: research/experiments/w3q-smith-fixed-20261216/run.py
  role: solver
  note: "67 行の駆動。13 ゲート（恒等行が Δ を再現、ψ+1=χ、Lefschetz=χ、各素数の合同式、次元上界、軌道サイズが p 巾、全群は空、固定点なしで空でない、Sylow の固定点は高々2、標数素数が最大）"
- path: research/experiments/w3q-smith-fixed-20261216/output/fixed.json
  role: data
  note: "67 行。各行に軌道型・固定点数・軌道数・cap 軌道数・f-vector・次元・χ・合同式・psi・Lefschetz 総当たり・小さい行の整数 Betti 数と mod p Betti 数・共役類サイズ"
- path: research/experiments/w3q-smith-fixed-20261216/test_fixedpoint.py
  role: verifier
  note: "24 テスト。八面体（flag でない複体）の鏡映が赤道 4-周期・3 回回転が 2 極になることを、汎用の『不変な面の軌道集合』実装で独立に確認。Δ の公表 Betti を p=2,3,5 の階数で再現。符号の恒等式・共役不変性・Sylow 位数"
- path: research/experiments/w3q-smith-fixed-20261216/mutate.py
  role: verifier
  note: "16 変異体を 16/16 捕捉。うち 2 件はテストの穴を暴いた: 多要素部分群の軌道（全テストが単一要素の軌道しか見ていなかった）と、非不変マスクで cycle_sign が停止せずハングする点。前者はテストを追加、後者はエンジンに不変性ガードを入れて解消した"
- path: research/experiments/w3q-smith-fixed-20261216/mutation.log
  role: data
  note: "16 変異体の判定と所要時間、生存した変異の末尾ログ"
- path: research/experiments/w3q-smith-fixed-20261216/brief.md
  role: data
  note: "外部監査ブリーフ。opencode CLI 経由で deepseek-v4.1-flash-free と muse-ember-1.1-free に投げた（生ログは output/oc-deepseek.txt と output/oc-muse.txt）。どちらも予算内に最終判定を書かなかったので、『レビュー』ではなく『調査の記録』として扱う。muse の調査で 15 点の固定構造が symplectic 部分四辺形 W(3,2)（Baer 対合）であることが分かり、記述を修正した"
---

## 主張

`Δ` を 4 盤の cap 複体（点集合の上の flag 複体）、`G` を共線変換群の部分群とする。

**(1) 構成.** `|Δ|^G` は「点軌道の集合 `S` で `∪S` が cap になるもの」を単体とする複体である。
`#orbits(σ) = k` の不変単体 `σ` は次元 `k−1` の胞体を与え、軌道集合が同じ 2 つの不変単体は
同じ点集合を与えるので単体は軌道の集合で書ける。`σ∩τ` は不変で軌道集合は共通部分なので
貼り合わせは単体的である。

**(2) 系.** 軌道が頂点になるのは「その軌道自身が cap のとき」だけである。したがって
`dim |Δ|^G ≤ α−1` で、サイズ 2 以上の軌道が固定点を与えうる。すなわち `|Δ|^G` は
`Fix(g)` の中の cap 全体ではなく、`W(3,3)` の固定点なし対合が 12 頂点の固定複体を持つ。

**(3) ψ の同定.** corpus の `F(g) = Σ_{不変 cap} (−1)^#orbits`、`ψ = −F` について
不変 cap は `|Δ|^g` の胞体と 1 対 1 で `dim = #orbits−1`、空 cap が `1` を寄与するので

    ψ(g) = χ(|Δ|^g) − 1.

**(4) Lefschetz 合同式.** `|g|` が `p` 巾のとき、`H_k(Δ;Q)` 上の固有値は `p` 巾の 1 の根で
`tr(g|H_k)` は有理整数だから `tr ≡ rank (mod p)`（差は `(ζ−1)` の和で、`(1−ζ)∩Z=(p)`、
円分拡大は `p` で完全分岐）。Hopf トレース公式の符号付き和は
`sgn(g|σ) = (−1)^(|σ|−#orbits)` により `(−1)^(#orbits−1)` へ約分され、その値は (3) の `χ` に等しい。よって

    χ(|Δ|^g) ≡ χ(Δ) (mod p).

左辺は高々 30 頂点の複体、右辺は 102,125 面の複体である。この合同式は `χ(Δ)` の公表値を
境界行列の再実行なしに mod 2・3・5 で検証する（実測 4 盤すべて、下の K2493）。

## 位置づけ

(1) は数学的には古典的である。単体的作用の幾何的実現の固定点集合は重心細分の部分複体になり、
その単体は「和が面になる軌道の集合」である、という標準的な記述（Bredon, *Compact
Transformation Groups* の水準の folklore）の、flag 複体への特殊化が本項の (1) である。
新しい主張として出さない。corpus に無かったのはこの形の記述で、以後「固定点集合」を cap 複体の
言語で扱えるようになること自体が本項の使い道である。
(2) は K2112 の `C^G` との混同を防ぐ。K2113 の `Z/3`・`Z/30`・`Z/6` は不変鎖複体の
torsion で、幾何的固定点集合の側には現れない（全群は推移的で固定複体が空）。

(3) は corpus が round 81–83 で指標計算に使った `ψ` の正体を与える。`ψ` は Hopf トレース
風の組合せ和として導入されたが、実際には固定点集合のオイラー標数である。

(4) の合同式自体は古典的で、p 群について `χ(X^G) ≡ χ(X) (mod p)` は P. Smith の定理
（A. Putman の Smith 理論ノート §7 に証明がある）。本項の (4) は Lefschetz と Hopf トレース
公式から 1 つの元 `g` について同じ内容を導く別証明で、`p` 巾位数の元に対しては p 群の定理より
少し細かい。新しいのは「この 4 盤の `χ(Δ)` を、遥かに小さい固定複体から検証する」という使い方。

## 未解決

- `dim |Δ|^G = α−1` が最大 cap を強制するか（`H(3,4)` の位数 3 類では 9 固定点が最大 cap で達成）。
- ここに現れたどの固定複体も p 群で可縮（点の楔）である。p 群作用で非可縮な固定複体が出るか。
- `M`（最大 cap 部分複体）の固定点集合。`M` は flag でないので (1) の構成はそのままでは使えない。
