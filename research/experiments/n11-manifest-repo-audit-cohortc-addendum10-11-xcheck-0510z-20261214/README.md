# n11 cohort C v2 manifest audit: addendum 10-11 xcheck + 参照元特定 (2026-12-14 0510z)

date: 2026-12-14 (session 04:50Z-05:10Z)
lane: 長期レーン (11x11 弱解決) / cohort C v2 manifest 監査の第三者クロスチェック
status: xcheck 完了。**11x11 空盤は UNKNOWN のまま** (本キットはmanifest監査であり、勝敗に関する主張を含まない)

## 位置づけ

本キットは cohort C v2 監査の addendum 10-13 (並走セッション、commits bdca6936/44929b60/de3a59c2/84078478) でクローズされた idx 183-193 のうち、idx 183/184/187/189/191 を独立に再実行した第三者クロスチェックと、その過程で得た4つの新規成果からなる。idx の新規クローズは行っていない (並走が idx 194-195 までクローズ済み: addendum 14, commit f2fb9abd。本キットは idx 194+ に触れていない)。

本セッションも idx 183-191 をクローズしたが、これは並走の addendum 10-13 と重複だった。重複クローズ自体は成果としない。本キットが出版するのは「並走の結果が第三者再実行で再現されたこと」と、並走が持っていない以下の差分である。

## クロスチェック結果 (並走結果との一致)

| idx | kit | 本セッション再実行 | 並走 addendum | 一致 |
| --- | --- | --- | --- | --- |
| 183 | dimensional-circle-kyouen-20261206 | 305行: 296 OK + 5 MISMATCH (sidon witness d6-d10) + 4 TOOLARGE | 10: 同左 (TOOLARGE-UNVERIFIED) | ✓ (TOOLARGE行は本キットで分類強化、下記) |
| 184 | 同 output/ 入れ子manifest | 275行: 269 OK + 5 MISMATCH (sidon) + 1 TOOLARGE。README行は verifier edge で未persist (下記) | 11: 276行: 269 OK + 6 MISMATCH + 1 TOOLARGE | ✓ (差 = README行の取り扱いのみ、下記で同一結論) |
| 187 | e11-corelock-realization-20261210 | 3 OK + 8 EXTERNAL-INPUT-RESOLVED-OK + 2 benign | 12: 同左 | ✓ |
| 189 | e12-lmm-realization-20261210 | 6 OK + 8 EXTERNAL-INPUT-RESOLVED-OK + 3 benign (1行は手動appendで復元) | 12: 同左 | ✓ |
| 191 | e13-constructive-points-20261210 | 7 OK + 9 EXTERNAL-INPUT-RESOLVED-OK + 3 benign (1行は手動appendで復元) | 13: 同左 | ✓ |

