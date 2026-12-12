# three-row q6 window 1e6+1e7 (K2208/K2209) — 第三者検証 (xcheck) 1715z 長期レーン

検証対象:
- `research/experiments/three-row-q6-window-1e6-1635z-20261212/`（K2208・
  1635zレーン出版・窓計数機械の Node.js 移植・S(x)/N₆(m) 全点表 X=10⁶・
  O(X·polylog)）
- `research/experiments/three-row-q6-window-1e7-1650z-20261212/`（K2209・
  1650zレーン出版・10⁷ 延長・N₆(10000001) = 24,797,426,738,964）

検証日: 2026-12-12 1715Z 長期レーン（K2207 xcheck 1710z と同一セッション）。
repo checkout なし（GitHub API 経由で取得・sha256 で輸送を担保）。検証ホストは
Vibe 実行 sandbox（出版コンテナと別系統・Node.js v22.23.5・1コア cgroup・
復旧チェイン step1 と CPU 共有の状態で実行）。
**XCHECK_Q6WIN verdict: OK（全軸 PASS・欠陥ゼロ・両キットは第三者検証済み）**。

## X1: 輸送 pin（sha256・出版 MANIFEST）

- K2208 キット scripts 2件・output 4件・K2209 キット scripts 1件・output 2件を
  GitHub API で取得し、出版 MANIFEST-sha256 と **9/9 完全一致**
  （q6_window_supply.js accd6119…・q6_window_eqcheck.js 87a5507a…・
  q6_window_supply_1e7.js eaae1530…・q6_window_1e6.json 47b6c72a…・
  verify_300k.json 3f589883…・eqcheck_1e6.json 1bff4054…・
  eqcheck_5k.json ca52d992…・q6_window_1e7.json 2cc03d48…・
  eqcheck_1e7.json 1371eabd…）。

## X2: 主計算の完全再実行（elapsed_ms のみ相違・他 byte-exact）

出版スクリプトを検証環境で再実行（すべて exit 0・verification allOk = true）:

- `q6_window_supply.js 1000000`（749ms）: 出版 `q6_window_1e6.json` との
  diff は **elapsed_ms 行のみ**（454 → 749）。N₆(1000001) = 247,969,292,706・
  S(10⁶) = 495,760・全窓解析・フィット・Cesàro・top_jumps が完全再現。
- `q6_window_supply.js 300000`（226ms）: 出版 `verify_300k.json` との diff は
  **elapsed_ms 行のみ**（289 → 226）。K2207 出版値ピン（S/N₆ 全点）allOk。
- `q6_window_supply_1e7.js 10000000`（4,704ms）: 出版 `q6_window_1e7.json`
  との diff は **elapsed_ms 行のみ**（3996 → 4704）。
  **N₆(10000001) = 24,797,426,738,964・S(10⁷) = 4,959,014**・
  n6_table 18点・窓解析・γ=0.4549 減衰・std γ=0.5242・
  C₆_fit = 0.24797327169380817（予想との差 −1.7e-7）まで完全再現。

## X3: eqcheck の完全再実行（byte-identical・タイムフィールドなし）

- `q6_window_eqcheck.js 5000` → 出版 `eqcheck_5k.json` と **byte-identical**
  （templates 1228・違反ゼロ・all_ok）。
- `q6_window_eqcheck.js 1000000` → 出版 `eqcheck_1e6.json` と **byte-identical**。
- `q6_window_eqcheck.js 10000000`（18.5s）→ 出版 `eqcheck_1e7.json` と
  **byte-identical**（全 2,479,507 テンプレート・方程式・順序・単射違反ゼロの
  第三者再実行）。

## 他アルゴリズムとの交叉（同一セッションの r₂ 検証と合わせて）

同セッションの K2207 xcheck（`three-row-q6-supply-extend-1615z-thirdparty-xcheck-1710z-20261212/`）
で構築した**第2独立 r₂ 因子分解実装**が、窓計数機の s_points と
x = 100000（49,616）・200000（99,212）・300000（148,694）で一致済み
（S(5×10⁵) = 247,910・S(10⁶) = 495,760 は復旧チェインで実行中）。
すなわち供給表プログラム全体（K2207 方法A・K2208/K2209 窓計数・r₂ 因子分解）
は3独立アルゴリズムで相互検証された状態にある。

## 再現手順

```sh
# K2208 = three-row-q6-window-1e6-1635z-20261212 / K2209 = three-row-q6-window-1e7-1650z-20261212
sha256sum "$K2208"/scripts/*.js "$K2208"/output/* "$K2209"/scripts/*.js "$K2209"/output/*  # MANIFEST 照合
node "$K2208"/scripts/q6_window_supply.js 1000000 out1e6.json   # 出版1e6出力と elapsed_ms 以外 diff 0
node "$K2208"/scripts/q6_window_supply.js 300000  out300k.json  # 出版verify_300kと elapsed_ms 以外 diff 0
node "$K2209"/scripts/q6_window_supply_1e7.js 10000000 out1e7.json  # 出版1e7出力と elapsed_ms 以外 diff 0
node "$K2208"/scripts/q6_window_eqcheck.js 5000      > eq5k.json   # byte-identical
node "$K2208"/scripts/q6_window_eqcheck.js 1000000   > eq1e6.json  # byte-identical
node "$K2208"/scripts/q6_window_eqcheck.js 10000000  > eq1e7.json  # byte-identical (~20s)
```

## エピステミック状態

- 11×11 空盤は **UNKNOWN**（本キットは計数論的供給表の第三者検証であり
  勝敗を変更しない）。
- verdicts 不消費。check.py/build.py 未実行（repo checkout なし・慣例開示）。
- パソコン到達不可（scheduled task 実行）。
- C₆・c* の存在と値は引き続き未解決（Hooley 型等分布予想に依存）。
  窓計数機の決定性（elapsed_ms 以外の byte 再現）は本検証で第三者確認済み。
