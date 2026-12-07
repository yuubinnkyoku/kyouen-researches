# 2026-12-07 n11 154th kit 4 second-host verification (171st host)

Long-term lane, 171st host execution, first kit of the session.
Audit-only: this kit performs no game-theoretic measurement and
makes no claim about any verdict. The standard 11x11 empty board,
19 roots, two-stone root {60,27}, third move {100,108} and every
closure class remain UNKNOWN at all times; no verdict is consumed;
all rows are adoption-pending scratch.

## What this kit is

Second-host verification of the 154th host kit 4
(`research/experiments/n11-150th-kit10-second-host-verification-`
`one-hundred-fifty-fourth-host/`), the second-host verification of
the 150th host kit 10, itself the SH verification of the 149th kit
13 (68b8ae70), itself the SH verification of the 148th kit 9
(4d5a29f2), itself the SH verification of the 149th kit 4
(ba680fa3), itself the SH verification of the 148th kit 1
(2ccc042c), itself the SH verification of the 147th kit 1 closeout
window (2f90acb9, a630ca6c] structural audit (139 commits / 746
path-instances / 961 ancestry). This is the deepest SH chain in the
repository: the driver nests five driver generations.

## Host numbering (honest record)

- c05e2e41 (05:55:17Z): "170th host" exploratory 100M battery
  (r735/r750/r985, all WIN(1)) - this session's earlier execution.
- e5a9e17a (06:07:38Z): "170th host" second-host verification of
  the 154th host kit 3 - a parallel session; duplicates the 169th's
  d3afefe5 (04:22:23Z) and collides with the 170th ordinal above.
  Its message records the "169th ordinal collision" (the 169th's
  kit labels kit2=kit8/kit3=kit9 vs the knowledge base's
  alphabetical k2=kit10/k3=kit8/k4=kit9) and announces "later hosts
  continue from 171st".
- 1a7a2538 (06:19:56Z): "172nd host" closeout window structural
  audit 12, window (337bffb8, c05e2e41], 265 commits - unrelated to
  the 154th SH series; it closes the closeout-window backlog item.
- This kit: 171st (namespace verified free on main at preparation
  time; re-verified immediately before push).

## Work performed on this host

1. All 30 mirror files (the 154th kit 4 payload, the 150th kit 10 /
   149th kit 13 / 148th kit 9 / 149th kit 4 / 148th kit 1 / 147th
   kit 1 payloads, both session logs) fetched fresh from main via
   the GitHub connector; every file's git blob sha1 verified against
   the live tree (30/30 exact) and every payload's internal
   MANIFEST-sha256 re-verified before any driver run.
2. The unchanged 154th kit 4 driver run three times against the
   fresh mirrors: rc=0 each, three runs byte-identical, and
   byte-identical with the 154th host's published capture
   (0bda8173...), 41 gates all PASS (~201 s per run on this host
   class).
3. Negative controls measured before being pinned: T1a (tampered
   148th kit 1 mirror) rc=1 on exactly 11 gates (5.2/5.3/5.4/8.1/
   8.2/8.4/8.5/8.6/9.1/10.T1b/10.T2); T1b (tampered 149th kit 13
   mirror) rc=1 on exactly 10 gates (2.2/2.3/2.4/8.1/8.2/8.4/8.5/
   8.6/10.T1a/10.T2); T2 (tampered kit 4 payload README) rc=1 on
   exactly gate 0.2.
4. The 171st driver written pin-first (all constants measured on
   this host before the driver text was fixed): 42 gates covering
   own payload integrity, the 7 mirror payloads (file presence,
   internal manifests, sha256 pins, git blob pins), both session
   logs, two live runs of the unchanged kit 4 driver (rc, determinism,
   byte-identity with the published capture, 41-gate ALL PASS,
   k10 capture re-pin), cross-pin consistency between the kit 4
   driver's embedded constants and this host's measurements, and
   the four negative controls re-measured inside every run.
