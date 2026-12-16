# n11 pin-horizon forward side kit, batch 32 (2345z session, 2026-12-16)

Thirty-second batch of the 1530z pin-horizon series (kits 2aa7bc5a
through batch 13 orphan-reclaim 31c54de6 + 1ee1bc095, batches 14-17
by the 1915z session, batch 18 + 20 by the 1930z session, batch 19 +
21 + 24 + 26 by the 2010z session, batch 22 + 23 + 25 by the 2050z
session, batch 27 by the 2115z session, batch 28 by the 2139z
session, batches 29 + 30 by the 2245z session, batch 31 orphan-reclaim
by the 2345z session). Early discharge of six more cheap future pin
obligations. Selected, claimed, measured and published by the 2345z
long-lane session as a same-session continuation after its batch-31
orphan-reclaim completion (day-crossing into 2026-12-16 disclosed).

SELECTION BASIS (disclosed in the claim
research/log/2026-12-16-n11-pinhorizon32-side-claim-2345z.md,
commit 93663278): whole-mount re-derivation from primary sources
this session (00:05-00:20Z 2026-12-16, bounded-depth walk over all
293 _n11* dirs: 3,262 r<N>.done + 3,117 r<N>.third.done + 13
r<N>.esc.done marker files, 3,174 distinct rows, 3,066 with both
markers -- exactly the batch-29 claim 593d2bd6 walk (3,244/3,099/13
files) plus the 18 batch-29/30/31 completions, i.e. no new markers
since the batch-31 completion: freshness), crossed against all
duplicate-key groups of the pinned probe worklist sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`
(63,759 lines, exact string key comparison per the 1731z
awk-precision erratum 83cf1608): 3,597 dup groups (matching every
prior snapshot); 38 groups with a measured member and far
unmeasured members / 42 open far rows; strict same-cap partner
criterion (partner gate and third at the same cap, third not INDEF)
-> 28 qualifying groups / 29 open far rows, exactly the batch-31
session-log snapshot (28/29) now re-derived from primary sources.
The 10 exclusions are unchanged from the batch-29 claim (eight
cross-cap 15M/30M groups, one gate-only group r634, the r2026
INDEF-third group); seven further groups qualify at partner cap 30M
(8 far rows) and are all more expensive than every 15M candidate.
These six rows are the next cheapest by partner gate node count:
9,159,106 / 9,755,835 / 9,830,968 / 10,292,080 / 10,347,665 /
10,439,018, continuing directly above batch 31's maximum
(8,879,574). This confirms the 0105z X5-lite projection
(r44417==r2135, r7110==r1345, r13013==r1512, r54424==r952,
r10896==r1785, r15792==r1000) from primary sources.

ACCOUNTING DISCLOSURE (strict same-cap partner criterion): after
the batch-31 discharge the open obligation set was 28 qualifying
groups / 29 open far unmeasured rows (batch-31 session snapshot,
re-derived this session before selection); this batch discharges
six rows in six distinct groups, after which the set is 22
qualifying groups / 23 open far rows (before any later batch; to be
re-derived by the next selecting session per protocol).

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r44417 | r2135 | 1157425106381705216:268435456 | 719064 | 105 | 22239 | 23966 (215th) |
| r7110 | r1345 | 1152921779485806592:68719476736 | 257094 | 97 | 7212 | 34912 (166th) |
| r13013 | r1512 | 1441151880766947328:33554434 | 261123 | 88 | 7305 | 14743 (169th) |
| r54424 | r952 | 1152930369687781376:16 | 748920 | 94 | 23283 | 23482 (154th) |
| r10896 | r1785 | 1153484454560333824:4100 | 167996 | 90 | 5897 | 11641 (174th) |
| r15792 | r1000 | 1152921504623759360:8 | 809519 | 90 | 26226 | 25835 (156th) |

GROUP STRUCTURE (disclosed, enforced by the verifier S1): all six
groups are EXACTLY-2-MEMBER (partner + one far unmeasured member
each; re-derived by exact string key match). All six row classes
(22239/7212/7305/23283/5897/26226) verified UNSTAGED at claim time
(no mount directory of any kind; machine-checked this session).
Host-era rows (<= 544) excluded per the 1515z map convention (all
six rows > 544). Far definition: zero standard markers (no
r<N>.done, r<N>.third.done or r<N>.esc.done anywhere under _n11*)
and probe_order > 544.

CLAIM-BEFORE-MEASURE (disclosed): claim commit 93663278 published
2026-12-16T00:24Z (research/log/2026-12-16-n11-pinhorizon32-side-claim-2345z.md),
strictly before the first measurement invocation was launched (the
driver logs PINHZ32_START 00:23:28Z as its own first log write; the
invocation was started after the claim push returned). The expected
partner ledgers were re-read from the lane outputs on the knowledge
mount and pinned verbatim in the claim (4-pass gate agreement +
third A/B pair identity re-verified per partner from the raw
files).

## Result (PINHZ32_OK, 0 conflicts)

All six rows measured (2026-12-16 00:23:28Z through 00:41:01Z,
single session) and every value reproduced the partner ledger
node-exactly (gate 4/4 node-exact @15M on replay fields 4-8 +
third A/B pair-identical @15M on fields 1-8,10-, wallS excluded):

- r44417 == r2135  LOSS-form (2) gate @9,159,106 / third @10,963,445
- r7110  == r1345  WIN-form (1)  gate @9,755,835 / third @11,758,615
- r13013 == r1512  WIN-form (1)  gate @9,830,968 / third @11,631,366
- r54424 == r952   LOSS-form (2) gate @10,292,080 / third @11,554,865
- r10896 == r1785  WIN-form (1)  gate @10,347,665 / third @12,257,344
- r15792 == r1000  LOSS-form (2) gate @10,439,018 / third @12,247,437

GATE_PARTNER_MATCH 6/6, THIRD_PARTNER_MATCH 6/6, PINHZ32_CONFLICT 0.
r7110/r13013/r10896 are WIN-form matching their WIN-form partners;
r44417/r54424/r15792 are LOSS-form matching their LOSS-form
partners; no WIN/LOSS disagreement anywhere. All six
exactly-2-member groups are now fully closed: every far member has
a complete measured ledger matching its partner. A final resume
re-run SKIPped all six rows (resume-safe, zero loss, 00:41:23Z,
rc=0). After this batch the open obligation set is 22 qualifying
groups / 23 open far unmeasured rows (snapshot: 28 groups / 29 rows
before this batch, minus the 6 discharged rows in 6 distinct
groups, before any later batch).

## Execution shape (disclosed)

Single session, one PINHZ32_START banner (2026-12-16 00:23:28Z).
The measurement ran as sequential single-threaded nice-19
foreground invocations capped at 300 seconds each by the execution
environment; three caps killed the driver without log lines (mid
third.B of r7110, mid third of r54424, right after the first START
of r15792), and the resume-safe driver SKIPped completed
rows/passes/sides and re-aggregated completed gate passes on resume
(the 1215z/b30 environment-mortality lesson playing out as
designed). Rows r7110 and r54424 therefore have two START lines and
two gate aggregation lines each, r15792 two START lines and one
gate aggregation line (its first invocation died before any gate
pass completed), the other rows one each; no log line was edited
or removed. The verifier S6 enforces this shape exactly. No other
lane driver was running in this container.

PUBLICATION-TIME DISCLOSURE: after the measurement completed and
the claim was pushed, the publishing container was reset
mid-staging (a second environment-mortality event this session),
wiping its scratch copies. The measurement raws were never at
risk: the append-only bank lives on the knowledge mount
(_n11-pinhorizon32-side-2345z-20261216-bank) and is byte-identical
to output/ (cmp-verified at staging, again after the reset). The
kit was re-staged from persistent sources: output/ from the bank,
input/ witnesses byte-copied from the partner lane raws on the
mount, worklist lines from the pinned worklist, per-row input.csv
regenerated deterministically (the driver's printf format), and
scripts/measure_pinhz32.sh regenerated by the same deterministic
patch from the published batch-31 driver
(measure_pinhz31.sh, fetched from main, 8,814 bytes) that produced
the executed copy before the reset (both generations produce the
identical 8,516-byte file; the generation is deterministic and the
base is byte-pinned). The verifier ran only against the re-staged
kit.

## Verifier

`python3 scripts/verify_pinhz32.py <kit-dir>` -- self-contained
(no lane mount, no network): re-derives every pinned value from
the kit's own files (dup-key identity from the shipped worklist
lines, per-row disclosed group sizes 2/2/2/2/2/2, gate 4-pass
node-exactness, third pair identity, partner witness cross-row
agreement modulo row id, done markers, log hygiene including the
disclosed single-session multi-invocation resume shape with exact
START/gate-line/SKIP counts per row, and driver disclosure pins).
PINHZ32_OK checks=456 BAD=0, verified twice byte-identically
(stdout and stderr, stderr empty).

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all six rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only. result=1/2 are per-row df-pn gate results, not board
verdicts. Standard 11x11 empty board remains UNKNOWN. check.py /
build.py not run (no repo checkout; standing disclosure).
