# n11 pin-horizon forward side kit, batch 20 (1930z, 2026-12-14)

Twentieth batch of the 1530z pin-horizon series (kits 2aa7bc5a, 23739adc,
18763d70, 0b1639c87, 2e592f10, 3bcbf3b7, batch 8 8437110dc + 8f428802d,
batch 9 3fcd7e1d + 074cbf8c, batch 10 2f75d82c + b3d100af, batch 11
e155d8c1 + 355789fa, batch 12 c5001185 + 50f339b7, batch 13 orphan-reclaim
31c54de6 + 1ee1bc095, batches 14-17 claimed and published by the 1915z
session, batch 18 by the 1930z session, batch 19 claimed by the 2010z
session). Early discharge of six more cheap future pin obligations,
measured by the 1930z long-lane session.

SELECTION BASIS (disclosed): the obligation set was RE-DERIVED this
session from primary sources. The full knowledge-mount measurement
ledger was re-dumped with the published dumper convention
(r<N>.done + r<N>.esc.done + r<N>.third.done, _n11* dirs only:
2,995 dirs walked 19:51-20:16Z, 3,079 rows with measurements), then
all duplicate-key groups of the pinned probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608) were crossed against it: 3,597 dup groups, 309 groups with
a complete member, 114 open obligation rows after excluding the
batch 15/16/17 claimed rows (excluded by claim commits). Cheapest
six rows by partner gate node count among groups whose only
complete-lane-ledger member (gate 4/4 node-exact AND third A/B
pair-identical at a common cap) is the partner and which have far
(non-host-era, row > 544) unmeasured members, after excluding all
claimed rows through batch 19 (batch 18 by the 1930z session claim
34f05b78c, batch 19 by the 2010z session claim -- excluded by their
claim commits). Host-era rows (<= 544) are excluded per the 1515z
map convention:

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r20952 | r755 | 1152921538967633920:2214592512 | 924795 | 86 | 31896 | 31600 (150th) |
| r3777 | r1494 | 1154047404513755136:65537 | 401827 | 76 | 11602 | 11490 (168th) |
| r44499 | r1810 | 1152991873351090176:4100 | 398621 | 89 | 11399 | 11641 (174th) |
| r16042 | r1018 | 1152921504607928320:68719478784 | 810377 | 88 | 26886 | 25835 (156th) |
| r20760 | r741 | 1152921505160499200:32768 | 920881 | 88 | 31388 | 31600 (150th) |
| r52518 | r2053 | 1152921504675004416:16778240 | 732426 | 104 | 23961 | 22637 (210th) |

GROUP STRUCTURE (disclosed, enforced by the verifier S1): all six
dup groups are exactly-2-member, re-derived this session by exact
string grep on the pinned worklist. All six row classes
(31896/11602/11399/26886/31388/23961) are UNSTAGED (no lane directory
exists, machine-checked this session), so these rows are genuine
far-future lane obligations.

CLAIM-BEFORE-MEASURE (disclosed): claim commit `0dc4b63a`
(research/log/2026-12-14-n11-pinhorizon20-side-claim-1930z.md)
published 20:35:04Z, strictly before PINHZ20_START 20:35:57Z
(53 s margin; the driver logs both). The expected partner ledgers
were re-read this session from the lane outputs on the knowledge
mount (results-gate CSV + 4-pass raw agreement + third A/B pair
identity re-verified per partner) and pinned verbatim in the claim.
Known cosmetic erratum (disclosed): the driver header comment says
"published 20:23Z", a stale timestamp carried over from the batch-18
template edit; the authoritative record is the claim commit 0dc4b63a
(20:35:04Z) and PINHZ20_START in output/measure.log (20:35:57Z).
The shipped scripts/measure_pinhz20.sh is byte-identical to the
executed driver (the comment was NOT edited post-execution).

## Result (PINHZ20_OK, 0 conflicts)

All six rows measured 20:35:57-20:43:34Z by the 1930z session and
every value reproduced the partner ledger node-exactly (gate 4/4
node-exact @15M on replay fields 4-8 + third A/B pair-identical
@15M on fields 1-8,10-, wallS excluded):

- r20952 == r755 WIN-form (1) gate @4,504,100 / third @5,178,446
- r3777 == r1494 LOSS-form (2) gate @4,511,925 / third @5,166,579
- r44499 == r1810 LOSS-form (2) gate @4,520,930 / third @5,214,543
- r16042 == r1018 WIN-form (1) gate @4,550,758 / third @5,322,940
- r20760 == r741 LOSS-form (2) gate @4,552,030 / third @5,328,993
- r52518 == r2053 LOSS-form (2) gate @4,553,364 / third @5,402,533

GATE_PARTNER_MATCH 6/6, THIRD_PARTNER_MATCH 6/6, PINHZ20_CONFLICT 0.
Both expected WIN-form rows (r20952, r16042) reproduced the WIN-form
result node-exactly; no WIN/LOSS disagreement anywhere. A resume
re-run (20:43:49Z) SKIPped all six rows (resume-safe, zero loss).
After this batch the re-derived open obligation set is 95 rows
(114 - 6 batch 18 - 7 batch 19 - 6 batch 20) in as many open groups
(snapshot: this session's ledger crossing, before any later batch).

## Verifier

`python3 scripts/verify_pinhz20.py <kit-dir>` -- self-contained
(no lane mount, no network): re-derives every pinned value from
the kit's own files (dup-key identity from the shipped worklist
lines, gate 4-pass node-exactness, third pair identity, partner
witness cross-row agreement modulo row id, done markers, log
hygiene including the resume tail, driver disclosure pins).
PINHZ20_OK checks=434 BAD=0, verified twice byte-identically
(stdout/stderr) before publication.

## Measurement design

Identical to the series (1530z kit 2aa7bc5a): gate = 4 independent
fresh-cold host_bin passes @15M node-exact on replay fields 4-8;
third = pinned third_impl.js A/B pair @15M node-identical on fields
1-8,10- (wallS excluded). Caps match the partners' caps (15M/15M).
HARDENED (1215z lesson): empty/short/corrupt output is a hard error,
never an INDET. RESUME-SAFE: completed rows/passes skipped. Raw
outputs and the driver live in output/ and scripts/; the measurement
bank on the knowledge mount
(_n11-pinhorizon20-side-1930z-20261214-bank) is byte-identical to
the kit raws (fetch-back verified).

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11
empty board remains UNKNOWN. check.py/build.py not run (no repo
checkout, standing disclosure).
