# X0: フェッチ整合（第三者取得の完全性記録）

対象キット: `research/experiments/three-row-q4-k0351-mathcore-audit-20261216/`
（出版コミット 061115cc、1030z fast lane セッション）。本 xcheck の検証者は
キット出版者と別の実行コンテナで、GitHub の現 main から全構成ファイルを
フェッチして以下を確認した（2026-12-16 13:35-13:44Z）。

## 1. MANIFEST sha256 — 13/13 一致

出版 `output/sha256_manifest.txt` の全13エントリ（MANIFEST 自身を除く）について、
フェッチした実体の sha256 がすべて記載値と一致。

## 2. witness 21件の git blob SHA — 21/21 一致

出版キット `input-pins.md` に記載された witness 21件の git blob SHA を
**input-pins.md からプログラム抽出**した値と、フェッチ実体から計算した
`git hash-object` 相当（`blob <len>\0<content>` の sha1）を照合し全一致。
計算値の一覧は `evidence/witness_blob_shas.txt`。

開示（転写事故）: 最初に heredoc で手書きした期待値リストでは
`wit_3x17_4` の1件だけ不一致と出たが、これは検証者自身の転写ミスであり、
input-pins.md の実際の pin `e9b466e8b8010d121ec283e6155c8ea80eab76ac` は
正しかった。教訓として期待値は必ず元文書から機械抽出した
（この事故は出版キット側の品質には影響しない）。

## 3. 正本 pin — 3/3 一致

| 正本 | 実測 | 出版 pin との一致 |
|---|---|---|
| `q34_exact_threshold.json` (sha256) | `e08c4abaee25d0edcaa957332a3f08e88959b606ddad8d8841d33df8049b1a71` | 一致 |
| `q34_exact_threshold.json` (git blob) | `9cf5e1c47104d60da8514ac86b8e9e76cd424149` | 一致 |
| `q34-exact-threshold.md` (git blob) | `464a61af97789722abf3be961abc65cd288cb3b8` | 一致 |

## 4. witnesses.txt 座標整合 — 21/21

キット入力 `input/witnesses.txt` の coord フィールドが、フェッチした
witness JSON 21件の coord / m と一致（witnesses モードの出力照合とは独立に
ファイル間で確認）。

## 5. K1203 replay キットの pin 照合（erratum の調査記録は別ファイル）

`three-row-q4-k0351-replay-20261121/input-pins.md` の pin 表に誤記2件を発見
（`evidence/replay_pin_erratum.md` 参照）。ただし出版正本アーティファクト自体は
無傷であり、K1203 の検証結論（45/45 bit-exact 再生）には影響しない。
