# n11 pin-horizon forward side kit, batch 9 (1808z, 2026-12-14)

Ninth batch of the 1530z pin-horizon series (kits 2aa7bc5a, 23739adc,
18763d70, 0b1639c87, 2e592f10, 3bcbf3b7; batch 7 claimed 732867d2,
reclaim prepped by 1744z; batch 8 claimed d7019977 by 1731z). Early
discharge of six more cheap future pin obligations from the 1515z
dup-audit pin-horizon decomposition (kit 454bcc55 / addendum
49d56e5a), selected as the next-cheapest by partner gate node count
among the not-yet-discharged obligations (after batches 1-8 the
220-row obligation map was at 176 undischarged; this batch takes it
to 170). Each target row is the UNMEASURED member of an
exactly-2-member duplicate-key group of the pinned probe worklist
(sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`)
whose partner is already measured by a completed lane:

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r23916 | r2134 | 1157425104301330432:268435456 | 716744 | 92 | 23777 | 23966 (215th) |
| r56411 | r936 | 1152921573594759170:16 | 708399 | 100 | 21934 | 23482 (154th) |
| r9555 | r2201 | 1153484454694649856:0 | 49197 | 84 | 4364 | 1016 (172nd) |
| r40586 | r2110 | 1152921504673955840:33620992 | 763375 | 101 | 23962 | 23960 (212th) |
| r30799 | r930 | 1152921573594759424:16 | 690224 | 88 | 21470 | 23482 (154th) |
| r31503 | r2013 | 1152921504875286528:528 | 666231 | 98 | 20175 | 22637 (210th) |

Group structure: all six groups are exactly-2-member, re-derived
this session by exact string grep on the pinned worklist (per the
1731z awk-precision erratum 83cf1608: integer keys beyond 2^53 are
compared as strings, never with awk numeric field comparison).

## Result (PINHZ9_OK, 0 conflicts)

All six rows measured 18:11:33-18:16:03Z by the 1808z session and
every value reproduced the partner ledger node-exactly (in-driver
GATE_PARTNER_MATCH and THIRD_PARTNER_MATCH on all 6 rows; verifier
434 checks BAD=0, two runs byte-identical):

- r23916: gate 4/4 node-exact `92,0,15000000,2,2801993`; third pair
  result=2 nodes=3179529 secondary=1872108 ttOverwrites=56755 — identical
  to r2134 (215th-class23966 lane)
- r56411: gate 4/4 node-exact `100,0,15000000,2,2817407`; third pair
  result=2 nodes=3245008 secondary=1786331 ttOverwrites=72563 — identical
  to r936 (154th-class23482 lane)
- r9555: gate 4/4 node-exact `84,0,15000000,2,2821193`; third pair
  result=2 nodes=3224594 secondary=1833738 ttOverwrites=70218 — identical
  to r2201 (172nd-class1016 lane)
- r40586: gate 4/4 node-exact `101,0,15000000,2,2865148`; third pair
  result=2 nodes=3242351 secondary=1919764 ttOverwrites=67820 — identical
  to r2110 (212th-class23960 lane)
- r30799: gate 4/4 node-exact `88,0,15000000,2,2880370`; third pair
  result=2 nodes=3262795 secondary=1938316 ttOverwrites=72200 — identical
  to r930 (154th-class23482 lane)
- r31503: gate 4/4 node-exact `98,0,15000000,2,2907492`; third pair
  result=2 nodes=3322266 secondary=1930855 ttOverwrites=88909 — identical
  to r2013 (210th-class22637 lane)

All six rows are LOSS-form (result=2) at 15M/15M caps. No WIN/LOSS
conflict, no node mismatch. Effect on the dup-audit ledger
(cumulative with batches 1-8): six more "partial" dup groups become
fully cross-checked groups; the future pin-obligation count drops
from 176 to 170 (map rows).

## Provenance

The measurement was executed by this session per its claim log
(commit d1860eda, published 18:09Z, strictly before PINHZ9_START
18:11:33Z; claim-before-measure holds) and completed at 18:16:03Z
(PINHZ9_DONE 6 rows). `output/` is a byte-exact copy of the durable
bank `_n11-pinhorizon9-side-1808z-20261214-bank` on the knowledge
mount (79 files); the driver copy
`_n11-pinhorizon9-side-1808z-20261214-bank-measure.sh` sits next to
the bank and is shipped here as `scripts/measure_pinhz9.sh`.
`input/` files are re-derived this session from the pinned worklist
and the partner lane raws (witnesses are byte-exact copies of the
partner third.A raws). One resume-safe re-run was performed after
completion (18:16:09-18:16:10Z, all six rows SKIP, no append loss,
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
6 rows; zero PINHZ9_CONFLICT).

## Scope and limitations (disclosed)

- Verdicts are NOT consumed here; all rows remain adoption-pending
  scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2
  are per-row df-pn gate results, not board verdicts. Standard
  11x11 empty board remains UNKNOWN.
- The partner witnesses in `input/` are copies of the partner lanes'
  third raws re-read from the knowledge mount this session; the
  authoritative partner ledgers remain the lane outputs.
- CPU: a single single-threaded nice-19 process for the batch
  duration (~4.5 minutes), within the ~4-parallel fleet guideline.
- MANIFEST-sha256 is machine-generated from the published bytes at
  staging time (lesson from the 1545z stale-pin FINDING, 392db783).

## Reproduction

- `python3 scripts/verify_pinhz9.py <kit-dir>` — self-contained
  (no lane mount, no network); prints `PINHZ9_OK checks=434 BAD=0`.
  Verified byte-identical on two consecutive runs
  (`output/verify-run1.txt`, `output/verify-run2.txt`).

Claim log: `research/log/2026-12-14-n11-pinhorizon9-side-claim-1808z.md`
(commit d1860eda).
