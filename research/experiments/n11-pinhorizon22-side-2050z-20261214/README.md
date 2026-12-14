# n11 pin-horizon forward side kit, batch 22 (2050z, 2026-12-14)

Twenty-second batch of the 1530z pin-horizon series (kits 2aa7bc5a,
23739adc, 18763d70, 0b1639c87, 2e592f10, 3bcbf3b7, batch 8
8437110dc + 8f428802d, batch 9 3fcd7e1d + 074cbf8c, batch 10
2f75d82c + b3d100af, batch 11 e155d8c1 + 355789fa, batch 12
c5001185 + 50f339b7, batch 13 orphan-reclaim 31c54de6 + 1ee1bc095,
batches 14-17 by the 1915z session, batch 18 + 20 by the 1930z
session, batch 19 + 21 by the 2010z session). Early discharge of six
more cheap future pin obligations, measured by the 2050z long-lane
session.

SELECTION BASIS (disclosed): the obligation set was RE-DERIVED this
session from primary sources. The knowledge-mount measurement ledger
was re-dumped with the published dumper convention (r<N>.done +
r<N>.esc.done + r<N>.third.done, 20:33-20:41Z: 6,242 marker files
under _n11* dirs plus 75 markers in non-_n11* dirs whose rows were
all already in the _n11* ledger; 3,100 rows with measurements), then
all duplicate-key groups of the pinned probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608) were crossed against it: 3,597 dup groups, 100 qualifying
groups / 107 open far unmeasured rows after excluding the batch
17/18/19/20 claimed rows. Cheapest six rows by partner gate node
count among groups whose only complete-lane-ledger member (gate 4/4
node-exact AND third A/B pair-identical at a common cap) is the
partner and which have far (non-host-era, row > 544) unmeasured
members. Host-era rows (<= 544) are excluded per the 1515z map
convention.

SELECTION CONVERGENCE (disclosed): this session's independent
re-derivation completed before the 2010z batch-21 claim (57ec7316d,
20:47:37Z) was visible and its six cheapest rows were IDENTICAL to
the batch-21 rows -- a two-context confirmation of the selection
basis from two independent ledger walks. This session yielded batch
21 to the earlier claim and selected the NEXT six cheapest rows
(partner gate nodes 4,793,605-4,948,713). An ad-hoc group-size check
with awk -v numeric comparison re-hit the 1731z awk-precision erratum
live during re-derivation (spurious matches on lo values differing
beyond 2^53); caught and re-verified with exact string key
comparison only (disclosed in the claim).

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r31459 | r2120 | 1157425241673175040:268435456 | 605303 | 97 | 20175 | 23966 (215th) |
| r30783 | r2016 | 1152921504875286784:16 | 689198 | 97 | 21470 | 22637 (210th) |
| r49556 | r1797 | 1152921504606928896:4100 | 364048 | 91 | 10355 | 11641 (174th) |
| r9319 | r1184 | 3458764513820541953:70368744177664 | 119745 | 94 | 6518 | 34948 (163rd) |
| r54074 | r2015 | 1152921504875287040:16 | 685766 | 106 | 21387 | 22637 (210th) |
| r28794 | r1917 | 1152921538966585376:544 | 472284 | 88 | 13708 | 14338 (205th) |

GROUP STRUCTURE (disclosed, enforced by the verifier S1): all six
dup groups are exactly-2-member, re-derived this session by exact
string key match on the pinned worklist. All six row classes
(20175/21470/10355/6518/21387/13708) are UNSTAGED (no lane directory
exists, machine-checked this session), so these rows are genuine
far-future lane obligations.

CLAIM-BEFORE-MEASURE (disclosed): claim commit `879798eba`
(research/log/2026-12-14-n11-pinhorizon22-side-claim-2050z.md)
published 20:53:30Z, strictly before PINHZ22_START 20:53:57Z
(27 s margin; the driver logs both). The expected partner ledgers
were re-read this session from the lane outputs on the knowledge
mount (results-gate CSV + 4-pass raw agreement + third A/B pair
identity re-verified per partner) and pinned verbatim in the claim.

## Result (PINHZ22_OK, 0 conflicts)

All six rows measured 20:53:57-21:01:41Z by the 2050z session and
every value reproduced the partner ledger node-exactly (gate 4/4
node-exact @15M on replay fields 4-8 + third A/B pair-identical
@15M on fields 1-8,10-, wallS excluded):

- r31459 == r2120 LOSS-form (2) gate @4,793,605 / third @5,502,047
- r30783 == r2016 LOSS-form (2) gate @4,799,170 / third @5,556,866
- r49556 == r1797 LOSS-form (2) gate @4,812,101 / third @5,587,964
- r9319 == r1184 LOSS-form (2) gate @4,893,862 / third @5,767,001
- r54074 == r2015 LOSS-form (2) gate @4,897,983 / third @5,702,443
- r28794 == r1917 LOSS-form (2) gate @4,948,713 / third @5,708,334

GATE_PARTNER_MATCH 6/6, THIRD_PARTNER_MATCH 6/6, PINHZ22_CONFLICT 0.
All six rows are LOSS-form, matching their LOSS-form partners; no
WIN/LOSS disagreement anywhere. A resume re-run SKIPped all six rows
(resume-safe, zero loss). After this batch the re-derived open
obligation set is 95 rows (107 - 6 batch-21 - 6 batch-22) in as
many open groups (snapshot: this session's ledger crossing, before
any later batch).

## Verifier

`python3 scripts/verify_pinhz22.py <kit-dir>` -- self-contained
(no lane mount, no network): re-derives every pinned value from
the kit's own files (dup-key identity from the shipped worklist
lines, gate 4-pass node-exactness, third pair identity, partner
witness cross-row agreement modulo row id, done markers, log
hygiene including the resume tail, driver disclosure pins).
PINHZ22_OK checks=434 BAD=0, verified twice byte-identically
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
(_n11-pinhorizon22-side-2050z-20261214-bank) is byte-identical to
the kit raws (fetch-back verified).

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11
empty board remains UNKNOWN. check.py/build.py not run (no repo
checkout, standing disclosure).
