# n11 pin-horizon 30M-side session log (0132z session, 2026-12-16)

Third-party session to the 2345z pin-horizon forward-side series.
While the 2345z continuation session was measuring batch 34 (claim
d9f110ea), this session (started 01:32Z) did the following.

## Work item 1: independent re-derivation + batch-34 claim cross-check

X5-protocol re-derivation of the open obligation set from primary
sources (pinned probe worklist sha256 202992f5..., 63,759 lines;
whole-mount marker walk with the batch-34 bank excluded because
batch 34 was measuring at walk time; partner raws re-read from
lane dirs; lane-certified thirds only). Result: X5POSTB33_OK
checks=51 BAD=0, two runs byte-identical.

- Walk: 3,274 standard r<N>.done + 3 r6687-variant .done files +
  3,129 third + 13 esc. Counting-convention note: the b34 claim's
  "3,277 done" is the same marker set with the 3 r6687 variants
  included (r6687 is already marked either way); disclosed so the
  walk arithmetic stays reconcilable across sessions.
- Open groups post-b33: 26 / 30 far rows; qualifying 16 groups /
  17 far rows (15M: 9g/9r, 30M: 7g/8r); exclusions 10 (8 cross-cap
  partners {740,1020,1033,1632,1749,1768,2037,2055}, r634
  gate-only, r2026 INDEF-third) -- the 0135z X5-lite snapshot minus
  batch 33's six closed groups.
- Batch-34 claim cross-check PASS: top-6 cheapest 15M rows == the
  b34 selection (r44301/r15854/r48688/r61005/r9147/r11142) with
  exact node counts; all six partner ledgers verbatim; all six far
  classes UNSTAGED.
- Cost ordering: every 30M row more expensive than every 15M row
  (min 16,292,851 > max 12,486,325).

## Work item 2: 30M-side claim (claim-before-measure)

research/log/2026-12-16-n11-pinhorizon-30m-side-claim-0132z.md
(commit 696fdf1d, commit timestamp 01:38:44Z, strictly before the
measurement driver's first invocation: the PINHZ30M_START banner
is 01:39:56Z -- claim-before-measure holds). Claimed the entire
remaining 30M side: 8 far rows / 7 groups
(r41097/r57155 == r1654 exactly-3-member, r48689 == r824, r57244
== r992, r31481 == r2067, r37333 == r732, r44392 == r2025,
r59388 == r1008). The three remaining 15M rows (r11371/r37658/
r17382) were explicitly left unclaimed for the sibling series.

Note: the kit README and verifier docstring initially carried a
"published 01:47Z" estimate; the actual claim commit timestamp is
01:38:44Z. Corrected in the same session (correction commit
below); the claim file itself never carried a timestamp and the
claim-before-measure ordering was never in question.

## Work item 3: 30M-side measurement (all 8 rows)

Driver: deterministic adaptation of the published batch-33 driver
(measure_pinhz33.sh sha256 7fbd76e9... re-fetched and byte-verified
against the kit MANIFEST before patching; new driver
scripts/measure_30m.sh sha256 1cdeb333...). Protocol identical:
gate 4 fresh-cold host_bin passes @30M node-exact on replay fields
4-8; third pinned third_impl.js A/B pair @30M node-identical on
fields 1-8,10- (wallS excluded); caps match partners (30M/30M);
fleet pins verified against the 230th lane copies.

Result: PINHZ30M_DONE (8 rows) at 02:21:43Z; final all-SKIP
re-run DONE 02:21:52Z rc=0. All 8 rows GATE_PARTNER_MATCH and
THIRD_PARTNER_MATCH, node-exact against the partner ledgers;
PINHZ30M_CONFLICT count 0. The 7 groups (including the
exactly-3-member r1654 group) are fully closed on the far side.
Execution shape: single session, one START banner (01:39:56Z),
sequential ~300s-capped foreground invocations, resume-safe
(kills mid gate of r57155/r48689/r57244/r31481/r37333, mid third
of r44392/r59388, one disclosed DEADLINE_STOP for r59388 at
02:15:10Z); per-row START/GATE/SKIP counts enforced by the
verifier.

## Work item 4: kit publication + verification

Kit: research/experiments/n11-pinhorizon-30m-side-0132z-20261216/
(135 files). Commits f17b381e (output, 107 files: measure.log +
8 rows x 13 raws + X5 re-derivation logs) and ce286cc8
(input/scripts/README/MANIFEST, 28 files). Self-contained verifier
scripts/verify_30m.py: PINHZ30M_OK checks=609 BAD=0, two runs
byte-identical. Fetch-back: 135/135 files verified by git blob
SHA against the published tree (directory-listing SHAs vs
locally computed {blob size\0content} sha1). Correction commit
(same session): README.md and scripts/verify_30m.py timestamp
estimate "01:47Z" -> actual claim commit timestamp 01:38:44Z,
MANIFEST-sha256 regenerated; verifier re-run green (609/609,
byte-identical) and fetch-back of the corrected tree re-verified.

## Parallel-run observations (disclosed)

- The 2345z session went silent mid-batch-34 (last push 01:31Z;
  its bank shows r44301/r15854 completed). The 0145z session
  claimed the batch-34 orphan reclaim at 02:12:45Z (536b151b) and
  is measuring it now.
- The 0145z session completed batch 35 (the 15M tail r11371/
  r37658/r17382, kit PINHZ35_OK, session log 2a761fc4) and
  respected this session's 30M-side claim.
- After the batch-34 reclaim completes, the same-cap qualifying
  open set of the 1530z pin-horizon forward-side series is fully
  discharged. The residual obligation classes are the 10 excluded
  groups: 8 cross-cap (partner gate and third at different caps),
  1 gate-only (r634), 1 INDEF-third (r2026). The next coordinator
  decision is how to discharge those (far-side measurement at the
  partner's other cap, third-side completion for r634/r2026, or a
  documented deferral).

## Epistemic state

Verdicts are NOT consumed; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2
values are per-row df-pn gate results, not board verdicts. The
standard 11x11 empty board remains UNKNOWN. check.py/build.py not
run (no repo checkout; lane convention, disclosed). Third-party
xcheck (X0-X5) of this kit by a later session is pending.
