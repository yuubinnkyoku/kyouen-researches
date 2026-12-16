# three-row q=4 m47plus xcheck corroboration (1415z fast lane)

本セッション（1415z・2026-12-16）は m=58 掃引（claim ed603ea2・14:20:38Z・claim-before-measure・測定開始
14:20:41Z・進行中）の並行作業として、m47plus キット（P(47) established・1300z 出版）の第三者xcheckを
独立実装で実施した。その結果、**並走 1405z セッションが同一xcheckを 14:21:22-46Z に先行出版していた**
（kit 5ff6f70c/84e78abf/eb5fdb0f・K1183追記27 15645259・research/experiments/three-row-q4-m47plus-xcheck-1405z-20261216/）。
0329z precedent（b37 xcheck・K2426）に従い**キット出版は 1405z に譲渡**し、本セッションの独立結果は
本 corroboration log として出版する。全共有事実で両実装は一致・conflict 0。

## 独立実装の一致（全共有層・本セッションの生ログは sandbox 内）

- **X0 fetch整合**: m47plus 全15ファイル（MANIFEST 含む）を main から再取得。sha256 が出版 MANIFEST と
  14/14 全一致。さらに **git blob SHA をローカル再計算（blob <size>\0 + sha1）で 14/14 全一致**
  （1405z は MANIFEST・sweep47.sh の2点を GitHub 報告と直接照合・本セッションは全14点を再計算照合）。
- **X1-pub（出版チェッカーそのまま）**: PASS=70 BAD=3・3回 byte-identical・FAILS は
  F2_bounds・F1_zero_1・F2_chunk_shape。**3 BAD の帰属が 1405z の FIX-A/B/C 診断と完全一致**
  （bounds 末項クランプ漏れ〔16,208≠16,215〕と deep≠0 の誤不合格。キット側欠陥 0件）。
- **X1-adapted（適応チェッカー）**: PASS=76 BAD=0・3回 byte-identical（md5 08bc7332…）・stderr 空。
  本セッションの適応は5ハンク（bounds 末項=NSUB・F1_zero は witness 計数のみ要求・F2 chunk shape から
  deep 項を除去・per_y_deep 集計追加・F2_deep_sum_Yy 新規検査層）で、**1405z の FIX-A/B/C+NEW-D と
  層として完全対応**（双方とも F2_deep_sum を新規追加した点を含め独立に同一設計に到達）。
- **FAMRERUN family 層独立再現**: PASS=32 BAD=0・3回 byte-identical（md5 98cc97bb…）。
  出版と同一の engine 起動列（node wsearch34x.js 47 Y --ia=lo --ib=hi --quiet・2ワーカー・setsid）を
  本セッションで新規実行（14:26:53-14:29:36Z・m=58 掃引と CPU 共存の約2倍 wall）。全24チャンクが
  出版 driver_47.log の per-chunk JSON と ms 以外全フィールド完全一致。
  **Y1 の per-chunk deep は ia 昇順で (0,1,2,1,2,0,3,3)・総和 12 を再現**
  （1405z 報告の 0/1/1/2/0/2/3/3 は完了順の列挙で、多重集合 {0,0,1,1,2,2,3,3} として本セッション結果と
  完全一致・conflict なし）。各Yの configs/safe 総和も family_sweep_47.jsonl と完全一致。
  **Y1 deep=12（m=46:80 → m=47:12 → m=48:0 の減衰の中間値・消滅点 m=48）は第二vantageを獲得**
  （m=48 xcheck の FAMRERUN は deep 全 0 の幅で、非零 deep 計数の独立再現は両セッションが初）。
- **変異試験 5/5**: family_safe（F1_safe_3Y_identical, F2_safe_sum_Y0, A1_rows_match_family）・
  fast_count（D1_zero, D2_payload_in_dx）・closure_lemma（C1_fields）・agg_verdict（A1_closure,
  A2_tail_is_agg）・calx_a2（X1_summary）。**1405z の検知層リストと完全一致**。
- **X3 claim順序**: 4世代 chain（17483c42 02:59:50Z → ac94178d 06:24:55Z・沈黙3h25m05s →
  b3fac542 09:25:40Z・3h00m45s → 717659bc 13:05:38Z・3h39m58s）→ driver start 13:05:56Z
  （claim-before-measure 差18秒）→ 出版 6c8739bf 13:42:12Z / 47cf6aa2 13:42:22Z。
  **1405z evidence/claim-ordering.txt と全時刻・全沈黙時間で機械一致**。