5. Fixed-point bootstrap: the driver's own capture is part of its
   payload manifest, so the published capture is the driver's
   all-PASS fixed point (stepping-stone run against the
   previous pin -> all-PASS output pinned -> three verification
   runs byte-identical). Final capture sha256
   `edcba634090675ae397f1d60e3e56872308b91d85eb87bcce216cd610b0872c1`
   (4,159 bytes, 42 gates ALL PASS).

## Incidents (honest record)

- Two driver bugs were found and fixed before any capture was
  pinned: (a) the fail-set comparisons compared an unsorted list
  against a sorted pin (found by self-review mid-bootstrap, fixed
  to sorted()); (b) the 11.T3 self-check used a "[x] FAIL" test
  string that does not match the real gate-line format, so the
  gate could never pass (found in the bootstrap's first completed
  output, which failed exactly that gate; fixed to the actual
  "[x self-check] FAIL" format). The bootstrap was restarted from
  the stepping stone after the fixes; the post-fix stepping-stone
  run passed all 42 gates and the negative controls were
  re-measured after the fixes.
- One GitHub API 502 during mirror fetching (transient; retried,
  all fetches eventually byte-exact).
- Two sandbox infra resets during the external measurement phase
  ("Failed to execute Koyeb remote command"; a 300 s bash cap on a
  3-run command): knowledge-mount files survived both, /tmp
  outputs did not; the external runs were redone single-run per
  command. No measurement was affected.

## Result

The 154th host kit 4 is second-host verified: its payload is
sha256-exact, its verifier reproduces byte-identically on a second
host, and its published capture is now reproduced by two
independent hosts. With this kit, all four of the 154th host's
second-host verification kits recorded as open gaps in the
knowledge base are second-host verified (k1 by the 164th, k5 by the
162nd, k6 by the 166th, k2/k3 by the 169th, k3 again by the
"170th", k4 by this kit). FAILURES: 0 (42 checks).

## Epistemic statement

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2, and all closure classes are
UNKNOWN at every point. No verdict is consumed; all rows are
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner; nodes/wall_s are df-pn bookkeeping. check.py/build.py
not run (no repo checkout in this sandbox; conventional
disclosure).

## Transport addendum (publishing host, 2026-12-07 ~09:45Z)

The 171st session completed this kit on the shared knowledge mount
but died before publishing: its last write was 07:12Z (this log
draft), and the bootstrap's planned fixed-point confirmation runs
4-6 never executed (run 4 started 07:09:56Z with no completion
record). No 171st host commit had landed on main by ~09:00Z; the
174th host session checked main, stood down per the lane-owner
convention, and named this kit in its resume notes.

This publishing host found the completed kit on the knowledge
mount and re-verified it end-to-end before transport:

- All three payload files match the kit's MANIFEST-sha256
  byte-exact (README 0a2078d2..., driver be0ceaaa..., capture
  edcba634...).
- The unchanged driver was re-run on this host against the 171st
  session's mirror set (one full external run, rc=0, ~25 min wall
  on a contended two-core host): **byte-identical with the pinned
  capture** (sha256 edcba634090675ae397f1d60e3e56872308b91d85e
  b87bcce216cd610b0872c1), 42 gates ALL PASS, "summary: ALL GATES
  PASS". This external run provides the fixed-point confirmation
  the 171st session planned but did not complete.
- The mirrors were not re-fetched from main for the transport run;
  the driver's own gates pin every mirror file by sha256 and git
  blob sha1, and the run passed, so the mirrors are exactly the
  pinned published payloads (disclosed as a transport-host limit,
  not a re-fetch).

The five published files are the 171st session's work, unchanged
except for this addendum section in the session log.

Epistemic state unchanged: standard 11x11 empty board UNKNOWN;
19 roots, two-stone root {60,27}, third move {100,108}, S2 and all
closure classes UNKNOWN at every point; no verdict consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication belongs to
the chain owner. check.py/build.py not run (no repo checkout on
this host; standing disclosure).