sidon witness 5行 (d6/d7/d8/d9/d10) の循環pinシフト (並走 FINDING C9 #7-#11) は本セッションの独立再実行でも同一の5行・同一の乖離パターンで再現された。idx 187/189/191 の外部入力pin (e3-neither-patterns, e10-census run1, e12-lmm run1) はすべて in-repo で解決し sha256 を再検証、addendum 12/13 のクローズに欠陥なし。

## 新規成果 (並走 addendum 10-13 にないもの)

1. **README pin 7e9f6572... の参照元特定** (addendum 11 が "origin unidentified" としていたものを解決): 参照元は sha256(README.md @ b8a2e027570756d04ac19b12f2980420494bdeb0, 2026-12-06T19:45:07Z, dimcirc round7b [3/4]) と完全一致 (30552 chars)。生成時点では正しい pin であり、その後 README が4回更新 (b7970ef6, f8b891cb, 8ed2c429, 7f9bd299) されて stale 化した。分類: stale-at-generation (生成時正しい・出版時点で stale)。入れ子manifest出版は f8b891cb (22:02:20Z) なので、出版時点で既に1世代古い。行自体は RUNNER-EDGE-2 (wrapper文言混入) も重なる。→ `output/readme-referent-7e9f6572.json` (全8 probe の sha256 は本セッションで再実測)。
2. **idx 183 の4 TOOLARGE 行 (>1MB, fetch不可) の blob chain 検証**: 4ファイルとも単一commit履歴で、publish時 blob SHA == 現行 blob SHA (cat_2_6_9: 801953f5..., cat_2_7_8: b45fd8ee..., cat_2_7_9: 298d05b3..., cat_2_7_10: 5210410b...)。publish以来バイト不変が証明された。pin (sha256) は依然未検証 (1MB超を取得する経路が本環境にない)。分類を TOOLARGE-UNVERIFIED から **TOOLARGE-BLOB-UNCHANGED** に強化。→ `output/blob-chain-idx183-toolarge.json` (値は本セッションで再検証済み)。
3. **fetchパイプラインの byte-exact 性の実証**: 純JS SHA-1 (sha1-inc.js, FIPS 180-1 + git empty-blob ベクトル PASS) で cat_2_7_7.json (939803 bytes) 取得テキストから git blob SHA-1 を計算したところ GitHub 報告値 34c7881d4f3436202264f455bd6fd2f95167ecd6 と完全一致。get_file_contents + UTF-8再エンコードが byte-exact であることが実証され、全監査の OK pin が真の content pin であることが裏付けられた。→ `output/pipeline-byteexact-cat_2_7_7.json` (再検証済み)。
4. **verifier edge (新)**: 公開 variant-verify.js は BAD 行が最終処理行だと persist しない。idx 184 の README 行 (wrapper混入行) と idx 189/191 の良性ノート行が喪失した (idx 189/191 は手動 append で復元、rowファイルに反映済み)。次回の verifier 改訂で BAD 行も persist すべき。

## 新規ツール (scripts/)

- **sha256-inc.js**: インクリメンタル SHA-256 (64B buffer, O(1) 追加メモリ)。公開 sha256str (2024z kit) と20ベクトルで完全一致 (FIPS/CRLF/サロゲートペア/ブロック境界 55B/56B/57B/63B/64B/65B/.../65536B 込み)。開発中に K[24] 定数typo (0x98e5152, 7桁) を発見: **abc/empty のFIPSベクトルでは検出できない** (round 24以降でしか影響しない)、公開libとの長入力比較でしか検出できない。→ `output/sha256-inc-vectors.json`。2.5MBファイルも16MiB制限内でハッシュ可能。
- **sha1-inc.js**: インクリメンタル SHA-1 (FIPS 180-1 + git blob vector PASS)。上記 byte-exact 検証に使用。
- **variant-verify-d3.js**: variant-D verifier + inc hasher + TOOLARGE blob捕捉。状態形式は公開版と同一 (variant-rows/NNNN-vd.json)。
- **runner5.js**: runner4 ベース。(a) inc hasher で多MB行の16MiB制限回避、(b) per-row key を (path,pin) にして RUNNER-EDGE-1 の重複path衝突を修正、(c) '*'-prefix 行 (VARIANT-D) を0 fetchで VARIANT-D-DEFERRED 記録、(d) >1MB 応答を banner の git blob SHA 付きで TOOLARGE 記録。

## Owner action (manifest 保有者への指示)

1. sidon witness 5行 (d6-d10): 両manifest (dimensional-circle kit 本体と output/ 入れ子) で repin が必要。現在の実ファイル sha256 に更新するか、witness の意図する版を明示して pin し直すこと (並走 FINDING C9 #7-#11 と同一結論)。
2. idx 184 README行: 現行 README sha256 4932112657d57a2a25e958dde01f1ea0262e9acd1418782992eec29521e44eb6 に repin、かつ wrapper文言を除去すること。
3. 次回 verifier 改訂時に BAD 行の persist を入れること (verifier edge #4)。

## ファイル

- `README.md` (本ファイル)
- `MANIFEST-sha256.txt` (全ファイルの sha256 pin)
- `scripts/` sha256-inc.js, sha1-inc.js, variant-verify-d3.js, runner5.js
- `output/variant-rows-idx183-vd-xcheck.json` idx 183 全305行の再監査記録
- `output/variant-rows-idx184-vd-xcheck.json` idx 184 全275行 (README行は verifier edge で喪失、分析は readme-referent 参照)
- `output/blob-chain-idx183-toolarge.json` 4 TOOLARGE 行の blob chain 証拠
- `output/readme-referent-7e9f6572.json` README pin 参照元特定の全probe
- `output/pipeline-byteexact-cat_2_7_7.json` byte-exact 性検証
- `output/sha256-inc-vectors.json` 20ベクトル交差検証と開発中バグの記録
- `output/idx187-189-191-xcheck.json` idx 187/189/191 の再実行サマリ

## エピステミック状態

- **11x11 空盤: UNKNOWN** (不変。本キットはmanifest監査であり探索結果を含まない)
- cohort C v2 監査: 並走により idx 183-195 クローズ (addendum 14時点, done 163/309)。本キットはそのうち5 idx の第三者再現を提供
- 本キットの証拠はすべて GitHub 上の公開ファイルから取得・再計算されており、独立検証可能 (scripts/ の実装 + 本READMEの手順で再現できる)
