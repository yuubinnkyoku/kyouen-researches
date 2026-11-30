# doily（GQ(2,2)）上の Kyouen ゲーム — s=1 と s=2

一般四角形 GQ(2,2)（doily）を Kyouen 盤として使う最初の実験。
点は `{1,...,6}` の 2 元集合 15 個、直線は 3 個の 2 元集合への分割 15 個で各直線 3 点。
点 `{i,j}` と `{k,l}` が共線とは互いに素なこと。

## 結果

| s | 意味 | 安全位置 | 極大サイズ（個数） | Grundy | 最大 |
|---:|---|---:|---|---|---:|
| 1 | どの 2 点も共線でない（partial spread） | 192 | 3 (20), 5 (6) | `(|S|+1) mod 2` | 1 |
| 2 | 直線を 1 本も含まない | 7,945 | 6 (10), 8 (60), 9 (15), 10 (6) | {0,1,2,3} | **3** |

- s=1 は完全パリティ。極大集合は 20 個の triad（3 元集合上の 3 辺）と 6 個の ovoid（星）。
  両方とも奇数サイズなので K1298 より Grundy は残り手数の偶奇だけで決まる（K1461）。
- s=2 はパリティ混在で Grundy 3 まで出る。極大サイズ 10 の 6 個は ovoid の補集合（K1462）。
- 極小ブロッキング集合の全数はサイズ 5 が 6（ovoid）、6 が 15（`K_4`）、7 が 60、9 が 10 で計 91。

## ファイル

- `scripts/doily_game.py` — 盤の構成、s=1/s=2 の完全 Grundy、`output/doily_spectrum.json`
- `scripts/doily_signature.py` — 極大拡大サイズ `E(S)` の分布と局所パリティ則の検査、`output/doily_signature.json`
- `scripts/doily_identify.py` — 極大集合の同定、補集合の極小ブロッキング性、`output/doily_identify.json`
- `scripts/small_boards.py` — PG(2,2)、3x3 rook 盤、AG(2,3)、`output/small_boards.json`

## 独立検証

| ディレクトリ | 内容 |
|---|---|
| `independent_s1/` | s=1 の独立実装（1 秒未満）。サイズ別 Grundy 表と極大 26 個が一致 |
| `independent_s2/` | s=2 の独立実装。7,945 位置と `M[k][g]` の全セルが一致 |
| `independent_grid33/` | 3x3 rook 盤 s=1/s=2。265 位置と最大 Grundy 3 が一致 |
| `independent_counts/` | partial spread のサイズ別個数（1, 15, 60, 80, 30, 6）を全数と閉じた形の 2 通りで一致確認 |
| `independent_structure/` | ブロッキング集合・極小ブロッキング集合・spread の全数と dual 検査 |
| `independent_dual/` | 双対盤（15 直線を点とみなす）での同一スペクトル |
| `independent_theorem/` | K1298 の局所形（`E(S)` が一色なら `G=(M−|S|) mod 2`）の監査 |
| `independent_counts/SUMMARY.md` | 交差族の分類（星か三角形）による閉じた形 |

## 再現

```sh
python research/experiments/gq22-spread-blocking-20261201/scripts/doily_game.py
python research/experiments/gq22-spread-blocking-20261201/scripts/doily_signature.py
python research/experiments/gq22-spread-blocking-20261201/scripts/doily_identify.py
python research/experiments/gq22-spread-blocking-20261201/scripts/small_boards.py
```

すべて `2^15`（小盤は `2^9`, `2^7`）の完全列挙で、乱数は使わない。
