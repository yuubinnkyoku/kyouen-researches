# K2718 COND-MIGRATION 集計 kit (fast lane s11 0830z task 10)

公開済み 6 prescan (k=8..13・s=14..24) の always/never/conditional 分類の
全量集計。**新規探索・新規列挙なし** (純集計)。task 9 次の課題 3
(K2716/K2717 claim Notes 推奨 (c)「ep+ 条件付きの k=8..13 遡及集計」)
の実行。

## 入力 (変更なし・読み取りのみ)

- `../s14-prescan-0830z-20261220/outputs/prescan14.json` (K2708)
- `../s16-prescan-0830z-20261220/outputs/prescan16.json` (K2709)
- `../s18-prescan-0830z-20261220/outputs/prescan18.json` (K2710)
- `../s20-prescan-0830z-20261220/outputs/prescan20.json` (K2715)
- `../s22-prescan-0830z-20261220/outputs/prescan22.json` (K2716)
- `../s24-prescan-0830z-20261220/outputs/prescan24.json` (K2717)

各 JSON の `windows.epminus / windows.epplus` が持つ 3 分類リスト
(`alwaysBelow` / `neverBelowAchieved` / `conditionalCandidates`) と
spot 数を読み、5 family (famA..famE・定義は K2718 item) の構成員を
窓ごとに always / never / cond / notAchieved に分類する。
3 分類の和が達成不変量 2k²−5 と一致することを全 12 (k,窓) レコード
で検証 (partition gate)。

## 実行方法

```sh
node condmig.js
```

- `outputs/condmig.json` (pretty 形) を書き出し、compact 形の
  FNV-1a dual-lane hash・バイト数・partition 成否を stdout に出力する。
- 決定性検証: 再実行して `outputs/condmig.json` の byte 比較と
  hash 一致を確認 (本 kit の出版時は 2 回実行で hash 一致・
  詳細は `outputs/determinism.txt`)。

## 出力

- `outputs/condmig.json`: perK (k=8..13 各窓の spot 数・always/never 数・
  条件付き全リスト (form・belowAt・monotoneBelow・bracket)・partitionSum)
  + families (famA..famE の構成員別 3 分類・fAtom・probe 形式)。
- `outputs/determinism.txt`: 決定性記録。
- `MANIFEST-sha256.txt`: 手書きファイルの sha256。
  `outputs/condmig.json` は生成物のため hash は determinism.txt の
  compact hash と再実行 byte 比較で検証する (sha256 は記載なし)。

## 実行環境の開示

集計コードは出版済み `condmig.js` と同一ロジックを sandbox 内で
2 回実行した (入力は API 経由で取得した公開 blob と byte 等価・
各源 kit 出版時の fetch-back 検証済み。特に prescan20.json は
K2715 corrigendum 修復時に 234,664 byte 全量一致を確認済み)。
2 回の compact hash が一致したことを出版時の abort-on-mismatch
ゲートで確認している (不一致なら本 kit は出版されていない)。
check.py/build.py は未実施 (repo checkout なし・慣例開示)。

## 結果の正本

数値の解釈・法則の主張は `research/knowledge/items/K2718-cond-migration.md`
参照。本 kit は再現コードと生データ集計のみを持つ。
