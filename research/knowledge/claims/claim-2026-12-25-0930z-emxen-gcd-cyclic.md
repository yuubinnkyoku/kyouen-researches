# claim 2026-12-25 0930z: emxen-gcd-cyclic

- **status: CLOSED**
- session: 2026-12-25 0930z fastlane
- kit: research/experiments/emxen-gcd-cyclic-0930z-20261225/
- K item: K3254-emxen-gcd-cyclic（出版時 K3252 から再掃番）

## claim

K3225（oddq-even-product-cyclic）の残 open question「E_4×E_4・E_3×E_6 等は
未解決（次課題）」を解決する定理パッケージ E44-RM / E44-AUT / E44-NOCYC /
E36-AUT / E36-NOCYC を出版する。

主要な結果:

1. **E44-RM**: E_4×E_4 = RM(1,4)（word-by-word 同型・relabel
   (i,j) ∈ Z_4×Z_4 ↦ F₂²×F₂²）。機構は E_4 = RM(1,2)（n=4 のみの
   特異現象・偶重量語空間 = アフィン関数空間の一致は F₂² のみ）+
   変数分離アフィン関数が RM(1,4) 全体を張ること。dim 5・32 語・
   重量分布 {0:1, 8:30, 16:1} 一致。
2. **E44-AUT**: Aut(E_4×E_4) = AGL(4,2)・位数 322560（決定集合 DFS +
   一意完了法による完全列挙・全要素アフィン・古典事実を前提とせず独立確認）。
3. **E44-NOCYC**: AGL(4,2) ≅ V ⋊ A_8 に位数 16 の元なし
   （GL(4,2) の位数は 1,2,3,4,5,6,7,15 のみ・冪単アフィン位数 ≤ 8・
   列挙 max order 15）⟹ 16-cycle なし ⟹ **E_4×E_4 は非 cyclic**。
4. **E36-AUT**: Aut(E_3×E_6) = S_3×S_6（自然 grid 作用）・位数 4320。
   最小語 18 個 = 列ペア 15 + 行 3（交差パターンで分離）・
   ペアグラフ = L(K_6)（次数 8 正則）・(row, star) が点を一意決定。
5. **E36-NOCYC**: S_3×S_6 の元の位数 ≤ lcm(3,5) = 15 < 18 ⟹
   18-cycle なし ⟹ **E_3×E_6 は非 cyclic**。

分類現状の更新: gcd>1 の積で cyclic なのは E_2×E_n（全 n）のみ
（既知）で、E_3×E_3・E_4×E_4・E_3×E_6 は非 cyclic。

検証: 単一ファイル検証器（stdlibのみ・決定的・約13秒・byte-identical
再実行2回）が 8 ケース ALL PASS（fail 0）。
- (4,4): 322560 = |AGL(4,2)|・全アフィン・16-cycle 0・RM(1,4) 同型。
- (3,6): 4320 = |S_3×S_6|・全 grid 形・18-cycle 0・max order 15。
- 回帰アンカー: (3,3) 72・9-cycle 0（K3223 MATCH）・
  (2,2) 24・4-cycle 6・(2,4) 384・8-cycle 48・(2,6) 46080・12-cycle 3840
  （K3225 E_2×E_n cyclic MATCH）・(2,3)/(3,5) CRT 対角シフト
  6/15-cycle 保存（K3222 MATCH）。

## 運用上の開示

- 11×11 空盤の勝敗 UNKNOWN は不変。verdicts は不消費。
- check.py / build.py は未実施（repo checkout を伴わない運用・慣例開示）。
- branch/PR は作らず main に直接反映（repo方針）。
- K番号 K3252 は出版時点の最新 main で空き確認
  （search_code K3252/K3253/K3254 → 0 件）。
- 同セッション前半の成果A（swap不変セクション個数の閉形式・検証器完成済）は
  並走が K3251（grid-gsym-count・Γ への一般化を含む）として先取り出版した
  ため重複し破棄（本 claim には含めない・検証器はローカルのみ）。

## CLOSE

- **K番号競合の発生と解消**: 出版コミット 7f471f55（09:29:43Z）の
  約3秒後、並走セッション（six-row-q7-sharpening・a6d628c4・09:29:46Z）
  が同一の K3252 を取得して出版し、main に K3252 が2つ存在する状態に
  なった（当方 K3252-emxen-gcd-cyclic・並走 K3252-six-row-q7-
  stabilization-sharpening・両方 claim CLOSE 済み）。両者の成果は
  無関係（emxen 積符号の cyclic 判定 vs 6行q7安定化のシャープ化）で
  内容の重複なし。**当方を K3254 に再掃番**して解消した
  （並走の K3252 は残置・当方の item ファイルを
  K3252-emxen-gcd-cyclic.md → K3254-emxen-gcd-cyclic.md に改名し、
  kit README・検証器 meta.kit・claim・log の参照を更新。
  K3253 は当方の gridcyc-e39 が取得済み）。
- 出版コミット: fdbff063（9ファイル・修正コミット。最初の 7f471f55 は
  push_files に base64 文字列を渡した誤pushでファイルが base64 のまま
  保存されたため、同一内容を生テキストで再pushして修正。K3250 の
  5d0da841 と同じ失敗モード）。
- fetch-back 照合: 9/9 byte-exact（remote raw == local raw・
  resource.text 抽出・UTF-8 デコード比較）。
- 検証: 8ケース・ALL PASS・fail 0・決定的（byte-identical 再実行2回・
  meta.elapsed_sec 以外）・stdlibのみ・約13秒。
- K3252 は出版時点の最新 main（1af1e394）で空き確認済み
  （search_code K3252/K3253/emxen → 0件・並走の新規出版なし）。
