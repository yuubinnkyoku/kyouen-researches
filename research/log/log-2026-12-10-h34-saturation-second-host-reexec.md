# 2026-12-10 h34-saturation second-host re-exec (0622z)

対象: `research/experiments/h34-saturation-20261208/`（h34飽和round:
GF(4)上のHermitean曲面 h34 のサイズ別cap飽和スペクトルとinterval check。
artifact output/h34.json。cap-complex依存チェーンの根に位置するキット
（gfext/herm/sat は後続全roundがロードするライブラリ）。

キット: `research/experiments/h34-saturation-second-host-reexec-0622z-20261210/`
（run1/run2 × 4 outputs（herm.log・run.log・unittest.log・h34.json）+
verify 2本 + README + session-log + MANIFEST、12ファイル）。

## 実施内容

- キット3ファイル（run.py 4ae75d1b・test_h34.py 0e45781b・出版 h34.json
  sha256 e46a45ed）+ ライブラリ gfext.py 91d2df0e・herm.py 5b1e844d・
  sat.py b3ee1cfe をfetch、**5/5 git blob SHA-1一致**（同セッションの
  各キットと同じステージバイト）。
- 3種×2走: `python3 herm.py`（q=2,3幾何セルフテスト）・`python3 run.py`
  （~0.6s）・`-m unittest test_h34 -v`（15 tests）。全exit 0。

## 結果

- **h34.json: run1 == run2 == 出版 byte-identical**（sha256
  e46a45ed785dfb0b8e07c42bac4d39907f6d26cf66965df9fb8fcf4f6fdb0c2a・
  8,170 B = READMEピン）。両run分をキットに同梱。
- **run.log・herm.log: run1 == run2 raw byte-identical**（タイミング
  トークンなし。「wrote <path>」行はステージングパス埋め込み・両走同一・
  開示済み）。
- **unittest 15/15 OK×2**（0.765s / 0.746s・最終行の壁時計のみ差）。

## 意義

cap-complex依存チェーン（rounds 56-68）の第二ホスト検証で、チェーン根の
h34-saturationが埋まった。同セッションで homology・layer-extension・
exchange-rigidity・equivariant・relation-algebra に続き6個目。チェーン
残りは h34-equality-class のみ（unitary.py は既にライブラリとして
blob検証済み・round 57）。

## 開示

11x11空盤はUNKNOWN。verdicts不消費、WIN/LOSS裁定はchain ownerのみ。
check.py/build.py未実行（repo checkoutなし・GitHub APIのみ）。ユーザーPC
（mount）到達不可。push前に最新main再取得・重複時は非出版プロトコル。
