# Second-host verification of the 180th host kit 2 (class-31600 third-60M re-run, r724 / r730) (190th host, nominal at build time)

Independent second-host verification of
`research/experiments/n11-class31600-third-60m-r724-r730-one-hundred-eightieth-host/`
(the 180th host kit 2, 15 files). That kit re-ran the pinned
third_impl.js pair (A/B independent runs) at the 60M cap on
probe-worklist rows r724 / r730 (serving class 31600, segment
704-756), closing the 163rd host's third-cap backlog item: r724
third WIN(1) at 31,766,947 nodes and r730 third LOSS(2) at
31,233,637 nodes, both status clean, both in full two-implementation
agreement with the 150th-host battery gate verdicts. This kit
re-verifies its mirror pins, its unmodified driver reruns, its
capture convention, and re-derives its verdict-relevant claims from
the published raws with a parser written for this kit.
Verification-only: no measurement, no verdict consumption; the
standard 11x11 empty board remains UNKNOWN.

## What this host did (2026-12-07 ~13:0x-13:3xZ)

1. **Mirror fetch with zero manual transcription**: all 15 files of
   the 180th kit 2 were fetched from live main via the connector with
   per-file banner git blob sha1 verification during fetch; all 15
   sha256s recomputed locally match the kit's own MANIFEST-sha256
   pins (14/14) plus the MANIFEST file itself — end-to-end transport
   integrity, 15/15 git blob sha1 exact. All driver pins in this kit
   were generated programmatically from the fetched bytes.
2. **Unmodified 180th-driver reruns**: the mirrored
   `verify-third60m-180th.py` ran 3 times against the mirror: rc=0,
   byte-identical, md5 `a8cc6838d9e167b3c04526675166f46f`, stdout
   364 bytes.
3. **Capture convention verified**: the published
   `verify-gates-output.txt` (369 bytes) equals the rerun stdout
   plus exactly one trailing `rc=0` line — the same convention the
   188th and 189th hosts pinned.
4. **Independent re-derivation from the raws** (parser written for
   this kit): 4 third lines well-formed (15 fields, tagged fields
   parse); A/B pair node-identity on fields 1-8,10- (wallS
   excluded); verdicts/nodes/status/budget (r724 result=1
   nodes=31766947 clean; r730 result=2 nodes=31233637 clean; both
   < 60M); stronger pins than the published V1-V5 (field 7 proof
   counter, quads, ttOverwrites, memoPower pinned per row, wallS
   positive); two-implementation agreement with the 150th-host gate
   constants (r724 WIN(1) 26474935 @30M; r730 LOSS(2) 25735327
   @30M); err sidecars exactly the benign UNDICI-EHPA warning pair
   (pids 200/201/232/233) with no other content; and the summary
   document quotes exactly the 4 raw 60M lines plus the 2 30M
   reference lines.

## Audit findings (verdict-neutral, gate-strength disclosure)

1. **Summary-document gap, demonstrated live (T6)**: the published
   180th kit 2 driver never reads `output/third-60m-summary.txt` —
   the human-readable resolution document is ungated. With the
   summary's r724 nodes tampered (31766947→31766948) in a staged
   copy, the unmodified 180th driver still returns rc=0 (its V1-V5
   never touch the summary), while this kit's sha pins (1.x) and
   summary-consistency gate (3.7) fail exactly as designed. The
   published summary is in fact consistent (3.7 PASS on the
   pristine mirror); this kit closes the gap for future hosts.
2. **V4 is redundant with V3 by construction, machine-checked
   (3.8)**: the published driver's V4 compares A[5] against
   `gate_result` while V3 compares the same field against `result`,
   and its FACTS pin `result == gate_result` on both rows — so no
   data tamper can reach V4 without failing V3 first. This is
   defense in depth, not a weakness; the underlying agreement claim
   is TRUE and independently re-derived by gate 3.5. Gate 3.8
   machine-checks the `result == gate_result` structure in the
   mirrored driver source.
3. **Single-sided tampering is caught by the pair gate**: any
   tamper to one side of an A/B pair (T3) is caught by the
   published V2 (pair node-identity) before the verdict gates, and
   additionally by this kit's 3.3/3.5/3.7 — a verdict tamper cannot
   hide in one side, in the constants, or in the summary.

## Result

**ALL 18 GATES PASS** (`output/second-host-verification-190.txt`,
3 runs byte-identical, rc=0). The 180th kit 2's closure of the
163rd host's third-cap backlog item (r724 / r730 full
two-implementation agreement) is independently confirmed on a second
host, with the gate-strength findings recorded above.

## Verification kit

- `scripts/verify-180k2-second-host-190th.py <mirror-180k2-dir>`:
  18 gates, offline, fail-closed. The mirror dir must be fetched
  fresh from live main by the running host. 3 runs byte-identical,
  rc=0.
- Own negative controls (measured before this README was pinned;
  each fails-closed with exactly the pinned gate set): T1 (mirror
  README.md +1 byte, staged) fires {1.1, 1.2, 1.3}; T2 (mirror
  verify-gates-output.txt +1 byte) fires {1.1, 1.2, 1.3, 2.3}; T3
  (staged r724.third.A.60000000 result 1→2, single-sided) fires
  {1.1, 1.2, 1.3, 2.1, 3.2, 3.3, 3.5, 3.7} and the published driver
  fails at its V2; T4 (both sides tampered) fires {1.1, 1.2, 1.3,
  2.1, 3.3, 3.5, 3.7} and the published driver fails at its V3; T5
  (staged err sidecar error injection) fires {1.1, 1.2, 1.3, 2.1,
  3.6} and the published driver fails at its V5; T6 (staged summary
  nodes tamper, the demonstration control) fires {1.1, 1.2, 1.3,
  3.7} while the published driver passes rc=0 on the same tampered
  input. No published data was harmed; every tamper is
  in-memory/staged only.

## Honest limits

- The mirror pins were re-derived from live main at this session's
  fetch time; the git blob sha comparison verifies content
  integrity of the fetched text end-to-end but does not re-derive
  shas from a git checkout on this host (no repo clone; standing
  disclosure).
- This kit does not re-run the 60M third searches and does not
  re-execute third_impl.js; the A/B pair node-identity and the
  pinned constants are verified as published data, not as fresh
  measurements.
- An environment reset destroyed this host's first mirror fetch
  mid-session; the mirror was fetched again in full and re-verified
  15/15 blob-exact. An earlier suspected sha discrepancy on
  `output/r730.third.B.60000000.err` (…2d94 vs …2f94) was resolved
  as a transcription typo in the host's own working notes: the
  connector listing, the per-file banner, and the raw URL all
  agree with the locally recomputed `fce2ca82…2d94`.
- The 180th kit's own honest limits carry over unchanged.
- check.py/build.py not run on this host (no repo clone; standing
  disclosure).

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}: all closure classes (31600 included) remain
UNKNOWN at all times. No verdicts consumed; both rows remain
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner only. This kit performs no measurement; nodes/wall_s
figures in the verified kit's raws are df-pn bookkeeping owned by
its lane.
