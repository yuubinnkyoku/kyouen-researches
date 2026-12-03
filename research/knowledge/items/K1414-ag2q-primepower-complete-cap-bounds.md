---
id: K1414
title: "GF(p^e) 素数冪 q (25, 27, 32) の AG/PG(2,q) 完全cap・完全arc 最小サイズの両側境界"
kind: proposition
status: proved
topics: [grundy, geometry]
aliases:
- AG(2,25) 9<=min<=12, AG(2,27) 9<=min<=12, AG(2,32) 10<=min<=14 (complete cap minima, bounds; exact values open)
- PG(2,25) 9<=min<=12, PG(2,27) 9<=min<=12, PG(2,32) 10<=min<=14 (complete arc minima, bounds; exact values open)
- K1410 lemmas A/B2/C and K1411/K1413 transfers D2/D4 are field-free and carry over verbatim to GF(p^e)
- first-admissible-k for the field-free lemmas: q=25,27 -> 9; q=32 -> 10
- five doubly-verified complete-cap witnesses for AG(2,25) k=12, AG(2,27) k=12/k=13, AG(2,32) k=14/k=15, all with full q+1 direction coverage
relations:
- type: depends_on
  target: K1410
  note: 下界は補題 A/B2/C (field-free であることを本項で証明)。
- type: depends_on
  target: K1412
  note: 素数 q witness (7/11/13) の完全再現により GF(p^e) 実装を較正。
- type: extends
  target: K1413
  note: D2/D4 (field-free) を素数冪 q に適用。AG/PG(2,32) 上界 14 は K1410 の 15 を改善。
artifacts:
- path: research/experiments/ag2q-primepower-complete-cap-bounds-20261129/PROOF.md
  role: proof
  note: 補題の field-freeness 監査 (§2)、D2/D4 の計数 (§3)、検証プロトコル (§4)。
- path: research/experiments/ag2q-primepower-complete-cap-bounds-20261129/out/results.json
  role: data
  note: 機械可読結果 (git blob e101e238)。
- path: research/experiments/ag2q-primepower-complete-cap-bounds-20261129/out/verify_witnesses.json
  role: data
  note: C census と独立 Python verifier の一致記録 (GATE-OK)。
- path: research/experiments/ag2q-primepower-complete-cap-bounds-20261129/MANIFEST-sha256.txt
  role: verifier
  note: 66 エントリ + 自己 sha 3accf9e3。
scope: 素数冪 q=25,27,32 のみ (GF(p^e))。確定値は開放。ヒューリスティック否定的探索は非主張。
evidence: publish-then-execute (宣言 07ccccf9, kit 35db1d0d)。fetch-back 67/67 git blob 一致、fresh_run FRESH-RUN-OK byte 一致。中間ドラフトの早まった NOTFOUND (q27 k12, q32 k14) は継続走査で反証し全開示 (PROOF.md §4)。
---
