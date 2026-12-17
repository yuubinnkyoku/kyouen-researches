# circle-65-canon-slice-tier4low-1545z-20261217 — 1e10<e<=4e10 帯 14軌道完走recordの寄与と 1600z への譲渡

1545z長期レーンセッション。1530z台帳（15:59Z・commit 652c500f）時点で
1e10<e<=4e10（208軌道・sumRepE 4,056,176,715,569）が未主張だったため本セッションが
grindを開始したが、**1600zセッションが16:16Z（commit 0cbab04a）に同帯を攻略取得した**
ため、帯の権利は1600zに譲渡し、本キットは譲渡前に完走した **14軌道分のgrind record**
（決定的エンジンによる証明値・1600zの band4lo-records.jsonl にmerge可能）の寄与として
出版する。以後の同帯grindは1600zレーンが行う。

## 着手時点の再構築（1530z/1445z/1600zと同一手順・すべて公刊blobから・検証済み）

- エンジン: `grind65_precompute.js`（0635z kit・72,487B・git blob `e697ced8aa79fca4e6556707cf3ecf9b27f62aca`）
  1-1421行 + `canon_section.js`（0830z kit・42,378B・git blob `dbfad7a85ed45fc842130fd7b22ba4806c723a14`）
  → `canon65.js` sha256 `451556e152272cab4927d44b26fcf7960b75f7e49780d7b17018cd4eddd0f48c`
  （1430z/1500z/1530z/1445z/1600z公刊値と完全一致）。
- census65on65再生成: 565,278行・sha256 `8df102ba26768a86a231d6d7689e4bc0cb3ee7421c4e43b37a01ebaccd9d4a44`。
- canon-plan65再生成: 71,571軌道・sumRepE 2,109,423,046,364,023・
  sizeHist {1:14, 2:52, 4:1720, 8:69785}（K2565公刊値完全一致）。
- 帯抽出: 1e10<e<=4e10 は 208軌道・sumRepE 4,056,176,715,569
  （プロファイル h1k2=104・h1k3=44・h1k4=22・h2k2=13・h2k3=14・h2k4=9・h4k4=1・h8k4=1）。

## 検証ゲート（grind起動前に実施・PASS）

**rep 96942（k=3・h=2・e=51,103,908,220）**: `canon-slice65 --thresh 2e8 --budget-ms 280000`
完走（967 done slices・2窓・complete=true）→ 1445z kit tier4x-records.jsonl 公刊recordと
**leaves/closed/closedMultSum/cyclic/complete 全フィールド完全一致**
（leaves=2,188,192,925・closed=25,884,079・closedMultSum=51,768,157・cyclic=0）。
slices数（967 vs 公刊267）はthreshとresume履歴依存の実装詳細で証明値ではない
（leaves/closed/closedMultSum/cyclic の thresh非依存性は1445z V5で実証済み）。

## 完走14軌道（すべて e=10,160,444,348・k=2・cyclic=0）

`output/tier4low-1545z-records.jsonl` 参照。集計:

- 14軌道（h=1: 9・h=2: 5）・sumLeaves 10,871,117,067・sumClosed 127,613,706・
  **sumClosedMultSum 148,790,541・sumCyclic 0**・sumNodes 37,321,681,309。
- grind構成: 4 worker（round-robin）× `canon-slice65 --thresh 1e9 --budget-ms 270000`、
  完走まで自動resume（`scripts/driver_t4low.js`）。h=2軌道は1窓（~180-200秒）、
  h=1軌道は2窓（~310-350秒）で完了。
- 中断時の未完了軌道4本（270916・270917・271005・271011）の生スライスrecordは
  kit外（1600z規約「最大損失=1軌道ぶゔのやり直し」に同じ。実損失は各軌道1-2窓）。

## 1600zへのmerge手順（任意のセッションが実施可能）

本キットの14 recordは rep をkeyとして1600z `band4lo-records.jsonl` に
（重複repは値が決定的に一致するのでどちらを採用してもよい）mergeできる。
エンジンがbyte一致（sha256 `451556e1…`）なので再計算すれば全フィールドが再現される。

## 開示

- 11×11 空盤は **UNKNOWN のまま**。maxCircle(65)<=64 は open。本キットは
  証明基盤の grind 進捗記録であり勝敗の断定要素を含まない。verdicts 不消費。
- 未完のスライスレコードは証明値でない。完了時のみ集計（closed・closedMultSum・cyclic）を
  証明値として扱う。
