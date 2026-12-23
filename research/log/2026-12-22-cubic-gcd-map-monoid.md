# 2026-12-22 Frobenius クラス写像の合成モノイド (新ゴール round 58)

前ラウンド: `research/log/2026-12-22-cubic-gcd-invariants-aut-all-d.md` (K3006)。
今回は 24 個の class map の合成構造を調べた。

## やったこと

- **`gcd_map_monoid.py`** (新規): 25 クラス上の map_d (d|360) の合成を全 576 ペアで計算。
  - **map_d ∘ map_e = map_{gcd(de,360)}** が全 576 ペアで成立 (不一致 0)。
  - 結合則 24³=13824 三つ組も確認。
  - 構造: 恒等 map_1 のみ; 零 (定値) map_360 のみ; 単元 map_1 のみ;
    べき等元 8 個 {1,5,8,9,40,45,72,360}; map_2,map_3,map_5 (+恒等) で全 24 元生成
    ({2,3,5} の閉包は 23 元); 像サイズ 13 種。
  - output/gcd_map_monoid.json (checks 8 個 all True)。
- **K3007** 追加。K3003/K3005/K2977 に追記。
- subagent verifymonoid に独立検証を依頼。

## 結果 (要点)

- 24 個の Frobenius class map は 360 の約数の乗法モノイド (d∘e = gcd(de,360)) に同型。
- 恒等 1, 零 360, 単元 1, べき等元 8 個, 生成元 2,3,5。

## 検証

- ゲート MAPMONOID/* 2 個 + VERIFYMONOID/* 2 個、テスト GcdMapMonoidTests 2 個、全ゲート再実行。
- 検証側の指摘で結合則チェックを gcd 公式非依存の直接合成に修正。
- subagent verifymonoid は PI_AI_ERROR → verifymonoid2: `verify_gcd_map_monoid.py` → `output/verify_gcd_map_monoid.json`:
  **28 チェック全通過, verdict agree**。

## 残る問い

- 他クラスの Aut、twist/descent、bounds 改善。

## ファイル

- 新規: `gcd_map_monoid.py`, `output/gcd_map_monoid.json`, `output/gcd_map_monoid.log`
- 更新: `run.py`, `test_sixer.py`, K2977, K3003, K3005
- 知識: `K3007`
