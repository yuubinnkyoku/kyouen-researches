# circle-65-canon-slice-whale-269414-2230z-20261217 — whale攻略第十レーン（269414 resume・cluster 5）

2230z長期レーンセッション。claim時点の最新main HEAD 4f94f73e（22:27:54Z）で主張状況を確認し、
**whale rep 269414（k=2・size=8・h=1・e=1,961,960,668,680・cluster 5）のresume grindを本セッションが取得**した。

## claim（着手主張）

- 他レーンと重ならない: 269412（2130zレーン・22:27Z push 4時点47.86%・稼働中の可能性）・
  96603（2140zレーン・22:16Z時点54.40%）・269416（1920zレーン・21:17Z claim・fresh）・
  96599（完走済み・1920zレーン）。269414は1840zレーン以降resume不在で、
  2130zレーンREADMEの「269412完走後に着手予定」を引き継ぐ形で本レーンが先行取得する
  （269412完走は見積~00:08Zで本セッション中に重ならない）。
- seed: 1840z kit出版record whale-269414.jsonl（198,579B・sha256 ebe0ec25…・
  73 done・doneCfrac 21.16%・pendC 1,546,735,524,693・cyclic 0・不変式OK・取得確認済み）。
- thresh 1e10（1840z/2100z/2130z系cluster 5レーンと同一）。

## 着手時点の再構築（全SHA一致・検証済み・2026-12-17 22:30-22:38Z）

- エンジン: canon65par.js（113,910B・sha256 df9bf461… 一致・1840z parallel kit公刊blob）。
- census65on65再生成: 565,278行・sha256 8df102ba…（K2564公刊値一致・単一プロセス・約4分）。
- canon-plan65再生成: 71,571軌道・sizeHist {1:14, 2:52, 4:1720, 8:69785}・
  totalE 4,218,855,878,118,032・sumRepE 2,109,423,046,364,023・sha256 08ae539a…（K2565公刊値一致）。
- 検証ゲート: rep 273223 canon-slice65 --thresh 1e8 完走・出力sha256 8f2ca366… が1720z公刊recordと
  **byte-identical（第11レーン再現）**。
- seed取得: 1840z kit output/whale-269414.jsonl（末尾LF確認済み）・progress65で
  21.16%/73 done/cyclic 0/不変式OKを再現。

## 計画（2130zレーンproduction recipeの踏襲）

1. phase A（純split展開・thresh 1e10・--only 空ファイル）: seed 495 split → cluster 5完全分割木
   （K2596検証済み・1,203 split・269412/269410/269416と同一）への展開を確認。
2. slice_partition pending → 2 worker分割（round-robin）→ worker-driver.sh
   （budget-ms 270000・1呼び出し1起動・setsid nohup）→ merge-dedup.js → progress65 →
   pendC>0なら再partition反復 → **pendC==0で完走**。
3. 進捗は環境リセットに備えてincrementを随時出版（increment-extract2.js・2130z方式）。
4. 完走時: 完走recordをただちにpush → 検証（無作為slice再実行byte比較・独立Python総和）→ K item・log更新。

## 副成果（96597 record取得問題の解決・本セッション）

- 1430z kit whale-96597.jsonl（1,096,424B・現main版・40.27%）はGitHub contents APIの1MB上限超えで
  取得不能（1840z/2140z監査と同一結論）。
- **ただし過去commit ref版は取得可能**: push 3版（commit bc93bd0b・995,174B・sha256 d0e65ae3…・
  827 done・35.98%・pendC 859,787,276,635・cyclic 0・不変式OK）をget_file_contentsのsha指定で
  完全取得・progress65検証済み。**resume seedとしては35.98%時点で十分に使用可能**
  （push 3→5の差分4.29pp相当の再grindコストのみ。+189/-1行のdelta patchはAPIが省略し復元不可）。
- 96597着手の際は push 3版 + 末尾LF 付与をseedとするのが正道。本副成果は96597軌道のresume可能性を
  「取得不能」から「35.98%起点で可能」に更新する。

## 進捗（progress pushごとに更新）

