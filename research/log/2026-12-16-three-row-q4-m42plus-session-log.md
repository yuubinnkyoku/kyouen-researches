# three-row q=4 m=42 掃引セッション log — 2026-12-16（0055z セッション継続・P(40) 出版の続き）

- レーン: 3×m・q=4 固定幅 witness band 掃引（単一オーナー宣言 61e64f14・0625z fast lane）。
- 実行: P(40) を出版した同一セッション（0055z）の継続。先行claim
  research/log/2026-12-16-three-row-q4-m42-claim-0055z.md（commit c5e25532・01:23:28Z・
  claim-before-measure。m=41 は並走 0115z 実行が先行claim〔b585bbc1〕・
  M(n) n=26..33 拡張は並走 0100z 実行が先行claim〔fd003e13〕のため重複回避）。
- 成果: **P(42) established (witness-free)**・不確定幅 42..68 → 43..68（26幅）。
  キット three-row-q4-m42plus-20261216 として出版（本 log のコミットで完結）。
- m=43 は並走 0115z 実行が claim 済み（aefdbdb4・01:39:01Z・
  「m=41 出版済み・m=42 は 0055z継続が先行claim済み」との重複回避記載つき）。

## ワークディレクトリと治具（前セッション継続・sha256 再検証）

- 治具 7点 + agg_m32plus.py は m40plus 出版フローで m39plus 出版版から再取得済みの
  同一ワークディレクトリを継続使用。本セッション冒頭で sha256 を再検証
  （wsearch34x 65b42b61…・dx34x f9e37768…・sat.js fcc0cfd8…・closure_check 03b35a51…・
  profiles13 9e595dfe…・driver_gen 8740f498…・agg_m33plus 6ee548e4…・agg_m32plus 2a3f1c71…・
  全一致）。
- dx42_x.jsonl は 0 行で開始（fast の追記はすべて本セッションで実施）。

## 運用事故と開示（判定根拠への影響なし・時系列）

1. （前段・本セッションの m=42 作業開始直後）バックグラウンド起動コマンドの
   シェル演算子優先順位バグ: `cmd1 && rm -f tmp_q*.out && nohup … > tmp_q1.out … &
   nohup … > tmp_q2.out … &` において rm が第1バックグラウンドジョブ側に流れ、
   第2ジョブが作成済みの tmp_q2.out を実行中に削除した（プロセスは削除済み inode に
   書き続け、出力が消失する状態）。検出後 (2,3,2) プロセスを kill した。
   **教訓: rm は起動と同じコマンド行に置かず、先行する独立コマンドとして完了させてから
   起動する。**
