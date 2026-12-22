# 2026-12-22 F64 同型類 21 ちょうど: 2 点不変量が候補 G1・G2 を分離 (新ゴール round 16)

前ラウンド: `research/log/2026-12-22-cubic-f128-base-change.md` (K2964)。
K2963 の 19 ≤ N_F64 ≤ 21 を決着させた: 候補 G1・G2 を **F64 2 点接平面不変量**が
分離 → 追加合流なし → **#F64-同型類 = 21 ちょうど**。

## やったこと

- **`f64_two_point_engine.cpp`** + **`f64_two_point_candidates.py`** (新規):
  F64 2 点不変量 (unordered pair {P,Q} ごとの |X(F64)∩T_P∩T_Q| の多重集合) と
  local profile (各 P のヒストグラムの多重集合) を 6 候補代表について計算。
  - C++: 接平面マスク (m×m bits) を作り、全ペアの popcount → global 2pt ヒスト;
    各 P の Q 上のヒストグラム = local sig → その多重集合。
  - 116 s。
- subagent verifyf64two に独立検証を依頼。

## 結果

- **global 2 点ヒストグラム**:
  - 68121 = 68125: {0:1528338, 1:4551685, 2:506380, 3:3675103, 65:63870, 128:732, 192:132}
  - 68169 = 68173: {0:1528095, 1:4552970, 2:504475, 3:3675966, 65:63870, 128:732, 192:132}
  - 73248: {0:2803617, 1:4258622, 2:404421, 3:1452380, 65:4096, 128:64}
  - 73250: {0:2801196, 1:4262497, 2:403934, 3:1451413, 65:4096, 128:64}
- local profile も同じ分離 (群分け同一: [68121,68125], [68169,68173], [73248], [73250])。
- → G1 の 2 成分、G2 の 2 成分は F64-非同型。
  21 closure 成分で profile が合流させる候補は G1・G2 のみだったので、追加合流なし。
- → **#F64-同型類 = 21 ちょうど**; **F4∪F8 同型の推移閉包 = F64-同型関係** (F64 固有の
  同型は無い)。
- F64 接平面プロファイル (19 値) は不完全; 2 点不変量は少なくとも候補を分離して
  21 類を分ける (全 36 行の 2 点ヒストは未計算)。

## つまずき・注意

- 最初 bounds の向きを逆に書いた (separated → 上界が下がる と誤記) → 修正:
  「分離される = 合流しない = 類数は closure の 21 のまま」。
- F64 の 2 点ヒストは 6 候補代表のみ (全 36 行は未計算)。

## 検証

- ゲート `F64TWOPT/*` 2 個 + `VERIFYF64TWO/*` 2 個、テスト `F64TwoPointTests` 2 個。
- 2pt ヒスト和 = C(m,2) を assert; 群分け・separation・bounds N=21 を assert。
- subagent verifyf64two: `verify_f64_two_point.py` → `output/verify_f64_two_point.json`:
  **96 チェック全通過**, discrepancies []。別 GF(64) モデルの独自 C++ で 6 候補の
  2pt ヒスト・local profile を完全再現、closure 再計算・logic も確認 → N_F64=21。

## 残る問い

- F128 の同型類数 (18 以上)・接平面プロファイル、F256 以降、Aut、twist/descent。

## ファイル

- 新規: `f64_two_point_engine.cpp`, `f64_two_point_candidates.py`
- 出力: `output/f64_two_point_candidates.json`, `output/f64_two_point_candidates.log`,
  `output/verify_f64_two_point.json`
- 更新: `run.py` (F64TWOPT/*), `test_sixer.py` (F64TwoPointTests)
- 知識: `K2965` (新規), `K2963` (K2965 参照に更新)
