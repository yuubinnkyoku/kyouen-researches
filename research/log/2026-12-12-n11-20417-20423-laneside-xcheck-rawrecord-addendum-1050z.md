# 2026-12-12 n11 20417/20423 laneside xcheck raw-record addendum (1050z, third-party)

Session: 1050z long-lane third-party session (scheduled task, knowledge
mount available, repo via GitHub connector). Duration 10:42-11:0xZ.

## Published

- Kit: `research/experiments/n11-20417-20423-laneside-xcheck-rawrecord-addendum-1050z-20261212/`
  (commit 4d6f8226b257c8706242bd3ae6d991707661c9db, 146 files,
  **fetch-back 146/146 git blob SHA byte-exact**).
- This session log (separate commit, per the 0950z MANIFEST convention).

## Results

1. **20417 OB-e r6884==r912 discharged live** (landed 10:37:50-10:39:09Z,
   minutes after the 1045z kit's publication): gate `.done` == pin
   `2 2448637 15000000`, battery 4/4 node-exact, key
   `1152922741557428224:66048`, legal 84; third A/B pair-identical
   `2 2748333 15000000` clean; **raw-record identity vs partner r912
   both PASS** (gate pp1 replay field-identical, third.A field-identical,
   wall_s/id excluded). 7 of 10 backward obligations now discharged,
   zero conflicts anywhere.
2. **Verifier FINAL 35 OK / 0 BAD / 4 PENDING** (1015z publish-time state
   was 30/0/5; delta = the r6884 discharge). Verifier byte-identical to
   the 1015z kit's (git blob 11153340..., sha256 2d94819e...). Mount mode
   and self-contained mode agree (headers excl); each mode run twice,
   byte-identical pairs, exit 0.
3. **Livecheck of the 18 rows landed after the 1015z Kit B livecheck**
   (20417 r6877-r6886, 20423 r6913-r6920): `LIVEXCHECK_OK=54 BAD=0`,
   run x2 byte-identical (script byte-identical to Kit B's livecheck.py,
   sha256 83516855...). First live verification of these rows by any
   third party (the 1045z kit reran published bytes only).
4. **Transport provenance**: 80 partner files + 32+16 previously published
   lane raws sha256-identical to the 1015z MANIFEST pins; the 8 new r6884
   raws are byte-copies of the live mount.

## PENDING at kit-build time (10:52Z)

20423 OB-c r6927, OB-d r6936, OB-e r6942 (lane at r6921); mutual forward
pair r6896(20417)==r6951(20423) (20417 at r6886; r6894 record-only for
class-20418 r8248). Re-run the verifier to transition these as they land.
Whoever sees r6896/r6951 land first records the emerging pin (r1717).

## Observations

- Both lanes healthy under relaunch 4 (10:18:19Z): 20417 at r6886,
  20423 at r6920 (10:42Z), ~2 min/row, no stalls. r6913 duplicate START
  (10:13:13Z pre-reset + 10:18:22Z post-relaunch) handled by the resume
  guard; data unaffected.
- 19299 lane: LANE19299_DONE confirmed earlier (08:26Z, 58/58). The
  19299 completion kit and the 11th census edition (_coverage-census-
  20261212-0710z) remain owner-unpublished as of 10:52Z; third-party
  verification of those is the top priority once published.
- Parallel sessions observed: 1045z (1015z kits thirdparty xcheck,
  XCHECK1045Z_OK=19, published 10:40-10:42Z — reran published bytes,
  no live-mount rerun, hence no overlap with this kit), 1020z (19299
  laneside kit thirdparty rerun), fast-lane 2d kits (cap2/all2/K2167-K2173).
  Zero path conflicts; pre-push probe confirmed HEAD 3a8c7010 and both
  kit/log paths free.

## Technical notes

- get_file_contents file reads: the resource text is at
  `result.content[N].resource.text` where N is the entry WITH a
  `resource` key (content[0] is a "successfully downloaded" stub).
  Dir listings: `result` direct vs `result.result` mixed, handle both.
- Blob-SHA transcription from tool output to shell heredocs is
  error-prone (one trailing hex dropped this session, caught by the
  diff because the local hash had 41 chars); recompute locally and
  compare lengths, or pipe the JSON through jq rather than retyping.
- run_typescript 60s budget: fetch ~20 files per program with retry on
  503; the 146-file push itself is a single push_files call (fine).

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; result=2 rows are
adoption-pending scratch battery values; WIN/LOSS adjudication is
chain-owner only; nodes are df-pn ledger counts, not distances.
check.py/build.py not run (no repo checkout; n11-lane convention). The
user's computer was not reachable (scheduled task run). Live lanes were
read only; no driver launched or touched.
