# X0 fetch-hashes — K2486 circle-jarnik-universal xcheck (1720z lane, 2026-12-16)

対象: `research/experiments/circle-jarnik-universal-0245z-20261216/`（2026-12-16 出版・高速レーン）。
取得方法: GitHub API（get_file_contents）。repo checkout なし。
セッション中に sandbox リセットが一度発生したため、全ファイルを再取得し
以下の hash を再検証した（README・script は転写も blob SHA 一致で確認）。
末尾 LF 喪失なし。

## git blob SHA（GitHub 側と一致・5/5）

| ファイル | git blob SHA（sha1("blob <len>\0" + bytes)） | bytes |
|---|---|---|
| README.md | `e78034cd62ee6ccf84add18c43d9c7dde66ee3ee` | 6838 |
| MANIFEST-sha256 | `d7f347f9c53449c5a329a86631b9fcd946d1153e` | 751 |
| output/log.json | `56214fc579f7eb26feb36e4779e89ccf87cc41b5` | 4241 |
| scripts/circle_jarnik_universal.js | `62b24db49cf5a29311eaa74aae73a4af520b8712` | 15518 |
| output/run1.log | `e2ef0a7bf5af3f7c80e55be150ca133d4f52c89a` | 1255 |

- output/run2.log・run3.log: run1.log と同一 blob（`e2ef0a7b…`）。
- output/run1.err・run2.err・run3.err: 空ファイル blob `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`（0 bytes）。

## MANIFEST-sha256 再 hash（4/4 一致）

対象 kit 自身の MANIFEST-sha256 が記載する sha256 と、取得 bytes の sha256 を照合:

| ファイル | MANIFEST 記載 sha256 | 実測 sha256 | 判定 |
|---|---|---|---|
| README.md | `9745021669835897f8ad2617207eac99b183780230327e05db3d4b8c096b2fca` | 同左 | ✓ |
| output/log.json | `6c6fe99e5ffeee4af14227ec301b8b54ab21db5338d75b7af4e84a9b26bc76e7` | 同左 | ✓ |
| output/run1.log（run2/3 同一） | `ffec77b6a343548be4813e159ada1b8e9827fad680145f56192c85e58b77ede5` | 同左 | ✓ |
| scripts/circle_jarnik_universal.js | `cc3b78c06d6e9f77a4f57329a12bc09a38225b43d4a83a0d4c44db943ec5ae43` | 同左 | ✓ |

- run*.err は MANIFEST に空ファイル sha256 `e3b0c44…` で記載・実測も空（0 bytes）✓。

## kit 内 byte 検証コピー

- `evidence/target-README.md` = 対象 README.md の byte-identical コピー
  （blob `e78034cd…`・sha256 `97450216…`）。
- `output/log.json` = 対象 output/log.json の byte-identical コピー
  （blob `56214fc5…`・sha256 `6c6fe99e…`・md5 `9765e58f6d347ad6e48bc72829f2af8e`）。
  X2/XR スクリプトはこのコピーを読む（kit 単独で再現可能）。
