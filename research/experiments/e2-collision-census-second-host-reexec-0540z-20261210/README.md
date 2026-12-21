# e2-collision-census-second-host-reexec-0540z-20261210 — K1955/K1956衝突センサスの第二ホスト完全再実行

s11長期レーン・2026-12-10 (0540z)。`e2-collision-census-20261209`（K1955/K1956、668点census完全same-w衝突センサス）を別ホストで入力から出力まで完全再実行し、**両runが原本MANIFESTピンに直接一致**することを確認したキット。

## 結果（要約）

- run1 == run2、sha256 **469b48738f23af8510863d374ba5b6a0cb7e83c84fcbe06df51fd502c3db2369**、byte-identical。
- この値は原本 `MANIFEST-sha256.txt` の `output/e2_collision_census_run1.log` / `_run2.log` ピンそのもの（直接一致・正規化なし）。
- TOTAL_BAD = 0、全検査パス、exit 0 ×2、実行時間 ~0.13s/run（決定論的・タイムスタンプなし）。
- 再現された主要数値は原本READMEの全主張と一致: 衝突28グループ = 14 |w|値 × ±鏡映、全28分岐ペアがquartet原因（14 neg-neg = K1953の7 Q=72対×両w符号、14 pos-pos = Φ像衝突+プルバック対 {pos(257,34),pos(301729,60817)}、neg-pos衝突 0）、5点円108組すべて異分岐quartet円、twin対合で 668線 = 332 twin対 + 4不動点、quartet member lines 220/668。

## 入力（原本MANIFESTピンに直接一致）

- scripts/e2_collision_census.js — sha256 a48723a89c4120dfb5c6499d7c448f8342392fa0ce71f5449f527dda21a4d0a7
- scripts/branches_110.txt — sha256 e9935149076205fe3ac390981f2d36e322cb132bd823133522a23b19808dcbc6
- scripts/e2_w_census_span16m.log — sha256 ef6249ba1dbf8349ff06eaa9295cb0baab75e5ad1a9d6173df26c00702f84b57

## 手法とprovenance

- ゼロ転写fetch: GitHubコネクタで原本3入力を取得しsandboxに直接書き込み、sha256ピン照合 + git blob SHA-1 gate（`sha1("blob <size>\x00" + bytes)`）の二重検証。
- **+LF則（K1944系キット共通）**: 原本repoの script / 出力log は末尾LFを欠き、原本MANIFESTピンは「repo bytes + 末尾LF」で一致する。実行にはscriptに末尾LFを復元した版（=ピンそのもの）を使用。scriptは `fs.writeFileSync(outFile, out.join('\n') + '\n')` で出力するため、本ホストのrun出力は著者の真バイト（末尾LF込み）に直接一致する。
- 検証済み: 原本repo側 `output/e2_collision_census_run1.log` は 93a25b54ce6fef859a6434e4b4bfb0d8541d09317e3b332944dc6b4655fd78f9（LF欠如）、+LF で 469b4873… = ピン。本キットの `output/run1.log` / `run2.log` はLF込みで出版するため**原本ピンに直接ハッシュ一致するrepo正本**となる（e2-samefield-structure再実行キットの1m表と同じ扱い）。
- 出力にstderr混入なし（scriptはstdout/logファイルのみを生成、sandboxのnode起動警告行は出力ファイルに含まれない）。データ行は無正規化でbyte-identical。

## ファイル

- README.md — 本ファイル
- MANIFEST-sha256.txt — 本キット全ファイルのsha256（出版時点。fetch-back記録のfixupでrepin）
- session-log.md — S1-S5プロトコル実行記録
- scripts/ — 入力3ファイル（原本ピン一致・LF復元版script）
- output/run1.log, output/run2.log — 2回実行（byte-identical、469b4873…）

## 主張の位置づけ

- 本キットはK1955/K1956の**再現性確認**であり、新たな数学的主張は追加しない。原本の全有限全数検証（computed）とtwin対合の機械証明（proved）の地位は不変。
- 11x11空盤はUNKNOWNのまま。verdicts不消費。WIN/LOSS裁定はchain ownerのみ。check.py/build.py未実行（repo checkoutなし）。
