# n11-k1722-q7-hmirror-catalog-correction-second-host-one-hundred-forty-second-host

`four-row-q7-hmirror-catalog-correction-20261205`（K1722 補正実験・commit `d8480712`）
の第二ホスト検証キット。142nd host セッションの kit 3。

## 検証したもの

- 対象: 4×m・q=7 H 不変セクターの違反カタログ補正（fam2/fam3 クリップ 7 点円の
  カタログ加算）と wall-only 定理の 12≤m≤50001 拡張 (K1722)、および
  K1721 主張2 の 69≤m≤73 での反証・K1706 T1 の健全範囲縮小 (12≤m≤68)。
- 検証スクリプト `scripts/verify_m74_extension.js`（34,369 bytes・759 行）と
  公表 9 出力を GitHub API で取得し、sha256 を公表 `MANIFEST-sha256` と
  11/11 照合（スクリプト pin `e422d019…`、出力 9 pin すべて一致）した後、
  不改変で全 81 コマンドを live 再実行した。

## 結果: 全出力が再現

- **決定的 4 モードは byte-identical**: catalog / wall / family3 / incidence の
  再実行出力 sha256 が公表 pin と一致
  （catalog `4f678cb2…`・wall `7d878cf3…`・family3 `053e7375…`・incidence `a37dcaa6…`）。
- **jsonl 5 出力は ms 除去後一致**: pairfix (23 行) / smallsum_s3 (22 行) /
  smallsum_s4 (2 行) / sample_s1 (22 行) / sample_s2 (8 行)。
  `ms` は `Date.now()` 由来の wall-clock でスクリプト内の唯一の非決定性
  （乱数は seeded mulberry32 で決定的）。`ms` を除く全フィールドが一致。
  control E で「生の出力は ms のみ異なる」ことを確認し、ms 除去比較が
  空振りでないことを担保。
- **意味的検査すべて PASS**: catalog allOk・pairfix 23/23 pointSetsEqual・
  smallsum S=3 22 行 violations=0・S=4 2 行 violations=0
  （m=73: 18,682,672 組・m=74: 19,731,028 組）・sample 22+8 行 violations=0・
  wall allOk（m=68..90 で safe+maximal）・family3 全 check good・incidence allOk。
- **陰性対照 A〜E2 すべて検出**: catalog 計数改ざん・pairfix pointSetsEqual
  改ざん・smallsum_s4 violations 改ざん・スクリプト sha 改ざん・
  pairfix 行刈り取り (22 vs 23)。

## canonical pin（ms 除去・sort-keys・host 非依存）

第三ホストは再実行なしで以下と照合できる（kit_run*.txt 末尾にも出力）:

```
dc6a460914218d72f21ec83f8e14f3db521a696d367529f9e672580f018bfce5  pairfix.jsonl
71472f3f5117a765e2f49771ea0b44fdd51fe0bacdce7d93312c470ba468fbee  sample_s1.jsonl
347e89c3b59813dae622b1a423bfd95a12edc8917d4af0c4e67579dbc6e253e3  sample_s2.jsonl
9a72bc648cc54a3d0e288e1022abc506b5d7a8cf1a00f53ffb44120466b6b3b7  smallsum_s3.jsonl
8ead4c7245b99589c80f0992c379e94d6a7b37a14562e617b5c78207914b4e78  smallsum_s4.jsonl
```

## キット検証の再現

```sh
# 作業 dir に以下を配置してから:
#   verify_m74_extension.js   <- 原実験 dir の scripts/ から (sha256 e422d019…)
#   published/                <- 原実験 dir の output/ 9 ファイル (公表 MANIFEST で sha 照合)
python3 scripts/kit_verify_k1722_second_host.py
```

- fail-hard（FAIL があれば exit 1）。全 81 コマンドを再実行するため
  Node.js が必要（依存なし・決定的）。
- 本ホストでの 2 走は byte-identical（43 行・md5 `8ea27d6625ab5ad760b3425a1f1a7d68`・
  両走 FAILURES: 0）。所要 2m13s / 3m49s（環境負荷依存・タイミングは比較に使わない）。
- 実行環境: Node v22・2 コア・bash 1 呼び出し上限あり。

## エピステミック状態

標準 11×11 空盤は **UNKNOWN**。19 roots・二石 root {60,27}・第三手 {100,108}・
全 closure class は全時点 UNKNOWN・verdict 不消費。本キットは有限計算の
再実行と bytes 比較のみで、勝敗主張は含まない。K1722 の数学的主張
（補正カタログ・wall-only 定理 12≤m≤50001・K1706 T1 の健全範囲縮小）は
原実験の所有者帰属であり、本キットはその計算証拠の第二ホスト再現を
確定させるもの。
