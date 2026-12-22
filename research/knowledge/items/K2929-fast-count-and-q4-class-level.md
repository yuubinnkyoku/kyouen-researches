---
id: K2929
title: "高速点数カウンタ fast_count (F_64: 69.6s→0.16s, 435倍) で q=4 のクラスレベル検定を実現 — (0,2) は exact と整合 (p .26)・size 比例を棄却 (p .023)、(1,1) は逆に size 比例寄り (exact p .024, prop p .95)。q=3 の (1,1) と食い違う軽い緊張"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- fast projective point counter via lookup tables; first q=4 class-level tests
- q=4 bucket (1,1) favours size-proportional, q=3 did not
relations:
- type: supersedes
  target: K2928
  note: "点数カウンタのコスト壁は fast_count で解消 (F_64 435倍)。q=4 class-level を実施"
- type: extends
  target: K2925
  note: "q=3 の class-level に続く q=4 の class-level 検定 (buckets (1,1), (0,2))"
- type: depends_on
  target: K2904
  note: "F_4→F_16 部分体埋め込み {0,1,6,7} (F_64 では w=58)。これを使わないと点数が誤る"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/fast_count.py
  role: solver
  note: "射影点 (先頭非零=1) を chart 分割し、chart (1,y,z,w) は w の Horner で評価"
- path: research/experiments/w3q-sixer-stabilizer-20261218/fast_count_check.py
  role: verifier
  note: "cubic.count_points と q=4,9,16,25,27,64 で完全一致; 時間も記録"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/fast_count_validation.json
  role: data
  note: "match true (q=4..64), q=64 old 69.63s → new 0.16s"
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_level_q4_buckets.py
  role: solver
  note: "500 標本 (seed 22222) → 349 滑らか → (1,1) 63, (0,2) 63 候補; t3 は #X(F64) via fast_count"
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_level_q4_buckets_summary.py
  role: verifier
  note: "exact/比例 share の chi² と MC p → output/class_level_q4_buckets_summary.json"
---

## 1. 高速点数カウンタ `fast_count`

`cubic.count_points` は 20 項の三次式を GF メソッド呼び出しで各射影点について評価するため
F_64 (266,305 点) で 69.6 s かかっていた (`K2928`)。GF の要素は int、`_mul_table` もあるので、
加算・乗算テーブルを作り int のインデックス参照で評価する実装を書いた。

- 射影点は「先頭の非零座標 = 1」で正規化: chart (1,y,z,w) の q³ 点 + (0,1,z,w) + (0,0,1,w) + (0,0,0,1)。
- 大きい chart (1,y,z,w) は w について Horner:
  `A_j(y,z) = Σ_{e: w-exponent j} c_e y^b z^c` を作り、w ごとに `((A3 w + A2) w + A1) w + A0`。
- **検証**: `cubic.count_points` と q=4,9,16,25,27,64 で完全一致。
  時間: q=64 **69.63 s → 0.16 s (435×)**、q=27 2.82→0.011、q=25 1.86→0.008、q=16 0.44→0.005。
- 途中のバグ: (i) 最初はアフィン点 q⁴ を列挙して不一致 → 射影点に修正、
  (ii) Horner の係数順を逆に unpack → 修正。
- **F_4 の埋め込み**: F_16/F_64 では部分体は整数 0..3 ではない (`K2904`)。
  F_16 は w=6 で {0,1,6,7}、F_64 は w=58。`x²+x+1=0` の根 w で埋め込む。
  確認: Fermat で F4 45, F16 369, F64 4545 (= 1+256+16·7, 1+4096+64·7) ✓。

## 2. q=4 のクラスレベル検定 (初)

500 標本 (seed 22222) → 349 滑らか (`gf4_smooth`)。t1=#X(F4), t2=#X(F16), t3=#X(F64)。

| bucket | N | 観測 [t3順] | exact share | exact χ² / p | size 比例 χ² / p |
|---|---|---|---|---|---|
| (1,1) | 63 | [3, 27, 33] (t3=7,1,−2) | (.0138, .3515, .6347) | **7.48 / .0239** | **0.12 / .9519** |
| (0,2) | 63 | [25, 38] (t3=0,3) | (.4698, .5302) | **1.35 / .2601** | **5.61 / .0227** |

- **(0,2): exact と整合、size 比例を棄却** — q=3 (`K2925`) と同じ結論。
- **(1,1): 逆に size 比例寄り** — exact は p .024 で棄却、size 比例は p .95。
  主因は C9 (t3=7) が 3 個 (exact 期待 0.87、P(≥3) ≈ .06) と C14 が少なめ。
  q=3 の (1,1) (N=110) は exact と整合し size 比例を棄却していた (`K2923`) ので、**食い違う**。

## 解釈

- 高速化で q=4 の class-level が 20 秒で回るようになった。
- (0,2) は exact 支持。 (1,1) は q=4 で exact に対して軽い緊張 (p .024, N=63)。
  N が 63 と小さく、q=11 の trace 緊張 (p .005) と同様 **要追試の軽い異常** として記録。
- q=3 と q=4 で (1,1) の結論が食い違うのは気になる。追加サンプル + 他の q で決着させたい。

## 検証

- ゲート `FASTC/*`・`QC4/*`、テスト `FastCountTests`・`Q4ClassLevelTests`。
