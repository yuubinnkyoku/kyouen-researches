# 2026-12-12 n11 1155z addenda third-party xcheck 1210z

Session: independent 1210z long-lane session (scheduled task; user's
computer not reachable). Knowledge mount at session start (11:56Z) is
still the ~10:50Z snapshot: 20417 through r6890 (row 51/58, gate done,
third pair in flight), 20423 through r6920 with r6921 mid-escalation.
Live discharge work (r6894, r6896==r6951, r6921 completion,
LANE20417_DONE observation) is therefore impossible this session; the
mount never refreshed during the session.

## Narrative: duplicate detected pre-push, pivot to third-party xcheck

The session assembled (before seeing the 1155z publications) a livecheck
kit covering exactly the post-1050z gap: 20417 r6887/r6888/r6889 complete
rows (`LIVEXCHECK_OK=9 BAD=0` with the byte-identical published
livecheck.py, sha256 83516855...), r6890 complete-pending-marker (gate
4/4 `2 3558141 15000000`, third A/B pair-identical clean
`2 4033719 15000000`, `.third.done` absent at snapshot), and r6921
(15M 4/4 INDET form, 30M escalation pp1/pp2 node-identical
**result=1 @ 23,876,171** — WIN-form gate value), plus a node-ratio
band screening (r6887 1.1495, r6888 1.1411, r6889 1.1468, r6890 1.1337,
all inside [1.10, 1.21]).

The mandatory pre-push latest-main re-fetch (11:59Z) revealed the
parallel 1155z session had published the same scope two minutes earlier
(2c053d1f, 11:58:27Z, laneside addendum) plus the noderatio 18683
extension (a2994df4, 12:01:10Z). Per the 0730z/0840z protocol the
duplicate publication was abandoned; the session pivoted to
third-party verification of both 1155z publications. The session's own
independently-written partial-row script (check_inflight_1200z.py,
`INFLIGHTCHECK1200Z_OK=23 BAD=0`) is preserved as the X5
independent-implementation axis of the xcheck kit.

## Kit

`research/experiments/n11-1155z-addenda-thirdparty-xcheck-1210z-20261212/`
(32 files; fetch-back 32/32 git blob SHA byte-exact; pushed in 5 parts
after a read_file truncation incident, see Lessons).

## Result: XCHECK1210Z_OK=37 BAD=0 SKIP=1, exit 0, 2 runs byte-identical

Both 1155z publications confirmed in full, zero conflicts, zero defects
found in the published kits:

- **X1a** re-hash of all fetched published files vs their own MANIFESTs
  (15/15 laneside incl. README, 7/7 noderatio; one disclosed
  fetch-normalization case, see below).
- **X1b** the 136 input pins overlapping the 1050z kit are
  line-identical in both MANIFESTs; exactly 37 new input lines
  (lane20417=31, lane20423=6); zero 1050z-only lines.
- **X2 (core)** all **173/173** published input files byte-identical at
  git-blob-SHA level to this session's INDEPENDENT mount copies
  (71 lane20417 + 22 lane20423 + 80 partners across five earlier lanes:
  153rd-16901, 153rd-19749, 180th-18683, 181st-19299, 208th-16686).
  The repo -> publisher -> mount chain has zero drift, second-party
  confirmed.
- **X2bis** the 18683 CSV repo blob (1feda041...) equals the git blob of
  the CRLF reconstruction of the fetched text.
- **X3** the three pinned scripts byte-identical to their published pins
  (livecheck 83516855..., verifier 2d94819e..., analyzer 2677a457...);
  check_partial_1155z.py new (f3b6c251..., no prior pin, as disclosed).
- **X4** all five published scripts rerun twice each, every rerun
  byte-identical to the published transcripts: livecheck 9/0;
  check_partial 9/0; verifier mount mode (partners independently
  re-copied from the mount) body-identical, FINAL 35/0/4; verifier SC
  mode (SC inputs assembled from mount copies) body-identical,
  mount==SC; analyze_noderatio live NODERATIO1115Z_OK=5 BAD=0 (132
  rows, 131 pairs, mean 1.1490 sd 0.0151, 0 outside band);
  analyze_noderatio_18683 live+csv NODERATIO18683_OK=8 BAD=0
  (four-lane pooled n=188 mean 1.1542 sd 0.0162, 0 outside; 18683 n=57
  mean 1.1661 sd 0.0118 min 1.1420 max 1.2038).
- **X5** independent implementation agreement: check_inflight_1200z.py
  (written before seeing the 1155z kit) agrees field-by-field with the
  published check_partial_1155z.py output on all nine facts (r6890
  done/gate/key/third/marker-absence; r6921 15M-form/key/30M-WIN-form/
  in-flight). Two independent implementations, zero discrepancies.

## Fetch normalization incident (new technical lesson)

The GitHub connector's file fetch returned LF-normalized text for
`input/lane-rows-18683.csv` whose published blob is CRLF (repo git blob
1feda041..., 2540 bytes; fetched text 2481 bytes). A naive
sha256-of-fetched-text comparison produced a FALSE mismatch against the
publishing kit's MANIFEST pin; the git-blob-SHA comparison against the
CRLF reconstruction resolved it: the published bytes are intact and the
1155z pin is correct. This refines the 0950z-era observation that
fetches preserve CRLF: fetch fidelity is per-file and must be verified
at the blob level, not assumed. Future fetch-back protocols should
prefer git blob SHA (transport-faithful) over sha256-of-fetched-text
for any file that may contain CRLF.

## Push lessons (this session's transport incidents, disclosed)

1. **file_system.read_file truncates at ~45KB**: the first push_files
   attempt read a 167KB JSONL through it and silently transported only
   the first 4 files (commit 389d6413, message claimed the full kit).
   Detected immediately by get_commit fetch-back (the "push_files is
   only as true as the files array" lesson, now with a second failure
   mode). Fixed by splitting into 4 size-safe batches (~36KB JSONL
   each); final state 32/32 blob-exact across commits 389d6413 +
   3cb23819 + dd6830c6 + 15e941fe + fef0de2b.
2. file_system.read_file cannot read /tmp (workspace escape); batch
   files must live under /home/user.
3. get_file_contents dir listings can fail transiently right after a
   multi-part push; retry per-directory works.

## Pending for the next session (unchanged from 1155z, plus)

- A refreshed mount is the blocker for: 20417 completion observation
  (LANE20417_DONE + owner completion kit), record-only r6894 value
  (class-20418 r8248 pin), MUTUAL r6896==r6951 cross-lane check, r6921
  third pair at 30M (WIN-form candidate: gate pp1/pp2 result=1 @
  23,876,171), r6927/r6936/r6942 discharges, 19299 completion kit and
  11th census third-party verification once the owner publishes.
- The 1155z laneside kit's verifier PENDING set (FINAL 35/0/4) is the
  standing tool for those discharges; re-run it on a fresh mount.

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; result=1/2 rows are
adoption-pending scratch battery values; the r6921 30M result=1 is an
in-flight 2/4-passes gate observation pending pp3/pp4 and the third
pair; WIN/LOSS adjudication is chain-owner only; nodes are df-pn ledger
counts, not distances. check.py/build.py not run (no repo checkout;
n11-lane convention). Lanes read only; no driver launched.
