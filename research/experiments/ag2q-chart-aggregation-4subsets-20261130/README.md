# K1449: チャート別 4-部分集合 u-ヒストグラム集計 (K1444 残務の secant 閉形式)

research/experiments/ag2q-chart-aggregation-4subsets-20261130/

## 内容

正規形 hyperoval H={P(t)}∪{INF,N} の各チャート (tangent/conic-secant/external) に
ついて C=H∖ℓ∞ の全 4-部分集合を u(S) で集計し、閉形式を確定する。

- **secant [PROVEN・全称]**: h 奇数 N3=0, N5=q(q−1)(q−2)/8, N6=q(q−1)(q−2)(q−6)/24。
  h 偶数 N3=(q−1)/3, N5=(q−1)(q−4)(q+2)/8, N6=(q−1)(q³−8q²+12q+16)/24。
  ケース別 (i)〜(iv) 内訳も閉形式で確定 (PROOF.md)。
- **tangent [組み立て]**: N3=q(q−1)(q−2)/24 (K1443 定理T), N6=C(q,4)−N3。
- **external [FINITE]**: N3=(q+1)/3 [h奇]/0 [h偶] (K1442 再照合)。
  N5/N6 は q≤128 全列挙データとして記録 (閉形式は次課題)。
- u=4 は 3 チャートとも不在 (K1444/K1445/K1447 と整合・機械再確認)。

## ファイル

- probe_chartagg.py: 決定的 probe (per-q phase + merge・乱数不使用)
- out/chart_agg_q{2,4,8,16,32,64,128}.json: per-q 公式出力 (2走 byte 同一)
- out/chart_agg_all.json: merge 出力
- PROOF.md / README.md / MANIFEST.md / fresh_run.sh

## 実行

```sh
for q in 2 4 8 16 32 64 128; do python3 probe_chartagg.py $q; done
python3 probe_chartagg.py merge   # ALL_OK
```

## スコープ

secant/tangent は全称。external の N5/N6 は有限データ。
標準 11×11 空盤・19 roots・二石root {60,27}・第三手 {100,108}・S2・
全 closure class は全時点 UNKNOWN・verdict 不消費。
