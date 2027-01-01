# 6頂点swap例外169型のmisère直和

## 設定

入力は `research/experiments/game-structure/output/game_structure_20261003_complexes.json` の
`censuses[5].exception_isomorphism_classes` にある169同型クラスである。
`output/results.json` に記録した入力SHA-256は
`0f80e0af49da7f2fba3792e8a3109fce0f89bf4ff80f0c1dc047262bec19c47e`。
各クラスについて `minimal_forbidden` から安全族を再構成し、公開済みの
`safe_mask` と完全一致することを計算前に確認する。

ゲームは、禁止集合を含まない限り未選択点を一つ追加する配置ゲーム。
直和は各成分を互いに素な6頂点コピー上で独立に動かす disjunctive sum である。
通常Grundy値 `g` は終端0、misère補助値 `h` は終端1で、それ以外はどちらも
子供の値のmexとする。したがって `h=0` がmisère P、`h>0` がNである。
以下では公開クラスの配列順のindexを使い、index 8を `C6` と呼ぶ
(`safe_mask=133430449439`, `minimal_forbidden=[5,6,9,18,40,48]`)。

## 結果

| 対象 | 個数 | 根 `h` | 訪問状態数 | 性格 |
|---|---:|---|---:|---|
| 単一クラス | 169 | 全て0（`g`も0） | クラスごとに全安全状態 | 完全計算 |
| 順序を同一視したペア `i<=j` | 14,365 | 全て0 | 11,469,267 | **完全計算** |
| 同型3コピー `(i,i,i)` | 169 | 全て0 | 4,063,067 | **完全計算** |
| 相異なる3型の固定seed標本 | 200 | 全て0 | 4,664,950 | seed 20270101の標本 |
| C6の1〜4コピー（Python） | 4 | 全て0 | 18 / 324 / 5,832 / 104,976 | 指定ケースの完全計算 |
| C++の指定ケース | 33 | 全て0 | 19,428,532 | 指定ケースの完全計算 |

C++の33ケースは、C6の1〜5コピー、8個の同型4コピー、20個の固定seed
（20270102）ランダム4型の組合せである。C6の5コピーは1,889,568状態を
全て訪問して `h=0` だった。全ケースで、報告された訪問状態数は安全状態の
直積の大きさと一致する。個別のindexと状態数は `output/case_metadata.json`
と `output/cpp_results.txt` にある。

## 独立検証

- `scripts/compute.py`: 安全族を層別にした反復DP。ペアは `x*64+y`、
  三つ組は `x*4096+y*64+z` のindexを使う。
- `scripts/sum_dp.cpp`: 6ビット/成分のキーを直接使う独立した再帰DP。
  ハッシュ表を持ち、状態数の上限や打ち切りはない。
- `scripts/verify.py`: `minimal_forbidden` から直接作る再帰、ペアの逆順
  index `y*64+x`、三つ組以上の積状態再帰で再計算する。全安全積状態を
  訪問したことも検査する。`--slow` はC6の5コピーもPythonで再計算する。

`verify.py --slow` は **15,750チェック全て通過** し、不一致0、独立再計算の
スキップ0だった。7ビット/成分の整数キーを使う積状態再帰も含め、結果は
`output/verification.json` に記録した。

## 再現

repo rootで次を実行する。

```bash
python research/experiments/misere-exception-direct-sums-20270101/scripts/compute.py

tmp=$(mktemp -d)
g++ -O3 -std=c++17 -Wall -Wextra \
  research/experiments/misere-exception-direct-sums-20270101/scripts/sum_dp.cpp \
  -o "$tmp/sum_dp"
"$tmp/sum_dp" \
  < research/experiments/misere-exception-direct-sums-20270101/output/cpp_cases.txt \
  > research/experiments/misere-exception-direct-sums-20270101/output/cpp_results.txt
python research/experiments/misere-exception-direct-sums-20270101/scripts/verify.py --slow
rm -rf "$tmp"
```

## 主張の範囲

**完全に列挙したのは、169型から作る順序を同一視した2成分直和14,365個と、
同型3コピー169個までである。** ランダム三つ組・四つ組とC6コピー列は、
記録した有限ケースの計算であり、全三つ組・全四つ組や任意個数への証明ではない。

「169例外型の**初期空配置**から選んだ成分による**空でない**任意有限直和は
すべてmisère P」という全称命題は、これらの結果が支持する**未証明の予想**である。
空直和は終端で `h=1` なので除外する。各成分の任意後続局面、他の盤サイズ・
他の禁止族・通常プレイへは拡張しない。
