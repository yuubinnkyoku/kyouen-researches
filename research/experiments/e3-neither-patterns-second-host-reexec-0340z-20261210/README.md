# e3 neither-patterns kit, second-host re-execution (0340z, 2026-12-10)

Second-host (sandbox host, non-mount, no network beyond the repo fetch,
node v22.23.5) independent re-execution of the s11 foundation kit
`research/experiments/e3-neither-patterns-20261209` (items K1978/K1979:
the pattern local-solvability census and the complete 10x-window integer
point search over the 110 primitive branches of the E2 label-form branch
equation, deriving the 95-candidate-branch universe and the 412-point
census - main 180 / flip 180 / both 48 / neither 4 / beyond 4, with the
neither-class realized only by pos(89,17) at (+-55, +-219)). This kit is
authored by the n11 long-term lane as a cross-lane verification (same
convention as the e10/e11/e12, cup-products, morse-compression, round-64
dual and round-65 morse second-host re-execution kits); the e3 kit
belongs to the s11 lane. No claims are changed by this kit.

The e3 kit is the foundation the later s11 kits (e4-e9, e10-e12) build
on: its 95-candidate universe and 412-point census are the base layer of
the e10/e11/e12 results re-executed earlier tonight, so an independent
reproduction of e3 closes the remaining gap at the root of that chain.

## Method

The three script files of the e3 kit (e3_neither_patterns.js,
branches_110.txt, e2_w_census_span16m.log - the kit is fully
self-contained) were fetched zero-transcription from main (HEAD 09d61eff
at fetch time) and staged in sibling layout. Every staged file was
verified against both its repo git blob SHA-1 and its published
MANIFEST sha256 pin before anything ran: 3/3 MATCH (see
`verify/staging-pins.txt`). The 12 published output logs were also
fetched and pin-verified (12/12 MATCH) to serve as the byte-comparison
reference.

## Result: full reproduction

- `node e3_neither_patterns.js analysis` x2 and
  `node e3_neither_patterns.js search 1` .. `search 5` x2: all 12
  invocations exit 0, stderr empty, total wall time ~13 s per pass
  (16,992,208 search iterations per pass across the 5 chunks).
- All 12 output logs are byte-identical: re-exec pass 1 == re-exec
  pass 2 == the published e3 blobs (cmp clean; sha256s equal the
  published MANIFEST pins, e.g. analysis.log
  `92a3d66cff630ea29703a6aafc49eb0e95a1eb05fb8000929dcc3937a2a3b430`,
  search-5.log
  `d10a098ee772c40d60bed7ff2bc485fb2279be0c4d1218b27400721eac68097e`).
  See `verify/determinism-check.txt`.
- Determinism is structural (no Date, no randomness, fixed MR bases,
  fixed rho c-ladder, fixed search order, BigInt only), so byte-identity
  across hosts is expected and confirmed.

Reproduced headline numbers (K1978/K1979):

- S0 input pins OK; 110 branches, 668 census rows, 336 distinct (w,r)
  keys, main-valid 336/336, also-flip-valid 116.
- S2 T4-prime classification: 15 impossible branches (effUnits <= 1),
  95 candidates (effUnits >= 2).
- S3: 756 pattern assignments / 808 lifts / 600 mixed, all locally
  solvable (Lemma S1/S2/S3 checks all pass).
- S5: pos(89,17) deep checks pass; S6 chunk plan reproduces.
- Search: 412 census points in the 10x window - main 180 / flip 180 /
  both 48 / neither 4 / beyond 4; the neither class is exactly
  pos(89,17) at (+-55, +-219); iter == est floorDiv bookkeeping clean
  (TOTAL_OK=28, TOTAL_BAD=0 in every chunk).

## Epistemic status

- The 11x11 empty board remains **UNKNOWN**. No verdicts consumed;
  WIN/LOSS rulings stay with the chain owner.
- This kit changes no claims of K1978/K1979; it strengthens their
  verification base by a second host.
- check.py / build.py were not run (no repo checkout on this host;
  disclosed per convention). The user's mount was unreachable this
  session; nothing on it was read or changed.
