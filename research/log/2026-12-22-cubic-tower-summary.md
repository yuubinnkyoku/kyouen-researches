# 2026-12-22 底変換タワー総覧 (q=2..262144) の合成 (新ゴール round 28)

前ラウンド: `research/log/2026-12-22-cubic-f131072-f262144-base-change.md` (K2976)。
18 体すべての底変換結果を 1 表に集約し、構造的な一致を確認した。

## やったこと

- **`tower_summary.py`** (新規): per-field JSON から q, deg, #Frob, #iso (完全 or
  上下界), #27-line orbits, t 値, 点範囲, 不変量, Aut, 同一分割グループを集約し
  `output/tower_summary.json` を出力。
- subagent verifytower に独立検証を依頼。

## 新たに分かったこと

- **同一 Frobenius 分割の組**: {F2, F128, F2048, F8192, F131072},
  {F4, F16384}, {F256, F65536}。それぞれ g⁷≡g¹¹≡g¹³≡g¹⁷≡g, g¹⁴≡g², g¹⁶≡g⁸ に由来。
- Frobenius 類数 (18,10,12,7,17,6,18,6,11,9,18,4,18,10,10,6,18,5; q=2 は 18) は
  非単調で F4096 の 4 が最少。同型類数が完全なのは q≤64 の 6 体のみ。
- 以前の「全体像」で q≤64 の数字 (25,30,22,35,21) を Frobenius 類と混同していた
  ので、表では #Frob と #同型類 を分けて記載した (値は K2953..K2965 の通り)。

## 結果 (表は K2977)

- q=2..262144 の 18 体。Frobenius 類 / 同型類 (下界..上界) / 27直線軌道 /
  t 値 / 点範囲 / 不変量 / Aut を一覧化。
- 不変量完全: F2 (tangent profile 36), F4 (two-point 25), F8 (tangent 30),
  F16 (two-point 22), F32 (tangent 35), F64 (two-point 21)。
- Aut(66880 類): 720 (F2), 25920 (F4 Fermat 類), 25920 (F16), 720 (F32), 25920 (F64)。

## 検証

- ゲート `TOWER/*` 3 + `VERIFYTOWER/*` 2 個、テスト `TowerSummaryTests` 2 個。
- subagent verifytower: `verify_tower_summary.py` → `output/verify_tower_summary.json`:
  81 チェック全通過・数値行一致。**q=2 の #Frob を 36 と書いた誤りと、
  same_partition_groups の F2 欠落を指摘 → 修正** (18 クラス, group に F2 追加)。
  F1024 Aut の説明も geometric upper bound に修正。

## 残る問い

- bounds の改善、F524288 以降、Aut_F1024 の直接計算、twist/descent。

## ファイル

- 新規: `tower_summary.py`, `output/tower_summary.json`, `output/tower_summary.log`
- 更新: `run.py` (TOWER/*), `test_sixer.py` (TowerSummaryTests)
- 知識: `K2977`
