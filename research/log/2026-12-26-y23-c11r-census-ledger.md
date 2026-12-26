# 2026-12-26 y23 C11r本体: census_rows.py台帳とcand23閉形式の完全一致（3回byte-identical）+ 改ざん電池v2 (long-lane)

- 実行: long-lane 2026-12-26 2345Z枠（lightweight環境・サンドボックスTSチャンク実行）。
- 対象: y=23全称検証器14チェックのうち **C11r本体**（census_rows.py台帳照合）と、付随するfail-closed改ざん電池。K1258はobservedのまま。
- 先行状況: C8/C9は2245zで完了（`research/log/2026-12-26-y23-c8-c9-boundary-shells.md`）。C11r-DP（第三実装・bottom-up DP）とC12r z=0..92は前回long-laneで完了済み。

## 1. 成果

1. **C11r本体 PASS**: census_rows.py構造（y=23版: ZHI=80, XMIN=23, XMAX=70, RBUF=25）の台帳を順序保持トップダウン再帰（パックbox memo a=0..70, b=0..23, z=0..82, R=0..174・24,750,600状態中11,900,276状態計算・4フラグ選択肢値0..3・mex>2でthrow・zインクリメントガード付き）で生成し、cand23閉形式から行単位再導出して文字列比較。
   - rows 3,840 / points 430,080（2026-11-23宣言の機械予想と厳密一致・fail-closed）。
   - 台帳行不一致 0（idx・T集合・P集合・tail・行形式すべて）。
   - raw値不一致 0。値ヒストグラム raw=cand {0:214,093, 1:139,866, 2:76,121}、zeros 214,093両側一致。
   - idxは全行で x+z+25 (=hi)。定数tail（最後の2点が両方tail）の構造的帰結。
   - merge帰結（x<=z-24、561行）71,808点 bad 0（K0832単一トークンエンジンS(x+23,z,R)照合・505,440状態）。
   - tail帰結 R>=x+z+24 ⟹ (x+23) mod 2（K3487）: 7,680点 bad 0。
   - mex>2 throw 0回・zガード発火 0回（fail-closed不変条件はすべて静観）。
2. **3回byte-identical**: 同一ロジックを独立サンドボックス実行3回（各回cold memo・別プロセス）。台帳SHA-256・全計数・状態数が完全一致。
   - 台帳SHA-256（定義ピン留め: 3,840行をLF区切りで連結・空白行なし・末尾改行なし・785,362バイト）: `5e32494c5abac9b2dd3020d89e83664d573f1630f4a90fbe9c5e34a3caa6ea62`
   - SHA-256実装はNISTテストベクトル（空列・abc）で検証済み。
3. **fail-closed改ざん電池v2 PASS**（§5）: 制限幾何 z=0..9（480行・36,960点）でT0制御 + T1..T8全検出。

## 2. 位置づけ（14チェックバッテリ内の位置）

- C11rは「C11 censusの1延長行（R=x+z+25）を含む全機スコープ」の台帳消費チェック。本実行で**サンドボックス実行可能な14チェックの残余は消費完了**。
- 残るネイティブ専任: C12 z=93..120（sandbox OOM天井確定済み・共有サーバー負荷注意）、フル機の累積レジストリ（C4→C7→C8→C9単一レジストリ）、フル14チェック3回byte-identical、その後のK1258昇格判定。
- 実装多様性: census_rows.py正本（Python・LRU付きraw再帰）に対し、本C11r（トップダウン再帰）とC11r-DP（bottom-up DP）の異アルゴリズム2実装+cand23閉形式で430,080点すべて一致。

## 3. ファイル

