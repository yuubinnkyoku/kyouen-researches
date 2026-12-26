# 2026-12-26 y23 C8 boundary manifolds PASS + C9 v-space shells PASS — types統計ラベリング解決、メモリ有界confluence確立、改ざん電池PASS

**種別**: long-lane (2245z) 実験記録。`K1258` は **observed のまま**（C8/C9 は昇格しない）。
**11×11 空盤は UNKNOWN のまま**。二石 root {49,60}/{59,60}、S2 {59,60}、classes 1/2/4 は本 family と無関係で未解決。

## 1. 成果

1. **C8 boundary manifolds PASS**（y=23、閉形式のみ、単一実行・決定論的・fail-closed）:
   z ∈ {0..5, 29..31, 59..61, 299..301, 999..1001, 2999, 3000}（20 行）、dx ∈ [-30,23]（x = z+dx、family 床 x>=23）、各 (z,x) 列の R=1..x+z+36 全列で identity（mex(opts23) === cand23）と 11 特徴タイプ confluence、加えて B-child tail probes R ∈ {x+z+24, x+z+25, x+z+26} で cand22(z,x,R) === (x+22)%2（tail は点数に含む）。
   **points 1,120,980（主掃引 1,118,856 + tail 2,124 = 708 列×3）、identity_bad 0、tail_bad 0、confluence_bad 0、tp23/tp22 overlap 0、pairs_len 127,175、distinct_types 41,256**。
2. **C9 v-space shells PASS**: v-space (v0,v1,v3) = (x-z, R-x, R-x-z) について max|v| ∈ [61,64], [89,92], [117,120] の 3 シェル、z=v1-v3>=0、x=v0+z>=23、R=v0+2v1-v3>=1。
   **points 887,274、identity_bad 0、confluence_bad 0、tp23/tp22 overlap 0、pairs_len 749,345、distinct_types 217,893**。
3. **types 統計のラベリング不整合を解決**（出版前に必須だった項目）。前回セッション実行の C9「types 749,345」は **per-column dedup 後のペア長（列内 distinct タイプ数の総和）** であり、大域 distinct タイプ数は **217,893**。C8 の「types 41,256」は大域 distinct（ペア長は 127,175）。両者を `pairs_len` / `distinct_types` として分離し、**両方をゲート**した。実質結果（points/identity/confluence/conflicting=0）は両実行で最初から一致しており、不整合は定義の混同のみ。
4. C8+C9 で **K1258 閉形式の identity 追加検証 計 2,008,254 点**（本レーンの preflight/C1d/C12r(z=0..92)/C2b/C1b/C4/C7 に積み増し）。
5. **fail-closed 改ざん電池 PASS**（addendum、§5）。

## 2. y=22 機との点数差（床の違い、すべて整合）

- C8: y22 機 1,122,279 − 本機 1,120,980 = **1,299** = x=21,22 行（z ∈ {0..5,29..31} の 9 行×2 列 = 18 列）の主掃引 1,245 点 + tail 54 点。y22 機は x>=21 床で cand21 を B-child に持つため x=21,22 行が成立する。本機（y=23、x>=23 床）では x=21,22 行は cand21 が必要なため**フル機に委ねる**（実装上の省略ではなく役割分担）。
- C9: y22 機 889,974 − 本機 887,274 = **2,700** = x 床違いのみ（v-space シェル内で x ∈ {21,22} に落ちる点）。

## 3. 手法（メモリ有界・ハッシュなし・厳密）

