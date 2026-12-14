# n11 pin-horizon forward side kit, batch 18 (1930z, 2026-12-14)

Eighteenth batch of the 1530z pin-horizon series (kits 2aa7bc5a, 23739adc,
18763d70, 0b1639c87, 2e592f10, 3bcbf3b7, batch 8 8437110dc + 8f428802d,
batch 9 3fcd7e1d + 074cbf8c, batch 10 2f75d82c + b3d100af, batch 11
e155d8c1 + 355789fa, batch 12 c5001185 + 50f339b7, batch 13 orphan-reclaim
31c54de6 + 1ee1bc095, batch 14/15/16/17 claimed and published by the 1915z
session). Early discharge of six more cheap future pin obligations,
measured by the 1930z long-lane session.

SELECTION BASIS (disclosed): the obligation set was RE-DERIVED this
session from primary sources. The full knowledge-mount measurement
ledger was re-dumped with the published dumper convention
(r<N>.done + r<N>.esc.done + r<N>.third.done, _n11* dirs only:
2,995 dirs walked 19:51-20:16Z, 3,079 rows with measurements vs 2,886
at the 1515z audit snapshot), then all duplicate-key groups of the
pinned probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608) were crossed against it: 3,597 dup groups, 309 groups with
a complete member, 114 open obligation rows after excluding the
batch 15/16/17 claimed rows (excluded by claim commits). Cheapest
six rows by partner gate node count among groups whose only
complete-lane-ledger member (gate 4/4 node-exact AND third A/B
pair-identical at a common cap) is the partner and which have far
(non-host-era, row > 544) unmeasured members. Host-era rows (<= 544)
are excluded per the 1515z map convention:

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r54530 | r2132 | 1157425104234222080:268435456 | 714250 | 110 | 22095 | 23966 (215th) |
| r12016 | r1007 | 1152921573326458880:8 | 809985 | 82 | 26565 | 25835 (156th) |
| r54242 | r2165 | 1157425104234221570:268435456 | 763392 | 107 | 23965 | 23966 (215th) |
| r14400 | r1793 | 1152921504606912544:4100 | 349582 | 94 | 14204 | 11641 (174th) |
| r7569 | r1292 | 1153484729438175232:1040 | 199064 | 82 | 5995 | 8956 (165th) |
| r18015 | r1514 | 1152921504615235584:33554435 | 350036 | 96 | 12200 | 14743 (169th) |

GROUP STRUCTURE (disclosed, enforced by the verifier S1): all six
dup groups are exactly-2-member, re-derived this session by exact
string grep on the pinned worklist. All six row classes
(22095/26565/23965/14204/5995/12200) are UNSTAGED (no lane directory
exists, machine-checked this session), so these rows are genuine
far-future lane obligations.

CLAIM-BEFORE-MEASURE (disclosed): claim commit `34f05b78c`
(research/log/2026-12-14-n11-pinhorizon18-side-claim-1930z.md)
published 20:20:31Z, strictly before PINHZ18_START 20:21:14Z
(43 s margin; the driver logs both). The expected partner ledgers
were re-read this session from the lane outputs on the knowledge
mount (results-gate CSV + 4-pass raw agreement + third A/B pair
identity re-verified per partner) and pinned verbatim in the claim.

## Result (PINHZ18_OK, 0 conflicts)

All six rows measured 20:21:14-20:28:17Z by the 1930z session and
every value reproduced the partner ledger node-exactly (gate 4/4
node-exact @15M on replay fields 4-8 + third A/B pair-identical
@15M on fields 1-8,10-, wallS excluded):

- r54530 == r2132 LOSS-form (2) gate @4,082,754 / third @4,714,152
- r12016 == r1007 WIN-form (1) gate @4,121,324 / third @4,785,229
- r54242 == r2165 LOSS-form (2) gate @4,253,373 / third @4,953,952
- r14400 == r1793 LOSS-form (2) gate @4,278,323 / third @4,995,118
- r7569 == r1292 WIN-form (1) gate @4,296,620 / third @4,902,153
- r18015 == r1514 LOSS-form (2) gate @4,299,041 / third @5,003,428

GATE_PARTNER_MATCH 6/6, THIRD_PARTNER_MATCH 6/6, PINHZ18_CONFLICT 0.
Both expected WIN-form rows (r12016, r7569) reproduced the WIN-form
result node-exactly; no WIN/LOSS disagreement anywhere. A resume
re-run (20:30:03Z) SKIPped all six rows (resume-safe, zero loss).
After this batch the re-derived open obligation set is 108 rows
(114 - 6) in as many open groups (snapshot: this session's ledger
crossing, before any later batch).

## Verifier

`python3 scripts/verify_pinhz18.py <kit-dir>` -- self-contained
(no lane mount, no network): re-derives every pinned value from
the kit's own files (dup-key identity from the shipped worklist
lines, gate 4-pass node-exactness, third pair identity, partner
witness cross-row agreement modulo row id, done markers, log
hygiene including the resume tail, driver disclosure pins).
PINHZ18_OK checks=434 BAD=0, verified twice byte-identically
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
(_n11-pinhorizon18-side-1930z-20261214-bank) is byte-identical to
the kit raws (fetch-back verified).

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11
empty board remains UNKNOWN. check.py/build.py not run (no repo
checkout, standing disclosure).
