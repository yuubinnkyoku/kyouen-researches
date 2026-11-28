# 2026-11-28 小q幾何盤Grundyスペクトラム6盤 完了 (K1386) [publish-then-execute]

宣言: `research/log/2026-11-28-smallq-geometry-grundy-spectra-declaration.md`
(commit `b58aaa99`・HEAD pin `84006a12`)。

## 手順と結果

1. **宣言出版** (`b58aaa99`): 主張・決定的方法仕様・事前登録値 (宣言前
   scratch 開示)・較正アンカー5件・K1298 予測・受理条件5件。
2. **fresh 再実行** (宣言後・全コマンド再実行・`out/fresh_run.log`):
   - JS フルDP (全6盤)・C フルDP (zig cc 0.13.0・tarball sha
     `d45312e6...` 一致・build exit 0)・Python 独立実装
     (盤独立構築 6/6 盤file byte 一致・n≤21 フルDP + AG(2,5) DFS列挙DP)。
   - `cross_check.py` exit 0: 3実装の全盤全セル一致 (totalSafe/gEmpty/maxG/
     gHistogram/terminals/sizeGTable)・アンカー5件一致・K1298 予測6/6 成立。
   - **fresh 出力は宣言前 scratch と byte-identical** (js: sha256
     `190da8772caa4c9757ebd052c400e2755634f9049747150f75d3cafa150cd8e8`・
     py: `a3c33391443c35bd5340eabda25755a7ad343aaa573adf80e4a6467847272fc1`)。
     事前登録値との不一致はゼロ (accept condition 1-3 すべて PASS)。
3. **実験キット出版**: `research/experiments/smallq-geometry-grundy-spectra-20261128/`
   (scripts 4・boards 5・out 12・README・MANIFEST-sha256.txt)。
4. **K1386 出版** (仮番号・統合時再採番規約どおり。K1387 は REMO レーン
   宣言済みのため回避)。

## 主結果 (詳細は K1386・キット README)

- 6盤の完全 Grundy 表 (PG(2,3) s=2 / AG(2,3) s=2 / AG(2,4) s=2 /
  PG(2,4) s=2・s=3 / AG(2,5) s=2)。
- **PG(2,q) s=3 空盤 g(∅)=1 が q=4 でも成立** (q=5,7 と系列一貫)。
- **AG(2,q) s=2 空盤 g(∅)=0 が系列 q=3,4,5,7,9 全部で成立**。
- AG(2,q) s=2 maxG 系列: 1,1,2,2,3 (q=3,4,5,7,9) の q=5=2 を確定。
- PG(2,4) s=2 terminal = 超楕円 168 個のみ (古典計数と一致)。
- K1298 予測は6盤すべてで成立 (一様パリティ4盤+PG(2,4) s=3 は G∈{0,1}・
  AG(2,5) s=2 は maxG=2)。

## 開示

- 宣言前 scratch (盤構築・design 検査・全盤DP・cross-check) は宣言に
  事前登録値として開示済み。fresh 再実行は scratch と完全一致。
- C 実装は JS 出力の盤fileを読み込む (盤構築の独立性は Python 側で担保・
  6/6 byte 一致)。C・JS の DP は同一アルゴリズムの独立実装で、
  Python の AG(2,5) DFS列挙はアルゴリズム自体が別 (2^n 掃引なし)。
- zig 0.13.0 tarball は公式 DL・sha が repo 既存 pin (`d45312e6`) と一致。
  glibc 2.41 警告 (2.39 提供) は結果に無影響 (前例どおり)。
- repo標準の uv run check.py / build.py は未実施 (K 項目は schema 形式を
  手保守・generated は直接編集していない)。
- zig toolchain・作業tree は環境リセットで消滅し得る (kit の scripts から
  再実行可能・MANIFEST sha で検証)。

## verdict

標準11×11空盤・19 central-reply roots・二石root {60,27}・第三手
{100,108}・S2・全closure class は全時点 **UNKNOWN**・verdict 不消費。
本実行は bookkeeping のみで 11×11 の勝敗は一切進んでいない。

## 出版事故の記録と修復 (開示)

1. **改行つきパス事故**: キット初回 push (commit `b375e2db`) で、パス生成に
   使った bash herestring (`jq -Rs . <<<"$p"`) がパス末尾に改行を付け、
   27 file 全てが「パス末尾改行」の不正なファイル名で作成された
   (content は無事。パスのみ汚染)。
2. **修復**: clean パスでの再出版 (`1eb77edc`・内容同一・MANIFEST 不変)、
   不正ファイル 27 個の削除 (`3433d247` から個別削除コミット27件)。
   ただし削除フェーズで一時的に clean 側 18 file を誤削除したため
   再出版 (`a4e9010b`) で復元した。
3. **最終検証**: ディレクトリ列挙で不正ファイル名ゼロ・clean 27 file
   (キット 25 + K1386 + 完了log) を raw CDN fetch-back でローカルと
   byte 一致確認 (27/27)。
4. **教訓**: `jq -Rs . <<<"$var"` は文字列末尾に改行が入る
   (herestring は追加分の改行を残す)。パスにも content と同じく
   `printf '%s' "$var" | jq -Rs .` を使うこと。get_file_contents の
   404揺らぎ・MCP schema エラーは再取得で解消すること。

## 次の課題 (レジューム)

- AG(2,5) s=2 の G=2 4-キャップ 3000/6500 の幾何学的特徴付け
  (K1336 機構 (極大5-キャップへの拡大を持つか) との照合・K1338 の
  AG(2,7) 分析の小q版)。
- PG(2,5) s=2 (31点) は 2^31 スケール・錐法 (K1353/K1354/K1368 手法) で
  長期レーン候補。
- 幾何盤Grundyシリーズの残り: PG(2,7) s=3 の AG(2,7) s=3 隣接盤 (K1368
  レジュームに記載済み・長期レーン)。

## addendum: AG(2,5) s=2 の G=2 4-キャップ特徴付け 完了 (同日)

宣言 `225c2396` (publish-then-execute) → fresh 実行・出版。K1386 の次の課題を解決:

- 全 6,500 個の 4-キャップの三分類: **both (極大5-キャップ拡大 ∧ 6-キャップ
  拡大) = 3,000・6only = 3,500・max5only/neither = 0**。事前登録値と
  fresh 実行が完全一致 (mismatches 0/6,500)。
- **G=2 ⟺ both** (K1336 機構「子に G0/G1 混在」の全数確認)。
  **AG(2,5) の全 4-キャップは 6-キャップへ拡大可能**・6only は G=0。
- 6-キャップ全て極大・非極大5-キャップは全て 6-キャップへ拡大可能
  (K1386 sizeGTable と整合)。
- files: scripts/characterize_g2.py・out/characterize_g2.txt・K1386 更新。
- 11×11 は UNKNOWN のまま・verdict 不消費。
