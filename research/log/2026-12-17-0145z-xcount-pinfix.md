# 2026-12-17 0145z セッションログ — XCOUNT ピン除去バグ修正と m=67 センサス和解 (K2553)

## 開始時の状態確認

- 最新 main: 64250259（0045z: n=67..62 定数テーブル + n≤65 ドメイン不完全性発見・拡張表で修正）。前回確認時の HEAD bd9b286（0034z K2552）から 1 commit 進んでいたが、本レーンの作業対象（workload67 センサス和解）とは独立で競合なし。
- K2552 commit の構成から kit 慣例を再確認: kit = `research/experiments/<topic>-<lane>-<date>/`（MANIFEST-sha256 + README.md + output/* + scripts/*）、K item は `research/knowledge/items/K2552-<slug>.md` の個別ファイル、セッションログは `research/log/2026-12-17-<lane>-<slug>.md`。MANIFEST 形式は `sha256  相対パス` 行（MANIFEST 自身は掲載しない）。
- K2553 は未使用（items に触れた最新 commit は bd9b286 = K2552 まで）。

## 今セッションの成果

### 1. 0030z 出版エンジンの byte-identical ローカル複製

`research/experiments/circle-67-m68-closure-0030z-20261217/scripts/n67_closure.js`（38,033 バイト）を get_file_contents 4 チャンクで転写し、1000 文字窓 charCode 総和比較で転写ミス 1 文字（`cyclicBig` 内 `verts[j][1]` → `verts[j1][1]`）を検出・修正、git blob SHA 3f041dc14df75d50f10f02fd2eb5e945108bf7b3 完全一致を確認。ローカル複製でバッテリー全再現: controls 7/7、mut 4/4、run68（k3 518/6/0・k2 23,142/42/0・k4 infeasible/0 = K2551 出版値）、workload67 総計 3,213,690,216,312 完全再現（1.4 秒）。

### 2. XCOUNT ピン除去バグの発見・修正・完全和解（主成果、K2553）

- 自レーン XCOUNT（E 側サフィックス表クラスカウンタ）の 361 構造別表の総計が 3,213,691,825,192 で、センサス 3,213,690,216,312 と差 +1,608,880。
- 原因: xcount が t-structure のピン（固定方向）を列挙ドメインから除去していなかった。超過項は割当あたり T(l²) = #{F ⊆ dom\{v} : |F|=67, Σflo(F) ≤ BUD_k(67) − flo12(l²)}。小さい l² では m=68-on-67 列挙数（k2 23,142 / k3 518 / k4 0）に等しい。n ≥ 68 では m=n+1 列挙が予算補題 P で排除されるため不可視、n=67 で初めて顕在化。多ピン構造は追加項 0（u2+u2 で A=0, B=0 を数値検証）。影響は単一ピン c=1 構造 23 個（k2 12・k3 11）、加重差分和 −1,608,880（k2 −1,573,656・k3 −35,224）が旧新差と完全一致。
- 修正: クラスマップ構築後にピンクラスの mult を減算。csize・req 不変（threshold 代数で flo(l²) 打消し、|E|=237 不変）。
- 検証: XCHECK68 94/94、XCHECK69 26/26（n69 22 + n70 4、出版値完全再現）、RUNX68 9/9、修正表 vs センサス 361/361 完全一致・総計一致、決定性 3 回（タイムスタンプ除き byte-identical）。前回のグラインド 15/15 は有効だが完了 13 サブケースが k4/多ピン領域で弁別力なし。
- センサス側追加確認: 361 構造すべて構造内一様、ゼロ割当 16 = k3 L37x2（idx 5311–5318）+ k2 L41x2（idx 10102–10109）。

### 3. cross67.js の開発（kit の検証可能性の中核）

依存なし Node スクリプト。K2551 workload67.jsonl（JSON 配列 pretty / JSONL 両対応）を 361 t-structure に集計し、正規ラベルを導出、16 項目を検証、structure-table.json と（--proj67 指定時）census-crosscheck.json を出力。16/16 PASS・決定的。

実装中に発見・修正した点:
- 構造キー `k|c:l2|...` の区切りが `|` のため `split('|')[1]` では最初の item しか取れない（`slice(1)` に修正）。
- センサスの extras はクラス圧縮前の (c, 方向) エントリごとの多重集合。同一 l2・同一 c の複数エントリ（例: u2+u2）と c をまとめた単一エントリ（u3）は別構造。
- エンジン側ラベル規約: u/d/q クラスは接尾辞直結（`q2`・`d4`・`u5`）、L{N} クラスは `L{N}x` 形式（`L10x2`）、ラベル部品順は (l2, c) 昇順。この規約で 361 ラベルが一意（衝突 0）。
- t1（extras 空）はキー `k|` の空 item として扱う。

### 4. 0045z TABLE (n=66..62) 定数の独立交叉検証 — 115/115（セッション後半の追加成果）

0045z の新 commit 64250259（TABLE モード・n≤65 ドメイン不完全性の拡張表修正）を受けて、自エンジンの PROJ コンテキスト（PRIM2: rmax=26・len²≤676 完全、n<66 で最初から完全ドメイン）から n=66..62 の定数を再導出し、出版 table-n67-n62.log の値と 115 項目交叉検証。全一致（NP 416/504/592/680/800・cutoff 205/265/305/362/410・P/BUD/窓/Lmax/csize/TOT/margin・flo12(next)>Lmax・N66 サブケース 279/394/569）。N65 サブケース数 865/1205/1721・nAssigns 96,554/172,775/295,949 は新規導出値。N64 以下はドライバのメモリ上限でサブケース構築を skip（0045z TABLE も --nosubs）。`scripts/proj_consts.js` + `output/proj-consts.json` + `output/proj-consts-crosscheck.json` として kit に追記。決定性・kit レイアウト再現確認済み。

さらに重いコンテキストのサブケース計数を `scripts/subcase_counts.js`（1 プロセス 1 ビルド・`--max-old-space-size=2560`）で導出（`output/subcase-counts.json`）: N64 全 k = 2514/3507/4856 サブケース（nAssigns 563,491/965,836/1,638,559）・N63 k4 = 5526（nAssigns 2,029,683）。いずれも新規導出値。N63 k4 は孤立実行で 3/4 成功（成功時の値は完全一致）・メモリ上限近傍。N63 k3/k2・N62 は本環境では静かな OOM-kill で不可（ドライバ内逐次実行も不可だったため 1 プロセス 1 ビルド方式に分離した経緯を README・スクリプトコメントに記録）。

## 出版 (K2553)

- `research/experiments/circle-67-xcount-0145z-20261217/`: README.md・scripts/cross67.js・scripts/proj_consts.js・scripts/subcase_counts.js・scripts/n67_precompute.js・output/structure-table.json・output/census-crosscheck.json・output/proj-consts.json・output/proj-consts-crosscheck.json・output/subcase-counts.json・output/proj67.json・MANIFEST-sha256。
- `research/knowledge/items/K2553-xcount-pin-removal-census-reconcile.md`
- 本ログ。
- （セッション内追加）XCOUNT エンジン本体 `scripts/n67_precompute.js`（56.6KB）とその成果物 `output/proj67.json` を追加公開。push 前に全モード再実行で回帰確認（XCHECK68 94/94・XCHECK69 26/26・RUNX68 9/9・PROJ67 再生成が proj67_fixed とタイムスタンプ除き一致・加重総計 3,213,690,216,312）。README・MANIFEST・K item もこれに合わせて更新。file_system.read_file 経由の直接 push により転写リスクゼロで全ファイル厳密一致検証済み。

## 未実施・次回への引き継ぎ

- check.py / build.py 未実施（repo checkout なし、慣例開示済み）。
- 0045z の whale-d150-segs.json / SEGX 系モード（xcountFix 実装）は今回未着手。0045z が 64250259 で whale-spine を進めているため、次回は先に最新 main の該当 kit を確認してから重複しない形で着手すること。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。本セッションの成果は m=67 列挙の計数整合性（証明基盤の信頼性向上）であって勝敗の進展ではない。
