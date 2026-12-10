# 2026-12-10 cap-exchange-rigidity second-host re-exec (0555z)

対象: `research/experiments/cap-exchange-rigidity-20261209/`（exchange
rigidity round: 5盤面の各maximal-cap層サイズkについて、maximal cap上の
exchange graphのvalency・minimal separation・fibre構造・layer分解、
artifact output/exchange.json）。

キット: `research/experiments/cap-exchange-rigidity-second-host-reexec-0555z-20261210/`
（run1/run2 logs各2件 + verify 2本 + README + session-log + MANIFEST、
8ファイル。exchange.jsonは両runとも出版target-kit artifactとbyte-identical
のため同梱せずsha256ピン参照で開示・533KB×2の重複を回避）。

## 実施内容

- キット4ファイル（README 3470a367・exchange.py 6bdf149b・run.py 1ae039bb・
  test_exchange.py b8e55d7e）+ 出版artifact exchange.json 978bba0a +
  依存チェーン h34 gfext/herm/sat 3件をゼロ転写fetch、**7/7 git blob
  SHA-1一致**（sibling-kit layout: exchange.pyのEXP = dirname(HERE)）。
- 隔離ツリー2本で各走: `python3 run.py`（~21s）・`-m unittest
  test_exchange -v`（18 tests）。全exit 0。exchange.pyはgfext.build
  （numpy依存・このホストに無し）を回避しgfextの演算表からW(3,q)盤面を
  再構築する構造（target READMEの構築メモに記載済み）。
  `uv run --locked`は素のpython3で代替（開示済み）。

## 結果

- **exchange.json: run1 == run2 == 出版 byte-identical**（sha256
  4a3527c349d5fa4aafbc4c58a6f408df22195d0640a498fb2c8ed4c15ce9b81f・
  533,156 B・blob 978bba0a）。
- **run.log: データ行は全行raw一致**。run間の唯一の差は末尾の
  "wrote <path>"行（出力ディレクトリ名のトークンノイズ）。タイミング・
  カウンタ・順序・浮動小数点トークンの差は一切なし。
- **unittest 18/18 OK×2**（0.187s / 0.184s・壁時計のみ差）。
- 再現スポット値: doily k=3 caps=20 / k=5 caps=6・H(3,4) k=5 216 /
  k=7 4,320（val=[6], minsep=1, fibres 34/71/51/25/8/3/1）/ k=9 200・
  GQ(2,4) k=5 216 / k=6 72・W(3,4) k=5 272 / k=17 120（minsep=12,
  12層 120/1..1/120）・W(3,3) k=7 2,880（val=[7], fibres 12/21/13/7/5/3/2）。

## 意義

cap-complexチェーン（rounds 62-68）の第二ホスト検証で、exchange-rigidity
とlayer-extension（同セッション0610zキット）が本キットで埋まった。
チェーン残りは h34-saturation・cap-relation-algebra・
cap-complex-equivariant（優先度低）。

## 開示

11x11空盤はUNKNOWN。verdicts不消費、WIN/LOSS裁定はchain ownerのみ。
check.py/build.py未実行（repo checkoutなし・GitHub APIのみ）。ユーザーPC
（mount）到達不可。push前に最新main再取得・重複時は非出版プロトコル。
