# n11 pin-horizon forward side kit, batch 35 (0145z session, 2026-12-16)

Thirty-fifth batch of the 1530z pin-horizon series (kits 2aa7bc5a
through batch 13 orphan-reclaim 31c54de6 + 1ee1bc095, batches 14-17
by the 1915z session, batch 18 + 20 by the 1930z session, batch 19 +
21 + 24 + 26 by the 2010z session, batch 22 + 23 + 25 by the 2050z
session, batch 27 by the 2115z session, batch 28 by the 2139z
session, batches 29 + 30 by the 2245z session, batch 31
orphan-reclaim + batch 32 + batch 33 by the 2345z session, batch 34
claimed by the 2345z continuation and measuring at claim time, the
30M side claimed by the 0132z session and measuring at claim time).
Early discharge of the ENTIRE remaining 15M tail: three future pin
obligations, selected, claimed, measured and published by the 0145z
long-lane session. These are exactly the three rows the 0132z
30M-side claim (commit 696fdf1d) explicitly left for the sibling
series' next 15M batch.

SELECTION BASIS (disclosed in the claim
research/log/2026-12-16-n11-pinhorizon35-side-claim-0145z.md,
commit 8294b3a28f662725d2aa034fe4d30c4e9b1c70cf): whole-mount
re-derivation from primary sources this session (X5R35 recount,
~01:43Z 2026-12-16, bounded-depth walk over all _n11* dirs with the
two in-flight banks -- batch-34 and 30M-side -- excluded:
6,419 files = 3,274 standard r<N>.done + 3 r6687-variant .done
(r6687.hostbin60m.done x2, r6687.60m.done x1; part of the marked
r6687 row since 2026-12-12) + 3,129 r<N>.third.done + 13
r<N>.esc.done; 3,186 distinct marked rows -- exactly the 0135z
xcheck walk (3,268/3,123/13 files, 3,180 rows) plus batch 33's six
completions, i.e. no new markers beyond the b33 bank: freshness),
crossed against all duplicate-key groups of the pinned probe
worklist sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`
(63,759 lines, exact string key comparison per the 1731z
awk-precision erratum 83cf1608): 3,597 dup groups (matching every
prior snapshot); strict same-cap partner criterion (partner gate
and third at the same cap, third not INDEF, lane-certified thirds
only) -> 16 qualifying groups / 17 open far rows (9 groups / 9 rows
at 15M, 7 groups / 8 rows at 30M), exactly the batch-33 session-log
snapshot (16/17) now re-derived from primary sources. The 10
exclusions are unchanged (eight cross-cap 15M/30M groups, one
gate-only group r634, the r2026 INDEF-third group). Subtracting the
two in-flight claims (batch 34's six rows, claim d9f110ea; the
30M-side eight rows, claim 696fdf1d; both machine-checked as
subsets of the qualifying set) leaves EXACTLY the three rows
claimed here. They are the cheapest unclaimed rows by partner gate
node count: 11,920,289 / 12,465,228 / 12,486,325, continuing
directly above batch 34's maximum (11,598,999). This confirms the
0135z xcheck projection (r11371==r2234, r37658==r1047,
r17382==r1511) from primary sources. X5R35: 32 checks BAD=0, two
runs byte-identical.

ACCOUNTING DISCLOSURE (strict same-cap partner criterion): after
the batch-33 discharge the open obligation set was 16 qualifying
groups / 17 open far unmeasured rows (batch-33 session snapshot,
re-derived this session before selection); batch 34 (in flight)
discharges six of them and this batch discharges the remaining
three 15M rows, after which the 15M side of the qualifying
obligation set is fully discharged and only the 30M side remains
(7 groups / 8 rows, in flight by the 0132z session; re-derive
before any further selection per protocol).

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r11371 | r2234 | 1153484454560333824:2129920 | 168401 | 96 | 11941 | 6203 (173rd) |
| r37658 | r1047 | 1152921504640401408:2170880 | 891783 | 81 | 29911 | 30565 (160th) |
| r17382 | r1511 | 5764607523042623488:33554434 | 251935 | 96 | 9435 | 14743 (169th) |

GROUP STRUCTURE (disclosed, enforced by the verifier S1): all three
groups are EXACTLY-2-MEMBER (partner + one far unmeasured member
each; re-derived by exact string key match). All three row classes
(11941/29911/9435) verified UNSTAGED at claim time (no mount
directory of any kind; machine-checked this session). Host-era rows
(<= 544) excluded per the 1515z map convention (all three rows >
544). Far definition: zero standard markers (no r<N>.done,
r<N>.third.done or r<N>.esc.done anywhere under _n11*) and
probe_order > 544.

CLAIM-BEFORE-MEASURE (disclosed): claim commit
8294b3a28f662725d2aa034fe4d30c4e9b1c70cf published
2026-12-16T01:46Z
(research/log/2026-12-16-n11-pinhorizon35-side-claim-0145z.md,
fetch-back blob-verified da14b2f7057e2695667ae913dd0d99aded60cfab),
strictly before the first measurement invocation was launched (the
driver logs PINHZ35_START 01:47:58Z as its own first log write; the
invocation was started after the claim push returned). The expected
partner ledgers were re-read from the lane outputs on the knowledge
mount and pinned verbatim in the claim (4-pass gate agreement +
third A/B pair identity re-verified per partner from the raw
files).

## Result (PINHZ35_OK, 0 conflicts)

All three rows measured (2026-12-16 01:47:58Z through 01:58:40Z,
single session) and every value reproduced the partner ledger
node-exactly (gate 4/4 node-exact @15M on replay fields 4-8 + third
A/B pair-identical @15M on fields 1-8,10-, wallS excluded):

- r11371 == r2234  LOSS-form (2) gate @11,920,289 / third @14,060,856
- r37658 == r1047  WIN-form (1)  gate @12,465,228 / third @14,549,285
- r17382 == r1511  LOSS-form (2) gate @12,486,325 / third @14,655,879

GATE_PARTNER_MATCH 3/3, THIRD_PARTNER_MATCH 3/3, PINHZ35_CONFLICT 0.
r37658 is WIN-form matching its WIN-form partner; r11371/r17382 are
LOSS-form matching their LOSS-form partners; no WIN/LOSS
disagreement anywhere. All three exactly-2-member groups are now
fully closed: every far member has a complete measured ledger
matching its partner. A final resume re-run SKIPped all three rows
(resume-safe, zero loss, 02:00:40Z, rc=0, second PINHZ35_DONE).
With batch 34's six rows this discharges all nine 15M qualifying
rows of the post-batch-33 open obligation set; the remaining open
set is the 30M side only (7 groups / 8 rows, in flight by the
0132z session).

## Execution shape (disclosed)

Single session, one PINHZ35_START banner (2026-12-16 01:47:58Z).
The measurement ran as sequential single-threaded nice-19
foreground invocations capped at ~290 seconds each by the execution
environment; two caps killed the driver without log lines (mid
gate of r37658, mid third of r17382), and the resume-safe driver
SKIPped completed rows/passes/sides and re-aggregated completed gate
passes on resume (the 1215z/b30 environment-mortality lesson
playing out as designed). Rows r37658 and r17382 therefore have two
START lines each; r17382 has two gate aggregation lines (its first
invocation completed the gate before the kill), r37658 one (its
first invocation died mid gate); no log line was edited or removed.
The verifier S6 enforces this shape exactly. No other lane driver
was running in this container (the batch-34 and 30M-side drivers
run in their own containers' banks on the shared mount; this
session's walk excluded both banks).

## Verifier

`python3 scripts/verify_pinhz35.py <kit-dir>` -- self-contained
(no lane mount, no network): re-derives every pinned value from
the kit's own files (dup-key identity from the shipped worklist
lines, per-row disclosed group sizes 2/2/2, gate 4-pass
node-exactness, third pair identity, partner witness cross-row
agreement modulo row id, done markers, log hygiene including the
disclosed single-session multi-invocation resume shape with exact
START/gate-line/SKIP counts per row, and driver disclosure pins).
PINHZ35_OK checks=242 BAD=0, verified twice byte-identically
(stdout and stderr, stderr empty).

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all three rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only. result=1/2 are per-row df-pn gate results, not board
verdicts. Standard 11x11 empty board remains UNKNOWN. check.py /
build.py not run (no repo checkout; standing disclosure).
