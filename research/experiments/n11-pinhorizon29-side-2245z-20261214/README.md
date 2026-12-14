# n11 pin-horizon forward side kit, batch 29 (2245z, 2026-12-14)

Twenty-ninth batch of the 1530z pin-horizon series (kits 2aa7bc5a
through batch 13 orphan-reclaim 31c54de6 + 1ee1bc095, batches 14-17
by the 1915z session, batch 18 + 20 by the 1930z session, batch 19 +
21 + 24 + 26 by the 2010z session, batch 22 + 23 + 25 by the 2050z
session, batch 27 by the 2115z session, batch 28 by the 2139z
session). Early discharge of six more cheap future pin obligations,
measured by the 2245z long-lane session.

SELECTION BASIS (disclosed): the obligation set was RE-DERIVED this
session from primary sources. The knowledge-mount measurement ledger
was walked with the published dumper convention (r<N>.done +
r<N>.esc.done + r<N>.third.done, own walk 22:44-22:50Z, bounded
depth 4 over all 290 _n11* dirs, parallel-4: 3,244 r<N>.done +
3,099 r<N>.third.done + 13 r<N>.esc.done marker files, 3,156
distinct rows with a standard marker, 3,048 rows with both markers
-- exactly the batch-28 README snapshot 3,232/3,087/3,144/3,036
plus the 12 batch-27/28 completions), then all duplicate-key groups
of the pinned probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
63,759 lines, exact string key comparison per the 1731z
awk-precision erratum 83cf1608) were crossed against it: 3,597 dup
groups (matching every prior snapshot), 53 groups with a measured
member and far unmeasured members / 60 open far rows, of which 43
qualifying groups / 47 open far rows under the strict same-cap
partner criterion. Cheapest six rows by partner gate node count:
partner gate nodes 7,119,610 / 7,279,786 / 7,302,418 / 7,480,822,
continuing directly above batch 28's maximum (7,087,749).

ACCOUNTING DISCLOSURE (strict same-cap partner criterion,
re-counted this session and unchanged from the batch-28 README): the
10 exclusions are the nine cross-cap / gate-only groups (r634
gate-only @15M; r740/r1020/r1033/r1632/r1749/r1768/r2037/r2055 gate
@15M + third only @30M) plus the r2026 group whose partner's third
is INDEF @30M; 13 far rows. The seven further same-cap partners at
30M caps (r732/r824/r992/r1008/r1654/r2025/r2067) qualify but their
gate node counts (16.5M-26.9M @30M) are all far above this batch's
rows, so they do not affect the cheapest-six selection either way.

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r37537 | r2224 | 1153484454560268290:2129920 | 125701 | 84 | 3593 | 6203 (173rd) |
| r49758 | r2224 | 1153484454560268290:2129920 | 125701 | 84 | 3560 | 6203 (173rd) |
| r46165 | r739 | 1152921505160511488:32768 | 919203 | 82 | 31284 | 31600 (150th) |
| r46243 | r739 | 1152921505160511488:32768 | 919203 | 82 | 31587 | 31600 (150th) |
| r20928 | r1052 | 1152923772349583360:134217728 | 897016 | 88 | 31896 | 30565 (160th) |
| r3508 | r1183 | 1153484454560269313:70368744177664 | 116049 | 92 | 3392 | 34948 (163rd) |

GROUP STRUCTURE (disclosed, enforced by the verifier S1): the r2224
and r739 groups are EXACTLY-3-MEMBER (partner + two far unmeasured
members each); both far members of each group are discharged in this
one batch, closing both groups completely (b15 r718 / b19 r2260
precedent: members of the same dup group share the same expected
ledger, so closing a group now is strictly cheaper than leaving a
residual obligation). The r1052 and r1183 groups are
exactly-2-member. All groups re-derived this session by exact
string key match on the pinned worklist. All six row classes
(3593/3560/31284/31587/31896/3392) are UNSTAGED (no mount directory
of any kind exists for any of them, machine-checked this session),
so these rows are genuine far-future lane obligations.

CLAIM-BEFORE-MEASURE (disclosed): claim commit `593d2bd6`
(research/log/2026-12-14-n11-pinhorizon29-side-claim-2245z.md)
published 22:58:10Z, strictly before PINHZ29_START 22:58:42Z (the
driver logs the START; 32-second margin). The expected partner
ledgers were re-read this session from the lane outputs on the
knowledge mount (4-pass gate agreement + third A/B pair identity
re-verified per partner from raw files) and pinned verbatim in the
claim.

## Result (PINHZ29_OK, 0 conflicts)

All six rows measured 22:58:42-23:10:33Z by the 2245z session and
every value reproduced the partner ledger node-exactly (gate 4/4
node-exact @15M on replay fields 4-8 + third A/B pair-identical
@15M on fields 1-8,10-, wallS excluded):

- r37537 == r2224  LOSS-form (2) gate @7,119,610 / third @8,174,485
- r49758 == r2224  LOSS-form (2) gate @7,119,610 / third @8,174,485
- r46165 == r739   LOSS-form (2) gate @7,279,786 / third @8,404,629
- r46243 == r739   LOSS-form (2) gate @7,279,786 / third @8,404,629
- r20928 == r1052  WIN-form (1)  gate @7,302,418 / third @8,481,084
- r3508  == r1183  LOSS-form (2) gate @7,480,822 / third @8,781,343

GATE_PARTNER_MATCH 6/6, THIRD_PARTNER_MATCH 6/6, PINHZ29_CONFLICT 0.
r20928 is WIN-form, matching its WIN-form partner r1052; the other
five rows are LOSS-form, matching their LOSS-form partners; no
WIN/LOSS disagreement anywhere. A resume re-run SKIPped all six
rows (resume-safe, zero loss, 23:11:31Z, rc=0). After this batch the
re-derived open obligation set is 39 qualifying groups / 41 open
far unmeasured rows (snapshot: this session's ledger crossing at 43
groups / 47 rows, minus the 6 discharged rows in 4 distinct groups
(two exactly-3-member, two exactly-2-member), before any later
batch).

## Verifier

`python3 scripts/verify_pinhz29.py <kit-dir>` -- self-contained
(no lane mount, no network): re-derives every pinned value from
the kit's own files (dup-key identity from the shipped worklist
lines, per-row disclosed group sizes 3/3/3/3/2/2, gate 4-pass
node-exactness, third pair identity, partner witness cross-row
agreement modulo row id, done markers, log hygiene including the
resume tail, driver disclosure pins).
PINHZ29_OK checks=<n> BAD=0, verified twice byte-identically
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
(_n11-pinhorizon29-side-2245z-20261214-bank) is byte-identical to
the kit raws (cmp-verified this session).

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11
empty board remains UNKNOWN. check.py/build.py not run (no repo
checkout, standing disclosure).
