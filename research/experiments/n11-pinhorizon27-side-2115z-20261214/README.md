# n11 pin-horizon forward side kit, batch 27 (2115z, 2026-12-14)

Twenty-seventh batch of the 1530z pin-horizon series (kits 2aa7bc5a
through batch 13 orphan-reclaim 31c54de6 + 1ee1bc095, batches 14-17
by the 1915z session, batch 18 + 20 by the 1930z session, batch 19 +
21 + 24 + 26 by the 2010z session, batch 22 + 23 + 25 by the 2050z
session). Early discharge of six more cheap future pin obligations,
measured by the 2115z long-lane session.

SELECTION BASIS (disclosed): the obligation set was RE-DERIVED this
session from primary sources. The knowledge-mount measurement ledger
was walked with the published dumper convention (r<N>.done +
r<N>.esc.done + r<N>.third.done, own walk 21:13-21:18Z: 6,461 marker
files under _n11* dirs only — 3,219 plain r<N>.done + 3,070
r<N>.third.done + 13 r<N>.esc.done + 159 r<N>.gate.fields4-8;
non-_n11* markers are already covered by _n11* ledgers per the 2050z
walk note), then all duplicate-key groups of the pinned probe worklist
(sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608) were crossed against it: 3,597 dup groups (matching every
prior snapshot), 55 qualifying groups / 59 open far unmeasured rows
after excluding ALL claimed rows through batch 26 (batch 12-26
claims plus the 1530z side rows and batches 9/10/11). Cheapest six
rows by partner gate node count among groups whose only
complete-lane-ledger member (decisive gate AND third A/B
pair-identical at a common cap with verdict agreement, re-verified
from raw files this session per partner: 4-pass gate agreement and
third A/B pair identity re-read from the lane outputs) is the partner
and which have far (non-host-era, row > 544) unmeasured members.
Host-era rows (<= 544) are excluded per the 1515z map convention.
The six partner gate node counts 6,128,500-6,551,305 continue
directly above batch 26's maximum (6,122,922). SNAPSHOT TIMING
(disclosed): this session's ledger walk finished 21:17:57Z, before
the batch 24/25/26 side-bank measurements landed on the mount; all
rows claimed by batches 12-26 were excluded by their claim lists
(fetched from main before the batch-27 claim), so the snapshot
timing does not affect the selection.

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r32003 | r1865 | 1152956688978935840:1040 | 478996 | 87 | 13949 | 14295 (199th) |
| r7552 | r1839 | 1153484454560268320:1040 | 144926 | 90 | 5995 | 14295 (199th) |
| r16666 | r726 | 1152921573879971840:32768 | 901328 | 86 | 30445 | 31600 (150th) |
| r34027 | r990 | 1152921504606982146:8 | 792894 | 81 | 25809 | 25835 (156th) |
| r10856 | r2241 | 1153486687943262208:128 | 191318 | 84 | 5087 | 6203 (173rd) |
| r56434 | r2131 | 1152991873352073216:35433480192 | 709171 | 108 | 21934 | 23966 (215th) |

GROUP STRUCTURE (disclosed, enforced by the verifier S1): all six
dup groups are exactly-2-member, re-derived this session by exact
string key match on the pinned worklist. All six row classes
(13949/5995/30445/25809/5087/21934) are UNSTAGED (no lane directory
exists, machine-checked this session), so these rows are genuine
far-future lane obligations. NOTE (disclosed): r56434's row class
21934 is the same unstaged class as batch 23's r56398 (published by
the 2050z session), but a different dup group and partner lane
(r2131, 215th-class23966 vs r2021, 210th-class22637) — disclosed to
prevent class-level double counting. r32003 and r7552 have partners
in the same lane (199th-class14295) but different dup groups and
row classes.

CLAIM-BEFORE-MEASURE (disclosed): claim commit `b4f69a395`
(research/log/2026-12-14-n11-pinhorizon27-side-claim-2115z.md)
published 21:58:38Z, strictly before PINHZ27_START 21:59:10Z
(32 s margin; the driver logs the START). The expected partner
ledgers were re-read this session from the lane outputs on the
knowledge mount (results-gate CSV + 4-pass raw agreement + third A/B
pair identity re-verified per partner) and pinned verbatim in the
claim.

## Result (PINHZ27_OK, 0 conflicts)

All six rows measured 21:59:10-22:09:05Z by the 2115z session and
every value reproduced the partner ledger node-exactly (gate 4/4
node-exact @15M on replay fields 4-8 + third A/B pair-identical
@15M on fields 1-8,10-, wallS excluded):

- r32003 == r1865 LOSS-form (2) gate @6,128,500 / third @7,090,111
- r7552 == r1839 LOSS-form (2) gate @6,181,686 / third @7,252,493
- r16666 == r726 WIN-form (1) gate @6,372,737 / third @7,396,764
- r34027 == r990 LOSS-form (2) gate @6,416,397 / third @7,522,083
- r10856 == r2241 WIN-form (1) gate @6,435,328 / third @7,450,635
- r56434 == r2131 LOSS-form (2) gate @6,551,305 / third @7,727,249

GATE_PARTNER_MATCH 6/6, THIRD_PARTNER_MATCH 6/6, PINHZ27_CONFLICT 0.
r16666 and r10856 are WIN-form, matching their WIN-form partners
r726 and r2241; the other four rows are LOSS-form, matching their
LOSS-form partners; no WIN/LOSS disagreement anywhere. A resume
re-run SKIPped all six rows (resume-safe, zero loss). After this
batch the re-derived open obligation set is 49 qualifying groups /
53 open far unmeasured rows (snapshot: this session's ledger
crossing at 55 groups / 59 rows, minus the 6 discharged rows in
6 distinct exactly-2-member groups, before any later batch).

## Verifier

`python3 scripts/verify_pinhz27.py <kit-dir>` -- self-contained
(no lane mount, no network): re-derives every pinned value from
the kit's own files (dup-key identity from the shipped worklist
lines, gate 4-pass node-exactness, third pair identity, partner
witness cross-row agreement modulo row id, done markers, log
hygiene including the resume tail, driver disclosure pins).
PINHZ27_OK checks=<n> BAD=0, verified twice byte-identically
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
(_n11-pinhorizon27-side-2115z-20261214-bank) is byte-identical to
the kit raws (fetch-back verified).

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11
empty board remains UNKNOWN. check.py/build.py not run (no repo
checkout, standing disclosure).
