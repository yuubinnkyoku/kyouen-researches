# ray-termination-1450z-20261219 — 共鳴レイ再開なしキット (fast lane s11)

K2672 の共鳴レイ (11,7) family A/B の**全メンバーにわたる再開なし定理**
(タイ勝者形・手証明)・底窓 BW1 による厳密整数必要条件・第二フリップ予測の
反駁証明・ktpi j=7..12 拡張。K2672 の無限族予想の反駁は同日の並行
1500z セッションが K2673 (証明書つき全メンバースキャン + ウィンドウ競合
理論) として 14:51Z に先に出版しており、本キットは K2673 の帯判定の
独立検証 (50 レコード完全一致) と、K2673 のスキャン上限 (m ≤ 272/245)
・補題適用範囲 (x ∈ (0,2)) を超える全 m の再開なし証明を提供する
(詳細は `proof.md` と K2673/K2674)。

## K2673 (並行セッション) との関係

- 同じ K2672 の予想を独立に解決した。帯の判定 (famA [0,52]・famB [0,21]・
  終端 m=53/22) は K2673 が証明書つきで先に出版。本キットは独立実装
  (WD_core のみ K2666/K2670 から共通 verbatim) で famA m=21..56・
  famB m=12..25 の 50 レコードが完全一致することを確認した。
- 本キットの新規寄与: (1) 全 m の再開なし定理 (K2673 はスキャン m ≤ 272/245
  かつ補題は x ∈ (0,2) 前提、famA は m ≈ 354 で x > 2 に達する)、
  (2) 必要条件 2|x_R| ≤ |x_{k−2}| の厳密整数版 (δ = 2xφ で K2673 の
  crossover x = 2/3 記述と同値・x=2/3 自体は1次近似で厳密境界は
  x* = 2/3 − O(φ²))、(3) 第二フリップ予測の反駁証明 (全 m)、
  (4) ktpi j = 7..12 の計算拡張。

## 結果 (要約)

- **family A = {(13+11m, 8+7m)}: failure は m ∈ [0, 52] の 53 点ちょうど**
  (m = 0..20 は K2672、m = 21..52 は本キットの新規 32 点で K2673 と一致)。
  終端 m = 53 (k=596, t=379)、相対マージン 3.3e-4 の紙一重。
- **family B = {(10+11m, 6+7m)}: failure は m ∈ [0, 21] の 22 点ちょうど**
  (m = 0..11 は K2672、m = 12..21 は新規 10 点で K2673 と一致)。
  終端 m = 22 (k=252, t=160)。
- **終端機構 [PROVED]**: 底窓 BW1 = {r0−, r1(+-), r_{k−1}(++), r_k(−+),
  r_{k−2}(++)} の値は厳密に |x_{k−2}| で、これが 2|x_R| (タイ値) を割ると
  非failure。全 46 計算レコードで fail ⟺ 2|x_R| ≤ |x_{k−2}|、非failure 点
  では W = |x_{k−2}| が厳密勝者。
- **再開なし [PROVED]**: m ≥ 53 / m ≥ 22 で W < タイ値 (タイ勝者形)。
  m ≤ 128 / 96 は厳密スイープ、以降は δ > 2φ の有理数境界証明。
- **第二フリップ予測 (1345z addendum, m ≈ 225) は誤り**: A/B ラベル境界は
  δ = φ で 2φ = δ ではない。δ/φ → ∞ により B 型のまま (famA m ≥ 16,
  famB m ≥ 1 で証明済み・スイープ一致)。
- ktpi j·(22,7) は j = 7..12 も全 failure (CK 成立)。終端未発見。
- ネガティブコントロール 8/8 非 failure・決定性 2 回 byte 一致。

## 構成

- `scripts/ray_termination.py` — 検証済みキット。model_points/rung_coords/
  WD_core/WD_full_subsets/WD_core_b/tt_ties(pt_label/structure_spans は
  K2672 キットから verbatim、WD_core は K2666/K2670 から verbatim)。
  新規: cipow_fast・rung_coords_fast・model_points_fast・tt_ties_f・
  onesided_spans/mixed_spans (診断用)・criteria (C0/CB/C1/CK)・
  bottom_window (厳密必要条件)・sweep モード。
- `outputs/validate.json` — all_ok: cipow_fast vs cipow 693・rung_coords_fast
  440・model_points_fast 275・WD_core_b vs WD_core 40・tt_ties_f 319・
  full-subset 18・出版アンカー 11・フリップ判定・底窓境界 6 スポット。
- `outputs/famA-21-56.json` / `famB-12-25.json` — レイ全メンバーの W/D/fail
  と全診断フィールド。
- `outputs/famA-samples-60-80-100.json` — 再開なしサンプル。
- `outputs/spot-*.json` — 終端近傍ネガティブコントロール 8 点。
- `outputs/sweep-famA-0-128.json` / `sweep-famB-0-96.json` — 必要条件
  2|x_R| ≤ |x_{k−2}| の全 m 厳密スイープ (famA [0,52]・famB [0,21] で真)。
- `outputs/ktpi-7-12.json` — k/t ≈ π サブレイ j = 7..12。
- `outputs/determinism-famA.json` — 2 回実行の canonical SHA256 一致。
- `proof.md` — 補題 B1/B2・必要条件・再開なし定理・第二フリップ不存在の
  手証明と [COMPUTED]/[PROVED]/[限界] 区分。

## 再現手順

```sh
python3 scripts/ray_termination.py validate
python3 scripts/ray_termination.py fam A 21 56 OUT.json
python3 scripts/ray_termination.py fam B 12 25 OUT.json
python3 scripts/ray_termination.py ktpi 7 12 OUT.json
python3 scripts/ray_termination.py ray A 60,80,100 OUT.json
python3 scripts/ray_termination.py spot 596 379 OUT.json
python3 scripts/ray_termination.py sweep A 0 128 OUT.json
python3 scripts/ray_termination.py sweep B 0 96 OUT.json
```

Python 3.12 標準ライブラリのみ。famA 21..56 は約 80 秒。

## エピステミック状態

有限計算はすべて厳密・決定的 [COMPUTED]。補題・再開なし (タイ勝者形)・
第二フリップ不存在は手証明 [PROVED]。「failure はすべて TT タイ勝者」は
762+ スポットの観測で全称証明がないため、failure 集合確定はこの仮定条件つき
(タイ勝者形の再開なしは無条件)。ktpi 族の無限性は未解決。
check.py/build.py は repo checkout なしのため未実施 (慣例開示)。
