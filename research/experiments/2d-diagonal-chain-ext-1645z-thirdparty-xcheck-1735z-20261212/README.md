# 2d diagonal chain ext 1645z — 第三者検証 xcheck 1735z

長期レーン（2026-12-12 1735z・長期レーン 1710z セッション継続）。出版キット
`2d-diagonal-chain-ext-1645z-20261212`（対角連鎖 a=29..51・218面下限更新・
K2202 未解決⑥肯定解決）の第三者検証キット。

## 総合判定: XCHECK_D2951 OK（X1〜X5 全軸 PASS・X-O 1件の観測補正あり）

検証者は出版キットとコード共有ゼロ:
det 述語は 2×2 小行列式による Laplace 展開（float64 で厳密・中間値 ≤ 約2.5e7）、
dihedral 変換は原点中心 (x,y)→(±x,±y),(±y,±x)（出版の盤面サイズ依存 flip 規約と独立）、
frontier は witness 族から全再計算。self-test: 乱数3000行列で BigInt cofactor 展開
（さらに別系統）と完全一致 + 構成的ゼロケース4件（コ円2・共線2）+ 非ゼロ1件。

## X1: pin（scripts/x1_pin_check.sh → output/x1_pin_check.txt）

40/40 PASS。内訳:
- 1555z kit 証人 a=18..28（11件・同キット MANIFEST の output/extdiag_* pin）
- 1645z kit 証人 a=29..51（23件）+ boxes_29to51.json + verify_frontier2.json
- 1645z kit input 3表（extras_boxes・faces_improved_1555z・published_improved_faces）
- verify_witness.py（両キットで同一 pin 9c1346e3…）
- 交叉確認: extdiag_fast.js pin 1d593d7c… は 1555z・1645z 両 MANIFEST で同一。
  faces_improved_1555z.json（84d75bcb…）は 1555z kit output/faces_improved.json と同一。
  seed a=28（a257b243…）は 1555z output と 1645z input で同一。
- 注記: faces_improved2.json（134KB・pin 409d59dd…）は 64KB 読み取り上限のため
  本キットでは未所持。ただし 218面の埋め込み証人は本キットで全件再生成・
  検証済み（X-D）のため、検証上の空白はない。

## X2: 出版独立検証器の再実行（scripts/run_x2.sh → output/x2_rerun_verify_witness.txt）

出版 verify_witness.py（byte-exact copy）で連鎖証人23件 + seed a=28 を再実行:
**24/24 WITNESS-OK・forbiddenQuads=0・nPoints=T**。出版
output/verify_witness_29to51.txt の23行と完全一致（seed行は本キット追加分）。

## X3: エンジン決定性 rerun（output/x3_rerun_*.json）

出版 extdiag_fast.js（pin 1d593d7c…・ablib.js pin 04d82a10…）で連鎖両端を再実行:
- a=28→29（4.8s）: 証人・method 文字列とも出版 output/extdiag_29x29_36.json と
  **byte-identical**
- a=50→51（68.9s）: 出版 output/extdiag_51x51_58.json と **byte-identical**

## X4: 算術（indep_verify_2951.js 内 X-A/X-D に統合）

- 全34証人（a=18..51）で T=a+7・quadsScanned=C(T,4)・witnessVerified=true
- タイトボックス: a=29..51 の出版 boxes が 8変換 bbox の最小面積と一致
- frontier 再計算値と出版 verify_frontier2.json の 218面が集合・T とも一致

## X5: 独立検証器（scripts/indep_verify_2951.js → output/indep_verify_out.json）

**verdict: INDEP-VERIFY-OK（failures 0）**。実行 1.7s。

- **X-A**: 証人34件（a=18..51・seed含む）。インデックス重複なし・盤内・
  C(T,4) 全走査 **4,953,256 quad で禁止quad 0**。
- **X-B**: タイトボックス 23件すべて出版と一致。
- **X-C**: 連鎖連続性33ステップ（a=18→19..50→51）すべて「dihedral×平行移動+1点」
  分解を確認。全ステップ iso=0（純平行移動）で、method 文字列の base/add 主張と
  整合。
- **X-D**: frontier 全再現。改善面集合・各T が出版 218面と完全一致。
  **218面すべての埋め込み証人を自前の算術で再生成し det 全走査で違反0**
  （出版 faces_improved2.json に依存しない構成的検証）。
- **X-E**: README ハイライト全確認: cap(19,28)≥36・cap(19,29)≥36
  （K2202 未解決⑥肯定）・cap(19,b)≥37 for b≥30・cap(29,49)=58=b+9 overfill・
  cap(24,43)≥50・cap(25,43)≥51・cap(27,47)≥54・cap(22,b) ストリップ b+7級。
- **X-F**: extras 対比: a=29..40 は extras T が連鎖 T=a+7 を上回り、
  a=41..51 は extras 表の範囲外で連鎖が既知最良（README 主張1と整合）。

## X-O: 観測の補正（数学的主張への影響なし）

README 主張4（追加点の位置観測）の「約8割が最上段/約2割が内部」は、
検証可能な33ステップ（a=18→19..50→51）では **20/33（61%）が y=a−1、
13/33（39%）が内部** で支持されない。README 明示の内部リスト
{19,23,31,35,40,42,44,45,48,51} は実測内部集合
{19,23,26,29,31,35,40,42,44,45,48,50,51} の部分集合（「等」に相当する
残り3件を含めると13/33）。34ステップ目（a=17→18）は a=17 証人が本キット
範囲外のため未計測。構成・下限・検証のすべての数学的主張は影響を受けない。
後継キット `2d-diagonal-chain-ext-1710z-20261212`（a=52..58）の主張4も
同一の「約8割」表現を引用しているため、本補正はそちらの記述にも及ぶ
（a=52..58 の7ステップ単体では 5/7 が y=a−1 と同キット記載どおり）。

## エピステミックな区分

- 本キットは構成的下限（存在主張）の第三者検証であり、11×11 空盤の勝敗には
  影響しない。**11×11 空盤は UNKNOWN のまま**。
- check.py/build.py は未実行（repo checkout なし・慣例開示）。
- ∀a≥8 で cap(a,a) ≥ a+7 は引き続き未証明（観測は a=18..51 の34連続値まで
  本キットで再確認）。

## ファイル

- scripts/: indep_verify_2951.js（独立検証器）・verify_witness.py（出版の
  byte-exact copy）・run_x2.sh・x1_pin_check.sh
- input/: 証人34件（1555z a=18..28・seed a=28・1645z a=29..51・すべて
  元キット MANIFEST と pin 一致）+ 表3種 + boxes + verify_frontier2
- output/: indep_verify_out.json（X5 全軸結果）・x1_pin_check.txt（40/40）・
  x2_rerun_verify_witness.txt（24/24）・x3_rerun_29x29_36.json・
  x3_rerun_51x51_58.json（両端 byte-identical）
