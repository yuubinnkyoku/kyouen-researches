# 2026-12-13 n11 20417 completion xcheck + 20423 new rows (0800z third-party)

Session: 2026-12-13 ~08:00Z long-term-lane session (scheduled task;
user's computer not reachable). Role: third-party lanes-read-only
verification, concurrent with the ~07:55Z owner session (claim
`4fe3af7b`). Latest main at session start: c013749e (07:59:30Z); at
publication: afa52ec5 (08:29:23Z). Race check at publication time
found two concurrent publications that take priority for part of this
session's work, disclosed below. No driver launched; no verdict
consumed; 11x11 empty board UNKNOWN throughout.

Kit: `research/experiments/n11-20417-completion-xcheck-20423-newrows-thirdparty-0800z-20261213/`
(226 files + MANIFEST-sha256; every check run twice, byte-identical; input/partners re-pinned byte-identical from the 1155z kit, sha-verified).

## Race disclosure (priority assignments)

- The owner session published the **20417 completion record first**
  (`n11-20417-lane-completion-0815z-20261213`, commit `3451e4d4`,
  08:17:44Z). This session's independent 58-row assembly (started
  after LANE20417_DONE 08:14:46Z was observed) is therefore published
  as the **third-party cross-check** of that record, not as a
  competing completion claim. Cross-check result: **results CSV
  byte-identical** (sha256 2cd3dd12... both sides).
- The concurrent 0808z session published the **r6921 WIN-form
  livecheck first** (`...r6921-winform-livecheck-thirdparty-0808z...`,
  commit `3b747f49`, 08:09:56Z, 20/20). This session's r6921
  verifier (gate-side axes first run 08:02:58Z; full run ~08:10Z)
  is an independent second lineage; priority theirs, agreement
  complete (same values on every field).

## Results

1. **20417 completion record cross-checked**: independent assembler
   (adapted from the 19299 kit's, + third-key echo check) from live
   raws: BAD=0, 58/58, win=0 loss=58 indef=0, two-impl agree 58/58,
   zero escalations; results CSV byte-identical to the owner kit's;
   full livecheck LIVEXCHECK_OK=174 BAD=0.
2. **OB-c r6927==r6717 discharged node-exact** (landed 08:26:21Z;
   first third-party verification of this discharge): gate 2 @
   12,132,825 / third pair 2 @ 14,301,147 == pin; raw-record identity
   vs partner r6717 raws both identical. Obligation verifier:
   FINAL2041723LANESIDE_OK=40 BAD=0 PENDING=3 (OB-d r6936, OB-e
   r6942, MUTUAL r6951 in flight; 20423 28 rows remaining at freeze).
3. **r6921 WIN-form corroborated independently** (second lineage,
   10/10): gate 30M 4/4 result=1 @ 23,876,171; third pair result=1
   @ 28,293,332 pair-identical clean; 15M INDET both impls;
   node-ratio 1.1850 in band. Verdict NOT consumed;
   adoption-pending scratch; chain-owner adjudication only.
4. **MUTUAL r6896 -> r6951 pin created (r1717)**: gate 2 @ 5,905,403
   / third 2 @ 6,862,801 pair-identical (also in the owner record;
   verified here independently). **r6894==r8248 record-only pin
   created (r1717)**: gate 2 @ 7,381,639 / third 2 @ 8,632,350.
5. **20423 r6922-r6927 livechecked** (first verification): all
   LOSS(2), gate 4/4 node-exact, third pairs identical clean.
6. **Node-ratio v2**: 146 pairs, mean 1.1496 sd 0.0152, 0 outside
   [1.10, 1.21]; third==gate result on all 146 rows. The 1115z
   analyzer's A3 "all rows result=2" assertion is stale on r6921
   (BAD=1 on live mount; fork v2 with the stronger cross-impl
   agreement axis: NODERATIO0800Z_OK=6 BAD=0).
7. Fleet pins 4/4 re-verified on both lanes.

## Disclosure

- Assembler first-draft index bug in the NEW third-key echo check
  (ap[9]:ap[10] vs ap[8]:ap[9] after wall_s exclusion); caught by its
  own 58 BAD output, fixed pre-publication, no published output
  affected.
- livecheck.py (1155z pin) asserts result=2 and would mislabel r6921
  BAD; r6921 is covered by the dedicated WIN-form checker (same
  handling pattern as the 1155z session's check_partial for
  in-flight rows).

## Next candidates

1. 20423 completion (owner session): OB-d r6936==r6837, OB-e
   r6942==r914, MUTUAL r6951==r6896 discharges; LANE20423_DONE;
   owner completion kit + third-party xcheck (same pattern as this
   kit for 20417).
2. 11th census edition over the post-20423 measured set (census
   session's duty).
3. r6921 WIN-form row: chain-owner adjudication path (C++
   second-implementation scrutiny gate + adoption pillars).

Epistemic: 11x11 UNKNOWN; no verdict consumed; nodes are df-pn ledger
counts, not distances; check.py/build.py not run (no repo checkout;
n11-lane convention).

## Publication record

Kit published to main in 9 commits: ca7a702d (README+MANIFEST+scripts),
c7b7c621 / ad57732a (lane20417 raws), 9cf692c0 / c6c00841 (lane20423
raws), 38ee8e60 / b830b170 (partners re-pinned, sha-verified vs the
1155z kit), 59b016f9 (owner CSV + outputs + MANIFEST updated to 226
entries to match the README's partners claim). This log published as
research/log/2026-12-13-n11-20417-completion-xcheck-20423-newrows-0800z.md.
