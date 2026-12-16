# circle-chordbudget-cap-1535z-20261216 第三者 xcheck 記録

対象キット: `research/experiments/circle-chordbudget-cap-1535z-20261216/`（K2529: 万有弦予算による maxCircle(n) < n の全称証明、閾値 n₀=664）。
本キットは K2529 の証明・実装を独立の視点から検証した記録であり、新しい数学的主張は含まない。

## 検証レイヤー

- **X0 fetch 正本の再 hash**: 出版 MANIFEST-sha256（3ファイル）に対し fetch 正本を再 hash。3/3 PASS。
  さらに fetch 時の git blob SHA 4件（README/MANIFEST/script/log）をローカル再計算（git hash-object）と照合し一致。
  記録: `evidence/fetch-record.json`。
- **X1 再実行の再現性**: 出版 `scripts/circle_chordbudget_cap.js` を 3 回再実行し、出版 `output/log.json` と byte 比較。
  3/3 byte-identical（出版 log.json sha256 = 38d96400...、run 出力同一）。
- **X2 外部変異テスト**: scratch copy 上で証明器の外部定数を 3 種変異:
  - π 証明書定数 355/113 → 354/113 → CHK-PI fail で kill
  - 予算分子 62679510 → 62689510（+10000）→ CHK-CONST-budget fail で kill
  - 予算分母 12217560 → 12217561（+1）→ CHK-CONST-budget fail で kill
- **X3 出版主張との整合**: kit 出力の n₀=664・D*=507/64・checkCount=4565・奇数 open [137,663]（264個）が K2529 本文・log.json と整合。

## 結果

`SUMMARY XCHECK1535ZKIT PASS=7 BAD=0`。3 回実行の出力は byte-identical（`output/xcheck-run{1,2,3}.txt`、sha256 = d31bb5dc...）。

## 使い方

```bash
./scripts/xcheck_circle_chordbudget.sh <stage_dir>
```

`<stage_dir>` は出版キットの fetch 正本（README.md・MANIFEST-sha256・scripts/・output/ が揃った状態）。
X2 は scratch copy に対してのみ実行し、正本・出版リポジトリは変更しない。

## エピステミック状態

- K2529 自体は全称証明（n ≥ 664 で maxCircle(n) < n、s_n ≥ LB'(n)）。本 xcheck はその実装・再現性・変異検出感度の検証であり、数学的内容の新たな拡張は含まない。
- 実行環境: node v22（sandbox）。fetch は github_app connector 経由。
