# n11 pin-horizon forward side kit, batch 30 (2245z, 2026-12-14)

Thirtieth batch of the 1530z pin-horizon series (kits 2aa7bc5a
through batch 13 orphan-reclaim 31c54de6 + 1ee1bc095, batches 14-17
by the 1915z session, batch 18 + 20 by the 1930z session, batch 19 +
21 + 24 + 26 by the 2010z session, batch 22 + 23 + 25 by the 2050z
session, batch 27 by the 2115z session, batch 28 by the 2139z
session, batch 29 by the 2245z session). Early discharge of six
more cheap future pin obligations, measured by the 2245z long-lane
session as a same-session continuation of batch 29.

SELECTION BASIS (disclosed): same-session continuation of the
22:44-22:50Z whole-mount re-derivation documented in the batch-29
claim 593d2bd6 (bounded depth 4 over all 290 _n11* dirs,
parallel-4: 3,244 r<N>.done + 3,099 r<N>.third.done + 13
r<N>.esc.done marker files, 3,156 distinct rows with a standard
marker, 3,048 rows with both markers), crossed against all
duplicate-key groups of the pinned probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
63,759 lines, exact string key comparison per the 1731z
awk-precision erratum 83cf1608): 3,597 dup groups, 43 qualifying
groups / 47 open far rows under the strict same-cap partner
criterion at crossing time. These six rows are the next cheapest
after the batch-29 six by partner gate node count: partner gate
nodes 7,576,410 / 7,617,785 / 7,835,644 / 8,013,411 / 8,043,259 /
8,172,594, continuing directly above batch 29's maximum
(7,480,822).

ACCOUNTING DISCLOSURE (strict same-cap partner criterion): after
the batch-29 discharge the open obligation set was 39 qualifying
groups / 41 open far unmeasured rows (batch-29 session log
snapshot); this batch discharges six rows in six distinct groups,
after which the set is 33 qualifying groups / 35 open far rows
(before any later batch).

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r20802 | r1059 | 1152921504640401408:69271552 | 901442 | 88 | 31893 | 30565 (160th) |
| r22801 | r1608 | 1154047404513689604:70385924046848 | 520970 | 86 | 34849 | 15453 (170th) |
| r35229 | r1592 | 1153203117022511360:16777216 | 519951 | 88 | 15402 | 15453 (170th) |
| r9445 | r1188 | 1152921504606848001:70368744177665 | 327926 | 94 | 12235 | 34948 (163rd) |
| r40592 | r2163 | 1157425104234229760:268435456 | 763386 | 99 | 23962 | 23966 (215th) |
| r48460 | r2121 | 1157425653990035456:268435456 | 625104 | 102 | 20080 | 23966 (215th) |

GROUP STRUCTURE (disclosed, enforced by the verifier S1): all six
groups are EXACTLY-2-MEMBER (partner + one far unmeasured member
each), re-derived this session by exact string key match on the
pinned worklist; discharging the single far member closes each
group completely. All six row classes
(31893/34849/15402/12235/23962/20080) are UNSTAGED (no mount
directory of any kind exists for any of them, machine-checked
this session), so these rows are genuine far-future lane
obligations. Host-era rows (<= 544) excluded per the 1515z map
convention (r9445 = 9445 > 544 is far).

CLAIM-BEFORE-MEASURE (disclosed): claim commit `f55c1b72`
(research/log/2026-12-14-n11-pinhorizon30-side-claim-2245z.md)
published 23:14:43Z, strictly before PINHZ30_START 23:15:08Z (the
driver logs the START; 25-second margin). The expected partner
ledgers were re-read this session from the lane outputs on the
knowledge mount (4-pass gate agreement + third A/B pair identity
re-verified per partner from raw files) and pinned verbatim in the
claim.

## Result (PINHZ30_OK, 0 conflicts)

All six rows measured 23:15:08-23:36:00Z by the 2245z session and
every value reproduced the partner ledger node-exactly (gate 4/4
node-exact @15M on replay fields 4-8 + third A/B pair-identical
@15M on fields 1-8,10-, wallS excluded):

- r20802 == r1059  WIN-form (1)  gate @7,576,410 / third @9,041,574
- r22801 == r1608  LOSS-form (2) gate @7,617,785 / third @8,803,337
- r35229 == r1592  LOSS-form (2) gate @7,835,644 / third @9,201,207
- r9445  == r1188  LOSS-form (2) gate @8,013,411 / third @9,395,182
- r40592 == r2163  LOSS-form (2) gate @8,043,259 / third @9,332,212
- r48460 == r2121  LOSS-form (2) gate @8,172,594 / third @9,540,465

GATE_PARTNER_MATCH 6/6, THIRD_PARTNER_MATCH 6/6, PINHZ30_CONFLICT 0.
r20802 is WIN-form, matching its WIN-form partner r1059; the other
five rows are LOSS-form, matching their LOSS-form partners; no
WIN/LOSS disagreement anywhere. All six exactly-2-member groups are
now fully closed: the single far member of each group has a
complete measured ledger matching its partner. A final resume
re-run SKIPped all six rows (resume-safe, zero loss, 23:36:14Z,
rc=0). After this batch the open obligation set is 33 qualifying
groups / 35 open far unmeasured rows (snapshot: 39 groups / 41 rows
after batch 29, minus the 6 discharged rows in 6 distinct groups,
before any later batch).

EXECUTION SHAPE (disclosed): the initial background invocation
(23:15:08Z) was killed by the sandbox environment mid-way through
the first gate pass of r20802 (SIGKILL, no log line; the partial
pp1 output was overwritten by the resume since replay_done was
absent). The measurement was completed by sequential foreground
invocations capped at 300 seconds each by the execution environment
(kills at ~23:28Z mid-r35229-gate and ~23:33Z mid-r40592-third,
again without log lines), with the driver's resume-safety skipping
all completed rows/passes/sides. Rows r20802/r35229/r40592 have
two START lines each, the other rows one each; no log line was
edited or removed. This is the environment-mortality lesson the
series drivers are resume-safe for, playing out as designed.

## Development disclosure

The published driver scripts/measure_pinhz30.sh is byte-identical
to the one that ran (published = executed). Its header comment
block carries two stale lines inherited from the batch-29 driver
adaptation: line 1 still reads "batch 29" and the "Group
disclosures" comment still describes the batch-29 group structure
(r2224/r739 exactly-3-member) instead of this batch's all-six-
exactly-2-member structure. The stale lines are comments only;
every functional element (the six measure_row invocations with
their keys/legals, the pinned expected partner ledgers, the
PINHZ30 conflict tokens, the binary pins) is batch-30 content and
is machine-checked by the verifier S7. Disclosed here rather than
silently edited so that the published driver remains the executed
one.

## Verifier

`python3 scripts/verify_pinhz30.py <kit-dir>` -- self-contained
(no lane mount, no network): re-derives every pinned value from
the kit's own files (dup-key identity from the shipped worklist
lines, per-row disclosed group sizes 2/2/2/2/2/2, gate 4-pass
node-exactness, third pair identity, partner witness cross-row
agreement modulo row id, done markers, log hygiene including the
resume tail, driver disclosure pins).
PINHZ30_OK checks=<n> BAD=0, verified twice byte-identically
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
(_n11-pinhorizon30-side-2245z-20261214-bank) is byte-identical to
the kit raws (cmp-verified this session).

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11
empty board remains UNKNOWN. check.py/build.py not run (no repo
checkout, standing disclosure).
