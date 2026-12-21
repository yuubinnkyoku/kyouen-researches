---
id: K1413
title: "PG(2,q) 素数 q の完全arc最小サイズ厳密決定 (q=7:6, q=11:7, q=13:8)"
kind: proposition
status: proved
topics: [grundy, geometry]
aliases:
- exact minimum sizes of complete arcs in PG(2,q) for prime q in {7,11,13}: 6, 7, 8
- every k-arc in PG(2,q) with C(k,2)+k(q+2-k) < q^2+q+1 has an external line (applied: q7 k<=5, q11 k<=6, q13 k<=7)
- complete-arc witnesses covering all q+1 secant directions for q=7,11,13
relations:
- type: depends_on
  target: K1411
  note: D4/D5 (外部直線→AG 帰結) と D2 (全方向被覆⇔PG 完全 arc) をそのまま適用。
- type: depends_on
  target: K1412
  note: 下界は K1412 の AG 最小値 (7,11,13)、上界は同 witness の全方向被覆。
- type: extends
  target: K1411
  note: K1411 の PG 最小値表 (4:6,5:6,8:6,9:6,16:9) に素数 q 3 点を追加。
artifacts:
- path: research/experiments/ag2q-prime-complete-cap-minima-20261129/PROOF.md
  role: proof
  note: §5 PG 帰結の数値チェック (30<57, 57<133, 77<183)
- path: research/experiments/ag2q-prime-complete-cap-minima-20261129/out/verify_outputs.json
  role: data
  note: witness の方向被覆 8/8, 12/12, 14/14 の検証記録 (sha 7273c56a)
- path: research/experiments/ag2q-prime-complete-cap-minima-20261129/out/results.json
  role: data
  note: PG 部の機械可読結果 (sha 33bbe1b7)
scope: PG(2,q) q 素数のみ (7,11,13)。完全 arc = 極大 arc。K1411 と同一枠組み。
evidence: publish-then-execute (宣言 98c8be28, kit 4ac73cc0)。検証は fetch-back 21/21 + fresh_run 2x。
---
