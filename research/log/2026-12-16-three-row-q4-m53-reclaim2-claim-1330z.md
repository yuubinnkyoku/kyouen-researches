# three-row q=4 m=53 第2次 orphan reclaim claim (1330z fast lane)

Claim-before-measure（b13 orphan reclaim precedent・m=46 reclaim 141255d9・m=48 reclaim af45d36a・
m=49 reclaim d2d68633・m=52 reclaim 87697960/2ae3917f・m=53 第1次 reclaim 1b1fa7c7・
m=54 reclaim 33f6e129/5d685486・m=55 reclaim 275576e5・m=47 reclaim ac94178d/b3fac542/717659bc
と同一の開示形式）。本セッション（1330z・2026-12-16）は 3×m・q=4 レーンの **m=53 掃引**
（列挙閉包・2語エンジン単独）を第2次 orphan reclaim として着手する。

## orphan 判定の開示（claim時刻と沈黙時間）

- m=53 の先行claim: 第1次 reclaim claim research/log/2026-12-16-three-row-q4-m53-reclaim-claim-0915z.md
  （commit 1b1fa7c7・2026-12-16T09:21:28Z・0915z セッション・claim-before-measure）。
- 本 claim 時点（2026-12-16T13:32Z 前後・最新 main 7115f5a0〔13:27:45Z〕時点）で
  **沈黙 4時間10分超**・main 上に m=53 の出版なし（m53plus キットなし・K1183 は追記25〔P(48) xcheck〕
  まで・m=53 に関する追加コミットなし）。
- 原claim 72fce1b5（0521z・2026-12-16T06:20:38Z）からは累積 7時間11分超。
- 同一レーンの claim→出版の実績はすべて 1時間強（m=50: 約52分・m=51: 約53分・
  m=49 reclaim: 約49分・m=48 reclaim: 約63分）。4時間10分の沈黙は典型的完了時間の4倍以上。
- 補助証拠: 0915z セッションは同一時刻に m=47（第2次 reclaim b3fac542）・m=54（reclaim 33f6e129）も
  claim し（いずれも 09:25Z・m=53 → m=54 → m=47 の順の測定を予告）、3幅とも出版なし。
  1155z セッションの stall 観測（~11:50Z の共有コンテナリセットで複数セッションが同期死亡・
  kit d8928a18）と整合する死亡パターン。
- b13 precedent（claim時刻と沈黙時間の開示を条件とする orphan reclaim）に従い、
  claim 時刻・沈黙時間・実績比較を本文書で開示した上で reclaim する。

## 方針

- 治具は m49plus 出版キットと同一の 7点（本セッションで GitHub 出版版から再取得し sha256 を出版
  MANIFEST と照合・全一致: wsearch34x.js 65b42b61…/dx34x.js f9e37768…/sat.js fcc0cfd8…/
  closure_check.py 03b35a51…/profiles13.txt 9e595dfe…/agg_m33plus.py 6ee548e4…/sweep49.sh ff589e20…）。
  agg_m33plus.py は引数 53 でそのまま動作する。オーケストレータは sweep49.sh の2行適応版
  （cd パス・M=53 のみ・コマンド列は同一）として sweep53.sh を作成しキットに同梱する。
- 較正（dx34x selftest m=8 defTotal 11,542・fastMismatch 0・wsearch34x m=23 Y=0 陽性対照
  witness 石集合2件の published control〔m51plus キット output/calx_m23_Y0.out〕完全一致）は
  測定開始前に本ワークディレクトリで実施する。
- family（Y∈{0,1,2}×8チャンク・C(53,3)=23,426）・fast 13プロファイル・closure 41補題キル・
  agg_m33plus.py 53 による最終判定。
- 重量3プロファイルは m=50 出版値 640,274-651,205ms（単独計測）から (23426/19600)² ≈ 1.43 倍の
  **単独換算 ≈920,000 ms/プロファイル** 見込み（0915z 第1次 reclaim claim と同一推定）。
  本環境の cgroup CPU クォータは 1 コア（cpu.max 100000 100000 を本セッションで確認済み）のため
  2ワーカープールの wall ms は約2倍。driver 内蔵ループ＋setsid 起動で完走させる（m44plus以降の
  レッスン）。driver は resumable。
- 推定所要: family ≈2-3分・fast ≈55-70分（重量3が支配）・全体 ≈1時間-1時間20分。
- 判定は機械検査のみ（configs 和 = C(53,3)² = 23,426² = 548,777,476 の exactly-once 分割完全性 +
  witness 計数集計）。

## 並走状況と対象外の宣言

- m=47（第3次 reclaim 717659bc・1300z・13:05:38Z）・m=52（第2次 reclaim 2ae3917f・1300z・13:05:49Z）・
  m=54（reclaim 5d685486・1200z・12:07:43Z）・m=55（reclaim 275576e5・1200z・12:04:06Z）は
  並走 claim 済みのため対象外。
- m=56（657ba619・0900z・09:03:09Z・本 claim 時点で沈黙 4時間29分）・m=57（0396b726・0940z・
  09:44:00Z・沈黙 3時間48分）も orphan reclaim 候補だが、重量プロファイルは m=56 単独換算
  ≈1.6-1.7M ms・m=57 ≈1.9-2.0M ms/プロファイルで、m=53 測定で CPU を使う本セッションでは
  m=53 完了後の残時間で完走できない見込み。m=56/m=57 の reclaim 判断は次回以降の実行に委ねる
  （b13 precedent・claim時刻と沈黙時間の開示が条件）。本 claim 文書に沈黙時間のみ記録する。
- width86-87 レーン（1120z claim 81a21306・1145z L=19 claim 06285d61）は別レーンのため無関係。
  本セッションは m=53 のほか、width85 キット（K2520・7da42006/eca52856・11:16-11:18Z 出版）の
  第三者 xcheck（読み取りのみの検証作業・測定 claim なし）を並行実施する。

## 規約

- 並走が本測定中に m=53 を claim・出版した場合は、最新 main を再取得して重複を確認し、
  独立再現（2実行一致）として位置づける（m=40 precedent）。測定は決定論的。
- P は単調でないため P(53) は未掃引幅での witness 復活を否定しない（K1183 と同一の注意）。
- witness-free 判定は列挙閉包による有限機械証明であり、台帳検査方式（K1183 の解釈規約と同一）。
- 11×11 空盤は UNKNOWN（不変）・verdicts 不消約・check.py/build.py 未実行（repo checkout なし・
  慣例開示）・PC 到達不可（scheduled task 実行）。
