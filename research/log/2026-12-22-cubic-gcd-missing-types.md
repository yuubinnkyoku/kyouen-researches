# 2026-12-22 gcd(d,360) 型の完成: d=72,90,120,180,360 の底変換 (新ゴール round 55)

前ラウンド: `research/log/2026-12-22-cubic-tower-periodicity.md` (K3003, gcd(d,360) 24 型)。
K3003 で d=1..64 に未出現だった 5 型 (gcd=72,90,120,180,360) を計算した。

## やったこと

- **`gcd_missing_types_census.py`** (新規): d=72,90,120,180,360 の base-change census
  (cls = M[d mod order], t, #X=q²+1+q·t, 直線 Σ_{l|d} l·c_l, 27 直線軌道,
   部分体 closure union, bounds)。output/gcd_missing_types.json。
- **K3004** 追加。K3003/K2977 に追記。
- subagent verifymissingtypes に独立検証を依頼。

## 結果

| d | gcd | 類 | sizes | t | n27 | closure | bounds |
|---|-----|----|-------|---|-----|---------|--------|
| 72 | 72 | 2 | C1:32,C15:4 | 2,7 | 32 | 19 | 2..19 |
| 90 | 90 | 4 | C1:21,C2:5,C3:4,C4:6 | −1,3,7 | 21 | 20 | 4..20 |
| 120 | 120 | 2 | C1:34,C11:2 | −2,7 | 34 | 18 | 2..18 |
| 180 | 180 | 2 | C1:30,C3:6 | −1,7 | 30 | 18 | 2..18 |
| 360 | 360 | 1 | C1:36 | 7 | 36 | 18 | 1..18 |

- d=360 は g³⁶⁰=1 → すべて C1 の 1 分割 (27 直線 36 軌道)。
- **24 gcd 型すべてが実現** (d=1..64 の 19 型 + 本計算の 5 型 = 360 の全 24 約数)。

## 検証

- ゲート GCDTYPES/* 2 個 + VERIFYGCDTYPES/* 2 個、テスト GcdMissingTypesTests 2 個、全ゲート再実行。
- subagent verifymissingtypes: `verify_gcd_missing_types.py` → `output/verify_gcd_missing_types.json`:
  **5 fields 全一致 (verdict agree)** (W(E6) 実冪, closure subfield 妥当性, 24 型完全性)。

## 残る問い

- bounds 改善 (特に d=90 の 20, d=120/180/360 の 18)、他クラスの Aut、twist/descent。

## ファイル

- 新規: `gcd_missing_types_census.py`, `output/gcd_missing_types.json`, `output/gcd_missing_types_census.log`
- 更新: `run.py`, `test_sixer.py`, K3003, K2977
- 知識: `K3004`