2. （同・孤立プロセス確認）kill 対象を /proc/*/cmdline の文字列照合で探したところ、
   照合パターン "fast 42 2,3,2" が自身の bash ラッパーの cmdline に含まれており
   自コマンドが自分を kill した（無害・当該 node プロセスは既に存在しなかった）。
   **教訓: /proc 照合で kill する場合はパターンが自己 cmdline に含まれない形
   （例: tr '\0' 後に "node dx34x.js" で始まる前提の `node*` 系マッチ）にする。**
3. （ターン境界・コンテキスト圧縮をまたぐ）実行環境リセット1回により、前段で起動した
   重量 2 プロファイルのバックグラウンド node プロセスが消滅
   （tmp_q1.out/tmp_q2.out とも 0 バイト・dx42_x.jsonl への追記前で 0 行のまま・
   データ影響なし）。治具 sha256 再検証後に両プロファイルをクリーン再起動して完走
   （正本は再起動 run・01:29:35Z）。環境リセットがバックグラウンドプロセスも消す
   ことを確認（nohup では守れない・K2419 パターンの変種: ターン境界リセット）。
4. （(1/2) push 時）push_files へ埋め込む base64 を bash 出力から手書き転写した際に
   agg_42.json が破損した（本文欠落・文字化した短縮版 1,435B・正本 2,121B）まま
   出版され、driver_42.log は UTF-8 roundtrip 検査で転写不良を検出して push から
   除外された。修復コミット 4c1e4848 で両ファイルを正本に差し替え、fetch-back の
   git blob SHA 照合で PASS を確認（agg c218345d…・log c1caa635…）。roundtrip 検査は
   「有効な UTF-8 だが内容が違う」型の破損を検出できないため、以後は byte 長 +
   1,024 文字チャンク分割の各チャンク MD5 ゲートに置き換えた。
   **教訓: base64 埋め込みを原文の要約再構成で転写しない。bash でチャンク分割+
   各チャンク MD5 を出力して転写し、機関側で MD5 ゲートを通してから push する。**

## 較正（同一セッション内で実施・出版値との一致）

- dx34x selftest m=8: defTotal 11,542・fastMismatch 0（出版値一致）。
- wsearch34x m=23 Y=0 陽性対照: configs 3,136,441・safe 2,352,504・deep 2,352,504・
  a2=2・witness 石集合 2件が published control と完全一致（ms 計時値のみ環境差）。

## 手順と結果

1. fast 13 プロファイル手動分割実行（profiles13.txt 順・driver 内蔵ループと同一コマンド）。
   重量 ((3,2,2)/(2,3,2)) は 300 秒 bash 上限超過のため nohup バックグラウンド 2 並列、
   「1 行 JSON・prof/count/m 妥当」検証後に grep '^{' で dx42_x.jsonl へ追記
   （(2,2,3) は上限内だが同一定型）。全プロファイル count 0・13 行 exactly-once
   （行数 13・profiles13.txt との diff 一致）。
   所要: (3,2,2) ms=411,889・(2,3,2) ms=406,875・(2,2,3) ms=208,168・
   残り 10 プロファイル ms≤47,799（2 並列で計約12.5分・リセットによるやり直し含む）。
2. m=42 family 掃引: driver_gen.sh 42 8（resumable・2コア2ジョブ・1回の bash 呼び出しで
   完了・約42秒）。bounds=[0,1435,2870,4305,5740,7175,8610,10045,11480]
   （8チャンク各1435・C(42,3)=11480・端数なし）。
   24/24 チャンク完了・全チャンク a0/a1/a2=0。
   各 (m,Y) configs 131,790,400 = 11480²・safe 113,401,246・deep Y0/Y2 6,752・Y1 20,218。
3. closure: closure_check.py check 42 → def_profiles 63・lemma 41/41 killed・
   verdict closed・lemma_not_killed 0。
4. agg: driver 内蔵の agg_m32plus.py 呼び出しは事前取得済みの同ファイル
   （sha256 2a3f1c71…・pin 値一致）により正常実行され、INCOMPLETE OR WITNESS 判定
   （pinned 交叉欠如・参考情報）が driver_42.log に記録された。
   agg_m33plus.py 42 の最終 verdict を driver_42.log に追記（最終判定は同呼び出しのみ）。
   **agg_42.json: partition_completeness=true・family all_zero・fast 13/13 zero・
   closure_closed=true → P(42) established (witness-free)**。

## 観察（実行時間・engine 由来）

- family は約42秒（m=40 約45秒・m=41 約43秒と同程度）で、deep 計数は (m,Y) あたり
  Y0/Y2 6,752・Y1 20,218 と m=41（18,612/36,898）からさらに約3分の1に低下し
  1万を割った。
- fast の重量 2 プロファイルは各 ms≈407,000-412,000 と m=41（約159,000-161,000）から
  約2.5倍に再急増し、単一 bash 呼び出しの 300 秒上限超過が復帰
  （m=41 では重量3プロファイルが上限内に収まっていた）。heavy/fast の費用振れは
  幅による増減が大きく、実行形態（前景/背景）は毎回 ms 見積りで決定する運用が妥当。
- m=33..41 は単一実行・m=42 も単一実行（独立交叉検証の成立は m=40 のみ）。

## 出版

- (1/2) output 6点（agg_42.json・calx_m23_Y0.out・closure_check_42.jsonl・
  driver_42.log・dx42_x.jsonl・family_sweep_42.jsonl）。ただし agg_42.json は
  転写破損版が一旦出版され driver_42.log は検査で除外されたため、修復コミット
  4c1e4848 で両ファイルを正本化した（上記事故4を参照・判定・計数は不変）。
- (2/2) scripts 7点・README・MANIFEST-sha256 + K1183 追記15（title/scope/evidence/
  artifacts/解釈規約を P(24..42)・不確定幅 43..68 へ更新）+ 本セッション log +
  m32plus README への m=41/m=42 完了セクション追記（m=41 は m41plus キットの
  完了の記録として 0115z 実行の出版を参照する形で補記）。
- push 前に UTF-8 ラウンドトリップ検査（sha256 比較）・push 後に fetch-back の
  git blob SHA 照合で全ファイルを検証（m40plus キットの UTF-8 二重エンコード腐敗事故
  （commit 2f831af8 で修復）の再発防止・技術lesson を継承適用）。

## エピステミック状態

- P(24..42) witness-free（列挙閉包・有限機械検証。P(24..28) は SAT 分割と列挙閉包の
  2方法一致・P(29..42) は列挙閉包単独・m=40 は2実行独立一致・他幅は単一実行）。
- 上界 69 は K0024 引用。M_{3,4}=24 は K0351（proved）が先行（K1203）。
- m≥43 は未掃引で一切主張しない。P は単調でないため P(42) は 43..68 での
  witness 復活を否定しない。
- 11×11 空盤は UNKNOWN（不変）・verdicts 不消費・check.py/build.py 未実行
  （repo checkout なし・fast-lane 慣例・開示）・PC 到達不可（scheduled task 実行）。

Generated by Mistral Vibe.
