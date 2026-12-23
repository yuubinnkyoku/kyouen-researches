# 2026-12-22 Aut_F2 位数分布 (36 F2 同型類) (新ゴール round 81)

前ラウンド: `research/log/2026-12-23-cubic-tower-series-index.md` (round 80 index).

## やったこと

- **`aut_order_census.py`** (新規): f2_isomorphism_classes の aut_order/size から
  Aut_F2 位数分布と F2 形数分布を集計:
  aut 分布 {1:9,2:10,4:4,5:1,6:2,12:2,16:1,18:2,24:2,48:2,720:1};
  forms 分布 {1:181440,2:100800,4:20160,5:4032,6:6720,12:3360,16:1260,18:2240,24:1680,48:840,720:28}。
  rigid 形 181440 (56.25%); total 322560; Σ1/|Aut|=16。
- **K3027** 追加。K3021 に追記。

## 検証

- ゲート AUTDIST/* 2、テスト AutOrderCensusTests 2、全ゲート再実行。lead 計算。

## ファイル

- 新規: `aut_order_census.py`, `output/aut_order_census.json`, `output/aut_order_census.log`
- 更新: `run.py`, `test_sixer.py`, K3021
- 知識: `K3027`
