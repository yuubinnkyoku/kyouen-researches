---
id: K1891
title: "最大 cap 層は双曲線の一様被覆 — n_2 = |MAX|·C(alpha,2)/L が 5 盤で 1・5・112・6・10、K1827 の q=5 全数 910,000（サイズ 18）を入れると 14,280 で外挿一致し、同じ 910,000 に q²+1=26 を当てると非整数になって (910000, 26) の組を棄却する"
kind: proposition
status: computed
topics: [geometry, statistics]
aliases:
- maximum caps cover hyperbolic lines uniformly
- n_2 divisibility law for maximum-cap censuses
- 双曲線の一様被覆
- 最大 cap 層の除法法則
- census integrality check
- rejection of the (910000, 26) pair
relations:
- type: depends_on
  target: K1824
  note: q=5 の最大 cap サイズは mu(5)=18 であって q^2+1=26 ではない。外挿検定はこの 18 を使う
- type: depends_on
  target: K1827
  note: q=5 の最大 cap 全数 910,000 を外挿検定の入力にする。本実験は q=5 を列挙していない
- type: related
  target: K1890
  note: 本項は K1890 の j=2 の行を命題として切り出したもの。K1890 の 5 盤の j=2 の数値（1・5・112・6・10）が本項の結論と同一
- type: related
  target: K1880
  note: 第 58 巡は最大層の内部の距離を測り、本項は最大層が下の層を覆う定数を決める。同じ 5 盤を使う
- type: related
  target: K1820
  note: K1820 は 2 つの spread の交差が 1 か q+1 という二値法則を与える。本項は層の被覆定数で、対象が違う
artifacts:
- path: research/experiments/cap-layer-extension-20261209/extension.py
  role: solver
  note: pair_layer が非隣接対の全列挙と閉形式の商を出し、非整数なら uncovered を assert で落とす
- path: research/experiments/cap-layer-extension-20261209/output/extension.json
  role: data
  note: 5 盤の pairs_hyperbolic・quotient・closed_form・spectrum（すべて一様）
- path: research/experiments/cap-layer-extension-20261209/test_extension.py
  role: verifier
  note: 一様性・閉形式・外挿（q=5 で 14,280）・誤った alpha の棄却を検査する 4 テスト
- path: research/experiments/cap-layer-extension-20261209/README.md
  role: source
  note: 定義と除法法則、外挿検定の説明
---

# 最大 cap 層は双曲線の一様被覆

## 命題

GQ(s,t) の点集合を `Ω`、`v = |Ω|`、点群を `G` とする。cap の 2 点は非共線なので、cap の 2 点対は
必ず**双曲線**（非退化 2-空間）を張る。双曲線の個数を `L` とすると、共線対の個数が `v*s*(t+1)/2` なので

    L = C(v,2) - v*s*(t+1)/2.

`G` が双曲線全体に推移的で、サイズ `alpha` の最大 cap が `N = |MAX|` 個あるとする。各最大 cap は
`C(alpha,2)` 個の双曲線を含むので、`N * C(alpha,2) = sum_{lines} n_2(line)`。左辺は定数で `G` は推移的なので
`n_2` は双曲線によらず一定、したがって

    n_2 = N * C(alpha, 2) / L                    (1)

でなければならない。とくに `L` は `N * C(alpha,2)` を割る。□

推移性の下では (1) は自動なので、命題の内容は「数え上げに対する除法の制約」である。最大 cap の全数を
主張する計算は (1) を満たさなければならず、満たさなければ個数の誤りか「サイズ `alpha` の cap が
一様でない」かのどちらかである。

## 5 盤の値

| 盤 | v | alpha | N | L | n_2 |
|---|---:|---:|---:|---:|---:|
| doily | 15 | 5 | 6 | 60 | 1 |
| GQ(2,4) | 27 | 6 | 72 | 216 | 5 |
| W(3,3) | 40 | 7 | 2,880 | 540 | 112 |
| W(3,4) | 85 | 17 | 120 | 2,720 | 6 |
| H(3,4) | 45 | 9 | 200 | 720 | 10 |

5 盤すべてで `n_2` は一様（スペクトルが 1 値）で、(1) の商は整数。doily では `n_2 = 1`、すなわち
6 個の最大 cap が 60 本の双曲線を**ちょうど 1 回ずつ**覆う。W(3,3) では 540 本の各双曲線が 112 個の
最大 cap に含まれる。

## 外挿検定（q=5、本実験は列挙していない）

`K1827` の q=5 の全数は 910,000 個、`K1824` によりそのサイズは `mu(5) = 18`（`q^2+1 = 26` ではない）。
`v = 156`、`s = t = 5` なので `L = C(156,2) - 156*30/2 = 12,090 - 2,340 = 9,750`、`C(18,2) = 153`。よって

    n_2 = 910,000 * 153 / 9,750 = 14,280 = 2^3 * 3 * 5 * 7 * 17.

整数であり、q=5 の全数は (1) と整合する。本実験は 156 点の盤を一切列挙していないので、
これは法則の外挿検定である。

同じ 910,000 個をサイズ `q^2+1 = 26` の層だと読むと `910,000 * 325 / 9,750 = 30,333.33…` で非整数になる。
すなわち (1) は「910,000 個・サイズ 26」という**組**を棄却する。`K1824` の `mu(5) = 18` と合わせると、
q=5 の最大層は 18 点側であることが数え上げの側からも整合する。
（本項は「26 点の ovoid が存在しない」ことを単独では示さない。棄却するのは上の組である。）

## 較正

- `L` は各盤の隣接データから非隣接対を全列挙して求めた（式は検算に使った）。
- 一様性は全 `j=2` 層のスペクトルが 1 値であることで確認した。`uncovered = 0` を assert している。
- 外挿値 14,280 は `test_extension.TestIdentities.test_pair_layer_arithmetic_out_of_sample` が固定している。

## 限界

- 点群の双曲線への推移性を仮定する。5 盤と q=5 では古典群について成り立つ（Witt）。
- q=3 で `n_2 = 112` は大きいが、これは最大 cap が 7 点しかないことの反映で、特別な構造ではない。
- 本項は `j = 2` だけを扱う。`j >= 3` では一様性は成り立たず（`K1890`）、除法の制約も層の非推移性で
  弱まる。
