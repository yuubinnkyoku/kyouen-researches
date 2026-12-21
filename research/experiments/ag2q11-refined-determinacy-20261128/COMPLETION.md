# 完了: AG(2,q) refined Grundy 決定性 (ag2q11-refined-determinacy-20261128)

- 宣言: `DECLARATION.md` (commit `720b751c`, HEAD pin `cd3a26d3`, publish-then-execute,
  単一オーナー高速レーン, 宣言前 scratch 実行の開示入り)。
- 完了時刻: 2026-11-28T20:47Z (sandbox UTC)。fresh 再実行 log は `out/fresh_run.log`
  (log 冒頭の sandbox クロック表記を正とする。宣言ヘッダの時刻は執筆時計)。

## accept 条件 (すべて PASS)

1. refined q9: 事前登録値 (cone 21353 / mixed_kM ["5|7.8.9"] / mixed_kM_profile [])
   と完全一致。K1388 の q9 プロファイル分離を包含的に再現。
2. refined q11: 事前登録値 (mixed_kM_profile 7 クラス・1,680 位置・各クラスの
   g_values/位置数/witness 56 mask) と完全一致。
3. 検証バッテリー V1-V4 が q=9, q=11 とも ALL PASS
   (V1 出版錐 JSON 全集計一致・V2 二重計数恒等式・V3 増加順 DFS 独立プロファイル
   q11 混合 1,680 全位置 + 無作為 3,000・V4 構成員再列挙)。
4. level2 A/B/C/D の 4 盤分類が事前登録のクラス数・混合数・位置数表と完全一致。
5. node 独立実装: refined 混合 7 クラス同一 (k∈{5,6} 全 42,204 位置)、
   level2 B/C/D 混合クラス集合が 4 盤すべて py と同一。
6. fresh 出力 (refined_q{9,11}.json, level2_q{5,7,9,11}.json) が宣言前 scratch と
   byte-identical (cmp 6/6 IDENTICAL)。

## 開示・教訓

- 宣言前に実装・検証バグ 2 件を発見・修正 (宣言に開示済み):
  V2 の恒等式は C(t-3,k-3) が正しい、V3 の独立 DFS は増加順で各極大キャップを
  ちょうど 1 回数える必要がある (非順序 DFS は (t-|S|)! 過剰計数)。
- node 実装の初版は Fmask ビット演算ミスで別の錐 (cone 1,658,581) を計算したが
  出版 JSON 較正が fail-closed に捕捉、修正後 PASS。2 件目の F 指定ミス
  (F=[0,1,10]) も cone_size 不一致で捕捉。較正の fail-closed 設計が有効。
- level2 D キーは点ラベル順を含む版 (40,494 クラス・見かけ上混合 0) を一度採用したが
  「ラベル順は AGL 不変でない人工キーで決定性を過大主張する」と判明し、
  数値順ソート多重集合 (313 クラス・混合 1) に差し替えた。独立 node 実装との
  不一致がこの問題を顕在化させた。
- 並走レーンの K 番号統合 (K1376/K1382/K1386/K1388/K1389 の重複 → K1398-K1403,
  commits 141833ed..cd3a26d3) が宣言直前に完了しており、本成果の参照先
  K1388 (=mspectrum) / K1389 (=ag2q11 spectrum) は統合後に一意になった。
  本項目の K1404 は仮番号 (統合時に再採番されうる)。

## 影響

- K1388 レジューム課題「q=11 でプロファイル拡張決定性は成り立つか」: **否** (7 クラス残存)。
- 新しい完全決定キー C (k, M, profile, childM 多重集合) が q=5,7,9,11 で成立。
- q=11 の depth-2 障害は 90 位置 (シグネチャ 5|8.9.10.12) のみで特徴付け済み。
- 次課題: q=13 への拡張 (169 点 > 128 bit mask のため C 実装要拡張)、
  q=8 (偶素体冪)、90 位置クラスのさらなる幾何学的特徴付け。

## 11×11 bookkeeping

標準 11×11 盤・19 central-reply roots・二石 root {60,27}・第三手 {100,108}・
全 closure class は全時点 UNKNOWN・verdict 不消費 (本成果も bookkeeping のみ)。
