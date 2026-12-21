# s=12 (k=7) q0 rank prescan, S12-PRESCAN (fast lane s11, 0720z, 2026-12-20)

s=10 で確立した prescan → formscan → achieve → certify パイプラインの
s=12 展開・第 1 段階。s=8 は両窓完了 (K2693/K2694)、s=12 は本 kit が最初。

## 設定

- 盤面: model_points(7,A,B)、30 点、C(30,5) = 142,506 部分集合。
- 原子 (K2701): f_{2r} = N^{7−r}(Im−Re)(z^{2r})、g_{2r} = N^{7−r}(Im+Re)(z^{2r})
  (r=1..7)、1 = N^7 の 15 原子。
- box_q0 pin (K2685 定理 QG、全偶数 s で [PROVED]):
  - **ep−** (φ ∈ (π/25, π/24)、t = A/B ∈ (cot(π/24), cot(π/25)) =
    (7.595754…, 7.915815…)): **box_q0 = +g2+g14**
  - **ep+** (φ ∈ (π/24, π/23)、t ∈ (cot(π/23), cot(π/24)) =
    (7.275540…, 7.595754…)): **box_q0 = +f14+g14 = 2·Im(z^{14})**
- spot: 各窓 16 個の既約有理 spot (B ≤ 20、窓内に分散選択)。
- 各 spot で 142,506 部分集合を BigInt 完全列挙し、box5 = max(us, vs) を
  計算、box_q0 との比較で below 分類、達成値を K2701 の有限形式宇宙
  (support≤2・係数 {±1,±2}) で形式同定。

## 結果 [COMPUTED] (32 spot × 142,506 = 4,560,192 部分集合評価・allOK)

### 達成値集合の不変性 (s=10 の 67 形式に対応)

- 各 spot の達成 distinct 値は **93**、形式同定も **93 形式**、
  **全 32 spot で不変** (値の重複一致 0: distinct 値数 = 形式数)。
- **K2701 系の k=7 実証**: 全 456 万 box 値が形式宇宙に過不足なく一致
  (universeMiss = 0)。
- 分割 (ep−): always-below 40 + conditional 2 + never-below 51 + box = 93。
- 分割 (ep+): always-below 37 + conditional 0 + never-below 56 + box = 93。

### box_q0 の達成 (q0count)

- **ep−: q0count = 82、ep+: q0count = 2、ともに全 spot で定数**
  (s=10 の 42/2 と同様の窓内定数性。82 = 2·41 + 0? s=10 の 42 との
  数論的関係は formscan/certify で解析予定)。

### rank 構造 (rank = box_q0 未満の達成 distinct 値数 + 1)

- **ep−**: rank(t) = 41 (t ≤ 7.7368 側 8 spot) / 42 (7.7692 ≤ t ≤ 7.8889
  側 7 spot) / 43 (t = 7.9091 の 1 spot)。**t について単調増加**。
  条件付き 2 形式 (すべて高 t 側で below):
  - **+f12+1**: below ⟺ t > cross₁、cross₁ ∈ (7.7368, 7.7692)
    (63/8 と 101/13 の間)
  - **+g4+f10**: below ⟺ t > cross₂、cross₂ ∈ (7.8889, 7.9091)
    (71/9 と 87/11 の間)
  - 予想: rank(t) = 41 + [t > cross₁] + [t > cross₂] ∈ {41, 42, 43}
    (s=10 ep− の 27 + 3 条件付き {27..30} と同じ構造、条件付き数は 2)。
- **ep+**: **rank = 38 が全 16 spot で一定**、条件付き 0。
  (s=8 ep+ rank 12 一定 (K2694) と同型。s=10 ep+ は 23/24 の 1 条件付き
  だったので s=12 ep+ が本当に定数かは formscan で全称確認要)。

### s=10 との対照

| 量 | s=8 (k=5) | s=10 (k=6) | s=12 (k=7) |
|---|---|---|---|
| 達成形式数 | ? | 67 | 93 |
| ep− always-below | 15 | 26 | 40 |
| ep− conditional | 2 | 3 | 2 |
| ep− rank | 16-18 | 27-30 | 41-43 (観測) |
| ep− q0count | ? | 42 | 82 |
| ep+ rank | 12 一定 | 23/24 | 38 一定 (観測) |
| ep+ q0count | ? | 2 | 2 |

## 限界

- [COMPUTED]: 有限 spot (各窓 16) の完全列挙による観測。
  always/conditional/never の全称性・rank 公式・cross の精密値は
  次段階の formscan (Sturm 全称) と certify で確定する。
- cross の bracket は float spot 間の挟み撃ち (1e-2 オーダ)。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## ファイル

- `prescan12.js`: prescan スクリプト (NSPOTS 環境変数で spot 数)。
- `model.js`: model_points/box5/cipow (既存 kit と verbatim)。
- `outputs/prescan12.json`: 全結果 (per-spot rank/q0count/belowForms・
  集計 always/conditional/never・achievedInvariant)。
- `MANIFEST-sha256.txt`: sha256 累積。
