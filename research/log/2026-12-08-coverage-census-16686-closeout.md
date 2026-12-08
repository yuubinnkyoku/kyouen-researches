# 2026-12-08 n11長期レーン: 16686 closeout census・停滞レーン2本再開・gather timeout事故

長期レーン session (~00:28-01:0xZ UTC)。到着時の最新mainは `02ba9277`
(excl3 refutation fix) → 作業中に並走が K1835/K1836・217th host kit
(class-16686 segment 1946-2000, `3304b1c6`..`4a0f1541`/`b009080b`) を出版。

## 到着時の状況と判断

- 208th-class-16686 lane が `LANE16686_DONE` (00:20:30Z, 55/55, WIN 4 /
  LOSS 51, BAD=0, dup cross-check r1980=r870・r1998=r845 node-exact) を
  完走し、並走セッションが assemble→出版 (217th host) まで完了済み。
  重複を避け、16686出版には触れず、次の価値順に着手。
- closeout queue (ledger v2 kit, 22:45Z時点) 上位の停滞レーン:
  #3 30565 (16残, 22:36Z死亡), #6 25835 (32残, 05:50Z死亡)。
  209th/210th/212th/166th/167th/168th も全て 21:05-22:40Z 以降無音。
  本sandboxは2コアにつき2本をフル速度で再開する方針。

## 実施内容

1. **停滞レーン2本をresume-safe再開** (30565=160th, 25835=156th)。
   両レーンともbin/third pin一致 (36542394…/08ea958f…) を確認後に
   `setsid nohup nice -n 19 bash scripts/laneNNNNN.sh $(date +%s)+10800`
   で起動。再開時の進捗: 30565 r1059〜 (16残), 25835 r989〜 (32残,
   r989はthird欠落のみ)。
2. **coverage census refresh kit を出版**
   (`research/experiments/n11-coverage-census-16686-closeout-20261208/`):
   ledger v2 + class-planner の出版済みスクリプトをbyte-identical
   再利用し、16686完走直後のfresh snapshot (00:37-00:52Z, 2,195
   markers, 29 dir) で再実行。**class 16686 が row-secured AND
   key-secured (27番目・残り0) に昇格 — closeout queue #1 の初完了**。
   **dup-key閉鎖グループは10→11** (新規 [845,1998] PASS node-exact
   gate+third, gate 1 @2,933,699 @15M・third 1 @3,309,259 @15M —
   153rd host r845原本と217th kit r1998の双方と一致)。conflict 0・
   FAIL 0・row-secured 26→27・free cross-class完了は引き続き0。
   fresh queue: 14338(4)→30565(13)→6040(16)→11641(19)→25835(30)→
   23960(34)→22637(36)→11490(41)→34912(48)→5160(50)。
   決定性再実行で5出力ともbyte-identical (verify/determinism-check.txt)。
3. **事故2件 (kit READMEに開示)**:
   (a) setsidなし初回起動はbash call境界でsilent死 (既知lessonの再確認。
   START行+pass file headerのみでloadavg ~0)。
   (b) 単一callでの全dir gatherが280s timeout→環境reset→再起動済み
   driver 2本がkillされた。測定損失0 (死亡前に30565 r1059/r1060・
   25835 r989/r990完走・done guard済み・00:43Z resume-safe再起動で
   SKIP確認)。対策として per-dir wrapper `gather_one_dir.sh` を作成し
   残16 dirを5回のバッチcall (25-60s) で収集、アクティブ2 laneは
   fresh re-gather (snapshot内二重sectionは設計上無害・per-row list
   の同一重複はdictで潰れpair checkも通る)。dangling 165th header
   (kill直後のheaderのみsection) も無害として開示。
   **lesson: gatherはdir単位でも1 callに収めようとしない。file数を
   見て200 file/call以下のバッチに分割する。**

## エピステミック状態

標準11×11空盤・19 roots・二石root {60,27}・第三手 {100,108}・全
closure class は全時点 UNKNOWN。verdict不消費・全行 adoption-pending
scratch・WIN/LOSS裁定はchain ownerのみ。census数値はcoverage
bookkeeping (raw 1,100 gate rows・third 964・ledger-only 702・
measured 1,802 rows / 1,628 keys of 59,962)。ordinal不消費
(census先例・K項目なし)。check.py/build.py未実行 (repo全体未取得・
慣例開示)。

## 引き継ぎ (次回レジューム)

1. 205th-14338 lane は snapshot時点で残4行 (r1942は30M昇格中)。
   完走次第、14338がqueue #1を閉じる (census再実行で確認→出版)。
2. 本sandboxの2 driver (30565・25835) は環境resetで死亡済みの可能性が
   高い。logのSTART行とoutput mtimeで生死判定し、死亡していれば
   resume-safe再起動 (setsid必須)。30565は13行残→完走ならclass閉鎖。
3. 停滞継続: 23960(34)・22637(36)・11490(41)・34912(48)・5160(50)・
   16513・167th/168th部分。169th/170th/171st (rows 1506-1670 gap) と
   215th-23966 (rows 2111-2165, active window最終セグメント) は
   未起動のまま。
4. upcoming free cross-check 残3件: [945→r2040(22637)]・
   [961→r2153(23966)]・[968→r2099(23960)] — 相手行測定完了後に
   ledger再実行で自動閉鎖確認。
