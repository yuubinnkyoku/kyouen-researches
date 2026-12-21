# W(3,3) のヘミシステム — Kyouen の s=2 が天井に到達する唯一の点

点は `F_3^4` の 1 次元部分空間 40 個、直線はシンプレクティック形式
`B(x,y) = x_0 y_1 − x_1 y_0 + x_2 y_3 − x_3 y_2` に関する等方 2-空間 40 個（各 4 点）。

## 天井補題

`GQ(q,q)` では各点が `q+1` 本の直線上にあり全直線が `(q+1)(q²+1)` 本なので

```
(q+1)|S| = Σ_L |S ∩ L| <= s (q+1)(q²+1)  ⟹  |S| <= s(q²+1)
```

等号は全直線がちょうど `s` 点を含むときに限る。

## W(3,3) の K(s) ラダー（天井 10s）

| s | 天井 | K(s) | 達成 | 個数 | 正体 |
|---:|---:|---:|---:|---:|---|
| 0 | 0 | 0 | ✓ | 1 | 空集合 |
| 1 | 10 | 7 | ✗ | 2,880 | 極大 partial ovoid |
| 2 | 20 | **20** | ✓ | **432** | ヘミシステム |
| 3 | 30 | 29 | ✗ | 360 | 最小ブロッキング集合の補集合 |
| 4 | 40 | 40 | ✓ | 1 | 全点 |

`s=1` と `s=3` の不足はどちらも「サイズ 10 の ovoid が無い」ことに帰着する。
exact-t ソルバで `t=1 → 0 解`、`t=2 → 432 解`、`t=3 → 0 解` を直接確認。

## doily（q=2）との対比

天井 `5s` は `0, 5, 10, 15` すべて達成（ovoid が 6 個存在）。偶奇で達成される天井が変わる。

## 432 個のヘミシステムの不変量

- 補集合で閉じる（216 対）。
- 相互交差 `|S ∩ S'|` は `0` が 216 対、`4..16` が 2 刻みで対称、合計 `C(432,2) = 93,096`。
- 内部共線次数は全点で 4（20 頂点 4 正則、辺 40 本 = 直線 40 本）。
- 各ヘミシステムは 90 個の非等方 2-空間のうち 10 個を含む。

## ファイル

- `scripts/w33_hemisystem.py` — 各直線とちょうど t 点で交わる集合の厳密列挙（単位伝播つき DFS）
- `scripts/w33_hemisystem_invariants.py` — 432 個の不変量
- `scripts/doily_ladder.py` — doily の全 2^15 列挙によるラダー
- `scripts/w33_ladder.py` — 3 つの既存成果物からラダーを組み立てて天井を検査
- `output/` — `w33_hemisystem.json`、`w33_hemisystem_invariants.json`、`w33_ladder.json`、`doily_ladder.json`
- `independent_*` — 独立実装（ILP、探索、構造、ラダー、天井補題、doily、文献、q=5）

## 再現

```sh
python research/experiments/w33-hemisystem-20261201/scripts/w33_hemisystem.py
python research/experiments/w33-hemisystem-20261201/scripts/w33_hemisystem_invariants.py
python research/experiments/w33-hemisystem-20261201/scripts/doily_ladder.py
python research/experiments/w33-hemisystem-20261201/scripts/w33_ladder.py
```

すべて決定的。`w33_hemisystem.py` は数秒。
