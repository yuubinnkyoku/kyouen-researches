# 高速レーン w45: W(3,11) 閉式全件検証・X(11)=17,515,355 確定（2026-12-01）

K1504 の次候補 (a)「q=11 X=17,515,355 列挙照合」を実行した。K1504 はこれを
「長期レーン規模」と記録していたが、外部ソート設計により高速レーン計算
（合計 ~25分・3GB RAM 制約内）で完結した。

## セッション流れ

1. 最新 main 確認: `4924b4c5`（並走43rd host 第2ログ・k230..k233 出版）。
   並走の k231..k233 は当方前回出版の k231..k233 と node-exact 一致
   （gate 7,641,810 / 1,727,693 / 3,796,202・third 全計数一致）で
   クロスホスト検証として記録するのみ（no-overwrite 規約・再出版なし）。
   k230 (LOSS 1,082,651) は並走が新規出版、当方未測定・重複なし。
2. K1504 kit (w39gf.js) を raw で取得し、q=11 対応の多モード検証器 w45.js
   を作成（pass / dedup / globalmerge / blockingfull・幾何は原義再転写）。
3. 進行中に4件の実装誤りを検出修正（後述）。いずれもキャリブレーション
   が即座に捕捉し、q=11 本番データは最終コードのみで取得した。
4. q=5 / q=4 で出版値完全再現を確認後、q=11 本番:
   - pass 776s: 395,385,408 インスタンス、with0 35,379,432 key 書き出し。
   - dedup（10側・外部 chunk ソート）~14分。
   - globalmerge: X(11) 確定。

## 結果（詳細は K1506・kit README・outputs）

- instances 395,385,408 = 期待値厳密一致・perK = 193,248·C(11,k)。
- with0_k = 17,292·C(11,k) 全 k 厳密一致。
- **定理A: 全 395,385,408 インスタンス dual equal・不一致 0**
  （q=2..8 合計 14,067,540 の全件 dualcheck を1桁更新）。
- クラス別 dedup uniques: 15,851 / 951,060 / 2,853,180 / 5,706,360 /
  7,988,904（両側対称・b 閉式全一致・定理B 重複度 q+1/1 全クラス確定）。
- **globalmerge distinct = 17,515,355 = X(11) 予測と厳密一致**
  （mult_k_and_qk = 17,515,355・mult_other=0）。
- blocking サンプル 5,055/5,055 bad=0（K1490 全称証明があるため全件省略）。
- キャリブレーション: q=4 X=1,444・q=5 X=9,425（出版一致・最終コード）。

## 誤り履歴（開示・最終コードには反映済み）

1. Bfv 選別条件の転写反転（`!==0` とすべきところを `===0` skip に）:
   q=5 で "line contains R" 即死で検出。原義は「平面内で x に非直交な y
   が張る射影直線（非 t.i.）」を T-line とする。
2. writeKey で `buf.writeUInt32LE(v, off, state)` の第3引数（noAssert）に
   state を渡し全 key を offset 0 に上書き: q=5 dedup uniques=2 で検出。
3. 8MB/16MB フラッシュバッファの境界判定 `off >= cap` が KEYBYTES 分
   短かった: q=11 r=0 完了直後の RangeError と k=2 merge で検出。
4. dedup chunk 4M keys が 3GB RAM で OOM kill: 1.5M に縮小。

## 運用メモ

- 3GB RAM 環境では 400M インスタンス掃引は RSS ~1.0GB で通るが、
  in-memory dedup は不可。外部 chunk ソート（1.5M×184B/chunk）で
  35M key を確実に処理。
- 背景プロセスは `setsid nohup ... &` で bash tool call をまたいで
  生存する（今回は成功）。tool call 内で直接 300s 待つより分割ポーリング。

## 標準ステートメント

標準 11×11 空盤: UNKNOWN。19 roots: UNKNOWN。二石root {60,27}: UNKNOWN。
第三手 {100,108}: UNKNOWN。全 closure class: UNKNOWN。verdict 不消費。
全行 adoption 前 scratch・WIN 行裁定は chain owner 待ち（本項は
k-chain 測定を行っていないので新規 WIN/LOSS 行はなし）。

## 次候補

- (a) q=11 の n_i 表（K1504 §5 拡張・軌道 11 前後の予想・列挙で確定可能）。
- (b) K1499 残課題「q≥4 で空軌道がちょうど2つ」の全称化（数学課題）。
- (c) 定理A の 11×11 レーン接続（分類予想が正しければ最小 blocking set の
  k-曖昧性という帰結の記述）。
- (d) q=13（pair store 外部化が必要・長期レーン）。
