# three-row q=4 m46/m50/m51 キット統合第三者xcheck — 2026-12-16 fast lane（1415z）

対象キット（いずれも単一実行のまま第三者交叉検証未実施だったもの）:

- research/experiments/three-row-q4-m46plus-20261216/（P(46) established・出版 26f08065
  06:43:39Z / b98899b4 06:44:53Z・0615z セッション・gen driver）
- research/experiments/three-row-q4-m50plus-20261216/（P(50) established・出版 21b9a858
  05:49:07Z / b8ca64cf 05:49:29Z・0455z セッション・gen driver）
- research/experiments/three-row-q4-m51plus-20261216/（P(51) established・出版 81d86a89
  06:18:57Z / 3864344f 06:19:30Z・0521z セッション・pool driver〔sweep51.sh〕）

本キットはこれらのキット作成セッションとは独立した **1415z セッションによる第三者検証**である
（claim順序は evidence/claim-ordering.txt に機械検証: m46 f07db183 02:32:44Z → 141255d9
06:17:30Z reclaim → 出版、m50 989fce41 04:57:23Z → 出版、m51 b3a1e2f9 05:25:37Z → 出版。
いずれも claim-before-measure が成立）。1415z セッションは m=58 掃引
（claim ed603ea2 14:20:38Z）を並行実施中で、本xcheckはその合間の 14:26-14:47Z に実行した。

## 使用チェッカー

m47plus xcheck（1405z・three-row-q4-m47plus-xcheck-1405z-20261216）で確立した修正パラメータ化
チェッカー **xcheck_mkit47.py**（FIX-A: bounds 末境=NSUB クランプ、FIX-B: F1_zero は witness
計数 a0/a1/a2 のみ要求、FIX-C: F2 chunk shape から deep 項を除去、NEW-D: F2_deep_sum_Yy）
をそのまま使用（blob SHA 6be543c1… の適応版・scripts/ に同梱）。出版チェッカー
xcheck_mkit.py の bounds 生成バグは NSUB % 8 != 0 の m で再発するため、本対象では:

- m=46: NSUB=15,180（15,180 = 8·1,897 + 4）→ 旧チェッカーは末境 15,176 を期待して誤BAD（AFFECTED）
- m=50: NSUB=19,600 = 8·2,450 → バグ潜伏（NOT AFFECTED）
- m=51: NSUB=20,825（20,825 = 8·2,603 + 5）→ 旧チェッカーは末境 20,820 を期待して誤BAD（AFFECTED）

## 検証層と結果（3キットともキット側欠陥 0 件）

### X0 fetch整合
各キット全ファイルを main から再取得し、sha256 が出版 MANIFEST-sha256.txt と全一致
（sha256sum -c ALL-OK）。さらに git blob SHA をローカル再計算（sha1("blob <len>\0"+bytes)）し
fetch 時の GitHub 報告値と照合: **45/45 一致**（evidence/fetch-blobs.txt）。m46/m50 の共有
スクリプト7点（agg_m33plus.py・closure_check.py・driver_gen.sh・dx34x.js・profiles13.txt・
sat.js・wsearch34x.js）は blob SHA が完全一致、m51 は pool 型で sweep51.sh に置換し残り6点が一致
（同一世代のエンジン・オーケストレータであることを確認）。

### X1-adapted 修正チェッカー（3回 byte-identical）
- m=46: PASS=74 BAD=0・md5 c737b2aed063221527210b2cc37eaca8（gen driver は D2 payload 2検査なし）
- m=50: PASS=74 BAD=0・md5 39f875befe18307599d8cb8426b5d16a
- m=51: PASS=76 BAD=0・md5 bf43277ce976d2c42d56a8c515ce2d30（pool driver は D2 13 payload 検査あり）

主要検証内容: M0 14ファイル sha256・F1 family 3行（8チャンク exactly-once タイリング・
configs = NSUB²〔m46: 230,432,400 / m50: 384,160,000 / m51: 433,680,625〕・safe 3Y 同一
〔201,015,738 / 338,964,984 / 383,641,416〕・witness 計数 a0/a1/a2 全 0）・F2 driver
family 層（24 done 行・per-chunk configs = width×NSUB・per-Y 総和一致・bounds 行一致・
deep 総和一致: m46 Y1 deep=80、m50/m51 は全 Y deep=0）・D1 dx{M}_x.jsonl 13行
（profiles13.txt 同一順序・全行 count=0・重量3プロファイルは m46 341-349s〔--heavy-ms-min
300000〕/ m50 640-651s / m51 1,250-1,549s〔--heavy-ms-min 600000〕でそれぞれ閾値超え・
m46 は 300000 での再実行で byte-identical を確認済み）・C1 closure・A1/A2 agg 整合・
X1 m=23 witness 制御（2件・published control 一致）・R1 README verdict 文。

