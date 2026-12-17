# circle-65-canon-slice-whale-1720z-20261217 — whale攻略第五レーン（269412 + 269414・2コア並列）・進捗push

1720z長期レーンセッション。17:29Z時点の最新main（HEAD 7524eef1）で主張状況を確認し、
**だれも未着手の固有whale rep 269412・rep 269414（ともに k=2・size=8・h=1・e=1,961,960,668,680）を
本セッションが取得する**。両repはe昇順リスト（1430z kit whales.tsv）で269410（1645zレーン）の直後・
269416・11・9・15の前で、1430z（96597・96603・269443 park・完了後は269445以降）・
1500z（96599・269442）・1530z（269466・269468）・1645z（19・269410）のいずれのレーンとも重ならない。
2コア環境のため2プロセス並列grind（控えめな並列度）。

## 着手時点の再構築（1430z/1500z/1530z/1645zと同一手順・すべて公刊blobから・検証済み）

- エンジン: `grind65_precompute.js`（0635z kit・git blob `e697ced8aa79fca4e6556707cf3ecf9b27f62aca`
  一致・72,487B）1-1421行 + `canon_section.js`（0830z kit・sha256 `44dbb5fa…`一致・42,378B）
  → `canon65.js` sha256 `451556e152272cab4927d44b26fcf7960b75f7e49780d7b17018cd4eddd0f48c`
  （公刊値完全一致・113,635B）。
- census65on65再生成: 565,278行・sha256
  `8df102ba26768a86a231d6d7689e4bc0cb3ee7421c4e43b37a01ebaccd9d4a44`（K2564公刊値一致・
  2分割並列実行 0-282639 / 282639-565278・約5分）。
- canon-plan65再生成: 71,571軌道・sha256
  `08ae539ac507d76317e77e52f31edf83def361a594157b9e529cddae24f4b6c3`・
  sumRepE 2,109,423,046,364,023・sizeHist {1:14, 2:52, 4:1720, 8:69785}（K2565公刊値完全一致）。
- whale帯抽出: 46軌道・sumE 2,065,395,675,857,104（1430z公刊値完全一致）。
  rep 269410/269412/269414/269416は同一e・同一プロファイル（k2・size8・h1）の4軌道
  （eの構造決定性（K2564）: eは(k, t-structure)のみで決まるため）。

## 検証ゲート（whale実行前に実施・PASS）

**rep 273223（k=2・h=1・e=1,221,596,464）**: `canon-slice65 --thresh 1e8` 完走
（121 done slices・432 splits・全slice complete=true・10.6秒）→ 1215z kit spot65t3.json 公刊recordと
**leaves/closed/closedMultSum/cyclic 全フィールド完全一致**
（leaves=129,174,020・closed=1,492,808・closedMultSum=1,492,808・cyclic=0）。
nodes は slice record 総和 434,850,343 vs 公刊 canon-run65 値 434,851,087
（差744・0.00017%・1445z記載の slice-mode と run-mode のノード会計差。証明値への影響なし）。
再実行がbyte-identical（決定性確認・`output/gate-273223.jsonl` sha256 `8f2ca366…` 両実行一致）。
本ゲートは k=2・h=1 プロファイルで、本セッションが攻略する2体（k=2・h=1）と同一プロファイル
（1430z/1500z/1530z/1600z/1645zゲートと同一rep・同一結果・6レーン目の再現）。

## 実行構成

- 2コア環境で2プロセス並列（各whaleに1プロセス）。`grind_driver.sh`（1645z kitと同一構造・
  work dirパスのみ修正・budget-ms 270000）が `canon-slice65 --thresh 1e10` をcomplete=trueまで
  自動resume（slice recordは `whale-<rep>.jsonl` に追記）。
- 進捗pushごとに `progress65.js`（1645z kit・verbatim）で正確な残作業・不変式
  （doneC+pendC==e）を検査し、recordファイルを出版する。
- 未完了軌道の生スライスrecordはkit外（1430z/1530z/1645z規約に同じ。最大損失=1窓ぶんのやり直し）。

## 進捗（このセクションはprogress pushごとに更新）

- 第1回push（claim・17:31Z）: grind起動直後。初回窓のDP計数とDFS進行中。
- 第2回push（17:39Z）: **269412 doneCfrac 1.57%**（6 done slices・leaves=1,777,292,444・
  closed=30,862,308・closedMultSum=30,862,308・**cyclic 0**・不変式OK）・
  **269414 doneCfrac 0.23%**（1 done slice・leaves=259,995,139・closed=4,847,461・
  closedMultSum=4,847,461・**cyclic 0**・不変式OK）。
  実測レート: 269412約7.4e7 c/s（開始から平均・1プロセス）。
- **構造交叉検証（第2回pushで出版）**: 269410（1645z公刊record・同一e・同一プロファイルの
  quartet隣接軌道）と269412（本セッション）のDP分割木を比較したところ、
  **共通431 split sliceすべてで c0/c1 が完全一致（不一致0）**
  （`output/xcheck-269410-269412-split-tree.json`）。一方、共通6 done sliceのleaves
  （正準DFS葉）は0/6で不一致（軌道固有）。これはK2564のe構造決定性
  （eは(k, t-structure)のみで決まる）の**分割木全体への拡張観察**である:
  同一(k, t-structure)軌道ではslice境界とDP計数cが全节点で軌道非依存であり、
  正準列挙の葉・閉包・cyclicのみが軌道固有。
  1645zの269410 resume recordは完了時の269412/269414/269416の正確な残作業会計
  （split木のc値表）としてそのまま使える。

## 開示

- 11×11 空盤は **UNKNOWN のまま**。maxCircle(65)<=64 は open。本キットは
  証明基盤の grind 進捗記録であり勝敗の断定要素を含まない。verdicts 不消費。
- 未完のwhaleレコードは証明値でない。完了時のみ集計（closed・closedMultSum・cyclic）を
  証明値として扱う。
- resume記録（whale-*.jsonl）は生のままでpushする（1530z規約・compact化は
  progress65.jsのsplitMap会計と非互換のため不採用）。
