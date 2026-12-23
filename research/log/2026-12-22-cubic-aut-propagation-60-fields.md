# 2026-12-22 Aut 伝播 (60 体タワー) と自己同型の統一 (新ゴール round 51)

前ラウンド: `research/log/2026-12-22-cubic-f576460752303423488-f1152921504606846976-base-change.md` (K2999)。
今回は Aut の統合: **F4 を含むフィールド (d 偶数) では |Aut_F(66880)| = 25920** を帰納で確定。

## やったこと

- **`aut_propagation.py`** (新規): 60 体 (d=1..60) の Aut 上下界を整理:
  - d 偶数 (30 体): F4 ⊆ F_{2^d} → Aut_F4 ⊆ Aut_F ⊆ Aut_geom、|Aut_F4|=25920、
    |Aut_geom|=25920 → **=25920** (sandwich)。
  - d 奇数 (30 体): 当初は 720 ≤ |Aut| ≤ 25920 としていたが、検証 subagent が
    「G=Aut_geom の 25920 元はすべて F4 係数、F2 係数はちょうど 720 元 (=Aut_F2)、
    奇数 d では F4∩F_{2^d}=F2」→ **|Aut_F|=720 (全 30 体 exact)** を確認 (strengthen.*)。
    以後 aut_propagation.json は全 60 体 exact (d 偶数 25920, d 奇数 720) を記録。
  - output/aut_propagation.json (rows 60, checks 全 True, proof)。
- `tower_summary.py`: AUT に F8=720 を追加 (K2988 の計算値を反映)、aut notes を更新し再生成。
  `aut` 既知 6 体: d=1:720, 2:25920, 3:720, 4:25920, 5:720, 6:25920。
- **K3000** (kind proposition, status proved) 追加。
- subagent verifyautprop に独立検証を依頼。

## 結果

- **d 偶数 30 体 (F4, F16, F64, F256, F1024, F4096, F16384, F65536, F262144,
  F1048576, F4194304, F16777216, F67108864, F268435456, F1073741824, ..., F1152921504606846976)
  で |Aut_F(66880)| = 25920 が確定** (個別列挙なしで 27 体が新たに確定)。
- d 奇数 30 体: 720 ≤ |Aut| ≤ 25920; 実測は d=1,3,5 で 720。

## 検証

- ゲート AUTPROP/* 2 個 + VERIFYAUTPROP/* 2 個、テスト AutPropagationTests 2 個、全ゲート再実行。
- subagent verifyautprop: `verify_aut_propagation.py` → `output/verify_aut_propagation.json`: **60 チェック全通過, AGREES** (奇数 d の exact 720 へ強化)。
  F4 アンカーは K2953 (F4 合流 + Vikulova) 依存 → F16 ヒットの F4 係数性で独立補強。

## 残る問い

- 奇数 d≥7 (F128 等) の |Aut_F(66880)| (720 のままか)。
- 他の 35 クラスの Aut、twist/descent。

## ファイル

- 新規: `aut_propagation.py`, `output/aut_propagation.json`, `output/aut_propagation.log`
- 更新: `tower_summary.py`, `output/tower_summary.json`, `run.py`, `test_sixer.py`, K2977
- 知識: `K3000`
