# 2026-12-22 gcd(d,360) 型ごとの不変量表と Aut の全 d への拡張 (新ゴール round 57)

前ラウンド: `research/log/2026-12-22-cubic-refinement-poset.md` (K3005)。
今回は 24 型の不変量 (block 数・27 直線軌道数・Aut) を整理し、Aut を全 d≥1 に拡張した。

## やったこと

- **`gcd_invariants_table.py`** (新規): 24 gcd 型ごとに
  n_blocks, n27 (=C1 ブロックサイズ), aut (25920/720) を計算。
  - n27 は gcd 型のみに依存 (P_d の C1 ブロックサイズ)。64 体タワー 64 行 + K3004 の 5 体と一致。
  - Aut: K3000 証明は d 非依存 → **全 d≥1 で |Aut|=25920 (d 偶数) / 720 (d 奇数)**。
    2|gcd(d,360) ⇔ 2|d なので 18 型→25920, 6 型 (1,3,5,9,15,45)→720。
  - output/gcd_invariants_table.json (checks 9 個 all True)。
- **K3006** 追加。K3000/K3003/K3005/K2977 に追記。
- subagent verifyinvariants に独立検証を依頼。

## 結果 (要点)

- n27 列 (gcd 1..360): 0,2,2,5,2,15,11,4,6,24,4,17,9,30,19,26,15,6,28,32,21,34,30,36。
- Aut: even gcd 18 型 → 25920; odd gcd 6 型 (1,3,5,9,15,45) → 720。
- d=72,90,120,180,360 (すべて偶数) の 66880 の Aut も 25920。

## 検証

- ゲート GCDINV/* 2 個 + VERIFYGCDINV/* 2 個、テスト GcdInvariantsTests 2 個、全ゲート再実行。
- 検証 subagent: verifyinvariants は PI_AI_ERROR、verifyinvariants2 は出力なし (タイムアウト)。
  → verifyinvariants3 (軽量な整合性検証) が 36 チェック全通過・agree。
- subagent verifyinvariants3: `verify_gcd_invariants_table.py` → `output/verify_gcd_invariants_table.json`:
  **36 チェック全通過, verdict agree** (24 型 n_blocks・n27・aut・Aut 証明前提の整合)。

## 残る問い

- 他クラスの Aut、twist/descent、bounds 改善。

## ファイル

- 新規: `gcd_invariants_table.py`, `output/gcd_invariants_table.json`, `output/gcd_invariants_table.log`
- 更新: `run.py`, `test_sixer.py`, K2977, K3000, K3003, K3005
- 知識: `K3006`
