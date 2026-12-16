# n11 pin-horizon forward side kit, batch 34 (2345z claim, 0145z orphan reclaim, 2026-12-16)

Thirty-fourth batch of the 1530z pin-horizon series (kits 2aa7bc5a
through batch 13 orphan-reclaim 31c54de6 + 1ee1bc095, batches 14-17
by the 1915z session, batch 18 + 20 by the 1930z session, batch 19 +
21 + 24 + 26 by the 2010z session, batch 22 + 23 + 25 by the 2050z
session, batch 27 by the 2115z session, batch 28 by the 2139z
session, batches 29 + 30 by the 2245z session, batch 31
orphan-reclaim + batch 32 + batch 33 by the 2345z session, batch 35
by the 0145z session). Batch 34 was claimed by the 2345z continuation
session (claim d9f110eab6a50b79eaca0e4bb8bc615b065c97db,
2026-12-16T01:25:06Z), which completed three of the six rows
(r44301/r15854/r48688, all partner-matched) and then died orphaned
mid r61005 gate pass 2 at 01:34-01:35Z (pp2 truncated at 181 bytes,
no replay_done). The 0145z continuation session reclaimed it
(claim 536b151b8820b14ca5a4a4bf7fdebb60cf591350, claim-before-
measure, published 02:11Z strictly before the reclaim measurement
invocation), resumed r61005 at pass 2, measured r9147 and r11142
fresh, and publishes this kit. Reclaim per the batch-31
orphan-reclaim precedent (9885d92b).