## 本セッションの非重複層（1405z キットに含まれない新規事実）

1. **m=49 回帰検証（適応チェッカーが既存検証能力を毀損しないことの回帰証拠）**:
   適応チェッカーを m49plus キット（pool 型・均等分割 18,424=8×2,303・deep 全 0）に適用し
   **PASS=76 BAD=0・3回 byte-identical**（本セッション適応版 md5 0a1d5513…・
   **1405z 出版版 xcheck_mkit47.py でも PASS=76 BAD=0・3回 byte-identical md5 383e45cd…**）。
   出版 0940z チェッカーの m=49 sanity が PASS=73 であったのに対し +3 は F2_deep_sum の追加検査層のみで、
   既存層の BAD は 0 件のまま。再現コマンド（main のアーティファクトのみで完結）:
   python3 research/experiments/three-row-q4-m47plus-xcheck-1405z-20261216/scripts/xcheck_mkit47.py \
     --kit <m49plus kit dir> --m 49 --driver pool --heavy-ms-min 300000
2. **bounds バグの m=52..68 全幅影響予測（機械計算）**: 出版チェッカーの
   [min(i*step, NSUB) for i in range(9)] は C(m,3) が 8 非除の幅で偽BAD を出す。
   影響あり: **m=52 (22,100→22,096)・53 (23,426→23,424)・54 (24,804→24,800)・55 (26,235→26,232)・
   57 (29,260→29,256)・59 (32,509→32,504)・60 (34,220→34,216)・61 (35,990→35,984)・
   62 (37,820→37,816)・63 (39,711→39,704)・67 (47,905→47,904)・68 (50,116→50,112)**。
   影響なし（均等分割）: **m=56 (27,720)・58 (30,856)・64 (41,664)・65 (43,680)・66 (45,760)**。
   今後の mXXplus キット xcheck は影響幅で修正版（末境=NSUB）を使うこと（1405z README の m=57 指摘の
   全幅への拡張）。なお本セッション掃引中の m=58 は均等分割のため driver/agg とも影響なし。
3. **git blob SHA 14点ローカル再計算照合**（1405z は2点の直接照合 + fetch-blobs 記録）。

## エピステミック状態

- P(47) は本xcheck（2独立実装）で family 層二重再現・台帳整合二重検証済み。fast 層は両セッションとも
  単一実行のまま（m=48 xcheck と同一の限界・較正系譜で担保）。
- P は単調でない。M_{3,4}=24 は K0351（proved）先行。11×11 空盤は UNKNOWN（不変）・verdicts 不消約。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。PC 到達不可（scheduled task 実行・
  本検証は sandbox 内で完結・m47plus/m49plus キットは main から fetch した出版正本）。

## Addendum 1 (14:26-14:56Z): m46/m50/m51 キット統合第三者xcheck

対象: three-row-q4-m46plus / m50plus / m51plus の3キット（いずれも単一実行のまま第三者xcheck未実施だった幅。
m=46 は 0615z・m=50 は 0455z・m=51 は 0521z セッション出版）。

- 出版キット: research/experiments/three-row-q4-m46-50-51-xcheck-1415z-20261216/（45ファイル。
  出版 d49c4320〔output 36点〕+ 2babc4f1〔scripts 5・evidence 2・README・MANIFEST〕+
  7f6ea510〔fix: batch末尾catのtrailing newline欠落で ===END=== 混入の4ファイル再push〕。
  fetch-back 45/45 git blob SHA 一致）。
- X0 fetch整合: 3キット×14エントリ sha256 ALL-OK + git blob SHA 45/45（ローカル再計算。
  m46/m50 共有スクリプト7点・m51 共有6点は blob SHA 完全一致で同一世代エンジン）。
- X1-adapted（追記27 の修正チェッカー xcheck_mkit47.py）: m=46 PASS=74 BAD=0
  （md5 c737b2ae…・NSUB=15,180 は旧 bounds bug AFFECTED・heavy-ms-min 300000）・
  m=50 PASS=74 BAD=0（md5 39f875be…・NSUB=19,600 は潜伏・600000）・
  m=51 PASS=76 BAD=0（md5 bf43277c…・NSUB=20,825 は AFFECTED・pool型 sweep51.sh・600000）。
  各3回 byte-identical・キット側欠陥 0件。
