# n11 pin-horizon b31/b32/b33 third-party xcheck (0135z, 2026-12-16)

Independent third-party xcheck of the three most recent pin-horizon
forward-side kits published by the 2345z session, plus a claim audit
of the b31/b32/b33 claims and an independent recount (X5-lite) of the
post-batch-32 open obligation set that the batch-33 selection was
drawn from:

- batch 31 orphan-reclaim kit: `research/experiments/n11-pinhorizon31-side-2245z-20261214/`
  (claim ce36327d 2026-12-14T23:43:24Z, reclaim 9885d92b 2026-12-15T23:49:38Z)
- batch 32 kit: `research/experiments/n11-pinhorizon32-side-2345z-20261216/`
  (claim 93663278 2026-12-16T00:23:08Z)
- batch 33 kit: `research/experiments/n11-pinhorizon33-side-2345z-20261216/`
  (claim 6ad06487 2026-12-16T00:50:20Z; the kit landed on main at
  01:12Z while this xcheck was running, so the b33 transport/verifier/
  row-side layers were added as a same-session extension)

Continuation of the xcheck series: b23-b28 (0001z kit e961e1a539, 0021z
replication kit aa0bbe0b + 4cdd5ac9), b29/b30 (0105z kit). xcheck-only:
no claim, no measurement, no mount write. FINDINGS: 0 on b31/b32/b33.

## Layers and results (all machine-checked this session, 2x byte-identical, rc=0)

### b31/b32 (kits + claims)

- X0 transport + repo integrity (scripts/x0_blobcheck_b3132.py,
  output/x0blob-run1/2.log): all 201 kit files (b31 100 + b32 101)
  verified against the pinned GitHub directory listings (git blob SHA-1
  + byte size, evidence/listings.tsv). output/ raws are byte-exact
  against the append-only bank originals on the knowledge mount
  (_n11-pinhorizon31-side-2245z-20261214-bank /
  _n11-pinhorizon32-side-2345z-20261216-bank). The 48 empty .ppN.err
  files cannot transit the connector; each is verified size-0 with the
  git empty-blob SHA-1 constant e69de29bb2d1d6434b8b29ae775ad8c2e48c5391
  in the listing (0001z precedent). MANIFEST-sha256 pins re-verified for
  every file (MANIFEST self-excluded: 99/100 entries per kit).
  `X0BLOB3132_OK files=201 BAD=0 empty=48`.
- X1 published verifiers re-run (kit scripts verify_pinhz31.py /
  verify_pinhz32.py, self-contained, no mount/network):
  `PINHZ31_OK checks=456 BAD=0` and `PINHZ32_OK checks=456 BAD=0`, each
  twice, byte-identical, rc=0, stderr empty (output/x1ver31-run1/2.log,
  x1ver32-run1/2.log; the four 0-byte .err captures are empty by
  definition and not transitable, so not pushed). Matches the published
  disclosure values exactly.
- X2-FULL independent re-derivation (scripts/x2full_pinhz3132.py,
  output/x2full-run1/2.log): 631 checks BAD=0, zero kit-code import.
  Increment over the 0105z X2LITE: this session has the knowledge
  mount, so all 11 partner ledgers (r1735/r1519/r2244/r1452/r1347/
  r2135/r1345/r1512/r952/r1785/r1000) are RE-READ from the partner lane
  raws (primary sources) instead of trusting kit witnesses: gate 4/4
  node-exact on replay fields 4-8, third A/B pair-identical on fields
  1-8,10- (wallS excluded), WIN/LOSS form vs claim expectation,
  worklist dup groups by exact string key (b31 2/2/3/3/2/2, b32 all-2),
  input.csv/worklist-lines consistency, log hygiene with the disclosed
  resume shapes (b31 two-session interleave; b32 single-session
  4-invocation with exact SKIP/START/gate line expectations), cross-kit
  uniqueness (12 far rows distinct), claim-before-measure margins
  (b31 orig 58s, reclaim 38s, b32 20s).

### b33 (claim + kit, same-session extension)

- X3 claim-uniqueness audit (scripts/x3_audit_0110z.py,
  output/x3audit-run1/2.log; covers b31/b32/b33): claim index rebuilt
  from the pinned 0001z evidence (evidence/claims/claimmsgs-b23.json,
  33 claims / 181 far rows) plus the b31/b32/b33 claim texts and commit
  messages. `CLAIMAUDIT3132_OK checks=39 BAD=0 claims=34 far-rows=202
  dup-rows=10`: duplicate far-row claims are exactly the ten
  already-disclosed ones (F1 pair r19133/r52025, 1540z b2 vs 1545z "#2"
  six rows, 1545z "#2" vs 1600z b3 two rows); b29..b33 far rows are
  mutually disjoint; each b31/b32/b33 row is claimed exactly once;
  commit-message rows == claim-log rows for all three batches.
  (Self-caught during development: a naive 'claim' substring filter
  also matches inside 'reclaim'; fixed with a (?<!re)claim lookahead
  before the recorded runs.)
