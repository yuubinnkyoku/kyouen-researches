# 2026-12-22 Frobenius 分割の細分順序 = 360 の約数束 (新ゴール round 56)

前ラウンド: `research/log/2026-12-22-cubic-gcd-missing-types.md` (K3004, 24 型完成)。
今回は 24 個の分割型の間の細分順序を調べた。

## やったこと

- **`tower_refinement_poset.py`** (新規): 24 約数 d について P_d (36 軌道の行き先クラス分割) を
  計算し、細分関係を全 576 ペアで判定。
  - **P_d refines P_e ⇔ d | e** (不一致 0) を発見。
  - 360 の約数束に同型: 階数 Ω(d), 階層サイズ 1,3,5,6,5,3,1, 被覆 46 (比 2,3,5)。
  - 最細 d=1 (18 ブロック), 最粗 d=360 (1 ブロック); ブロック数表 (24 型)。
  - output/tower_refinement_poset.json (checks 11 個 all True)。
- **K3005** 追加。K3003/K2977 に追記。
- subagent verifyrefinement に独立検証を依頼。

## 結果 (要点)

- **Frobenius 分割の細分順序は 360=2³·3²·5 の約数束と同型** (P_d ≼ P_e ⇔ d|e)。
- 被覆 46 本 (18+16+12), 階層 [1,3,5,6,5,3,1] (Ω(d) 階)。
- 例: d=1 (18 blocks) → d=2 (10) → d=4 (7) → d=8 (6) → d=24 (3) → d=72 (2) → d=360 (1)。

## 検証

- ゲート REFINEMENT/* 2 個 + VERIFYREFINEMENT/* 2 個、テスト RefinementPosetTests 2 個、全ゲート再実行。
- 検証側の指摘で `rank_is_omega_d` の恒真チェックを最長鎖の順序階数に修正。
- subagent verifyrefinement: `verify_tower_refinement_poset.py` → `output/verify_tower_refinement_poset.json`:
  **49 チェック全通過, agree** (W(E6) 再列挙, 24 分割再計算, 576 ペア, 46 被覆, 階数, block 数, 端)。

## 残る問い

- 他クラスの Aut、twist/descent、bounds 改善。

## ファイル

- 新規: `tower_refinement_poset.py`, `output/tower_refinement_poset.json`, `output/tower_refinement_poset.log`
- 更新: `run.py`, `test_sixer.py`, K3003, K2977
- 知識: `K3005`
