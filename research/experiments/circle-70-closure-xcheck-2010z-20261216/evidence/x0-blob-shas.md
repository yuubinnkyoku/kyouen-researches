# X0 — 正本取得とhash照合（2010z xcheck）

対象: `research/experiments/circle-70-direction-window-closure-1905z-20261216/`
取得時点: main HEAD c6d54ee7（19:18:58Z・c1e579c8 の 1945z xcheck 出版より前。
対象kitの6ファイルはその後も不変・blob SHAで確認）。

GitHub get_file_contents で取得した本文をローカルに保存し、
git blob SHA（sha1("blob <len>\0" + 本文)）をローカル計算して照合:

| ファイル | git blob SHA（GitHub側） | ローカル再計算 | 一致 |
|---|---|---|---|
| scripts/circle70_closure.py | 7255156d9b94111263ab7bc785b2bb46dfe09c1c | 同左 | ✓ |
| output/log.json | 2a716ed22994f4992740ed0ce42805ea43948d92 | 同左 | ✓ |
| output/stdout.txt | 9a1f7e5a949db134189a5e343cf83125398ea67a | 同左 | ✓ |
| README.md | be5239a1a4dbc43b16d1194e934bfd318fddf19f | 同左 | ✓ |
| MANIFEST-sha256 | 4a715567cf786c8465fbdac20678112b39026fc1 | 同左 | ✓ |
| evidence/controls-and-mutations.md | 020d1da129bb64a8b7aa5ff5b0ed12f3d006d30b | 同左 | ✓ |

**git blob SHA 6/6 一致**（fetch時の trailing newline 喪失なしも含めて確認）。

MANIFEST-sha256 の再計算（sha256）:

| ファイル | 状態 |
|---|---|
| README.md | ✓ |
| evidence/controls-and-mutations.md | ✓ |
| output/stdout.txt | ✓ |
| scripts/circle70_closure.py | ✓ |
| output/log.json | ✓ |

**MANIFEST sha256 5/5 一致**。

補足: 1945z xcheck（c1e579c8）は対象kit本体ではなく自kit・K2541 item・
session log のみを追加しており、対象kitの6ファイルは 1905z 出版時
（08d63486）から不変。