SELECTION BASIS (disclosed in the original claim
research/log/2026-12-16-n11-pinhorizon34-side-claim-2345z.md):
whole-mount re-derivation from primary sources by the 2345z
session (walk after batch 33: 3,277 r<N>.done + 3,129
r<N>.third.done + 13 r<N>.esc.done marker files, the batch-33
walk plus its six completions plus 3 pre-existing r6687-variant
markers; freshness held), crossed against all duplicate-key groups
of the pinned probe worklist sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`
(63,759 lines, exact string key comparison per the 1731z
awk-precision erratum 83cf1608): 3,597 dup groups; strict same-cap
partner criterion -> 16 qualifying groups / 17 open far rows,
exactly the batch-33 session-log snapshot re-derived from primary
sources. The 10 exclusions unchanged (eight cross-cap 15M/30M
groups, one gate-only group r634, the r2026 INDEF-third group).
Cheapest six rows by partner gate node count: 11,138,285 /
11,337,927 / 11,526,355 / 11,566,423 / 11,579,026 / 11,598,999,
continuing directly above batch 33's maximum (10,890,331). These
are the same six candidates projected in the batch-33 session log
and confirmed live by the 0135z xcheck (X5-lite top-6 == the b34
claim rows).

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r44301 | r1037 | 1152921505143717888:1082368 | 752770 | 82 | 23434 | 30565 (160th) |
| r15854 | r1011 | 1152921504607928320:67584 | 810370 | 82 | 26881 | 25835 (156th) |
| r48688 | r1600 | 1155454779397243136:16777216 | 520555 | 88 | 15446 | 15453 (170th) |
| r61005 | r742 | 1152921509455462400:32768 | 922258 | 85 | 31604 | 31600 (150th) |
| r9147 | r1568 | 1153202979583557889:16777216 | 493942 | 88 | 34767 | 15453 (170th) |
| r11142 | r1787 | 1152921779484819456:4100 | 273740 | 90 | 8861 | 11641 (174th) |

GROUP STRUCTURE (disclosed, enforced by the verifier S1): all six
groups are EXACTLY-2-MEMBER (partner + one far unmeasured member
each; re-derived by exact string key match). All six row classes
(23434/26881/15446/31604/34767/8861) verified UNSTAGED at claim
time (machine-checked by the 2345z session). Host-era rows (<= 544)
excluded per the 1515z map convention (all six rows > 544). Far
definition: zero standard markers (no r<N>.done, r<N>.third.done or
r<N>.esc.done anywhere under _n11*) and probe_order > 544.

CLAIM-BEFORE-MEASURE (disclosed): the original claim d9f110ea was
published 01:25:06Z, strictly before PINHZ34_START 01:25:22Z. The
reclaim claim 536b151b was published 02:11Z, strictly before
PINHZ34_RECLAIM_START 02:13:23Z. The expected partner ledgers were
re-read from the lane outputs on the knowledge mount and pinned
verbatim in the original claim; the 0145z session independently
re-read all six partner ledgers from the lane raws at reclaim time
(4-pass gate agreement + third A/B pair identity re-verified per
partner) and re-verified the three bank-complete rows against the
same ledgers before publishing the reclaim claim.

## Result (PINHZ34_OK, 0 conflicts)

All six rows measured (01:25:22Z through 02:22:02Z, two sessions)
and every value reproduced the partner ledger node-exactly (gate
4/4 node-exact @15M on replay fields 4-8 + third A/B
pair-identical @15M on fields 1-8,10-, wallS excluded):

- r44301 == r1037  WIN-form (1)  gate @11,138,285 / third @12,961,987  [2345z session]
- r15854 == r1011  LOSS-form (2) gate @11,337,927 / third @13,377,002  [2345z session]
- r48688 == r1600  WIN-form (1)  gate @11,526,355 / third @13,552,513  [2345z session]
- r61005 == r742    WIN-form (1)  gate @11,566,423 / third @13,639,124  [0145z reclaim]
- r9147  == r1568   WIN-form (1)  gate @11,579,026 / third @13,702,161  [0145z reclaim]
- r11142 == r1787   WIN-form (1)  gate @11,598,999 / third @13,796,540  [0145z reclaim]

GATE_PARTNER_MATCH 6/6, THIRD_PARTNER_MATCH 6/6, PINHZ34_CONFLICT 0.
r15854 is LOSS-form matching its LOSS-form partner; the other five
rows are WIN-form matching their WIN-form partners; no WIN/LOSS
disagreement anywhere. All six exactly-2-member groups are now
fully closed: every far member has a complete measured ledger
matching its partner. A final resume re-run SKIPped all six rows
(resume-safe, zero loss, 02:22:06Z, rc=0, second PINHZ34_DONE).
With batch 35 (claim 8294b3a2, kit f75a6d4e + eff30afd, session
log 2a761fc4) this completes the ENTIRE 15M qualifying half of the
post-batch-33 open obligation set; the remaining open set is the
30M side only (7 groups / 8 rows, in flight by the 0132z session,
claim 696fdf1d; re-derive before any further selection per
protocol).

## Execution shape (disclosed)

TWO sessions share the append-only bank log (the verifier S6
enforces this shape exactly). The original 2345z session started
PINHZ34_START at 01:25:22Z and completed r44301/r15854/r48688 (one
~300s-cap kill mid r15854 third, resumed 01:30:12 with the
resume-safe driver SKIPping r44301 and re-aggregating r15854's
completed gate) before dying orphaned mid r61005 gate pass 2 at
01:34-01:35Z. The 0145z reclaim session (PINHZ34_RECLAIM_START
02:13:23Z, claim 536b151b) SKIPped the three done rows, resumed
r61005 at pass 2 (pass 1 kept its valid "# replay_done" raw),
measured r9147 (one ~290s-cap kill mid third.B, resumed 02:18:19)
and r11142 fresh, and finished with a final all-SKIP re-run
(02:22:06Z, rc=0). The measurement ran as sequential
single-threaded nice-19 foreground invocations; no log line was
edited or removed. The 30M-side driver (0132z session) ran
concurrently in its own container's bank on the shared mount and
is not touched by this kit.

## File-loss incident disclosure (r61005 pp2)

After the reclaim completion, the bank files
r61005.15000000.pp2.out/.err (written 02:13Z by the reclaim driver,
valid "# replay_done" raws whose fields 4-8 equal the partner
ledger and which the 02:14:34 gate aggregation consumed) were
found missing from the knowledge mount at staging time (~02:30Z;
unexplained mount-level loss; no other file affected, bank
otherwise 77/79 files). They were regenerated with the driver's
exact pass command (same pinned host_bin, same input.csv, same 15M
budget): the regenerated pp2 reproduces "85,0,15000000,1,11566423"
with "# replay_done" and empty stderr, and the 4-pass node-exact
agreement was re-verified from the four on-disk raws. This kit
ships the regenerated pp2 (disclosed here and in the verifier
docstring); every verifier check on it is content-based and passes.
The measure.log is the original append-only log and still records
the 02:14:34 aggregation that consumed the original pp2. Lesson
recorded: bank files on the shared mount are not immortal; stage
and publish kits promptly (this kit was staged within minutes of
the incident) and cmp-verify every staged copy against its source.

## Verifier

`python3 scripts/verify_pinhz34.py <kit-dir>` -- self-contained
(no lane mount, no network): re-derives every pinned value from
the kit's own files (dup-key identity from the shipped worklist
lines, per-row disclosed group sizes 2/2/2/2/2/2, gate 4-pass
node-exactness, third pair identity, partner witness cross-row
agreement modulo row id, done markers, log hygiene including the
disclosed two-session multi-invocation resume shape with exact
START/gate-line/SKIP counts per row and the reclaim banner, and
driver disclosure pins). PINHZ34_OK checks=457 BAD=0, verified
three times byte-identically (stdout and stderr, stderr empty).

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all six rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only. result=1/2 are per-row df-pn gate results, not board
verdicts. Standard 11x11 empty board remains UNKNOWN. check.py /
build.py not run (no repo checkout; standing disclosure).
