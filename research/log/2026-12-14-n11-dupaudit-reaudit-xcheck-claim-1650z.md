# n11 dup-audit re-audit + xcheck claim (2026-12-14 long-term lane session 1650z, ~16:50Z)

Claim-before-work. This session claims two non-overlapping targets:

1. Third-party xcheck + CURRENT-STATE RE-AUDIT of the 1515z dup-pair
   cross-lane consistency audit kit (454bcc55 + addendum 49d56e5a):
   - transport sha256 of the kit files (incl. the addendum's
     pin-horizon.json),
   - independent reimplementation of the audit logic (fresh ledger
     scan of the knowledge mount, own code, zero import from the kit
     scripts),
   - current-state re-audit: the published audit is a snapshot at
     ~15:13Z (ledger 2,886 rows, 98 decided groups, CONFLICTS 0).
     Since then the mount grew substantially (pin-horizon batches
     1-4 side banks, lane4725/6239/8247/5596 progress, esc4725
     re-measurements). The re-audit re-derives the full dup-group
     census on the ~16:50Z mount state, re-verifies that all
     previously decided groups still agree (superset property), and
     checks every NEWLY decided group (incl. the 15 rows discharged
     by the 1530z/1540z/1545z/1600z batches and any new lane rows)
     for verdict + node-exact agreement. Any WIN/LOSS conflict or
     node mismatch anywhere is a FINDING.
2. Third-party xcheck of the esc4725 battery lane re-confirmation
   kit (95139dee, ESCRECONFIRM_OK 29 checks): transport, published
   verifier re-run (2x byte-identical), independent re-derivation
   of the 29 checks from the lane4725 mount raws and the esc4725
   bank raws.

Disclosure: this session earlier completed a full independent
xcheck of the four pin-horizon forward side kits (own implementation,
XCHECKPINHZ4_OK checks=1040 BAD=0, 2 runs byte-identical, includes
cross-session raw agreement for the 8 doubly-measured rows and
claim-ARMED value reproduction). A parallel session (claim c88f2388,
kit cdf314d2, XCHECKPINHZ_OK 465 checks) published the same-scope
xcheck first (with a real FINDING: 1545z MANIFEST stale pins, repaired
392db783); my run was post-repin and agrees on every overlapping
check. Per the collision protocol the duplicate kit is NOT
published; agreement is recorded here only.

Fleet observation at claim time: 4 lane drivers alive (lane4725
r2359+, lane6239 r2458+, lane8247 r2578+, lane5596 r2414+); the
1645z session reclaimed the 1615z batch-4 kit (3431f9ca); the
parallel 1620z session claimed pin-horizon batch 5 (ece93268).
This session runs only a single-threaded read-only mount walk
(nice 19) for the re-audit; no lane is touched.

Epistemic state (unchanged): standard 11x11 empty board remains
UNKNOWN. result=1/2 values are per-row df-pn gate results, not
board verdicts; verdicts are NOT consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner-only.
check.py/build.py not run (no repo checkout; standing disclosure).
