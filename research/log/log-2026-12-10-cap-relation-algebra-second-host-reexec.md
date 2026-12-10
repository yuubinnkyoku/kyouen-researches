# 2026-12-10 cap-relation-algebra second-host re-exec (0620z)

対象: `research/experiments/cap-relation-algebra-20261209/`（round 59:
cap stratum の関係代数。各cap層の orbital 分解・構造定数・transporter。
artifact output/algebra.json）。

キット: `research/experiments/cap-relation-algebra-second-host-reexec-0620z-20261210/`
（run1/run2 × 2 outputs（run.log・unittest.log）+ verify 2本 + README +
session-log + MANIFEST、8ファイル）。

## 実施内容

- キット3ファイル（run.py 0f222c53・test_algebra.py c0e37d76・出版
  algebra.json d476310f）+ ライブラリ algebra.py b9844437・exchange.py
  6bdf149b・unitary.py 81f93d94 をfetch、**6/6 git blob SHA-1一致**
  （python hashlib による `blob <len>\0` 計算・同セッションの
  equivariantキットと同じステージバイト）。round 58 artifact
  exchange.json（533,156B・sha256 4a822d96... ではなく 4a3527c3...）は
  test_algebra.CrossCheckTests が必要とするため**ピン参照でステージ**
  （キット同梱せず・0555z exchange-rigidityキットと同一ピン）。
- sibling layout で2種×2走: `python3 run.py`（~19.5s・9層）・
  `-m unittest test_algebra -v`（17 tests・~20.7s）。全exit 0。

## 結果

- **algebra.json: run1 == run2 == 出版 byte-identical**（sha256
  4f822d9675d703df8a1c2d90f094fb2d35da66fca66964d898303d83f64fd028・
  58,130 B・blob d476310f = READMEピン）。**キットには同梱せずピン参照**
  （58KB×2の重複回避・63493ec3 amendmentと同じ運用）。
- **run.log: データトークンは全てraw一致**（9層: doily:3 20 caps/4
  orbitals・doily:5 6/2・H(3,4):5 216/7・H(3,4):7 4320/446・H(3,4):9
  40+160（3+8 orbitals）・GQ(2,4):5 216/10・GQ(2,4):6 72/5・W(3,3):7
  2880/392）。唯一の生差はH(3,4):5の実行時間トークン（8.7s vs 8.5s）。
  「wrote <path>」行はステージングパス埋め込み（両走同一・開示済み）。
- **unittest 17/17 OK×2**（20.862s / 20.614s・最終行の壁時計のみ差）。
- **実験事実（ステージングギャップ）**: 完全ステージ前の最初の
  unittestパスは exchange.json の FileNotFoundError で17テスト中1 ERROR。
  ピン検証済みステージ後に17/17 OK。キット同梱のログは完全ステージ後の
  もの。

## 意義

cap-complexチェーン（rounds 62-68）の第二ホスト検証で、cap-relation-
algebra（round 59・出版artifact持ち）が埋まった。同セッションで
homology・layer-extension・exchange-rigidity・equivariantに続き5個目。
チェーン残りは h34-saturation・h34-equality-class（gfext/herm/sat/
unitaryは本キット群でライブラリとしてblob検証済み）。

## 開示

11x11空盤はUNKNOWN。verdicts不消費、WIN/LOSS裁定はchain ownerのみ。
check.py/build.py未実行（repo checkoutなし・GitHub APIのみ）。ユーザーPC
（mount）到達不可。push前に最新main再取得・重複時は非出版プロトコル。
