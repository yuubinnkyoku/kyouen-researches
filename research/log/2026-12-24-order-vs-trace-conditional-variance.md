# order vs trace を条件付けた分散説明力 (新ゴール round 36 / 丸 392–394, 2026-12-24)

round 36 は K3110 の trace 条件付けに加え、**order** と **joint (trace,order)**
条件付けの η² を Haar / q=2 で比較した (K3115)。

## K3115: order vs trace (trace_order_conditional_variance.py)

- Haar: **order が trace を上回るのは ds36 (.6076 vs .3127) と tri45 (.6780 vs .3654) のみ**;
  残り8 sets は trace 優位 (lines .7729, sixers .5027, int/flags .6628,
  skew .6737, pairs .7396, sixerline .8853)。
  - exact: ds order 401/660; tri order 179/264; lines order 553/1320;
    sixerline order 439/1375。
- **q=2**: order 優位が ds36, tri45, int135, flags135 の4つに増える; 他6 sets は trace 優位。
- **joint (trace,order)**: 25 類 → **21 buckets** (衝突 C4/C18, C7/C12/C21, C10/C22);
  **η²_joint ≥ max(η²_trace, η²_order)** が全 scheme×regime。
  Haar joint 例: lines 299/320=.9344, ds 2371/2880=.8233, tri 2419/2880=.8399,
  sixers131/160=.8188, int/flags251/280=.8964, skew331/360=.9194,
  pairs271/280=.9679, sixerline/dsline239/250=.9560。
- 検証: joint≥both, 21 buckets/collisions, Haar order-better only ds/tri,
  q2 order-better ds/tri/int/flags, flags=int, sixerline=dsline — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3110 と整合)。

## 検証・数値

- **917 ゲート 0 失敗** (前回 914 + ETAORD 3)、**594 テスト OK** (前回 591 + 3)。
  (最初の gate 実行で per_scheme dict の key 順序により 1 失敗 → sorted 比較に修正。)
- K3115 validation エラー 0。
- 新規 K: **K3115**。
- 新規 script: `trace_order_conditional_variance.py`;
  出力: `output/trace_order_conditional_variance.{json,log}`,
  `output/run_round36_checks.log`。
- 注: 当初 K3114 として push したが、他レーンが
  `K3114-oddq-mod4-shadow-linear-certificate.md` を追加したため、
  **K3115 へ再採番** (自分のファイル・参照のみ更新; 他レーンの K3114 は変更せず)。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. 他の class 不変量 (order only, centralizer 等) による分散分解。
2. group algebra center dim25 と V-center dim10 の kernel; e_i の V 上行列。
3. 11 incidence maps が生成する部分代数; v1,v2 の意味/Gram 189; 37 の起源。
4. C12/C13 の理由, torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近,
   g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `trace_order_conditional_variance.py`
- `output/trace_order_conditional_variance.{json,log}`, `output/run_round36_checks.log`
- K: `research/knowledge/items/K3115-order-vs-trace-conditional-variance.md`
