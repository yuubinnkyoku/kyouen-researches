---
id: K2515
title: "spread の交わり分布は二重数え上げが強制する — 線あたり m_L = q²(q−1)/2、交わらない 2 線あたり n = q(q−1)/2、総数 S = q²(q²−1)/2 から共有 q+1 本の対の数は (Σ_L C(m_L,2) − C(S,2))/q。q=2,3,5 の公表値と一致し、q=4 の予測 {1:3060, 5:4080} も一致。K2511 の q=5 の二重数え上げ 156·C(25,2)=46800 は算術誤りで、正しくは 156·C(50,2)=191100（結論は不変）"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the number of spreads of W(3,q) through a fixed line is q^2 (q-1) / 2"
- "the number of spreads through a fixed skew pair is q (q-1) / 2"
- "the intersection distribution of spreads is forced by the double count once the shared-line count is 1 or q+1"
- "the q=4 distribution is 3060 pairs sharing 1 line and 4080 pairs sharing 5 lines"
- "the published q=5 double count 156*C(25,2)=46800 is an arithmetic slip, the correct value is 156*C(50,2)=191100"
- spread の交わり分布は強制される
- 線あたり・交わらない 2 線あたりの spread 数
- K2511 の q=5 算術の訂正
relations:
- type: depends_on
  target: K1820
  note: "総数 S = q²(q²−1)/2 は K1820 が q=2,3,5,7 で確認している（6, 36, 300, 1176）。本項はそれを入力として m_L と n を導出し、分布を強制する。S の値を書き換えない"
- type: extends
  target: K2511
  note: "K2511 は交わりが {1, q+1} に収まることと二重数え上げの非線型性を示したが、分布そのものは観測だった。本項は m_L と n を導出して分布が強制されることを示し、q=4 を予測として加える。あわせて K2511 の q=5 の算術を訂正する（主張の結論は変わらない）"
- type: verifies
  target: K2511
  note: "q=3 の {1:360, 4:270} と q=5 の {1:15600, 6:29250} を独立に再現し、二重数え上げの両辺が一致することをゲートした"
- type: related
  target: K2514
  note: "本項の数え上げはモデルを使わない。K2514 の対称行列モデルは独立な説明で、本項の分布からは何も仮定しない"
artifacts:
- path: research/experiments/w3q-spread-regulus-20261216/spreadmodel.py
  role: solver
  note: "spread を完全被覆で列挙し、線あたりの本数・交わらない 2 線あたりの本数・交わり分布・二重数え上げの両辺を計算し、導出した分布と比較する。q=4 は予測として先に置き、計算が一致することをゲートにしている"
- path: research/experiments/w3q-spread-regulus-20261216/output/model.json
  role: data
  note: "q=2,3,4,5 の分布と強制された分布。canonical JSON で 2 回 byte 一致（sha256 4f8b092a7090b00d00cd688767e5aa13b55467277b5811149555e260063d52ba）"
- path: research/experiments/w3q-spread-regulus-20261216/test_spreadmodel.py
  role: verifier
  note: "18 tests。強制分布が各 q で census と一致すること、q=2..25 で整除が成り立つこと、K2511 の 46800 と正しい 191100 の差"
- path: research/experiments/w3q-spread-regulus-20261216/mutate.py
  role: verifier
  note: "7 変異体。制御は緑で 7/7 kill。うち 2 つはゲート自体の変異で、当初は生存した（テストがゲート計数を検査していなかった）ため TestGates を追加して kill した"
---

## 主張

`S = q²(q²−1)/2` を spread の総数、`m_L` を 1 本の線を通る spread の数、`n` を交わらない
2 線を通る spread の数とする。`W(3,q)` の線は `(q+1)(q²+1)` 本、spread は `q²+1` 本の線からなる。

1. **`m_L = q²(q−1)/2`.** `Sp(4,q)` は線に推移的なので `m_L` は線によらない。
   `(spread, その線)` の対を 2 通りに数えて
   `S·(q²+1) = (q+1)(q²+1)·m_L`、よって `m_L = S/(q+1) = q²(q−1)/2`。

2. **`n = q(q−1)/2`.** 1 本の線に交わらない線は `q³` 本なので交わらない 2 線の対は
   `(q+1)(q²+1)q³/2` 個。`(spread, その中の交わらない 2 線)` の対を数えて
   `S·C(q²+1,2) = (q+1)(q²+1)q³/2 · n`、よって `n = q(q−1)/2`。

3. **分布は強制される.** 2 つの spread の共通線数が常に `1` か `q+1` なら、
   `Σ_L C(m_L,2) = Σ_{対} |X∩Y|` から共有 `q+1` 本の対の数は
   `y = (Σ_L C(m_L,2) − C(S,2))/q`、共有 `1` 本の対の数は `C(S,2) − y`。

## 結果

| q | `S` | `m_L` | `n` | 強制された分布 | 実測 |
|:--|:--|:--|:--|:--|:--|
| 2 | 6 | 2 | 1 | {1: 15, 3: 0} | {1: 15} |
| 3 | 36 | 9 | 3 | {1: 360, 4: 270} | {1: 360, 4: 270} |
| 4 | 120 | 24 | 6 | {1: 3060, 5: 4080} | {1: 3060, 5: 4080} |
| 5 | 300 | 50 | 10 | {1: 15600, 6: 29250} | {1: 15600, 6: 29250} |

- `m_L` と `n` は計算値（`2,9,24,50` と `1,3,6,10`）と一致。ゲート。
- `Σ_L C(m_L,2) = C(S,2) + q·y` が各 q で整数解を持つこと、`q=2..25` で整除が成り立つこと。ゲート。
- q=4 は**予測を先に置いて**計算した。`{1: 3060, 5: 4080}` が一致。
- q=2,3,5 の実測は K2511 の公表値と一致（独立再現）。

## 閉じた形（査読による）

`y = q³(q²−1)(q−2)(q²+1)/8`。二重数え上げの `y` と `q=2,3,4,5,7,11` で一致（ゲート）。
`q=2` で 0、`q=3` で 270、`q=4` で 4080、`q=5` で 29250、`q=7` で 514500（q=7 は予測で、
spread の列挙はしていない）。

査読は「`1` か `q+1` の二肢は古典的な定理（spread ↔ ovoid、交わりは `1 mod q`）で、
`S = q²(q²−1)/2` も `W(3,q)` の標準的な spread 数」と指摘した。本項はその出典を確認して
いないので、法則自体を新規とは主張しない。本項の内容は `m_L` と `n` の導出、分布の強制、
`q=4` の予測一致、閉じた形、そして K2511 の算術の訂正。

## 訂正（K2511 の q=5 二重数え上げ）

K2511 は「`q = 5` では左辺 `= 156·C(25,2) = 46800 > 44850 = C(300,2)`」と書いている。
しかし spread 数 300・1 spread 26 本・線 156 本から `m_L = 50` が強制され、左辺は
`156·C(50,2) = 156·1225 = 191100`。`46800` は `m_L = 25` に対応する値で、自分自身の
spread 数と矛盾する。結論（左辺 > 右辺、よって非線型）は `191100 > 44850` で変わらない。
K2511 の該当箇所を訂正済み。

## 限界

- 「共通線数が常に 1 か q+1」は本項でも証明していない。計算した 4 つの q で成立し、
  q=4 では分布ごと予測が当たった、というのが本項の内容。
- q=7 は spread の列挙が予算内に終わらず、本項では計算していない（総数 1176 は K1820 にある）。
- `m_L` と `n` の導出は `S` を入力にする。`S` 自体の証明はしていない。
