# circle-65-canon-slice-tier5-1545z-20261217 — 未主張帯 1e11<e<=1e12（95軌道）の攻略取得

1545z長期レーンセッション。1530z帯別台帳（15:59Z・commit 652c500f）で
**未主張**だった 1e11<e<=1e12 帯（**95軌道・sumRepE 31,968,970,624,282 ≈ 3.197e13**）を
本セッションが取得たる。1600zが 1e10-4e10（208軌道）を取得した時点（16:16Z・commit 0cbab04a）
で残る未主張帯は本帯のみだった（それ以外: 5e9-1e10=1230z・4e10-1e11=1445z・
e>1e12 whale=1430z/1500z/1530z・1e10-4e10=1600z、(0,5e9]は完走済み）。

## 帯プロファイル（plan65から抽出・e昇順）

- 95軌道・sumE 3.1969e13。プロファイル: h1k2=39・h1k3=19・h1k4=8・h2k2=14・
  h2k3=7・h2k4=5・h4k4=1・h8k2=1・h4k2=1。
- 先頭 rep 269817（e=123,101,947,752）・末尾 rep 96623（e=917,818,233,284）。
- `output/tier5-plan.jsonl` に帯のplan行（rep・k・extras・h・e・size・members）を出版。

## エンジン再構築（他レーンと同一手順・すべて公刊blobから・検証済み）

- `canon65.js` sha256 `451556e152272cab4927d44b26fcf7960b75f7e49780d7b17018cd4eddd0f48c`
  （1430z/1500z/1530z/1445z/1600z公刊値と完全一致）。
- census65on65 565,278行・sha256 `8df102ba26768a86a231d6d7689e4bc0cb3ee7421c4e43b37a01ebaccd9d4a44`。
- plan65 71,571軌道・sumRepE 2,109,423,046,364,023・sizeHist {1:14, 2:52, 4:1720, 8:69785}。
- 検証ゲート: **rep 96942**（k=3・h=2・e=5.11e10）を `canon-slice65 --thresh 2e8` で完走し
  1445z公刊recordと leaves/closed/closedMultSum/cyclic/complete 全フィールド一致
  （leaves=2,188,192,925・closedMultSum=51,768,157・cyclic=0）。
  このゲートは本セッションの実行（1545z・tier4low kitに詳細記録）。

## 実行構成

- 4 worker（round-robin）× `canon-slice65 --thresh 1e9 --budget-ms 270000`、
  完走まで自動resume（driverは tier4low-1545z kit `scripts/driver_t4low.js` と同一方式）。
- 完了軌道ごとにgrind record形式（1445z tier4x-recordsと同一フィールド+slices）を
  `output/tier5-records.jsonl` に統合して出版。未完了軌道の生スライスrecordはkit外
  （最大損失=1軌道ぶんのやり直し）。
- 本帯は h1 軌道66本・e が 1.2e11-9.2e11 で、1軌道あたり nodes 概算 0.3e（h1）/0.15e（h2）。
  帯全体で概算 6-9e12 nodes ≈ 4コアで数十時間。**複数セッションをまたぐ長期grind**とし、
  進捗は本キットの `output/tier5-records.jsonl` に継承する。次セッションは
  最新mainの本キットrecordsに含まれない rep を e 昇順に処理すればよい。

## 開示

- 11×11 空盤は **UNKNOWN のまま**。maxCircle(65)<=64 は open。本キットは
  証明基盤の grind 進捗記録であり勝敗の断定要素を含まない。verdicts 不消費。
- 未完のスライスレコードは証明値でない。完了時のは集計（closed・closedMultSum・cyclic）を
  証明値として扱う。
