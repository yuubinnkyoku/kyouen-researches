# 2026-12-10 cap-complex-equivariant second-host re-exec (0615z)

対象: `research/experiments/cap-complex-equivariant-20261209/`（round 63:
cap complex を G-module として保持するround。4盤面 doily/GQ(2,4)/W(3,3)/
H(3,4) の Delta（全cap複体）と M（最大cap生成部分複体）について、符号付き
Hopf trace 公式による指標 psi の類函数計算・S_6 分解・nerve 係数付き
ゲート・6-set 分離。artifact output/characters.json）。

キット: `research/experiments/cap-complex-equivariant-second-host-reexec-0615z-20261210/`
（run1/run2 × 4 outputs（run.log・verify.log・unittest.log・characters.json）
+ verify 2本 + README + session-log + MANIFEST、12ファイル）。

## 実施内容

- キット6ファイル（README 05e0e7ef・capchar.py 2ddc50d8・run.py e24351be・
  test_capchar.py 400a97d1・verify_trace.py f47f04c0・出版 characters.json
  d8b77a80）+ 依存ライブラリ9ファイル（extension.py 03693f4a・
  algebra.py b9844437・capcomplex.py f2f95ce8・complexes.json e01c151f・
  exchange.py 6bdf149b・unitary.py 81f93d94・gfext.py 91d2df0e・herm.py
  5b1e844d・sat.py b3ee1cfe）をゼロ転写fetch、**15/15 git blob SHA-1一致**
  （ホストにgitバイナリなしのため python hashlib による `blob <len>\0`
  計算で検証・前ターン環境リセット後の新規ステージ）。
- sibling layout で3種×2走: `python3 run.py`（~26.5s）・
  `python3 verify_trace.py`（有理数厳密線形代数ルート）・
  `-m unittest test_capchar -v`（25 tests・~1.75s）。全exit 0。
  test_capchar.TestQuotedConstants は round 62 出版 complexes.json を
  ゲートとして再読するため同ファイルをステージに含めた（skip不発動）。

## 結果

- **characters.json: run1 == run2 == 出版 byte-identical**（sha256
  6227f0223e20ca09c4d41de09e7df5f0f3829ccb802a42e4f52d25def618bfbc・
  32,238 B・blob d8b77a80 = READMEピン）。両run分をキットに同梱
  （32.2KB×2・pin-by-referenceは不要）。
- **run.log: run1 == run2 raw byte-identical**（両走とも elapsed 26.5s・
  artifact hash 行同一。「wrote <path>」行のステージングパスは両走同一
  ツリーのため同一・開示済み）。
- **verify_trace.py: 両走 exit 0・verify.log byte-identical**（6要素で
  一致: H_1(M) 10,2,1,-2,1,0 / H_2(Delta) 10,-2,1,-2,1,0・dim H_1=10・
  dim H_2=10・ker/im 46/36・34/24）。
- **unittest 25/25 OK×2**（1.750s / 1.752s・最終行の壁時計のみ差）。
- 再現スポット値: doily order 720・11類・psi_D(1)=10 norm 1・
  psi_M(1)=-10 norm 1 / GQ(2,4) 51,840・25類・26 norm 2・-190 norm 4 /
  W(3,3) 25,920・20類・-87 norm 8・3 norm 9（psi_M constant ⇒
  Theorem 3 により自明作用）/ H(3,4) 51,840・25類・364 norm 10・
  -1,796 norm 84。

## 意義

cap-complexチェーン（rounds 62-68）の第二ホスト検証で、残っていた
cap-complex-equivariant（round 63・出版artifact持ち）が本キットで埋まった。
チェーン残りは h34-saturation・h34-equality-class・cap-relation-algebra
（round 59・algebra.py は本キットでライブラリとしてblob検証済み）。

## 開示

11x11空盤はUNKNOWN。verdicts不消費、WIN/LOSS裁定はchain ownerのみ。
check.py/build.py未実行（repo checkoutなし・GitHub APIのみ）。ユーザーPC
（mount）到達不可。push前に最新main再取得・重複時は非出版プロトコル。
