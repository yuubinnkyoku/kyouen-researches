# circle-65-canon-slice-whale-269466-2330z-20261218 — whale攻略第十四レーン（269466 resume・cluster 3・k2s8h1）

2330z長期レーンセッション（2026-12-18）。cluster 0閉鎖（96597完走・K2596アドエンダム）後に
**whale rep 269466（k=2・size=8・h=1・e=1,343,022,689,364・cluster 3・1530zレーン着手後環境喪失）のresume grindを本セッションが取得**した。

## claim（着手主張）

- 他レーンと重ならない: 269412（0050zレーン・72.10%・完走見積~03:05Z）・
  269414（2230zレーン・57.81%・完走見積~01:45Z）・269416（1920zレーン・fresh）・
  96597/96599/96603（完走済み）。269466/269468は1530zレーン（2026-12-17）が
  着手後16:05Z環境リセットで喪失、以降未主張。本レーンが269466を取得。
  **269468（19.61%起点・1530z kitにseedあり）は未主張のまま残す**（他レーン取得可）。
- seed: 1530z kit `output/whale-269466.jsonl`（172,157B・git blob SHA-1
  `81c0143c099d5a00458afffaff32c605eeafd3d1` GitHub掲載値一致・519 record
  〔done 49・split 470〕）。progress65検証: doneCfrac **23.21%**・
  doneC=311,780,681,474・pendC=1,031,242,007,890・**cyclic 0**・不変式OK
  （1530z README公刊値と全フィールド一致）。
- **thresh 1e10**（1530z seedと同一・cluster 3のk2s8h1側の慣例。
  同clusterの96603完走（2140z）はk3s4h2側でthresh 1e9の別レベルの木）。

## 着手時点の再構築（全SHA一致・検証済み・2026-12-18 01:11-01:25Z）

- エンジン: `canon65par.js` sha256 `df9bf4617f09fd7c86c4b03bde0944fa8d5297217080b3515838c59e58ef6efc`
  （1840z parallel kit公刊blob一致・96597作業dirからSHA検証コピー）。
- census65on65-full.jsonl sha256 `8df102ba26768a86a231d6d7689e4bc0cb3ee7421c4e43b37a01ebaccd9d4a44`
  （K2564公刊値一致）・plan65.jsonl sha256 `08ae539ac507d76317e77e52f31edf83def361a594157b9e529cddae24f4b6c3`
  （K2565公刊値一致）。
- 検証ゲート: rep 273223（k2h1・e=1,221,596,464）`canon-slice65 --thresh 1e8` 完走
  （10.45s・121 slices・432 splits・complete=true）・出力sha256
  `8f2ca366fbbcd95e723207c529953cdaa928892df556c2b5f7ec3183960ef42b` が
  1720z公刊recordと**byte-identical（第14レーン再現）**。攻略対象と同一k2h1プロファイル。

## 本セッションの構造成果（grind前に確定）

1. **K2596 cluster 3全木拡張**: 269466と269468のphase A全木（thresh 1e10・fresh・
   budgetStopなし・各5.2s・890 split）をslice単位で比較し
   **890/890 splitのc0/c1が完全一致（mismatch 0・片側のみ0）**。
   1840z監査の461/461（当時の部分record）を全木規模へ拡張した独立再現。
   含意: 269466の完走recordは269468の全650系 pending葉の正確なc値表となる
   （ただし269468の完走は独立grindが検証標準・K2596アドエンダム参照）。
2. **seed部分木の正当性検証**: seed 470 splitのうち462はphase A全木と値完全一致。
   残り8 split（slice長423-425・c≈9.6e9≤1e10）は**閾値以下スライスの
   maxNodes-abort分割**（親splitのc0/c1は全木と一致・不正値0）。grind中に
   maxNodes上限で中断された閾値以下葉をengineが再分割した正当な細分化。
3. **base統合**: merge-dedup（phaseA 890 + seed 470/49）→ **898 split + 49 done**
   （947 record・splitMismatch 0・doneConflict 0・dedupIdentical 462）・
   progress65: doneCfrac 23.21%・pendC 1,031,242,007,890・**cyclic 0**・不変式OK。

## 実行構成（歴代production recipeの踏襲）

- partition: 完全木のpending葉 **650枚** → 2 worker × 325（round-robin・disjoint）。
- worker: `scripts/worker-driver466.sh`（2130z系driverのthresh 1e10・作業dir適応）で
  `canon-slice65 --thresh 1e10 --budget-ms 270000 --only` をcomplete=trueまで自動resume。
  01:13Zに2 worker起動（2コア環境・控えめ並列）〔claim push 01:13:34Zと同時〕。
- **完走判定はpendC==0**（workerのcomplete=trueは自分のリストの完了のみ）。
- 進捗は環境リセットに備えてincrementを随時出版（increment-extract2.js方式）。

## 進捗（progress pushごとに更新）

- claim時点（01:26Z）: 再構築・ゲート・phase A全木・seed検証・base統合完了・worker 2本起動直後。
- 第1回push（01:21Z・進捗push 1）: **269466 doneCfrac 25.78%**（176 done slices・doneC=346,233,204,814・
  pendC=996,789,484,550・**cyclic 0**・不変式OK・leaves=21,013,057,839・closed=301,000,607・
  closedMultSum=301,000,607・nodes=77,571,916,004）。seed起点から+2.57pp（約7分）。
  実測: w0=103.6e6 c/s（59 slice・159s窓・depth 375-424で浅層と同等のレートを維持）。
  合計~1e8 c/s（実効doneCベース）・workerサイクル270s+起動3sで利用率98.8%。
  出版: `output/inc1-269466.jsonl`（seedに含まれないrecord 559件〔split 432・done 127〕・
  280,542B・sha256 `8b63eb1d…`）+ `output/phaseA-269466.jsonl`（全木890 split・349,500B・
  sha256 `6432d2d9…`）+ `output/phaseA-269468.jsonl`（349,500B・sha256 `60ca67f7…`）+
  `output/xcheck-269466-269468-fulltree.json`（890/890完全一致の機械検証結果）。
  計測lesson: errログのelapsedは**エンジン起動からの累積値**（スライス単位でない）。
  per-slice時間は連続done行の差分で取る（resume境界で負差分が出るので除外）。

- 第2回push（01:34Z・進捗push 2）: **269466 doneCfrac 32.95%**（257 done slices・doneC=442,565,337,726・
  pendC=900,457,351,638・**cyclic 0**・不変式OK・leaves=28,027,338,519・closed=386,985,442・
  closedMultSum=386,985,442・nodes=103,142,115,141）。inc1起点から+7.17pp（約13分）・
  実効~1.4e8 c/s（合成・スライスc増加で上昇）。完走見積~03:26Z。
  出版: `output/inc2-269466.jsonl`（inc1時点以降の新規record 83件〔split 2・done 81〕・
  45,847B・sha256 `2322d184…`・inc1と素）。**chain検証: seed+inc1+inc2のmergeが測定時点の
  curと全証明値一致（doneCfrac 32.95両側・不変式OK）** — increment chainからの完全再構成を各pushで確認。

## 開示

- 11×11 空盤は **UNKNOWN のまま**。maxCircle(65)≤64 は open。本キットは
  証明基盤のgrind進捗記録であり勝敗の断定要素を含まない。verdicts 不消費。
- 未完のwhaleレコードは証明値でない。完了時のみ集計（closed・closedMultSum・cyclic）を
  証明値として扱う。
- resume記録は生のままでpushする（compact化不採用・歴代知見継承）。