### X2 変異検査（5変異 × 3キット = 15/15 検知）
family_safe / fast_count / closure_lemma / agg_verdict / calx_a2 の5変異がすべて
rc=1 で検知（FAILS 署名は m47 xcheck と同一族・m51 の fast_count は pool 型のため
D2_payload_in_dx も同時検知）。チェッカーが恒等変換を通さないことを確認。

### X3 FAMRERUN（family 層の独立再実行・本キットの主再現層）
出版 driver と同一の engine 呼び出し（node wsearch34x.js M Y --ia=lo --ib=hi --quiet・
2ワーカー）で family 24チャンクを新規実行し、compare_rerun_m.py で出版 driver log の
per-chunk JSON とフィールド単位（ms 除く）で照合。3回 byte-identical:

- m=46: PASS=32 BAD=0・md5 a19dd9312fcef7eac3da4721a206a7d7（rerun_46/・完了 14:38:58Z）
- m=50: PASS=32 BAD=0・md5 6c6bfb198daa6fbb2dbb2c49545be4d3（rerun_50/・完了 14:43:12Z）
- m=51: PASS=32 BAD=0・md5 3f4b59aaf9e84330965344d21872ea70（rerun_51/・完了 14:47:05Z）

全72チャンクで configs/safe/deep/a0/a1/a2 が出版値と完全一致。とくに m=46 Y=1 の
deep 計数は per-chunk で {2,3,5,5,10,12,17,26}（ia 昇順・総和 80 = 出版値）を新規実行で
再現した。m50/m51 は全チャンク deep=0。

## 不採用層（開示）

- **fast 層（2語エンジン13プロファイル）の再実行**: 重量3プロファイルが単独換算で
  m=51 は 1,250-1,549s 等、本セッションは m=58 掃引が同一ホストの 1 コア cgroup を
  占有中のため再実行せず（m47plus xcheck・m48plus xcheck と同一規約）。D1/D2 の
  構造検査（13行・順序・count=0・payload 一致）で出版アーティファクトの整合は検証済み。
- 変異後の3回反復は実施せず（検知署名の再現で十分・m47 と同じ扱い）。

## 結論

P(46)/P(50)/P(51) の3キットについて、(1) 出版アーティファクトの fetch・sha256・git blob SHA
整合、(2) 台帳整合の独立実装検査（修正チェッカー76/74検査・BAD=0）、(3) 変異15/15検知、
(4) family 層 72チャンクの独立再実行による完全再現、をすべて確認した。**キット側の欠陥は
0件**であり、P(46)/P(50)/P(51) の witness-free 判定は第三者検証で裏付けられた。
これにより P(24..51) のうち第三者交叉検証済みとなるのは m=47（1405z xcheck）+
m=48/m49（0940z xcheck）+ m=46/m50/m51（本xcheck）で、単一実行のまま残るのは
m=24..45 の各キットのみ（ただし P(24..45) は複数セッションの独立掃引で安定化済みの幅も
含む・詳細は K1183 台帳）。

## ファイル構成

- scripts/: xcheck_mkit47.py（修正チェッカー）・compare_rerun_m.py（FAMRERUN比較器）・
  rerun_family_{46,50,51}.sh（独立再実行オーケストレータ・実行時の絶対パスは
  /home/user/work/xcheck{M}/ を参照）
- output/: xcheck{46,50,51}_run{1,2,3}.log（X1）・mut{46,50,51}_{name}.log（X2・15点）・
  compare{46,50,51}_run{1,2,3}.log（X3・各PASS行に新規実行の全チャンクJSONを verbatim 記録）・
  rerun{46,50,51}_outer.log（X3 進行ログ・生チャンクファイルは compare ロックの
  rerun_fields 行が全情報を保持するためキットには同梱しない）
- evidence/: fetch-blobs.txt（X0）・claim-ordering.txt（claim順序の機械検証）
