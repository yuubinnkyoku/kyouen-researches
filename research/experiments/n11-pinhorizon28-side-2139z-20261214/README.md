# n11 pin-horizon forward side kit, batch 28 (2139z, 2026-12-14)

Twenty-eighth batch of the 1530z pin-horizon series (kits 2aa7bc5a
through batch 13 orphan-reclaim 31c54de6 + 1ee1bc095, batches 14-17
by the 1915z session, batch 18 + 20 by the 1930z session, batch 19 +
21 + 24 + 26 by the 2010z session, batch 22 + 23 + 25 by the 2050z
session, batch 27 by the 2115z session). Early discharge of six more
cheap future pin obligations, measured by the 2139z long-lane
session.

SELECTION BASIS (disclosed): the obligation set was RE-DERIVED this
session from primary sources. The knowledge-mount measurement ledger
was walked with the published dumper convention (r<N>.done +
r<N>.esc.done + r<N>.third.done, own walk 21:51:19-22:10:34Z,
bounded depth 4 over all 287 _n11* dirs: 3,232 r<N>.done + 3,087
r<N>.third.done + 12 r<N>.esc.done marker files, 3,144 distinct rows
with a done marker, 3,036 rows with both markers -- consistent with
the batch-26 claim's 3,132/3,027/3,024 snapshot plus the 12
batch-25/26 completions), then all duplicate-key groups of the
pinned probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608) were crossed against it: 3,597 dup groups (matching every
prior snapshot), 49 qualifying groups / 53 open far unmeasured rows
after excluding ALL claimed rows through batch 27 (batch 12-27
claims plus the 1530z side rows and batches 9/10/11). Cheapest six
rows by partner gate node count among groups whose only
complete-lane-ledger member (gate 4/4 node-exact AND third A/B
pair-identical at a common cap, re-verified from raw files this
session per partner: 4-pass gate agreement and third A/B pair
identity re-read from the lane outputs) is the partner and which
have far (non-host-era, row > 544) unmeasured members. Host-era rows
(<= 544) are excluded per the 1515z map convention. The six partner
gate node counts 6,609,146-7,087,749 continue directly above batch
27's maximum (6,551,305).

CONVERGENCE DISCLOSURE (two-context confirmation): this session's
independent re-derivation, run with only the batch-25/26 claim
exclusions (i.e. as of 21:58Z, before the batch-27 claim was
visible), selected exactly the six rows the 2115z session claimed
as batch 27 (r32003==r1865 @6,128,500 / r7552==r1839 @6,181,686 /
r16666==r726 @6,372,737 / r34027==r990 @6,416,397 /
r10856==r2241 @6,435,328 / r56434==r2131 @6,551,305), in the same
order; the six rows measured here are the next six after those.
This session's post-batch-27 open-set accounting (49 qualifying
groups / 53 open rows) also matches the batch-27 README's own
post-batch accounting exactly.

ACCOUNTING DISCLOSURE (strict same-cap partner criterion): nine
further groups with far members have a would-be partner whose gate
resolved @15M but whose third exists only @30M (cross-cap, e.g.
r740: gate `1 13844050 15000000` + third `1 16695205 30000000
pair-identical`, no common-cap raw pair), plus one group whose
partner's third is INDEF @30M (r2026). These 9 groups / 13 far rows
are excluded from the obligation count per the 1915z same-cap
partner convention and disclosed here; their partner gate node
counts (13.4M-14.9M) are all far above this batch's rows, so they
do not affect the cheapest-six selection either way.

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r11502 | r787 | 1224979098644791296:274877906946 | 386267 | 84 | 14462 | 10968 (153rd) |
| r18064 | r2209 | 1297071877054791680:9 | 49205 | 90 | 12225 | 1016 (172nd) |
| r8855 | r1663 | 1152925902653358081:274877907200 | 540317 | 80 | 33072 | 16008 (171st) |
| r40053 | r1728 | 1153484454560268290:544 | 125867 | 86 | 3586 | 6040 (173rd) |
| r31691 | r1905 | 1152921504606847024:544 | 435234 | 88 | 12723 | 14338 (205th) |
| r45102 | r994 | 1152921504607506432:8 | 801162 | 80 | 25837 | 25835 (156th) |

GROUP STRUCTURE (disclosed, enforced by the verifier S1): all six
dup groups are exactly-2-member, re-derived this session by exact
string key match on the pinned worklist. All six row classes
(14462/12225/33072/3586/12723/25837) are UNSTAGED (no mount
directory of any kind exists for any of them, machine-checked this
session), so these rows are genuine far-future lane obligations.

CLAIM-BEFORE-MEASURE (disclosed): claim commit `57bca96ae`
(research/log/2026-12-14-n11-pinhorizon28-side-claim-2139z.md)
published 22:15Z, strictly before PINHZ28_START 22:16:15Z (the
driver logs the START). The expected partner ledgers were re-read
this session from the lane outputs on the knowledge mount (4-pass
gate agreement + third A/B pair identity re-verified per partner
from raw files) and pinned verbatim in the claim.

## Result (PINHZ28_OK, 0 conflicts)

All six rows measured 22:16:15-22:27:06Z by the 2139z session and
every value reproduced the partner ledger node-exactly (gate 4/4
node-exact @15M on replay fields 4-8 + third A/B pair-identical
@15M on fields 1-8,10-, wallS excluded):

- r11502 == r787   LOSS-form (2) gate @6,609,146 / third @7,563,561
- r18064 == r2209  LOSS-form (2) gate @6,635,362 / third @7,589,102
- r8855  == r1663  LOSS-form (2) gate @6,689,386 / third @7,845,782
- r40053 == r1728  WIN-form (1)  gate @6,846,385 / third @7,975,398
- r31691 == r1905  LOSS-form (2) gate @6,917,441 / third @8,012,866
- r45102 == r994   WIN-form (1)  gate @7,087,749 / third @8,325,241

GATE_PARTNER_MATCH 6/6, THIRD_PARTNER_MATCH 6/6, PINHZ28_CONFLICT 0.
r40053 and r45102 are WIN-form, matching their WIN-form partners
r1728 and r994; the other four rows are LOSS-form, matching their
LOSS-form partners; no WIN/LOSS disagreement anywhere. A resume
re-run SKIPped all six rows (resume-safe, zero loss, 22:28:16Z,
rc=0). After this batch the re-derived open obligation set is 43
qualifying groups / 47 open far unmeasured rows (snapshot: this
session's ledger crossing at 49 groups / 53 rows, minus the 6
discharged rows in 6 distinct exactly-2-member groups, before any
later batch).

## Verifier

`python3 scripts/verify_pinhz28.py <kit-dir>` -- self-contained
(no lane mount, no network): re-derives every pinned value from
the kit's own files (dup-key identity from the shipped worklist
lines, gate 4-pass node-exactness, third pair identity, partner
witness cross-row agreement modulo row id, done markers, log
hygiene including the resume tail, driver disclosure pins).
PINHZ28_OK checks=<n> BAD=0, verified twice byte-identically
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
(_n11-pinhorizon28-side-2139z-20261214-bank) is byte-identical to
the kit raws (fetch-back verified).

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11
empty board remains UNKNOWN. check.py/build.py not run (no repo
checkout, standing disclosure).
