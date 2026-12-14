# n11 pin-horizon forward side kit, batch 11 (1808z, 2026-12-14)

Eleventh batch of the 1530z pin-horizon series (kits 2aa7bc5a, 23739adc,
18763d70, 0b1639c87, 2e592f10, 3bcbf3b7, batch 8 8437110dc + 8f428802d,
batch 9 3fcd7e1d + 074cbf8c, batch 10 2f75d82c + b3d100af; batch 7
reclaim by 1744z, claim 765beff53). Early discharge of six more cheap
future pin obligations from the 1515z dup-audit pin-horizon
decomposition (kit 454bcc55 / addendum 49d56e5a), selected as the
next-cheapest by partner gate node count among the not-yet-discharged
obligations (after batch 10 the 220-row obligation map was at 164
undischarged; this batch takes it to 158). Each target row is the
UNMEASURED member of an exactly-2-member duplicate-key group of the
pinned probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`)
whose partner is already measured by a completed lane:

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r43783 | r897 | 1152924322105393152:32 | 652702 | 83 | 19752 | 19749 (153rd) |
| r35301 | r877 | 1152922123082137608:32 | 588603 | 86 | 19721 | 19749 (153rd) |
| r15161 | r1670 | 1153202979583819776:16640 | 540634 | 80 | 16831 | 16008 (171st) |
| r20678 | r1072 | 1152921505143717889:1081344 | 903143 | 84 | 31065 | 30565 (160th) |
| r8060 | r1866 | 1188950301692919808:268435458 | 479976 | 90 | 13995 | 14295 (199th) |
| r30029 | r940 | 1152921573595021312:16 | 720942 | 86 | 22309 | 23482 (154th) |

Group structure: all six groups are exactly-2-member, re-derived
this session by exact string grep on the pinned worklist (per the
1731z awk-precision erratum 83cf1608: integer keys beyond 2^53 are
compared as strings, never with awk numeric field comparison).

## Result (PINHZ11_OK, 0 conflicts)

All six rows measured 18:35:24-18:40:31Z by the 1808z session and
every value reproduced the partner ledger node-exactly (in-driver
GATE_PARTNER_MATCH and THIRD_PARTNER_MATCH on all 6 rows; verifier
434 checks BAD=0, two runs byte-identical):

- r43783: gate 4/4 node-exact `83,0,15000000,2,3010888`; third pair
  result=2 nodes=3396714 secondary=2043545 ttOverwrites=111186 — identical
  to r897 (153rd-class19749 lane)
- r35301: gate 4/4 node-exact `86,0,15000000,2,3017043`; third pair
  result=2 nodes=3439391 secondary=1966922 ttOverwrites=114211 — identical
  to r877 (153rd-class19749 lane)
- r15161: gate 4/4 node-exact `80,0,15000000,2,3021439`; third pair
  result=2 nodes=3425194 secondary=2005469 ttOverwrites=113178 — identical
  to r1670 (171st-class16008 lane)
- r20678: gate 4/4 node-exact `84,0,15000000,1,3033994`; third pair
  result=1 nodes=3514485 secondary=1884007 ttOverwrites=127735 — identical
  to r1072 (160th-class30565 lane)
- r8060: gate 4/4 node-exact `90,0,15000000,2,3049614`; third pair
  result=2 nodes=3475927 secondary=1977177 ttOverwrites=112318 — identical
  to r1866 (199th-class14295 lane)
- r30029: gate 4/4 node-exact `86,0,15000000,2,3076858`; third pair
  result=2 nodes=3511361 secondary=1990816 ttOverwrites=132509 — identical
  to r940 (154th-class23482 lane)

Five rows are LOSS-form (result=2); r20678 is WIN-form (result=1),
matching its WIN-form partner r1072. No WIN/LOSS conflict, no node
mismatch. Effect on the dup-audit ledger (cumulative with batches
1-10): six more "partial" dup groups become fully cross-checked
groups; the future pin-obligation count drops from 164 to 158 (map
rows).

## Provenance

The measurement was executed by this session per its claim log
(commit 503fb92d, published 18:34Z, strictly before PINHZ11_START
18:35:24Z; claim-before-measure holds) and completed at 18:40:31Z
(PINHZ11_DONE 6 rows). `output/` is a byte-exact copy of the durable
bank `_n11-pinhorizon11-side-1808z-20261214-bank` on the knowledge
mount (79 files); the driver copy
`_n11-pinhorizon11-side-1808z-20261214-bank-measure.sh` sits next to
the bank and is shipped here as `scripts/measure_pinhz11.sh`.
`input/` files are re-derived this session from the pinned worklist
and the partner lane raws (witnesses are byte-exact copies of the
partner third.A raws). One resume-safe re-run was performed after
completion (18:41:22-18:41:23Z, all six rows SKIP, no append loss,
no re-measurement); the re-run tail is disclosed in the verifier's
S6 hygiene check.

## Measurement design (identical to the series)

Per row: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8 (pinned host_bin `36542394eb3f7ab0...`); third =
pinned third_impl.js `08ea958f...` A/B pair @15M node-identical on
fields 1-8,10- (wallS excluded). Caps match the partners' caps
(15M/15M). HARDENED (empty/short/corrupt output is a hard error,
never INDET) and RESUME-SAFE. Source lane for the binaries:
`_n11-154th-class23482-lane` (a partner lane; pins re-verified
byte-exact this session). Expected partner ledgers were pinned
verbatim in the claim (published before measurement) and checked
IN-DRIVER (GATE_PARTNER_MATCH / THIRD_PARTNER_MATCH, logged for all
6 rows; zero PINHZ11_CONFLICT).

Driver-derivation note (batch-10 lesson applied): the driver was
derived from the batch-9 driver by scripted substitution covering
BOTH the banner tokens AND the BANK/WORK path constants, and the
pre-run slip grep explicitly included the BANK/WORK/SRC path
constant lines (zero stale batch-9 references confirmed before
launch). The batch-10 wrong-bank incident class cannot recur under
this check.

## Scope and limitations (disclosed)

- Verdicts are NOT consumed here; all rows remain adoption-pending
  scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2
  are per-row df-pn gate results, not board verdicts. Standard
  11x11 empty board remains UNKNOWN.
- The partner witnesses in `input/` are copies of the partner lanes'
  third raws re-read from the knowledge mount this session; the
  authoritative partner ledgers remain the lane outputs.
- CPU: a single single-threaded nice-19 process for the batch
  duration (~5.2 minutes), within the ~4-parallel fleet guideline.
- MANIFEST-sha256 is machine-generated from the published bytes at
  staging time (lesson from the 1545z stale-pin FINDING, 392db783).

## Reproduction

- `python3 scripts/verify_pinhz11.py <kit-dir>` — self-contained
  (no lane mount, no network); prints `PINHZ11_OK checks=434 BAD=0`.
  Verified byte-identical on two consecutive runs
  (`output/verify-run1.txt`, `output/verify-run2.txt`).

Claim log: `research/log/2026-12-14-n11-pinhorizon11-side-claim-1808z.md`
(commit 503fb92d).
