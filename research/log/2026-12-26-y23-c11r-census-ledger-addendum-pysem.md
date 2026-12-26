# 2026-12-26 y23 C11r addendum: census_rows.py再帰セマンティクスの三点照合 (long-lane)

- 実行: long-lane 2026-12-26 2345Z枠。C11r本体出版（`research/log/2026-12-26-y23-c11r-census-ledger.md`・commit 98c8ad70）に続く同日addendum。
- 目的: 出版した `census_rows.py`（y=23版）は、C11r本体では台帳「構造+box engine値」の照合として検証済みだが、Pythonコードそのものの再帰セマンティクスは未実行だった。Python再帰（順序タプル・正規化なし・値1トークンの除去でz+1・値>1はデクリメント・C手 1^H・mex over set）をTSで逐語再実装し、制限幾何 z=0..9（480行・36,960点）で box engine・cand23 と三点照合した。

## 1. 成果

- **py vs box engine**: 不一致 0。**py vs cand23**: 不一致 0。台帳行（idx・T集合・P集合・tail・行形式）文字列完全一致 480行。idx=hi 全行。
- Python側tail assert（R>=x+z+24 ⟹ (x+23) mod 2）: 960点 bad 0。
- **pyMaxValue = 2**: Python再帰は理論上 mex over {0,1,2} で値3を生成し得るが、閉包901,421状態中で発生せず。box engineのmex>2 throw 0回（フル幾何）と整合。
- 両エンジンの状態計算数が完全一致（901,421）。box engineも順序保持（正規化なし）のため状態空間が同一。
- 2回独立サンドボックス実行、全計数完全一致。

## 2. 位置づけと限界（誠実記録）

- 本照合は**制限幾何（z=0..9）**であり、フル幾何（z=0..79）のPython実行（census_rows.py本体・ネイティブ）はフル機に委ねられたまま。フル幾何の値自体は box engine（C11r本体・3回byte-identical）と C11r-DP で検証済み。本addendumは「出版Pythonコードのセマンティクスが検証済み値と同じ値を計算する」ことの制限幾何での実証であり、新しいidentity証拠ではない。
- K1258は**observedのまま**。**11×11空盤はUNKNOWNのまま**。

## 3. インシデント

- 初稿Hpyはオプションフラグに共有配列を使い、再帰の子計算が親のフラグを破壊して mex>=8 でthrowした（box engineが局所ブール f0..f3 を使うのと同じ理由）。局所ブール化（o0..o4）して修正。初稿のthrowは成果に不使用。

## 4. ファイル

- `verify_y23_c11r_pysem.js`（本実験dir）: 単一ファイル検証器（Python逐語再実装 + box engine + cand23 + ゲート + JSON監査 + exit 1・REPEATS=2内蔵）。
- `output/audit-c11r-pysem.json`: 実測値。
