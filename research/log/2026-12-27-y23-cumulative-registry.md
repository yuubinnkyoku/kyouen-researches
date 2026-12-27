# 2026-12-27 y23 累積レジストリ: C4→C7→C8→C9 単一レジストリ衝突検査 PASS (long-lane)

- 実行: long-lane 2026-12-27 0005Z枠（lightweight環境・サンドボックスTSチャンク実行）。
- 対象: y23 universal proof の残項目「フル機の累積レジストリ（C4→C7→C8→C9単一レジストリ）」。

## 1. 成果

1. **累積レジストリ衝突0**: 4チェック族（C4 box confluence・C7 seeded far probes・C8 boundary manifolds・C9 v-shells）の飽和点を単一レジストリに投入し、同一tnum・異effectペア（WIN/LOSSキャッシュ衝突のチェック族横断類）を全数検出する方式で、**569,909 (tnum, effect) ペア中 conflicting 0**。出版C8/C9の独立レジストリが持つ per-column first-wins の理論的ブラインドスポットを埋める完全検出（first-wins dedupなし）。
2. **c0分割による完全性論証**: tnumの最上位構成要素 c0=clip48w(x-z)+49 ∈ [0,98] は「同一tnum ⇒ 同一c0」を満たすため、7つのc0部分レジストリ（{0,98}, [1,16], [17,32], [33,48], [49,64], [65,80], [81,97]）で衝突検出は完全。サンドボックスの2秒実行制限下で全領域を実行可能にした方式。
3. **全出版ピン再現**: C4 556,699点/interior 91,905/saturated 464,794/saturated distinct types 374,034、C7飽和feed 199,987→8,955タイプ、C8主掃引1,118,856+tail 2,124=1,120,980/pairs 127,175、C9 887,274点/pairs 749,345/distinct 217,893、すべて出版値と一致。
4. **クロスチェック共有タイプの初計測**: C4∩C7 1,592 / C4∩C8 18,125 / C4∩C9 24,451 / C7∩C8 2,103 / C7∩C9 7,325 / C8∩C9 23,595、3チェック共存タイプ 10,786、4チェック共存 910。独立レジストリでは得られない、4チェックのタイプ空間被覆の重複構造を定量化。
5. **2回独立実行byte-identical**: 7レンジすべて、全計数・FNV/polynomial両ハッシュが2回の実行で完全一致。
6. **ゲート全部PASS**: MT19937 known-answer、small-region 24,705点 bad 0、C4tアンカー3点（値/opts/clip47 type_str完全一致。アンカー2/3のclip47衝突＝C4t tightness 182違反の起点を再確認し、レジストリtnumはc0 98/97で分離）、C7 verbatim 200,000点 idBad 0 confBad 0 newTypes 8,968、C8 tail probe 708列×3=2,124点 tailBad 0。

## 2. 手法

- レジストリ: 飽和点のみ投入（内部点はタイプが(v0,v1,v3)に単射で衝突不能、飽和点とタイプ共有も不可のため除外は安全）。(tnum*240+effCode) をFloat64Arrayにパック、50kブロックソート→originビットマスク付きマージ→最終スキャンで同tnum異effectを検出。
- effCode = want*80 +（3要素: 16+o1*16+o2*4+o3 昇順 / 2要素: lo*4+hi）。最大214 < 240。
- 各チェックの points/idBad/tp/pairsLen/interior/fed/added はパーティション加算的。C8 tail probe は別ゲート（708列×3）。

## 3. 位置づけ（誠実記録）

- 残項目「フル機の累積レジストリ」について、c0分割による完全性論証付きでサンドボックス検証が完了。フル機での非分割単一レジストリ実行は冗長となったが、ネイティブ実機での `verify_y23_cumulative_registry.js`（REPEATS=2）による再実行は独立検証として有効。
- 残るフル機項目: フル14チェック3回byte-identical、census_rows.pyネイティブ実行、K1258昇格判定。
- **K1258はobservedのまま昇格しない。11×11空盤はUNKNOWNのまま。verdicts不消費。**

## 4. インシデント（誠実記録）

1. [65,80]レンジの初回実行でループ変数の転写ミス（v60 is not defined）によりReferenceError即停止。修正して再実行。偽データは不使用。
2. コンパクションにより[33,48]実行1回目の詳細JSONが失われたため再実行して完全データを回収（2回目実行とも完全一致、再現性を損なわず）。
3. 出版後のサンドボックス最終確認で、検証器のC4tアンカーゲートにおけるoptsピンの順序転写誤りを発見（A1(60,108,108)・A3(58,106,106)を実測と異なる [0,0,2] にピン）。実測は両点とも [2,0,0]（opts23の自然順: cand23(z,x-1,R-1), cand22(z,x,R-1), 1^cand23(z-1,x,R-1)）。mexは両順序で1のため v=1 ピン、clip47 type_str ピンは最初から正確。effCodeはoptsを昇順ソートして符号化するため、レジストリ本体・監査JSONの全計数・FNV/polyハッシュ・conflicting 0 の結果には影響なし。本コミットでピンを [2,0,0] に修正。修正後の検証器本文（出版ライブラリ逐語抽出）で anchorBad=0 を再確認済み。

## 5. ファイル

- `verify_y23_cumulative_registry.js`: 単一ファイル検証器（全ゲート・7レンジ×REPEATS=2・ピン照合・exit 1）。
- `output/audit-cumulative-registry.json`: 実測値・レンジ別表・集計・共有タイプ計測。

## 6. 修正後追試（0045z、同一実行内）

- **pin audit**: 検証器16ゲートの全数値ピンを監査JSONと機械全照合（構造定数は除外）。不一致0。アンカーopts順序の転写誤り以外に同種の誤りは残っていないことを確認。
- **軽量ゲート全件の独立再実行**（修正後検証器から出版ライブラリを逐語抽出）: MT known-answer seed0/seed1 とも true、small-region 24,705点 bad 0、C4tアンカー3点 anchorBad 0、C7 verbatim 200,000点 idBad 0 confBad 0 newTypes 8,968、C8 tail 708列×3=2,124点 tailBad 0。すべて出版ピンと一致。
- 重いゲート（7レンジ×REPEATS=2のレジストリ掃引・フィンガープリント）はアンカーoptsピンの修正の影響を受けず（effCodeはoptsをソート、レジストリ入力は不変）、本log前段の実測（byte-identical・全ピン一致）がそのまま有効。
