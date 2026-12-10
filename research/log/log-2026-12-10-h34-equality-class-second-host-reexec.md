# 2026-12-10 h34-equality-class second-host re-exec (0623z)

対象: `research/experiments/h34-equality-class-20261208/`（round 57:
h34 cap の等値類。ユニタリ群の軌道と stabiliser を層別に計算。
artifact output/h34-orbit.json）。本キットで**cap-complex依存チェーン
（rounds 56-68）の第二ホスト検証がセッション内で完結**。

キット: `research/experiments/h34-equality-class-second-host-reexec-0623z-20261210/`
（run1/run2 × 3 outputs（run.log・unittest.log・h34-orbit.json）+
verify 2本 + README + session-log + MANIFEST、10ファイル）。

## 実施内容

- キット3ファイル（run.py 13b3e54c・test_equality_class.py c06f249f・
  出版 h34-orbit.json sha256 985b9710）+ unitary.py 81f93d94 +
  h34-saturationの gfext.py 91d2df0e・herm.py 5b1e844d・sat.py b3ee1cfe
  をfetch、**6/6 git blob SHA-1一致**（0622z h34-saturationキットと同一
  ステージングツリー）。
- 2種×2走: `python3 run.py`（~14.6s）・`-m unittest test_equality_class
  -v`（15 tests・~12.5s）。全exit 0。

## 結果

- **h34-orbit.json: run1 == run2 == 出版 byte-identical**（sha256
  985b9710b129d9bed6bfb52b7d478f8784a0cd23e5411c56283cd4794f687dfe・
  4,512 B）。両run分をキットに同梱。
- **run.log: run1 == run2 raw byte-identical**（タイミングトークンなし）。
  再現値: orbit sizes point 5→[216]・7→[4320]・9→[160,40]・line 5→[216]・
  6→[72]、stabilisers point [240]/[12]/[324,1296]・line [240]/[720]。
- **unittest 15/15 OK×2**（12.493s / 12.527s・最終行の壁時計のみ差）。

## 意義

本セッション（第28セッション・compaction後の続き）で、cap-complex依存
チェーンの第二ホスト検証が**全キット完了**: homology（5e4d2eab）・
layer-extension（2cdacb84）・exchange-rigidity（bff9542a）・equivariant
（386854d3）・relation-algebra（7e36b791）・h34-saturation（e94da35c）・
h34-equality-class（本キット）の7キット。e2レーン17キット（前半セッション）
と合わせ、rounds 56-68の出版artifactはすべて別ホスト再現済み。

## 開示

11x11空盤はUNKNOWN。verdicts不消費、WIN/LOSS裁定はchain ownerのみ。
check.py/build.py未実行（repo checkoutなし・GitHub APIのみ）。ユーザーPC
（mount）到達不可。push前に最新main再取得・重複時は非出版プロトコル。
