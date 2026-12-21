# n11 cohort C v2 manifest audit: xcheck session (2026-12-14 0510z)

独立セッション (04:50Z-05:10Z)。並走の addendum 10-13 (commits bdca6936/44929b60/de3a59c2/84078478) と並行して idx 183-191 をクローズしたが、これは並走と重複していたため、クローズ自体は成果とせず、第三者クロスチェックとその過程で得た差分のみを出版した。共有ログ (2026-12-14-n11-cohortc-audit-addendum5-0153z.md) は並走が addendum 9 まで使用中のため、本セッションはこの独立ファイルに記録する (C4 clobber 回避)。

Kit: `research/experiments/n11-manifest-repo-audit-cohortc-addendum10-11-xcheck-0510z-20261214/`

## クロスチェック (並走結果はすべて再現)

- idx 183 (dimensional-circle-kyouen-20261206): 305行 = 296 OK + 5 MISMATCH (sidon witness d6-d10, 循環pinシフト; 並走 FINDING C9 #7-#11 と同一) + 4 TOOLARGE。→ addendum 10 と一致。
- idx 184 (同 output/ 入れ子manifest): 275行 = 269 OK + 5 MISMATCH (sidon) + 1 TOOLARGE。README行 (wrapper混入) は verifier edge で未persist。→ addendum 11 (276行, 6 MISMATCH) と実質一致 (差は README 行の取り扱いのみ、下記参照元特定で同一結論)。
- idx 187/189/191 (e11/e12/e13): OK + EXTERNAL-INPUT-RESOLVED-OK、外部pinはすべて in-repo 解決・sha256 再検証。→ addendum 12/13 と一致、欠陥なし。

## 新規成果 (並走にない差分)

1. **README pin 7e9f6572... 参照元特定**: sha256(README.md @ b8a2e027570756d04ac19b12f2980420494bdeb0, round7b [3/4], 2026-12-06T19:45:07Z, 30552 chars) と完全一致。生成時正しい pin、出版 (f8b891cb 22:02:20Z) 時点で stale (README はその後4回更新)。addendum 11 の "origin unidentified" を解決。
2. **4 TOOLARGE 行の blob chain 検証**: cat_2_6_9/7_8/7_9/7_10.json は単一commit履歴で publish時 blob SHA == 現行 blob SHA (801953f5/b45fd8ee/298d05b3/5210410b)。バイト不変を証明、分類を TOOLARGE-BLOB-UNCHANGED に強化 (pin自体は依然未検証)。
3. **pipeline byte-exact 性の実証**: 純JS SHA-1 (FIPS 180-1 + git blob vector) で cat_2_7_7.json の git blob SHA-1 を計算 → GitHub 報告値 34c7881d... と一致。get_file_contents + UTF-8再エンコードが byte-exact、全 OK pin が真の content pin であることが裏付けられた。
4. **verifier edge (新)**: 公開 variant-verify.js は BAD 行が最終処理行だと persist しない (idx 184 README行喪失、idx 189/191 良性ノート行喪失→手動復元)。次回改訂で BAD 行も persist すべき。
5. **新ツール**: sha256-inc.js (inc SHA-256, 公開sha256strと20ベクトル一致; 開発中に K[24] 定数typo を発見: FIPS abc/empty ベクトルでは検出不可、公開libとの長入力比較でしか検出できない)、sha1-inc.js、variant-verify-d3.js、runner5.js ((path,pin) key で RUNNER-EDGE-1 修正、TOOLARGE blob捕捉)。

## Owner action

- sidon witness 5行 (d6-d10): 両manifestで repin。
- idx 184 README行: 現行 sha256 49321126... に repin + wrapper文言除去。
- verifier 改訂時に BAD 行 persist を追加。

## エピステミック状態

**11x11 空盤: UNKNOWN (不変)**。verdict 不消費、check.py/build.py 未実行 (scheduled-task convention)。cohort C v2 監査は並走が done 163/309, resume idx 196 (state-cohortc-v2-0510z.txt)。本セッションは worklist を進めていない。

Resume (次回の実行): 最新 main・state ファイル確認から。並走が idx 196+ を進行中の場合は重複クローズを避け、本キットの owner action (repin) が実施済みか確認し、未実施なら補助する。