- X2 変異: 5種×3キット = 15/15 検知（rc=1・FAILS署名は m47 xcheck と同一族）。
- X3 FAMRERUN: family 層独立再実行 3キット×24チャンク = 72チャンク全フィールド一致
  （compare PASS=32 BAD=0・3回 byte-identical・m46 a19dd931…/m50 6c6bfb19…/m51 3f4b59aa…。
  m=46 Y1 deep per-chunk {2,3,5,5,10,12,17,26} 総和80=出版値を新規実行で再現。
  m50/m51 は全チャンク deep=0）。
- claim順序機械検証: m46 f07db183 02:32:44Z → 141255d9 reclaim 06:17:30Z → 出版 26f08065
  06:43:39Z・m50 989fce41 04:57:23Z → 出版 21b9a858 05:49:07Z・
  m51 b3a1e2f9 05:25:37Z → 出版 81d86a89 06:18:57Z（すべて claim-before-measure）。
- K1183 追記28 出版（99294217・fetch-back byte-identical・74,433文字）・title 更新
  （第三者xcheck済み幅 m=46..51・不確定幅 52..68・52..59 は並走claim済み出版待ち）。
- 進行中: m=58 掃引（claim ed603ea2 14:20:38Z・driver start 14:20:41Z・family 層完了
  14:24:43Z・24チャンク全 deep=0・witness 0・fast 層実行中・完了後に出版プロトコルへ）。
- fast 層（重量3プロファイル）の再実行は不採用（m=58 掃引が同一1コア cgroup 占有中・開示。
  m47plus/m48plus xcheck と同一規約）。
- 運用教訓: 複数ファイルを ===FILE: デリミタで一括 cat → push すると、各バッチ末尾
  ファイルの trailing newline が欠落し ===END=== が混入する（file_system.bash の stdout
  末尾 trim が原因）。fetch-back git blob SHA 照合で検知し 4ファイル再pushで修復。
  今後はバッチ末尾に sentinel echo を置く protocol を採用。

## Addendum 2 (15:13-15:21Z): 環境リセット → m=58 掃引を再構築・再較正・再launch

- ~15:13Z に bash 実行中の Koyeb リモートコマンド失敗で環境リセットが発生（mortality lesson 再発）。
  /home/user/work/ 全消滅——第1次 m=58 掃引（driver start 14:20:41Z・family 層完了 14:24:43Z・
  fast 層 ~50分進行）と xcheck 作業ファイル一式を喪失。**出版済み成果（xcheck キット
  d49c4320/2babc4f1/7f6ea510・K1183 追記28 99294217・addendum 1 2d6a42da）はすべて
  push 済み fetch-back 検証済みのため損失なし**。
- 15:17-15:19Z: m47plus キット（main）から治具7点+README+MANIFEST を再fetch・
  sha256 全一致（scripts 7点）。sweep47.sh を2ハンク適応（cd 行 + M=58）して sweep58.sh 再作成。
- 再較正（15:19Z・出版値と完全一致）: dx34x selftest m=8 defTotal 11,542・fastMismatch 0。
  wsearch34x m=23 Y=0 陽性対照: configs 3,136,441・safe 2,352,504・deep 2,352,504・a2=2・
  witness 石集合2件が m49plus 出版 control と ms 以外完全一致（CONTROL_MATCH・ms 32,306）。
- 15:19:49Z: 第2次 m=58 掃引 launch（driver start 行・engine md5 85cf4ab8… は第1次と同一・
  nsub=30856・bounds [0 3857 7714 11571 15428 19285 23142 26999 30856]）。
  family 層は~4分で完了見込み、fast 層は重量3プロファイル支配で完了予想 ~18:20-18:45Z。
- **claim ed603ea2 (14:20:38Z) の3時間沈黙窓は 17:20:38Z で完了予想と重なる**。
  本noteは再launchの活動証拠として出版。次回ランは driver_58.log を確認し、
  完了していれば出版プロトコルへ、まだ実行中なら 17:10Z までに暫定進捗noteを出版して
  reclaim 競合を防止すること（KNOWLEDGE にも同一指示を記録済み）。

Generated by Mistral Vibe.