- X4 claim-before-measure blob audit (x3_audit checks A5/A6): the four
  claim files (b31 orig ff605a2c, b31 reclaim 6f0c2e43, b32 b2298bef,
  b33 7103d2c7) have git blob SHAs identical between the claim commit
  and current main; claim commit dates precede the START banners
  (23:43:24 < 23:44:22, 23:49:38 < 23:50:16, 00:23:08 < 00:23:28; the
  b33 claim 00:50:20Z precedes PINHZ33_START 00:51:33Z).
- X5-lite independent recount (scripts/x5lite_recount_0110z.py,
  output/x5lite-run2.log == x5lite-run3.log, 49 checks BAD=0): the
  post-batch-32 open obligation set re-derived from primary sources
  (own whole-mount marker walk + pinned probe worklist + partner lane
  raws; no kit code, no 2225z table input). See below.
- X0-b33 transport (scripts/x0blob_b33.py, output/x0blob33-run1/2.log):
  all 101 b33 kit files verified against the pinned listing
  (evidence/listings-b33.tsv, fetched from main at 01:12Z kit
  publication); output/ raws byte-exact against the flat bank original
  (_n11-pinhorizon33-side-2345z-20261216-bank, 79 files); the 24 empty
  .ppN.err files verified via the empty-blob constant; MANIFEST-sha256
  pins 100/100, MANIFEST set == listing set.
  `X0BLOB33_OK files=101 BAD=0 empty=0 manifest=100`.
- X1-b33 published verifier re-run (kit script verify_pinhz33.py,
  self-contained): `PINHZ33_OK checks=456 BAD=0`, twice,
  byte-identical, rc=0, stderr empty (output/x1ver33-run1/2.log).
  Matches the kit commit message disclosure exactly.
- X2-lite b33 independent re-derivation (scripts/x2lite_b33.py,
  output/x2lite33-run1/2.log): 112 checks BAD=0, zero kit-code import.
  Row-side raws re-parsed from the staged kit and checked against the
  claim pins AND the partner lane values already verified by X5-lite:
  gate 4/4 node-exact on fields 4-8 == gate.fields4-8 == claim for all
  six rows (r15727 @10,493,380 WIN-form, r22737 @10,603,748,
  r40233 @10,645,635, r20217 @10,679,198, r60914 @10,738,527 WIN-form,
  r20697 @10,890,331 LOSS-form); third A/B pair-identical (fields
  1-8,10-, wallS excluded) == partner witness == lane-pinned partner
  third modulo row id (12,677,765 / 12,458,404 / 12,634,108 /
  12,636,200 / 12,628,072 / 12,230,220); done/third.done markers;
  worklist-lines == pinned worklist (partner + row lines); input.csv
  format; measure.log resume shape exactly as disclosed (1 START banner
  00:51:33Z, 2 DONE banners, 54 lines, per-row START/gate/SKIP counts
  r15727 1/1/4, r22737 2/2/3, r40233 1/1/3, r20217 2/1/2, r60914 2/2/1,
  r20697 1/1/1 reflecting the three environment kills; no bad tokens).
  Every row reproduced its partner ledger node-exactly; no WIN/LOSS
  disagreement (PINHZ33_CONFLICT 0 confirmed independently).

## X5-lite: post-batch-32 open obligation set (re-derived)

Inputs (point-in-time ~01:00Z 2026-12-16, b33 measurement bank excluded
because batch 33 was still measuring at walk time): own marker walk
over all _n11* dirs -> 3,268 r<N>.done + 3,123 r<N>.third.done + 13
r<N>.esc.done marker files, 3,180 distinct marked rows (exactly the
b33 claim walk: b32 walk 3,262/3,117/13 + the 6 b32 completions;
freshness). Pinned verbatim in evidence/walk-all-0100z.txt and
evidence/partner-files-0100z.txt.

Result (machine-derived, matches the b32 session-log snapshot and the
b33 claim selection exactly):

