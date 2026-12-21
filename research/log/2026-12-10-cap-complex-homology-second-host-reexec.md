# 2026-12-10 cap-complex-homology second-host re-exec (0550z)

対象: `research/experiments/cap-complex-homology-20261209/`（Round 62・K1899/K1900:
cap complexシリーズの基盤キット。Delta = cap複体（隣接グラフの独立複体）・M =
最大cap複体のF_2 Betti計算・tau捕捉深度・doilyのnerve = K6（chi(N) = -9）・
相対複体の直接計算と捕捉スケルトン定理・round 60スペクトラム照合・F_3ねじれ
フリープローブ。artifact complexes.json sha256 253eb5cc…）。

キット: `research/experiments/cap-complex-homology-second-host-reexec-0550z-20261210/`
（run1/run2 × 8 outputs + verify 2本 + README + session-log + MANIFEST、19ファイル）。

## 実施内容

- キット4ファイル + 出版artifact 5件（complexes.json + boards 4件）+ 依存
  ライブラリ4件をゼロ転写fetch、**13/13 git blob SHA-1一致**（依存チェーン
  extension → exchange → h34 gfext/herm/sat は同セッションのw33再実行で
  検証済みの同一バイトを再使用）。
- 隔離ツリー2本で各走: `run.py doily "GQ(2,4)" "W(3,3)" "H(3,4)"`（~9.5s）・
  `run.py assemble`・`-m unittest test_capcomplex -v`（~2.6s）。全exit 0・
  stderr空。`uv run --locked`はstdlibのみのため素のpython3で代替（開示済み）。

## 結果

- **run_boards.log: run1 == run2 byte-identical**。4盤面のBetti・tau・nerve・
  chi(N)を全行再現（doily [1,0,10,0,0]/[1,10,0,0,0] tau 3 nerve [1,10]
  chi -9・GQ(2,4) [1,0,0,0,26,0]/[1,0,0,190,0,0] tau 5 chi -189・W(3,3)
  [1,0,0,89,1,0,1]/[1,0,1,0,1,0,1] tau 4・H(3,4) [1,0,0,0,387,24,1,0,0]/
  [1,0,0,1796,0,0,0,0,0] tau 4）。
- **boards/*.json 4/4・complexes.json: run1 == run2 == 出版 byte-identical**
  （complexes.json 253eb5cc… = READMEピン）。
- **unittest 36/36 OK両走**、差は最終wall-clock行のみ。**件数開示**: READMEは
  「35 tests」と記すが、現行test_capcomplex.py（b4403fdd・K1899/K1900監査修正
  2026-12-08T20:25Z最終更新）は36テスト持ち、READMEの件数は1つ古い。
- run_assemble.logは「wrote <path>」行のステージングパストークン正規化のみで
  run1==run2一致（sha256行・Betti表は生一致）。

## 状況と規律

- 11×11空盤はUNKNOWNのまま。verdict不消費・WIN/LOSS裁定はchain ownerのみ。
- check.py / build.py 未実行（repo checkoutなし・慣例開示）。mount到達不可
  （scheduled task）。
- 同セッションでw33-maxcap-homology-manifold再実行（0545z・42c259dc + fill
  0ddbbe05）を出版済み。e14再実行は並走（同一会話post-reset・開示済み）が
  0535zで出版済みのため本セッションは不出版（結果は完全一致を確認）。
- push前に最新mainを再取得し、cap-complex-homology再実行キットの競合なしを確認。
