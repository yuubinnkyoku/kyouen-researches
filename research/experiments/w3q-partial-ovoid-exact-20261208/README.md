# W(3,q) の最大 partial ovoid（cap 数）: μ(5)=18 の厳密決定と μ(7) の現状

`K1824` の実験コード。`K1518` の K(s) ラダーの `s=1` 段、すなわち
`K(1) = max{|S| : すべての等方直線と高々 1 点で交わる}` を扱う。

## 問い

`W(3,q)` の点は `F_q^4` の 1 次元部分空間（すなわち `PG(3,q)` の全点）、
2 点 `x,y` が共線なのは `B(x,y)=0` のとき。**partial ovoid（cap）**は
どの 2 点も共線でない点集合で、全直線と高々 1 点で交わることと同値。
その最大サイズを `μ(q)` と書く。

双対 GQ により、これは `Q(4,q)` の **partial spread**（互いに交わらない直線の
最大個数）に等しい。本実験は両方の模型で同じ値を出し、片方が他方の検算になる。

既知の上界は Tallini（q 奇数）の `μ(q) ≤ q²−q+1`
（Anil Kumar–Prajapati arXiv:1601.04133 Thm 4.9 が明示。原典は
G. Tallini, *Mitt. Math. Sem. Giessen* **201** (1991) 141–147）。
q 奇数での達成例は `q=3` の `2q+1 = 7 = q²−q+1` のみで、
`q>3` では達成も非達成も知られていない。

## 結果

| q | μ(q) | 状態 | Tallini 上界 | 備考 |
|---|---|---|---|---|
| 2 | 5 | **厳密** | — | ovoid（q 偶数なので `q²+1`） |
| 3 | 7 | **厳密** | 7 | 上界が達成される。`K1463` の全数 40,055 と一致 |
| 5 | **18** | **厳密（本実験）** | 21 | 上界は未達。`K1600` は `18 ≤ K(1) ≤ 25` だった |
| 7 | 33–43 | 未決 | 43 | 下界 33 は `K1513` の MILP と独立に一致 |

要点:

- `μ(5) = 18` は上界と下界が一致した新しい厳密値。`K1600` の 18 は下界だった。
  `q²−q+1 = 21` は q=5 で**達成されない**ので、「q 奇数の値は `q²−q+1`」という
  形の主張は偽である。
- 厳密値 3 個は `(q+1)²/2` の ±1 に入る（7 対 8、18 対 18、33 対 32）。
  Tallini 上界はその約 2 倍で、q が大きいほど差が開く。
- `μ(7)` は未決。343 点に落とした厳密探索が node 上限内に終わらないため、
  「33 ≤ μ(7) ≤ 43」を主張する（下界の 33 点は検証済み、上界は Tallini）。

## ファイル

| path | 役割 |
|---|---|
| `w3q.py` | `W(3,q)` の模型と、座標からの独立検証（全直線を別経路で構成） |
| `cap_exact.c` | 最大 clique の分枝限定（彩色上界）。幾何モードと任意グラフモード |
| `cap_ils.c` | 反復局所探索（下界と witness の生成）。決定的 |
| `q4_dual.py` | `Q(4,q)` を独立に構成し、partial spread の最大値を出す |
| `stabiliser.py` | `p0` の安定化群の 343 点（q=7）への推移性を transvection で確認 |
| `two_level.py` | 近傍 2 段還元の試み（**失敗**。下記） |
| `test_exact.py` | 分枝限定をランダムグラフ 240 例で全数え上げと比較 |
| `run_all.py` | 全出力を決定的に再生成 |

`cap_exact` と `cap_ils` はビルドが必要:
`gcc -O2 -o cap_exact cap_exact.c`、`gcc -O2 -o cap_ils cap_ils.c`。

## 検証の階層（何が証明で何が計算か）

1. **分枝限定の正しさは単体テストで担保**する。ランダムグラフ 240 例
   （n ≤ 18、5 種の密度、固定種）で全数え上げと一致（`output/unit_test.json`）。
   これは「上界の取りこぼし」が proof に見える事故を防ぐため。
2. **witness は 2 つの独立模型で検査**する。`W(3,q)` 側は座標から
   `B(x,y) ≠ 0` を全対で確認し、さらに別経路で構成した全直線との交わりが
   すべて 1 点以下であることを確認（`w3q.check`）。`Q(4,q)` 側は
   `Q(x)=x0²+x1x2+x3x4` の等方点と直線から skew グラフを作り、同じ最大値を得る。
3. `μ(7)` の 33 は**下界**であって proof ではない。

## 失敗した近道（記録）

「`H` が点推移的なら `α(H) = 1 + α(H[N(v0)])`」を使って 343 点を 48 点に
落とそうとしたが、**clique 版では近傍ではなく非近傍に落ちる**ので還元にならない。
`two_level.py` はその誤った方向の実装で、`q=3` で `6`（正解 `7`）を返す。
正しい方針は `cap_exact --pin`（343 点）で、これは既に 1 段目の還元そのもの。
`q=3` の既知値が即座に誤りを暴いた。

## 再現

```sh
gcc -O2 -o cap_exact cap_exact.c
gcc -O2 -o cap_ils cap_ils.c
python run_all.py            # q=7 の厳密探索は node 上限つき
python run_all.py --quick    # 高価な探索を飛ばす
```

出力は `output/` に固定順・固定種で書かれ、2 回の実行で byte 一致する。
`q=7` の厳密探索は `"complete": false` と node 数を記録する
（上限で打ち切った数を個数として報告しない）。

## 出力の sha256（2 回の実行で byte 一致、LF 固定）

```
0a5891ce43b98d8b110829a9c94ab9da59b42ced16f159b76b73cfb48d188b09 *output/exact_q2.json
13c20c8fe8728ed8c12d727f381e137dd1a389cceaaec8aede94c63be584c8c4 *output/exact_q3.json
b46f2d91086b58d02c8c293e573badf1d28de2dc0f57d72ee27832e1477c2a04 *output/exact_q5.json
455653750f102347120aa1c30cfcba82a3b448b090ed1a21d6d1bf416d78c871 *output/exact_q5_pin.json
0f6c42916b84b737a026db543e21ab9e71d65a721a91f3025a013f46ab935804 *output/exact_q7_pin.json
d80069cdcb22ada52293b0cb407d27ab3d3d6f806c77d9ab297cdb8d821ab82c *output/ils_q7.json
c261ac4c574af01769029671f6c57d4786e0a5311cdc88c5182da42568080941 *output/q4_dual_q3.json
3d456ba9c9d9c7168e84f9a58181b1ab0c125d51c8c6fcf7bb0ed56c246ad862 *output/q4_dual_q5.json
22df9d5bc05cae8553160871833585e05d28ad4b0aacc54fba93bc28ed48e549 *output/summary.json
2cc155875c5f6fbd5c868c175a2b2074a95a7b8388a6cc8dd5f485487052fb14 *output/unit_test.json
```
