---
id: K1416
title: "GF(p^e) 素数冪 q = 49, 64, 81, 121, 125, 128, 169 の AG/PG(2,q) 完全cap・完全arc 最小サイズの両側境界"
kind: proposition
status: proved
topics: [grundy, geometry]
aliases:
- AG(2,49) 12<=min<=19, AG(2,64) 13<=min<=23, AG(2,81) 15<=min<=27 (complete cap minima, bounds; exact values open)
- PG(2,49) 12<=min<=19, PG(2,64) 13<=min<=23, PG(2,81) 15<=min<=27 (complete arc minima, bounds; exact values open)
- first-admissible-k for the field-free lemmas: q=49 -> 12, q=64 -> 13, q=81 -> 15
- three doubly-verified complete-cap witnesses (greedy terminals) with full q+1 direction coverage: 19/23/27 caps
- SA NOTFOUND at k = greedy-min - 1 for all three q (heuristic context, non-claim), in contrast with q=25..32 where SA found caps one below the greedy minimum
- AG(2,121) 18<=min<=34, AG(2,125) 18<=min<=36, AG(2,169) 20<=min<=43 and PG same (bounds; exact values open; addendum)
- AG(2,128) 18<=min<=32; PG(2,128) 18<=min<=38 (the 32/37-caps cover only 31/127 of 129 directions and do not transfer via D2)
- first-admissible-k for the field-free lemmas: q=121/125/128 -> 18, q=169 -> 20
- GF(2^7) small complete caps cover markedly few secant directions (31-127 of 129); finite observation
relations:
- type: depends_on
  target: K1410
  note: 下界は補題 A/B2/C (field-free、K1414 PROOF §2 監査を GF(49)/GF(64)/GF(81) にそのまま適用)。
- type: depends_on
  target: K1414
  note: 実装 (gfcap.c/gf_verify.py/lemma_bounds_fieldfree.py verbatim)、PG 転移 D2/D4、較正 witness を継承。q>=49 への初拡張。
- type: extends
  target: K1413
  note: PG 側境界は field-free D2/D4 で AG 境界から導出。
artifacts:
- path: research/experiments/ag2q-primepower-cap-bounds-q49-64-81-20261129/PROOF.md
  role: proof
  note: 体構成と既約性機械証明、継承される補題の適用、検証プロトコル、非主張。
- path: research/experiments/ag2q-primepower-cap-bounds-q49-64-81-20261129/out/results.json
  role: data
  note: 機械可読結果 (sha256 d027fa89...)。
- path: research/experiments/ag2q-primepower-cap-bounds-q49-64-81-20261129/out/verify_witnesses.json
  role: data
  note: C census と独立 Python verifier の一致記録 (GATE-OK)。
- path: research/experiments/ag2q-primepower-cap-bounds-q49-64-81-20261129/MANIFEST-sha256.txt
  role: verifier
  note: 53 エントリ + 自己 sha。
- path: research/experiments/ag2q-primepower-cap-bounds-q49-64-81-20261129/addendum-q121-125-128-169/README.md
  role: data
  note: 同一セッションの q=121/125/128/169 追加境界 (addendum)。
- path: research/experiments/ag2q-primepower-cap-bounds-q49-64-81-20261129/addendum-q121-125-128-169/out/results.json
  role: data
  note: addendum の機械可読結果。
scope: 素数冪 q=49,64,81 (本体) + q=121,125,128,169 (addendum)。確定値は開放。ヒューリスティック否定的探索は非主張。
evidence: publish-then-execute (宣言 0ab5d419, kit 82bc62bc)。fetch-back 54/54 git blob sha1 一致。fresh_run 2 連続実行 byte 一致。K1414 witness (q25/27/32) 3/3 完全再現較正。addendum (q121/125/128/169) は同一プロトコル・両実装検証 5/5。11x11 盤は無関係 (bookkeeping のみ)。
---
