# n11 staged-lane backward-pin batch kit third-party xcheck (2026-12-14 1320z session, ~14:00Z)

Independent third-party cross-check of
`research/experiments/n11-staged-backpin-batch-1345z-20261214`
(commit 351b84dd, published 2026-12-14T13:56:44Z by the parallel
1345z/1230z session): the three staged-lane backward dup pins
r3087==r1515 (LOSS, class-10237 lane / class-14743 partner),
r6369==r1843 (WIN, class-8522 lane / class-14295 partner),
r6370==r1315 (LOSS, class-8522 lane / class-8956 partner).

The xcheck session is NOT the measurement session and did not run
any measurement. Every expected value was re-derived from primary
sources by this session, before reading the kit's verifier:

- dup keys: the PINNED probe worklist (sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa),
  file lines 3088/1516/6370/1844/6371/1316, read directly from the
  lane mount (169th-class14743 lane input dir, sha256 re-verified).
- partner ARMED ledgers: lane mount primary raws re-read by this
  session (169th-class14743 r1515, 199th-class14295 r1843,
  165th-class8956 r1315): gates 4/4 node-exact @15M, third A/B
  pairs pair-identical @15M; byte-identical copies are pinned in
  this kit's input/ (MANIFEST-sha256).
- 92nd host duplicate-key map on main (commit 27f37f90,
  2026-12-03): the three group lines verbatim
  (reference/dupkey-map-r445end-hits.txt).
- claim ordering: claim commit 65dcc8d6 published
  2026-12-14T13:31:25Z < first BATCH_START 13:31:54Z (measure.log).

## Result

- **X1 transport**: 54/54 sha256 OK against the published
  MANIFEST-sha256 (12 zero-byte .err pinned by the empty-file
  sha256 e3b0c442…). One transcription slip occurred on the xcheck
  side during local reconstruction (a lost blank line in
  verify_batch.py) and was caught by the MANIFEST pin itself; after
  byte-exact re-fetch the pin matched — the kit's MANIFEST is
  correct, the slip was ours and is disclosed here.
- **X2 published verifier re-run**: `BATCHDUPPIN_OK checks=199
  BAD=0`, run twice byte-identical, and byte-identical to the
  published verify-run1/2.txt (sha256 5d5ae8cf…).
- **X3 independent implementation**
  (`scripts/xcheck_1345zbatch.py`, written without reusing the
  published verifier's logic): **XCHECK_1345ZBATCH_OK checks=442
  BAD=0, run twice byte-identical** (sha256 3c1b0673…), and
  re-run with this kit as the arming source: byte-identical again
  (self-reproducible). Covers: transport, dup-key re-derivation
  from the pinned worklist both directions, kit worklist excerpts
  byte-identity, 92nd-map agreement, input CSV bytes + dup-key
  witness vs partner lane inputs, per-row gate 4/4 node-exactness
  vs the partner lane ledgers, third A/B pair identity (wallS
  excluded), cross-row third ledger equality with the partner
  lane raws, kit witness byte-identity to the lane mount raws,
  done markers, claim-before-measure ordering, multi-chunk
  measure.log timeline (5 BATCH_START / 5 SKIP lines, disclosed
  incident), log hygiene, and driver disclosure sanity (pins,
  15M budgets, nice 19, resume-safe guards).
- **DOC-NOTEs**: none. The kit README's verifier claim
  (checks=199) matches the actual count; the incident record
  (first driver killed by a 300s bash timeout mid-r3087-third,
  environment reset, hardened resume-safe relaunch, multi-chunk
  completion 13:38-13:55Z) is disclosed in the README and fully
  consistent with the published measure.log.

## Verdict

All three dup groups (r3087==r1515, r6369==r1843, r6370==r1315)
are **FULLY-VERIFIED (two-implementation, two-context,
third-party-confirmed), WIN/LOSS conflict 0**. The staged
class-10237 and class-8522 lanes' future lane-side measurements
of r3087/r6369/r6370 must reproduce these values (r2312
precedent; third independent confirmation).

## Reproduction

```
python3 scripts/xcheck_1345zbatch.py <target-kit-dir> <pinned-probe-worklist.csv> <this-kit-dir>
# expect XCHECK_1345ZBATCH_OK checks=442 BAD=0
```

The target kit must be the published
n11-staged-backpin-batch-1345z-20261214 tree (54 files); the
pinned worklist is the lane-mount probe-worklist.csv (sha256
202992f5…); this kit dir supplies the arming copies (input/) and
the 92nd-map hits (reference/).

## Epistemic state

Standard 11x11 empty board UNKNOWN (unchanged). result values are
per-row df-pn gate results for specific probe positions, not
board verdicts; nodes are df-pn ledger counts, not distances; all
rows remain adoption-pending scratch; verdicts NOT consumed;
WIN/LOSS adjudication is chain-owner only. check.py / build.py
not run (no repo checkout in sandbox; n11-lane convention). User's
computer unreachable (scheduled task run).
