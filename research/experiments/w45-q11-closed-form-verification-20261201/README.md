# w45: W(3,11) pencil族 閉式の全件機検証（高速レーン・2026-12-01）

K1504 の閉式（定理A root-swap complement duality・定理B 生成タプル重複度・
定理C with0_k / b_class / X(q)）を **q=11** で完全列挙により機械検証する。
K1504 の列挙範囲は q<=9（q=9 は出版値照合）で、q=11 は X=17,515,355 が
**予測値**だった。本 kit は予測を列挙で確定させた。

幾何・有限体・インスタンス列挙は K1504 kit `w39gf.js` の自前再転写
（`research/experiments/w43-k-duality-ak-closed-form-20261201/w39gf.js` と同じ
構成）。geometry 側の変更は `fieldSpec` に素数 q=11 を追加した点のみ。
T-line の選別条件（Bfv(x,y)==0 の y を skip = 平面内の非 t.i. 射影直線を採用）
は w39gf.js の原義どおり（最初に転写で反転させ、q=5 キャリブレーションで
即座に検出・修正した。進行中バグは log 参照）。

## コマンド

- `node w45.js <q> pass <dir>` — 全順序対 (r,x)（x ∈ r^⊥∖{r}）×
  x を通り r を避ける q 本の平面直線の全サブセットマスク（k=1..q−1）
  を1周: |W|=q²+q−1 検査、定理A をインスタンス単位（双対タプルを独立
  構成して bit 比較）、per-k/with0-per-k 計数、with0 インスタンスの
  W bitset key（46×uint32 LE）を k 別に生バイナリ書き出し、
  blocking の決定的サンプル検査（q=11 で約5000件）。
  per-instance 全件 blocking 再検査は行わない（K1490 で全素数冪 PROVED。
  サンプルは実装サニティチャネル）。
- `node w45.js <q> dedup <keysfile>` — 外部 chunk sort + k-way merge で
  distinct 族集合数を計数し、sort 済み unique ストリームを `<file>.u` に。
- `node w45.js <q> globalmerge <dir>` — k 別 unique ストリームをマージし、
  各 distinct 族がちょうど param k と q−k の2タプルで生成されることを
  検証して X(q) を計数。
- `node w45.js <q> blockingfull <r>` — 1 root の全インスタンスの
  blocking 全件検査（q=5 キャリブレーションで使用）。

## キャリブレーション（出版値との一致・最終コードで再実行）

- q=5: instances 140,400（K1504 出版一致）; with0 per k 4,350/8,700/8,700/4,350;
  duality 140,400/140,400 OK; dedup uniques 725/8,700/8,700/725;
  global distinct **9,425** = published X(5); mult 全て {k,5−k};
  blockingfull r=0: 900 instances bad=0。
- q=4: instances 23,800; dedup uniques 304/1,140/304; global distinct
  **1,444** = published X(4); class {2,2}（q/2）は同一 param 2タプル
  生成として受理; duality 23,800/23,800 OK。

## q=11 結果（全件・厳密）

- instances = 1464·132·2046 = **395,385,408** = 期待値と厳密一致
  （per-k = 193,248·C(11,k) 全 k 一致）。
- with0_k = 17,292·C(11,k)（定理C with0 式）全 k で厳密一致
  （190,212 / 951,060 / 2,853,180 / 5,706,360 / 7,988,904 対称・計 35,379,432）。
- **定理A: 395,385,408 / 395,385,408 dual equal・不一致 0**
  （q=11 の全インスタンスで、q=8 までの全件 dualcheck を超える最大規模）。
- クラス別 distinct（dedup・外部ソートでメモリ制約下も全件）:
  k=1 側 190,212 keys → **15,851** = b_{1,10} 閉式; k=2: 951,060;
  k=3: 2,853,180; k=4: 5,706,360; k=5: 7,988,904（k=6..10 側も同数）。
  → 定理B の「2≤k≤q−2 は param あたり重複度 1」が q=11 全クラスで列挙確定。
- **globalmerge: distinct with0 族集合 = 17,515,355 = X(11) 予測と厳密一致**、
  全 17,515,355 族がちょうど {k, 11−k}（k≤5）の2 param で生成
  （mult_k_and_qk=17,515,355 / mult_other=0・q=11 奇素数なので q/2 クラスなし）。
- blocking サンプル 5,055/5,055 bad=0（K1490 全称証明のサニティチャネル）。
- 実行時間: pass 776s（RSS 峰 ~1.0GB）、dedup+merge 合計 ~14分
  （chunk 1.5M keys、workspace ~560MB/chunk）。合計 ~25分で
  K1504 が「長期レーン規模」としていた q=11 検証が高速レーンで完結。

## 開示

- 生 key ファイル（約6.5GB・10ファイル）はサイズのため出版しない。
  `w45.js` のコマンド列で全数値が再生成可能。
- 誤り履歴（出版コードには反映済み）: Bfv 選別条件の転写反転（q=5
  キャリブレーションで検出）、writeKey の writeUInt32LE 第3引数誤用
  （offset に state を渡していた・q=5 uniques=2 で検出）、
  8MB/16MB フラッシュバッファの KEYBYTES 境界オーバーフロー
  （q=11 k=2 の RangeError で検出）、dedup chunk 4M で OOM kill
  （1.5M に縮小）。キャリブレーション→本番→再キャリブレーションの
  順で最終コードを認証。
- check.py / build.py は repo 全体が sandbox に無く未実行
  （K1474–K1504 と同じ開示）。
