---
id: K1412
title: "AG(2,q) 素数 q の完全cap最小サイズ厳密決定 (q=7:6, q=11:7, q=13:8) と q=17,19 の境界 8<=min<=10"
kind: proposition
status: proved
topics: [grundy, geometry]
aliases:
- exact minimum sizes of complete caps in AG(2,q) for prime q in {7,11,13}: 6, 7, 8
- AG(2,11) has no complete cap of size 6 (triangle-normalized exhaustive, 39,216 leaves)
- AG(2,13) has no complete cap of size 7 (triangle-normalized exhaustive, 1,429,940 leaves)
- any complete k-cap in AG(2,q) is AGL(2,q)-equivalent to one containing the fixed triangle {(0,0),(1,0),(0,1)} (normalization lemma)
- AG(2,17) and AG(2,19) complete-cap minima are between 8 and 10 (bounds only)
- lemma first-admissible-k table for q in {4,5,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37}
relations:
- type: extends
  target: K1410
  note: K1410 の補題 A/B2/C と最小値表を素数 q (7,11,13) に拡張し厳密決定。first-admissible-k 表は K1410 既知値と較正一致。
- type: related
  target: K1389
  note: AG(2,11) の最小完全 cap 7 は K1389 の極大 cap センサス (最小 7) と整合し、k=6 不存在を新規に網羅で確定。
- type: depends_on
  target: K1410
  note: 下界は K1410 の補題 A (C(k,2)(q-2)>=q^2-k)・B2・C の再実装。
- type: related
  target: K1409
  note: greedy 終端 k=10 (q17/q19) は K1409 の randomized greedy 手法の再利用。
artifacts:
- path: research/experiments/ag2q-prime-complete-cap-minima-20261129/DECLARATION.md
  role: certificate
  note: 事前登録宣言 (publish-then-execute, 宣言 98c8be28, HEAD pin aa6875cd)
- path: research/experiments/ag2q-prime-complete-cap-minima-20261129/PROOF.md
  role: proof
  note: 正規化補題の証明・補題較正・3 バグ開示
- path: research/experiments/ag2q-prime-complete-cap-minima-20261129/scripts/exhaustive_complete.c
  role: source
  note: ecc 三角形正規化網羅 (zig cc 0.13.0, 決定論的 2 回 byte 一致)
- path: research/experiments/ag2q-prime-complete-cap-minima-20261129/scripts/verify_witness.py
  role: source
  note: 独立 verifier (全直線センサス・完全性・方向被覆)
- path: research/experiments/ag2q-prime-complete-cap-minima-20261129/out/results.json
  role: data
  note: 機械可読結果 (sha 33bbe1b7)
- path: research/experiments/ag2q-prime-complete-cap-minima-20261129/out/lemma_bounds.json
  role: data
  note: 補題判定表 (sha ccf50047)
- path: research/experiments/ag2q-prime-complete-cap-minima-20261129/MANIFEST-sha256.txt
  role: certificate
  note: 21 エントリ + 自己 sha 80486ea0 (fetch-back 21/21 byte-identical)
- path: research/log/2026-11-29-ag2q-prime-complete-cap-minima-completion.md
  role: certificate
  note: 完了 log (fresh 再実行 2x FRESH-RUN-OK・開示)
scope: AG(2,q) q 素数のみ (7,11,13 厳密; 17,19 は境界のみ)。素数冪には本ツールを不適用。
---
完全 cap = 極大 cap (addable <=> unattacked)。点 id は ecc/verifier で i=y*q+x、SA 内部は i=x*q+y (転置は線形自己同型)。
evidence: publish-then-execute (宣言 98c8be28, kit 4ac73cc0, 完了log+本項目)。ecc は宣言前 scratch と出版後 fresh の両方で同一結果。
