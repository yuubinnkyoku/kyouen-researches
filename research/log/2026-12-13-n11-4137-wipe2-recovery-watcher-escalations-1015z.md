# 2026-12-13 n11 4137レーン: コンテナフルワイプ2回目からの復旧とescalation watcher自動化（r2288 WIN-form・r2289 LOSS-form自動解決）〜10:15Z

0822z-0900zセッション（takeover claim 9978e209/dd432e0f・r2280/r2281
escalationキット出版 dd36af5f まで）の直接継続。compactionを挟んで
同じコンテナで継続していたが、~09:16Zに**本日2回目のコンテナフルワイプ**
が発生した（0730zワイプと同一障害モード）。

## 成果1: ワイプからの復旧（進捗喪失ゼロ・機械検証済み）

- **障害状況**: driver (pid 1391, 08:29:35Z launch) はr2285のthird
  (A@15M, INDET記録直後) 実行中にkill。/home/user/kwork 全滅
  （最初のwatcher pid 5818・asmtest・r2281esc等の生データ含む）。
  knowledge mount（レーンraws r2276-r2285一部）は無事。
- **復旧**: pin再検証（bin 36542394eb3f... / third 08ea958ff59c... /
  k18.input 40a6aa78... / facts 51f7804a...・全一致）→ 他driverの
  START lineなし確認 → **09:17:46 LANE4137_START pid=278**
  （deadlineは元のまま1797164972=12:29:32Z）→ r2276-2284 SKIP・
  r2285はthirdから再開 → **r2285はlane protocol内で完了**:
  gate 30M 4/4 node-exact result=1 @20,192,037 + third pair
  node-identical (30M) result=1 @23,850,154（two-impl一致）。
- **教訓（既存のstale-cache教訓の再確認）**: resume-safe設計
  （per-row/per-pass .doneガード・third content validation）が
  実ワイプで零喪失復旧を成立させた。ワイプはlane logのSTART line
  （共有証拠）からのみ検知可能。

## 成果2: escalation watcherの構築と初の全自動解決（2モード実証）

- **watcher** (`/home/user/kwork/esc4137/`, 09:18:20Z start pid=542,
  deadline 12:45Z): lane logを60秒毎にcat全文読みで監視し、
  lane protocolが30M capで放置する2形状だけを捕捉:
  (a) `gate-indef-30m`行 → full escalation（gate 60M 4-pass・
  解決ならthird A/B 60M・60M third INDETなら90Mへ自動延伸）
  (b) gate解決済み+`third INDET at 30M`行 → third-only A/B 60M。
  1度に1行（CPU 2並列まで）・resume-safe markers
  (.esc.done/.esc.indef60/.esc.CONFLICT/.esc.busy)・lane dirへの
  書き込みなし。r2280/r2281はpublished kitsからmarker seed済み
  （再実行防止）。
- **r2288 (key 1729945206865793024:0, legal 98) = WIN-form確定**:
  lane: 15M INDET・30M 4/4 node-exact INDET (gate-indef-30m)・
  third A 15M/30M runlimit:cap。watcher full escalation:
  **gate 60M 4/4 node-exact result=1 @43,554,336**
  （4 pass完全一致・09:38:04 dispatch→10:01:19 rc=0）+
  **third A/B 60M pair node-identical result=1 @51,729,203**
  （wallS 315.92/307.32除外・node比1.1876=band内）。
  **30M capを44%超過する行で、60M escalation capの必要性を
  実証**（near-missではない）。
- **r2289 (key 1729945206863712256:0, legal 98) = LOSS-form確定**:
  lane: gate 30M 4/4 node-exact result=2 @26,342,630だがthird A
  15M/30M runlimit:cap（third INDET at 30M）。watcher thirdonly:
  **third A/B 60M pair node-identical result=2 @31,412,128**
  （gateと一致・node比1.1924）（10:02:19 dispatch→10:09:03 rc=0）。
  **LOSS行でもthirdが30M cap直上になり得る**ことを初確認
  （r2280型の一般化・第三例）。
- キット: `research/experiments/n11-4137-r2288-r2289-60m-esc-watcher-1002z-20261213/`
  （41ファイル: scripts 2・watcher.log・r2288/r2289各lane30m+esc
  raws・README・MANIFEST-sha256）。

## 成果3: WIN-form行ノード分布の精密化（「30M直上」パターンの修正）

r2281キットで「WIN-form行は30M cap直上（2/2）」と一般化したが、
その後の測定で**精密化が必要**:

| 行 | gate nodes | third nodes | escalation要否 |
|---|---|---|---|
| r2287 | 15,964,138 | 19,044,183 | 不要 |
| r2285 | 20,192,037 | 23,850,154 | 不要 |
| r2280 | 25,791,918 | 30,786,090 | thirdのみ60M |
| r2281 | 30,929,258 | 36,424,190 | full 60M |
| r2288 | 43,554,336 | 51,729,203 | full 60M |

- WIN-form gate nodesは**15.9M〜43.6Mの帯に分布**（5行）。
  30M capはgate 2/5行（r2281・r2288）・third 3/5行
  （r2280・r2281・r2288）を過小測定。
- **60M escalationは5/5で解決**（r2280 third 30.8M・r2281
  30.9M・r2288 43.6M gate/51.7M third・r2289 third 31.4M）。
  90M third自動延伸は未必要。
- 教訓: 2/2からの早期一般化は修正された。cap設計論は
  「noderatio band上限1.206×gate nodes」でthird capを決める
  見通しが実測と整合（60M capはgate ~49M行まで対応）。

## レーン進捗（10:15Z時点）

- 完了16行 (r2276-r2291): **WIN-form 5行** (r2280/2281/2285/2287/2288)
  ・**LOSS-form 11行** (r2276-2279/2282-2284/2286/2289-2291)。
  残40行 (r2292-r2331)・r2292進行中・deadline 12:29:32Z
  （行間DEADLINE_STOP・進行中の行は完了後に停止）。
- r2317==r350 cache義務は未到達（期待値は前セッション記録の通り:
  gate result=1 @9,505,485・third pair 11,092,888 identical・
  15Mで解決するはず・result≠1ならWIN/LOSS conflict即時flag）。
- r2328==r7026 forward pairも未到達。

## エピステミック状態

**11×11空盤はUNKNOWNのまま**。verdicts不消費・全行adoption-pending
scratch・WIN/LOSS裁定はchain owner専限・nodesはdf-pn ledger計数
（距離ではない）。r2288のresult=1はbattery値であって空盤の勝敗では
ない。check.py/build.py未実行（repo checkoutなし・n11-lane慣例開示）。
パソコン到達不可（scheduled task実行）。

## 次回候補

1. レーン継続監視（deadline 12:29:32ZでDEADLINE_STOP→次セッションが
   claim確認の上resume・進捗喪失ゼロ）。watcherは12:45Zまで稼働し、
   それ以降のgate-indef/third-INDET行は次セッションがmarker確認の上
   watcher再launchで回収。
2. r2317==r350一致確認（最重要）・r2328==r7026 forward pair。
3. レーン完了時: pinned assembler（BAD=0）+ escalation rawsの
   assembly反映（r2280/2281/2288/2289の60M data・キットraws参照）。
4. 完了後はcensus queue次head（6239/8247/10237 staging済み・
   7791/7948/20418もstaging済み a89b3f56）。