- 第1回push（claim・8d7b645a）: 再構築・ゲート完了・phase A（1,203 split・cluster 5完全木・269412の1840z公刊record 500 splitと500/500 byte一致・mismatch 0）・worker 2本起動直前（22:38Z）。
- 第2回push（22:48Z・進捗push 1）: **269414 doneCfrac 26.20%**（96 done slices・doneC=514,097,433,874・pendC=1,447,863,234,806・**cyclic 0**・不変式OK・leaves=33,366,276,324・closed=475,292,201・closedMultSum同値・nodes=123,868,678,052）。seed起点から+5.04pp（約9.5分）・実測合計~1.73e8 c/s（2 worker/1コアquota・2130zレーンの269412実測1.63e8と整合）。完走見積り: 残り73.79%に対し約2.3時間（~01:07Z）。出版: output/inc1-269414.jsonl（seedに含まれないrecord 48件〔split 25・done 23〕・25,621B・sha256 9247ff33…）。
- 第3回push（23:08Z・進捗push 2）: **269414 doneCfrac 36.46%**（142 done slices・doneC=715,494,786,030・pendC=1,246,465,882,650・**cyclic 0**・不変式OK・leaves=47,471,869,540・closed=658,567,283・closedMultSum同値・nodes=178,440,644,850）。inc1起点から+10.26pp（約21分）・実測合計~1.59e8 c/s。完走見積り: 残り63.53%に対し約2.2時間（~01:20Z）。出版: output/inc2-269414.jsonl（inc1時点snapshot以降の新規record 92件〔split 46・done 46〕・49,215B・sha256 f4cae392…・inc1と素）。
- 第4回push（23:39Z・進捗push 3・復旧報告）: **~23:29Z環境リセットでwork dir喪失**。出版済み分（claim・inc1・inc2＝36.46% snapshot）は損失ゼロ。公刊blobから全再構築（engine/census/plan65全SHA公刊値一致・gate再実行byte-identical〔第11レーン再々現〕・seed+inc1+inc2のmergeで**36.46%全桁再現**〔doneC=715,494,786,030・pendC=1,246,465,882,650・cyclic 0・不変式OK〕）し23:38Zに2 worker再開（886 pending葉→443/443）。損失=inc2 snapshot（23:08Z）からリセットまでの約21分の進行中窓（~10pp相当・再grindで回復）。
- 第5回push（00:04Z・進捗push 4）: **269414 doneCfrac 49.46%**（200 done slices・doneC=970,512,950,252・pendC=991,447,718,428・**cyclic 0**・不変式OK・leaves=64,151,609,035・closed=874,303,119・closedMultSum同値・nodes=242,908,567,568）。復旧起点36.46%から+13.00pp（約25分）・実測合計~1.70e8 c/s。完走見積り: 残り50.53%に対し約1.6時間（~01:40Z）。出版: output/inc3-269414.jsonl（inc2時点出版状態に含まれないrecord 113件〔split 55・done 58〕・60,255B・sha256 d0441ffb…）。
- 第6回push（00:21Z・進捗push 5）: **269414 doneCfrac 57.81%**（240 done slices・doneC=1,134,211,231,412・pendC=827,749,437,268・**cyclic 0**・不変式OK・leaves=75,870,740,111・closed=1,020,795,273・closedMultSum同値・nodes=287,182,690,980）。inc3起点から+8.35pp（約17.5分）・実測合計~1.65e8 c/s。完走見積り: 残り42.18%に対し約1.4時間（~01:45Z）。出版: output/inc4-269414.jsonl（inc3時点以降の新規record 82件〔split 42・done 40〕・43,391B・sha256 b8f30a6c…・inc3と素）。

## 開示

- **11×11空盤はUNKNOWNのまま**。maxCircle(65)≤64 open。本キットは証明基盤のgrind進捗記録であり
  勝敗の断定要素を含まない。verdicts不消費。
- 未完のwhaleレコードは証明値でない。完了時のみ集計（closed・closedMultSum・cyclic）を証明値として扱う。
- 未完了軌道の生スライスrecord（worker別ファイル）はkit外（歴代規約に同じ）。
- 他レーンが存命中だった場合の重複grindについては、決定的エンジンによるbyte-identical recordである
  ためmerge-dedupで安全に統合できる（dedupIdenticalで吸収）。