- dup groups by exact string key: 3,597 (matches every prior snapshot)
- open groups (>=1 measured member + >=1 far unmeasured member,
  far = zero standard markers + probe_order > 544): 32 groups / 36 far
  rows (= the b32 session's pre-selection 38/42 minus the 6 discharged)
- strict same-cap partner criterion (resolving 4/4 gate and clean A/B
  third pair at the same cap, third not INDEF): 22 qualifying groups /
  23 open far rows -- 15 groups / 15 rows at partner cap 15M,
  7 groups / 8 rows at partner cap 30M; every 30M row is more expensive
  than every 15M row (min30 16,292,851 > max15 12,486,325)
- 10 exclusions, matching the disclosed set: eight cross-cap 15M/30M
  groups (partners r740, r1020, r1033, r1632, r1749, r1768, r2037,
  r2055), the r634 gate-only group, the r2026 INDEF-third group
- top-6 cheapest 15M rows == the batch-33 claim selection with exact
  node counts: r15727==r991 @10,493,380, r22737==r1611 @10,603,748,
  r40233==r2020 @10,645,635, r20217==r1614 @10,679,198,
  r60914==r1066 @10,738,527, r20697==r734 @10,890,331 (continuing
  directly above b32's max 10,439,018)
- the six b33 partner ledgers re-read from lane raws match the claim
  pins verbatim (gate fields 4-8; third fields 3-8,10-, wallS
  excluded); all six groups EXACTLY-2-MEMBER; all six far rows'
  worklist key/legal/s5 match the claim; all six serving classes
  (25359, 34848, 21857, 30541, 30564, 31065) UNSTAGED (no mount dir)

Remaining 15M qualifying rows after the b33 six (projected next
cheapest, for the next selecting session; re-derive before claiming):
r44301==r1037 @11,138,285, r15854==r1011 @11,337,927,
r48688==r1600 @11,526,355, r61005==r742 @11,566,423,
r9147==r1568 @11,579,026, r11142==r1787 @11,598,999,
r11371==r2234 @11,920,289, r37658==r1047 @12,465,228,
r17382==r1511 @12,486,325; then the 30M set (8 rows, 16.3M-24.7M).
(The b33 kit's own post-b33 snapshot of 16 qualifying groups / 17 rows
equals this 22/23 minus the 6 discharged, consistent. Subsequent
note: batch 34, claim d9f110ea 2026-12-16T01:25:06Z, claimed exactly
the first six of these rows -- r44301/r15854/r48688/r61005/r9147/
r11142 -- matching this projection.)

## Verifier defects found and fixed during development (disclosed)

All defects were in THIS xcheck's own first implementations, not in the
audited kits or claims; after the fixes the published derivations
reproduce exactly:

1. X5-lite run1 (output/x5lite-run1.log, 48 checks BAD=8): (a) the
   third-ledger verbatim comparison included field 9 (wallS); the
   claims' pinned third format is fields 3-8,10- with wallS excluded.
   (b) The 221st r989/r2026 60M battery's clean A/B third pair was
   counted as r2026's completing third, misclassifying the r2026
   group as cross-cap instead of INDEF-third. Fixed with the
   lane-certified third rule: a third pair counts only in a dir that
   also holds the partner's r<N>.third.done marker (battery dirs never
   hold it). r2026's lane thirds at 15M and 30M are both INDEF
   (runlimit:cap), so the group is INDEF-third exactly as disclosed.
2. X2-lite b33 pre-record runs: log-line token positions (timestamp
   prefix) and two miscounted expectations (54 log lines, r22737 SKIP
   count 3) fixed before the recorded byte-identical pair.

Protocol lessons for future verifiers (machine-demonstrated):

- Marker walks must match the standard forms ^r\d+\.done$ /
  ^r\d+\.third\.done$ / ^r\d+\.esc\.done$ exactly: the mount carries
  non-standard r*.done files (r6687.hostbin60m.done in two dirs,
  r6687.60m.done) that inflate a loose done count to 3,271 vs the
  correct 3,268.
- A same-cap partner criterion must be evaluated against the
  lane-certified third (third.done-bearing dir), or experimental
  battery pairs (e.g. the 221st 60M battery) flip the classification.

## Reproducibility

- scripts/x0_blobcheck_b3132.py, x2full_pinhz3132.py, x3_audit_0110z.py:
  need the staged kits + listings + mount (paths hardcoded as run).
- scripts/x0blob_b33.py, x2lite_b33.py: need staged/b33 + listings-b33.tsv
  + mount bank + the pinned worklist.
- scripts/x5lite_recount_0110z.py: needs the two point-in-time snapshots
  (regeneration commands in the script docstring) + mount + pinned
  worklist. The snapshots are pinned verbatim in evidence/ so the
  derivation is re-checkable without re-walking.

## Epistemic state (disclosed)

xcheck-only session: no claim, no measurement, no mount write, no
verdict consumption. All audited rows remain adoption-pending scratch;
WIN/LOSS adjudication is chain-owner-only. The X5-lite recount is an
accounting snapshot at ~01:00Z (the open set moves as lanes progress;
re-derive before claiming). check.py/build.py not run (no repo
checkout, standing disclosure). Standard 11x11 empty board remains
UNKNOWN.
