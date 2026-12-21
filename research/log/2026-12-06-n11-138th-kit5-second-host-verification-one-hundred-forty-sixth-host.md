# 2026-12-06 n11 138th kit 5 second-host verification 146th host (kit 1)

Long-term lane, 146th host execution, first kit. Audit-only; no
measurement; standard 11x11 empty board UNKNOWN at all times; no
verdict consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.

## What was done

Second-host verification of the 138th host kit 5 (the 136th host
kit 3 second-host verification, itself the second-host verification
of the 132nd kit, the session-closeout chain audit of the window
(a4303bed, 82cd61b6], 38 commits / 808 path-instances). This was the
heaviest carry-over: the 132nd script embeds 257 git-blob pins and
re-executes a 130th->126th cascade (~2 min per run). The 143rd host
kits 4-7 had closed the 138th kits 1-4; this kit closes the 138th
kit 5. With it, all five 138th host kits have second-host coverage.

Live work on this host: the 4 published kit files re-fetched and
sha256-verified (4/4); the published verifier re-run unchanged twice
(rc=0, byte-identical, byte-identical to the published output); the
136th kit 3's 6 published files re-fetched and verified against its
own MANIFEST and the 138th verifier's PAYLOAD_SHA256 pins (6/6 both
ways, run1/run2 captures identical); the mirror rebuilt via the
connector (the 132nd kit's five files blob-verified 5/5, the 257
pinned paths re-fetched and verified 257/257 through the 132nd
script's own verify_pins, bad=0); the 136th kit 3 verifier re-run
unchanged twice with the mirror as repo root (~2 min each, rc=0,
byte-identical, byte-identical to its published output, so the
132nd cascade gains fresh byte-identical executions on a fourth
host); an independent live re-collection of all 38 window commits
(list_commits walk + one get_commit per commit, detail=stats,
perPage=100, ff13e50b in 5 pages) equal to the 138th verifier's
embedded LIVE_RECOL in every field (38/38 shas in order, 38/38
committer dates, 38/38 stats.additions, deletions after absent->0,
808/808 (path, additions) pairs in order incl. the raw-null,
author == committer dates 38/38); the five multi-page pagination
facts re-verified live at perPage=30 (24 page calls) and ff13e50b
at perPage=100 ([100, 100, 100, 100, 31]).

## Verified facts (all 38 gates PASS, driver 2 runs byte-identical)

- Payload integrity 4/4 sha256-exact.
- 138th verifier re-execution: rc=0 twice, byte-identical runs,
  byte-identical to the published output (sha256 2da02889...).
- 136th kit 3 payload 6/6 against its MANIFEST and the embedded
  PAYLOAD_SHA256 pins; run1/run2 captures identical.
- Mirror: 5/5 pins132 blob-exact, 257/257 script pins sha1-exact
  through the 132nd script's own verify_pins (live, bad=0).
- Live re-execution of the 136th kit 3 verifier: rc=0 twice,
  byte-identical, byte-identical to the published output (sha256
  5b558130...); every embedded gate re-PASSes on a third host.
- Live RECOL == embedded LIVE_RECOL in every field; window adds
  242176; addsSum == stats.additions 38/38; delsSum 27
  (7b30ae4a:24 + 712228f1:3); timestamps strictly increasing;
  first 92db738d, last 82cd61b6.
- Pagination: 18fda0e7 [30,12], e7f4e4c1 [30,22], e3afa497 [30,0]
  (empty-second-page quirk), be38d403 [30,30,7], ff13e50b
  [30 x 14, 11] = 431 files; perPage=100 ff13e50b [100 x 4, 31].
- Negative controls T1-T6 fail-closed (rc=1 each): bumped
  stats.additions, dropped path-instance, tampered payload pin,
  tampered pins132 mirror pin, tampered pagination list, filled
  raw-null.

## Environment lessons (recorded for future hosts)

- **The raw-URL fetcher (web open_url on raw.githubusercontent.com)
  is NOT byte-exact**: it strips trailing newlines and hard-wraps
  lines at 2000 characters. 203/241 mirror files fetched through it
  failed the git-blob-sha1 pin check (first mismatch exactly at the
  2000-char boundary). Mirror reconstruction must use the connector
  get_file_contents (byte-exact; proven by verify_pins bad=0).
- **A full environment reset can strike mid-session** (remote command
  failure, working tree wiped). The first complete verification pass
  was lost; every layer was rebuilt deterministically from main
  (payload re-fetch, 257-path mirror, fresh live re-collection
  identical in every field, fresh driver runs). Stage kit artifacts
  to the persistent knowledge mount as soon as they are created.
- get_commit pagination: a single perPage=100 page returns only the
  first 100 files; ff13e50b (431 files) needed 5 pages. The
  path-instance count (477 vs 808) caught the truncation.
- A background process started with plain `nohup ... &` is killed
  with the tool call (process group teardown, 0 bytes output).
  `setsid nohup ... < /dev/null &` detaches and survives across
  calls; poll via /proc cmdline walk (the polling shell's own
  cmdline matches the pattern, do not confuse it with the target).
- The first driver run failed its own gate 0.2: the driver's
  embedded published-output sha256 constant was mistyped (a dropped
  hex char). The published kit under verification was never at
  fault; the constant was corrected against the published MANIFEST
  bytes and the driver re-run clean.
- A `&&` chain that fails before the `setsid` segment silently
  prevents the background start; check the output file exists right
  after launching.

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 central-reply roots,
two-stone root {60,27}, third move {100,108}, S2, and all closure
classes (12643, 13758, 14103, 16513 included) are UNKNOWN at every
point of this kit. This kit audits session-chain integrity and
published arithmetic only; no measurement was made and no verdict
was consumed.

## Artifacts

- research/experiments/n11-138th-kit5-second-host-verification-one-hundred-forty-sixth-host/
  (README.md, MANIFEST-sha256, output/second-host-verification.txt,
  output/live-recol-146.json,
  scripts/verify-138th-kit5-second-host-one-hundred-forty-sixth-host.py)
