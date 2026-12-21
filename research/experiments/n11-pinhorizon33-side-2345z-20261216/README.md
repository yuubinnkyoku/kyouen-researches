# n11 pin-horizon forward side kit, batch 33 (2345z session, 2026-12-16)

Thirty-third batch of the 1530z pin-horizon series (kits 2aa7bc5a
through batch 13 orphan-reclaim 31c54de6 + 1ee1bc095, batches 14-17
by the 1915z session, batch 18 + 20 by the 1930z session, batch 19 +
21 + 24 + 26 by the 2010z session, batch 22 + 23 + 25 by the 2050z
session, batch 27 by the 2115z session, batch 28 by the 2139z
session, batches 29 + 30 by the 2245z session, batch 31
orphan-reclaim + batch 32 by the 2345z session). Early discharge of
six more cheap future pin obligations. Selected, claimed, measured
and published by the 2345z long-lane session as a same-session
continuation after its batch-31 orphan-reclaim and batch-32
completions (third continuation of this session, disclosed in the
batch-32 session log 9ebce8ad).

SELECTION BASIS (disclosed in the claim
research/log/2026-12-16-n11-pinhorizon33-side-claim-2345z.md,
commit 6ad0648721dac88ae779ae39baede501d8782668): whole-mount
re-derivation from primary sources this session (00:50-01:00Z
2026-12-16, bounded-depth walk over all 293 _n11* dirs: 3,268
r<N>.done + 3,123 r<N>.third.done + 13 r<N>.esc.done marker files
-- exactly the batch-32 claim walk (3,262/3,117/13 files) plus the
6 batch-32 completions, i.e. no new markers beyond this session's
own batch-32 bank: freshness), crossed against all duplicate-key
groups of the pinned probe worklist sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`
(63,759 lines, exact string key comparison per the 1731z
awk-precision erratum 83cf1608): 3,597 dup groups (matching every
prior snapshot); strict same-cap partner criterion (partner gate
and third at the same cap, third not INDEF) -> 22 qualifying
groups / 23 open far rows, exactly the batch-32 session-log
snapshot (22/23) now re-derived from primary sources. The 10
exclusions are unchanged (eight cross-cap 15M/30M groups, one
gate-only group r634, the r2026 INDEF-third group); seven further
groups qualify at partner cap 30M (8 far rows) and are all more
expensive than every 15M candidate. These six rows are the next
cheapest by partner gate node count: 10,493,380 / 10,603,748 /
10,645,635 / 10,679,198 / 10,738,527 / 10,890,331, continuing
directly above batch 32's maximum (10,439,018). This confirms the
batch-32 session-log projection (r15727==r991, r22737==r1611,
r40233==r2020, r20217==r1614, r60914==r1066, r20697==r734) from
primary sources.

ACCOUNTING DISCLOSURE (strict same-cap partner criterion): after
the batch-32 discharge the open obligation set was 22 qualifying
groups / 23 open far unmeasured rows (batch-32 session snapshot,
re-derived this session before selection); this batch discharges
six rows in six distinct groups, after which the set is 16
qualifying groups / 17 open far rows (before any later batch; to be
re-derived by the next selecting session per protocol).

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r15727 | r991 | 1152921504606982145:8 | 795081 | 88 | 25359 | 25835 (156th) |
| r22737 | r1611 | 1154047404513689604:85899345920 | 521085 | 86 | 34848 | 15453 (170th) |
| r40233 | r2020 | 1152921504875286532:16 | 704585 | 96 | 21857 | 22637 (210th) |
| r20217 | r1614 | 1153202979583557888:17825792 | 521270 | 78 | 30541 | 15453 (170th) |
| r60914 | r1066 | 1152921505143980032:1081344 | 903065 | 85 | 30564 | 30565 (160th) |
| r20697 | r734 | 1152921505160495105:32768 | 914090 | 88 | 31065 | 31600 (150th) |

GROUP STRUCTURE (disclosed, enforced by the verifier S1): all six
groups are EXACTLY-2-MEMBER (partner + one far unmeasured member
each; re-derived by exact string key match). All six row classes
(25359/34848/21857/30541/30564/31065) verified UNSTAGED at claim
time (no mount directory of any kind; machine-checked this
session). Host-era rows (<= 544) excluded per the 1515z map
convention (all six rows > 544). Far definition: zero standard
markers (no r<N>.done, r<N>.third.done or r<N>.esc.done anywhere
under _n11*) and probe_order > 544.

CLAIM-BEFORE-MEASURE (disclosed): claim commit
6ad0648721dac88ae779ae39baede501d8782668 published
2026-12-16T00:50Z
(research/log/2026-12-16-n11-pinhorizon33-side-claim-2345z.md),
strictly before the first measurement invocation was launched (the
driver logs PINHZ33_START 00:51:33Z as its own first log write; the
invocation was started after the claim push returned). The expected
partner ledgers were re-read from the lane outputs on the knowledge
mount and pinned verbatim in the claim (4-pass gate agreement +
third A/B pair identity re-verified per partner from the raw
files).

## Result (PINHZ33_OK, 0 conflicts)

All six rows measured (2026-12-16 00:51:33Z through 01:09:25Z,
single session) and every value reproduced the partner ledger
node-exactly (gate 4/4 node-exact @15M on replay fields 4-8 +
third A/B pair-identical @15M on fields 1-8,10-, wallS excluded):

- r15727 == r991   WIN-form (1)  gate @10,493,380 / third @12,677,765
- r22737 == r1611  LOSS-form (2) gate @10,603,748 / third @12,458,404
- r40233 == r2020  LOSS-form (2) gate @10,645,635 / third @12,634,108
- r20217 == r1614  LOSS-form (2) gate @10,679,198 / third @12,636,200
- r60914 == r1066  WIN-form (1)  gate @10,738,527 / third @12,628,072
- r20697 == r734   LOSS-form (2) gate @10,890,331 / third @12,230,220

GATE_PARTNER_MATCH 6/6, THIRD_PARTNER_MATCH 6/6, PINHZ33_CONFLICT 0.
r15727/r60914 are WIN-form matching their WIN-form partners;
r22737/r40233/r20217/r20697 are LOSS-form matching their LOSS-form
partners; no WIN/LOSS disagreement anywhere. All six
exactly-2-member groups are now fully closed: every far member has
a complete measured ledger matching its partner. A final resume
re-run SKIPped all six rows (resume-safe, zero loss, 01:09:30Z,
rc=0). After this batch the open obligation set is 16 qualifying
groups / 17 open far unmeasured rows (snapshot: 22 groups / 23
rows before this batch, minus the 6 discharged rows in 6 distinct
groups, before any later batch).

## Execution shape (disclosed)

Single session, one PINHZ33_START banner (2026-12-16 00:51:33Z).
The measurement ran as sequential single-threaded nice-19
foreground invocations capped at 300 seconds each by the execution
environment; three caps killed the driver without log lines (mid
third of r22737, right after the first START of r20217, and mid
third of r60914), and the resume-safe driver SKIPped completed
rows/passes/sides and re-aggregated completed gate passes on
resume (the 1215z/b30 environment-mortality lesson playing out as
designed). Rows r22737 and r60914 therefore have two START lines
and two gate aggregation lines each, r20217 two START lines and one
gate aggregation line (its first invocation died before any gate
pass completed), the other rows one each; no log line was edited
or removed. The verifier S6 enforces this shape exactly. No other
lane driver was running in this container.

## Verifier

`python3 scripts/verify_pinhz33.py <kit-dir>` -- self-contained
(no lane mount, no network): re-derives every pinned value from
the kit's own files (dup-key identity from the shipped worklist
lines, per-row disclosed group sizes 2/2/2/2/2/2, gate 4-pass
node-exactness, third pair identity, partner witness cross-row
agreement modulo row id, done markers, log hygiene including the
disclosed single-session multi-invocation resume shape with exact
START/gate-line/SKIP counts per row, and driver disclosure pins).
PINHZ33_OK checks=456 BAD=0, verified twice byte-identically
(stdout and stderr, stderr empty).

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all six rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only. result=1/2 are per-row df-pn gate results, not board
verdicts. Standard 11x11 empty board remains UNKNOWN. check.py /
build.py not run (no repo checkout; standing disclosure).