- `census_rows.py`: y=23版（y=5..y=22出版版と同一構造・LRU host adaptation継承）。C11r台帳生成の正本。ネイティブ実行はフル機に委ねる。
- `verify_y23_c11r_census.js`: 単一ファイル検証器（cand23逐語・フル掃引・台帳行比較・merge/tail帰結・ゲート・JSON監査・exit 1・REPEATS=3 byte-identical内蔵・出版sandbox監査との全フィールド一致ゲート）。
- `verify_y23_c11r_census_tamper.js` + `output/audit-c11r-census-tamper.json`: 改ざん電池v2。
- `output/audit-c11r-census.json`: 実測値・3回byte-identical記録・SHA定義。

## 4. インシデント（誠実記録）

1. **C手オプション値バグ（初稿エンジン）**: 1^H は H=2 で3になるが、初稿のガードは3を-1拒否し、フル掃引で1,768点の偽不一致を生んだ。4フラグ化（f0..f3）+状態値>2でthrowするfail-closed設計に修正。偽不一致は成果に不使用。
2. **電池T1のno-opバグ（v1）**: 値1の点(1,25,30)を値0と誤認してフリップが黙no-opになり電池FAIL。値0の点(1,25,29)（実測確認済み）に修正しv2で全検出。
3. **前回セッションの台帳SHA非再現**: コンテキスト圧縮で失われた前回セッション記録の台帳SHA-256（32484109…）は、本再実行で試した全直列化定義（LF連結・末尾改行あり/なし・census.txt形式・空白行あり/なし・CRLF・値列バイト列/digit列/CSV）のいずれでも再現しなかった。値レベルの全計数（rows/points/zeros/ヒストグラム/状態数11,900,276/merge/tail/idx）は前回記録と完全一致しており、台帳内容の同一性は確認済み。SHAは本ログで定義をピン留めした上記値に差し替え、旧値は再現不能として破棄（旧値はrepo上に未出版だったため不整合なし）。
4. **verify_y23_c11r_dp.jsの2bitパックのロバスト性**: fillDpはmex=3のときmex+1=4を2bitスロットに書き込む隣接破壊の潜在を持つ（実行時は未発生・出版PASSは無効でない）。本C11r検証器はmex>2でthrowするfail-closed設計で、独立エンジンによりこの潜在を塞いだ。

## 5. 改ざん電池v2（fail-closed実証・新しい証拠ではない）

T0制御480行 lineBad 0・T1値フリップ(z=1,x=25,R=29,値0確認済み) lineBad 1・T2行削除 structural検出（missing entry z=9 x=70）・T3行複製 structural検出（extra 1）・T4 T集合改ざん(最初のT要素+1, z=1,x=24) lineBad 1・T5 idx改ざん(idx-1) lineBad 1・T6 tail期待値偶奇シフト lineBad 480・T7 P集合改ざん(最初のP要素削除, z=0,x=23) lineBad 1・T8キー改ざん(x 23→24, z=6) keyBad 1。全9ケースPASS。

## 6. 残作業（次回以降の継承）

- C12 z=93..120（ネイティブ専任・sandbox OOM天井確定済み・共有サーバー負荷注意）。
- フル機の累積レジストリ（C4→C7→C8→C9単一レジストリ）でのネイティブ正本実行。
- フル14チェックの3回byte-identical実行記録。
- census_rows.py y=23版と verify_y23_c11r_census.js のネイティブ実行（本レーンはsandbox TS同一ロジックで代用済み）。
- K1258昇格判定（フル14チェック完了後・本レーンでは昇格しない）。

## 7. 誠実記録

- K1258は**observedのまま**。C11rは閉形式のidentity追加検証（台帳構造の完全一致）であり、昇格材料ではない。
- **11×11空盤はUNKNOWNのまま**。本familyの結果を勝敗や距離として読まないこと。
- 本実行はlightweight環境（ネイティブ不可）のため、計算はサンドボックスTSチャンク実行。出版したnode検証器のネイティブ実行はまだ行われていない（フル機の一部として実施予定）。
- 3回byte-identicalの3回は同一コードの独立プロセス実行であり、実装多様性（bottom-up DP・トップダウン再帰・Python正本）はC11r-DPと本C11rで確保済み。
