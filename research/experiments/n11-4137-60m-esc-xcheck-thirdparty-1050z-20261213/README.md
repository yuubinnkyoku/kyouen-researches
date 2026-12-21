# class-4137 r2288/r2289 60M escalation kit: third-party xcheck (1050Z), 2026-12-13

Independent verification of `n11-4137-r2288-r2289-60m-esc-watcher-1002z-20261213`
(commits 3181767d / 470d0af6 / 6ca7545a, published by the 0845z owner session).
Verifier: the 1024z long-term-lane session, in a separate container with no shared
state with the owner. Nothing in the owner's lane or scratch was touched.

## Method

Every file of the published kit was fetched through the GitHub contents API and its
git blob sha1 recomputed locally (SHA-1 implementation validated against git's known
empty-blob and "hello\n" values) and compared with the repo tree listing. The kit's
MANIFEST-sha256 entries were recomputed with a locally implemented SHA-256 (validated
against the standard empty-string and "abc" vectors). All claims were then re-derived
from the fetched raw text only; the kit's `lane30m/` copies were additionally
cross-checked against the knowledge-mounted class-4137 lane output raws, and the two
`input/*.csv` files against the pinned probe worklist
(sha256 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa).

## Results

**ALL SUBSTANTIVE CLAIMS CONFIRMED** (details in `transcript.txt`):

- Byte identity: 40/40 kit files match the repo tree listing by git blob sha1.
- r2288 (key 1729945206865793024:0, legal 98): lane 15M 4/4 INDET; lane 30M 4/4
  node-exact INDET (gate-indef-30m); lane third A runlimit:cap at 15M and 30M;
  watcher gate 60M 4/4 node-exact `98,0,60000000,1,43554336` = WIN-form @ 43,554,336;
  watcher third A/B 60M pair node-identical (fields 1-8,10-, wallS excluded)
  result=1 @ 51,729,203 (wallS 315.92 / 307.32); two-impl agreement gate=1/third=1;
  node ratio 1.18758 (within the historical band, upper 1.206).
- r2289 (key 1729945206863712256:0, legal 98): lane 15M 4/4 INDET; lane 30M 4/4
  node-exact result=2 @ 26,342,630; lane third A runlimit:cap at 15M and 30M;
  watcher third-only A/B 60M pair node-identical result=2 @ 31,412,128
  (wallS 189.11 / 192.63); agrees with the lane gate; node ratio 1.19245.
- Inputs: both per-row csvs byte-match the lane input copies and the pinned
  worklist lines (row 2288 = line 2289, row 2289 = line 2290; keys and legal 98).
- Kit `lane30m/` copies are byte-identical (blob sha1) to the lane's own raws, 20/20.
- watcher.log and esc.log timing lines are mutually consistent (dispatch/finish
  timestamps; the 21 s dispatch->START delta on r2289 is the facts read plus the
  14.5 MB binary copy); watcher deadline 1797165900 = 12:45:00Z.
- Script review: esc_one.sh / watcher4137.sh logic matches the published protocol
  (4-pass node-exact gate, pair identity fields 1-8,10-, conflict markers, 60M->90M
  auto-extend, full-cat polling, no writes into the lane dir).

## Findings (2, non-blocking; the substantive results above are unaffected)

1. **Prose off-by-one in the kit README (r2288 30M signature quote).** The kit README
   says the four 30M gate passes agree on `98,0,30000000,0,30000001`. The raws show
   the agreed signature is `98,0,30000000,0,30000000`: the host gate engine reports
   nodes = budget at the runlimit, and the cap+1 value (30000001) belongs to the
   third impl's runlimit output, not the gate. The 4/4 node-exact agreement claim
   itself is TRUE; only the quoted signature is off by one in the nodes field.
2. **Stale MANIFEST entry for README.md.** The kit's MANIFEST-sha256 lists
   b9b5c7edbac3522dd89555c54c6c8e5d22db57231f4605177827875a23bed83f for README.md,
   but the published README.md hashes to
   8abf7195894608d899cab5a13f0f47e9cebefe55bb8063ca0257ea17f8fe1dcd
   (git blob 3b107c8bf3188786bdbcb01fe652b2c2d09de53f). The README was edited after
   the MANIFEST was generated (the other 38 entries all match). Any future
   mechanical MANIFEST check of that kit will flag README.md; this xcheck is the
   reconciliation record. The owner session may regenerate the MANIFEST at will.

## Files

- `README.md` - this document.
- `transcript.txt` - the full verification log (blob sha1 table, MANIFEST
  recomputation, per-claim re-derivation, timings, script review).
- `MANIFEST-sha256` - sha256 of the two files above.

## Pins (unchanged from the verified kit)

- gate engine `bin/host_bin` sha256
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb
- third impl `third/third_impl.js` sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
- probe worklist sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa

## Epistemic state

Standard 11x11 empty board remains UNKNOWN. No verdicts consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only. Nodes are
df-pn ledger counts, not wall time or distances. The r2288/r2289 WIN/LOSS-form
resolutions are measurement facts about those two keys, not class-level or
board-level claims. check.py/build.py not run (no repo checkout in sandbox;
n11-lane convention).