- **内部点**（6 つの clip 入力すべてが [-48,48] に生で入る点）は 3 特徴が生座標 (v0,v1,v3) そのままなので、タイプが (v0,v1,v3) に単射となり衝突しない。
- **飽和点**は 11 特徴の単射整数符号化 tnum（先頭 5 特徴 + 6 clip 座標を M=99 基数でパック）と効果コード effect（値×80 + sorted opts 多重度コード、<240）を `tnum*240+effect` で Float64Array にパック（< 2^53、倍精度で厳密）、ソートしてグループ化し、**同一タイプに効果 2 種以上**があれば confluence 違反。
- **per-column dedup**（列ごと Map、最初の効果を採用）でペア数を境界づけ（C8: 127,175、C9: 749,345）。dedup は distinct タイプ集合を変えないため、大域 distinct（C8: 41,256、C9: 217,893）は dedup なしと一致する。
- 各チェックは**独立 fresh registry**。フル機の累積 registry（C4→C7→C8→C9 の単一レジストリ）はネイティブ正本実行に委ねる。
- ゲート: clip sentinel spots [49,-49,-48,49]、小域 identity 24,705 点 bad 0（z=0..14, x=23..40, R=1..x+z+53、R>=1 のみ。R=0 は mex が自明に非ゼロで偽 bad になるため除外）。

## 4. ファイル

- `verify_y23_c8c9.js`（本実験 dir）: 新ヘッダー + verify_y23_c7.js（commit 8c360d7e）の VERBATIM prefix（MT..c7Run、バイト同一）+ C8/C9 スイープ + ゲート。単一実行・決定論的・fail-closed。
- `output/audit-c8c9.json`: ゲートと実測値（上記の通り）。
- `verify_y23_c8c9_tamper.js` + `output/audit-c8c9-tamper.json`: 改ざん電池（§5）。

## 5. Addendum: fail-closed 改ざん電池 PASS

`verify_y23_c8c9_tamper.js`: C8/C9 verifier のゲートが荷重を持つ（改ざんを必ず検出する）ことの自己テスト。制御と注入の全ゲート PASS。

- **T0 制御**: 小域 identity 24,705 点 bad 0、C8 制限掃引（z=29..31、幾何は本 C8 と同一）9,675 点 idBad 0 confluence 0、tail 279 探針 bad 0。
- **T1 cand23 値フリップ**（小域内 1 点 (3,30,40) を反転）: identity ゲートが **bad=1**（その 1 点のみ）で検出。
- **T2 タイプ機退化**（6 座標 draft = 歴史的 11 特徴転写インシデントと同じ故障クラス）: confluence ゲートが **819 違反**で検出。y22 C7 97,586 / y23 draft 99,203 の偽 violation を生んだ故障モードが、制限掃引（9,675 点）でも確実に捕まることを実証。
- **T3 ゲート定数改ざん**: 厳密等価ゲートがずらした期待値を拒否（自明だが記録）。
- **T4 B-child tail 期待値の偶奇シフト**（(x+22)%2 → (x+21)%2）: tail ゲートが **279/279 全探針**で検出。

本電池は verifier の fail-closed 性の実証であり、**新しい identity/confluence 証拠ではない**。

## 6. 残作業（次回以降の継承）

- （訂正）初版では「C1d z=8/9/10/15/16/17 アンカー転写」を残作業に挙げたが、これは**誤記**だった。当該アンカー（A8u..A17u、3-way raw=A-form=cand23、124,944 点 bad 0）は commit c7179465（2145z）で**既に完了済み**。C1d のスコープはこの 6 アンカーで、y23 側の転写は完了している。
- C11r 第三実装（census_rows.py 台帳照合）。
- 3 回 byte-identical 実行の記録（単一実行決定論性の外部確認）。
- C12 z=81..120（ネイティブ専任、共有サーバー負荷に注意）。
- **K1258 昇格判定はフル 14-check 機の完了後**（本レーンでは昇格しない）。

## 7. 誠実記録

- K1258 は **observed のまま**。C8/C9 は K1258 閉形式の identity 追加検証と clip 48/49 タイプ機の confluence 実測であり、昇格材料ではない。
- **11×11 空盤は UNKNOWN のまま**。本 family の結果を勝敗や距離として読まないこと。
- 前回セッションの C9 types 749,345 は本ログで**ラベリング修正**（ペア長であり distinct ではない）。数値自体は正しい計算結果で、distinct 217,893 と矛盾しない。
- 本ログ初版の残作業「C1d アンカー転写」は誤記（§6 に訂正を残す）。並走する毎時実行が同時刻に C1d を完了していたため、最新 main を確認せずに書いた。教訓: 残作業リストは main の実ファイル確認後に書く。
