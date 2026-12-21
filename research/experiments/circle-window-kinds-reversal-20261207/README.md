# 円窓の種類数逆転帯（K0232 Layer 2）: 出版round4データへの独立再集計

2026-12-07。K0232（円窓B457・scope-unclear）の bounded advance が次ステップとして挙げていた
「round4 fixed-side データの集計による最小 Layer 2 反例の確認」を完了した。

## 主張（有限計算・computed）

出版済みの13円データ `research/experiments/original-claims/output/round4_circle_windows.json`
（commit 9a574ca8 でpin）について、点集合からの独立再計算で次を確認した。

1. **出版データの完全再検証**: 156件すべての `fixed_side_checks` が点集合からの再計算と一致（0不一致）。
2. **種類数逆転の確定**: 同一完全点数 m・同一固定窓 n での種類数比較
   kinds(n, class) = max over class of |S_n(P)|（S_n は n×n 整数正方形窓の実現点数スペクトル）は、
   「q≥3 なら種類が多い」という無制限の全称読みに対して反例を持つ。
   - **最小反例 (m, n) = (4, 2)**: denominator_3_4（q=3）は |S_2| = 3 種、
     integer_axial_4（q=1）は |S_2| = 4 種。
   - m=4 の逆転帯は n ∈ [2, 5]、n ≥ 6 で q≥3 ≥ q≤2 が安定（掃引 n ≤ 14）。
   - m=6 の逆転帯は n ∈ {3} ∪ [5, 12]、n ≥ 13 で安定（掃引 n ≤ 21）。
   - 種類数の 0（空窓）を含めない規約でも逆転帯は同一。
3. **Layer 1（十分大きい窓）との整合**: これらの円対では「十分大きい」の発端は
   n=6（m=4）・n=13（m=6）であり、それ未満で逆転する。Layer 1 の主張とは矛盾しない。

## エピステミックな限界

- 13円（うち q≥3 は2円・m=4 と m=6 に各1円）への有限観察である。他の m・他の円での
  逆転帯の一般特徴付けは open のまま。
- 本計算は「無制限全称読みの反証」と「K0232 Layer 2 の確認」を確定するが、
  K0232 Layer 3（統計的傾向）の母集団・量化は引き続き未指定で、status は scope-unclear のまま。
- 反証されるのは「同じ m・同じ n なら常に q≥3 の種類数 ≥ q≤2」という読みのみ。

## 再現

```sh
python3 research/experiments/circle-window-kinds-reversal-20261207/scripts/kinds_reversal_aggregation.py \
  research/experiments/original-claims/output/round4_circle_windows.json \
  research/experiments/circle-window-kinds-reversal-20261207/output/kinds_reversal_aggregation.json
```

repo root から。Python 標準ライブラリのみ。入力は出版済み round4 データを改変なく参照する
（本実験には入力を複製しない）。3独立実装で一致を確認済み:
出版 round4_circle_windows.py（第一）・集計セッションの in-sandbox JS（第二）・
本スクリプト（第三）。fail-closed: 出版 `fixed_side_checks` との不一致があれば rc=1。

## ファイル

- `scripts/kinds_reversal_aggregation.py`: 検証・集計スクリプト
- `output/kinds_reversal_aggregation.json`: 全結果（per-n の種類数・逆転フラグ・帯・onset）
- `MANIFEST-sha256.txt`: 上記ファイルの sha256
