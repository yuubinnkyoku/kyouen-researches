# n11 pin-horizon forward side batch 23 (2050z, 2026-12-14)

Twenty-third batch of the 1530z pin-horizon series. Early discharge
of six cheap future pin obligations, selected by the 2050z session's
fresh primary-source re-derivation (mount ledger walk 20:33-20:41Z,
3,100 measured rows, 3,597 dup groups; duplicate-key groups of the
pinned probe worklist sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608), after excluding all rows claimed through batch 22.

## Rows (all six dup groups exactly-2-member, all row classes UNSTAGED)

| row | partner | key (lo:hi) | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-------------|----------|-------|----------------------|----------------------|
| r63269 | r1796 | 1152921504606920704:4100 | 360638 | 93 | 10297 | 11641 (174th) |
| r20991 | r1044 | 1152923772349579265:134217728 | 887233 | 90 | 31894 | 30565 (160th) |
| r31036 | r850 | 1152922054362791936:288 | 560444 | 83 | 16872 | 16901 (153rd) |
| r9383 | r1186 | 5764607523034235905:70368744177664 | 228198 | 94 | 9478 | 34948 (163rd) |
| r56398 | r2021 | 1152921504875286530:16 | 707420 | 105 | 21934 | 22637 (210th) |
| r54408 | r2036 | 1152930300968308736:16 | 731381 | 108 | 23283 | 22637 (210th) |

r20991 is WIN-form (result=1, matching its WIN-form partner r1044);
the other five are LOSS-form (result=2).

## Results (gate 4/4 node-exact @15M + third A/B pair-identical @15M)

All six rows reproduced their partner ledgers node-exactly:
GATE_PARTNER_MATCH and THIRD_PARTNER_MATCH 6/6, CONFLICT 0.
Claim-before-measure holds: claim f6d5f4255 published strictly
before PINHZ23_START 21:07:17Z; PINHZ23_DONE 21:15:31Z; resume
re-run 21:18:27Z (all six rows SKIP, rc=0). Gate replay fields 4-8
and third fields 3-8,10- per row are pinned verbatim in the claim
log (research/log/2026-12-14-n11-pinhorizon23-side-claim-2050z.md).

## Protocol

Identical to the series (1530z kit 2aa7bc5a onward): gate = 4
independent fresh-cold host_bin passes @15M node-exact on replay
fields 4-8; third = pinned third_impl.js A/B pair @15M
node-identical on fields 1-8,10- (wallS excluded). Caps match the
partners' caps (15M/15M). HARDENED (empty output = hard error) and
RESUME-SAFE. Binaries pinned by sha256 (host_bin
36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
third_impl.js
08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
source lane `_n11-154th-class23482-lane`. Partners' complete-lane
ledgers (gate 4/4 node-exact AND third A/B pair-identical) were
re-verified from the lane raw files on the knowledge mount this
session per partner (174th/160th/153rd/163rd/210th lanes).

## Verification

`python3 scripts/verify_pinhz23.py <kit-dir>` re-derives every claim
from the kit's own files (no lane mount, no network): dup-key
identity and exactly-2-member groups from the pinned worklist
lines, gate 4-pass node-exactness, third A/B pair identity,
cross-row agreement with the partner witnesses, done markers, log
hygiene (single START, no error tokens, resume-only tail), and
driver disclosure sanity. Run twice, byte-identical output:
`PINHZ23_OK checks=434 BAD=0`.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11
empty board remains UNKNOWN. check.py/build.py not run (no repo
checkout, standing disclosure). Host-era rows (<= 544) are excluded
per the 1515z map convention.
