# n11 134th host kit 2 (audit-only): third-host verification of the 125th kit 1

Experiment date: 2026-12-05. Long-term lane, 134th host execution, second
kit of the session (kit 1: third-host re-execution of the 124th kit 4,
sixth live re-collection, and first independent re-verification of the
133rd kit 3, commit 8c539521). Audit-only profile identical to hosts
104-133 (no compiler toolchain, no git binary, direct network 403,
node + python3 only, GitHub via the connector API). No measurements
were made in this kit and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

Third-host verification of the 125th host kit 1 (dir
`research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-fifth-host/`),
the 125th host's session closeout chain audit of the window
(e8b07790, 334b38aa] (the audit of the 124th host kit), plus the
first independent re-verification of the 133rd host kit 4 (the
second-host verification of the same 125th kit 1, commit 2e1cf9da).

Honest scoping note: this session started assembling a second-host
verification of the 125th kit 1 (mirror build + two unchanged
re-executions) in parallel with the 133rd host, without knowledge of
its in-flight kit 4. The 133rd host published its second-host
verification first (17:02:56Z). Rather than publish a duplicate,
this kit was re-scoped additively: the already-completed work
becomes the third-host verification (the runs are byte-identical to
both the published output and the 133rd host's published run
captures), and the 133rd host kit 4 itself is independently
re-verified here for the first time.

## Provenance disclosure

The 151-pin mirror was built on this host BEFORE the 133rd host kit
4 was published, fetched from main via the connector API strictly
from the 125th kit 1's published pin list (the reproduction path
the kit promises), and verified blob-sha1-exact (151/151) before any
check ran. The two unchanged re-executions of the 125th kit 1
script were run detached on this host (~2 min per run, ~116 s and
~112 s wall). The 133rd host kit 4's published files were fetched
from main after its publication and verified against its published
MANIFEST-sha256 on this host (6/6, plus blob-sha1 spot checks
against the connector-reported git blob sha1s). One transcription
defect was caught and fixed during assembly: a first local copy of
the 133rd k4 verifier script dropped one "[" in the extract_pins
regex (blob sha1 mismatch, detected by the sha256 check before any
use); the copy was rebuilt from the fetched bytes and verified
blob-exact (a581d746...).

## Layers

- **[0] Mirror pin checks**: the 151 git blob sha1 pins embedded in
  the 125th kit 1 script (the 124th kit's five published files and
  the 146 pins embedded in the 124th script, the 123rd kit's
  re-execution closure down to the 110th-host chains) verified
  blob-exact against the mirror root (151/151), on a mirror built
  independently of the 133rd host's post-reset rebuild.
- **[1] Published-file integrity**: the 125th kit 1's five published
  files (README, audit-logs, second-host-verification output,
  script, log) sha256-verified against this host's independently
  observed constants (identical to the constants embedded in the
  133rd k4 verifier, an independent cross-check); the script
  execution copy is byte-identical to the published copy (blob
  sha1 0a0bfde04c29..., no transcription).
- **[2] Unchanged re-execution, x2**: the 125th kit 1 script re-run
  UNCHANGED twice on this host (detached, ~2 min per run), both
  runs exiting 0 with stdout byte-identical to the published
  `output/second-host-verification.txt` (md5
  `607e038eaaa5f4c9b7a4e1816baafe16`, 67 lines), to each other, and
  to the 133rd host's published run captures (sha256
  `12313e1e...` both). This brings the script to six byte-identical
  executions across three hosts (the 125th host's two publication
  runs, the 133rd host's two, this host's two).
- **[3] First independent re-verification of the 133rd host kit 4**:
  its MANIFEST-sha256 is parsed (6 entries) and every listed file
  verified sha256-exact against the mirror (6/6); its verifier
  script is blob-sha1-verified (a581d746...); its published output
  (sha256 6b1fdeac...) and run captures (sha256 12313e1e... both)
  are verified; and the 133rd k4 verifier itself was re-run
  UNCHANGED on this host against this host's independently built
  mirror and runs: exit 0, FAILURES: 0, output byte-identical to
  its published output (sha256 6b1fdeac...).
- **[4] Negative controls**: tampered pin, tampered published byte,
  tampered MANIFEST token count and tampered 133rd-k4 output byte
  all break their checks; baseline guards intact.

## Result

FAILURES: 0 (verifier run twice, byte-identical output). The 125th
kit 1's closeout audit of the window (e8b07790, 334b38aa] (the 124th
host kit, and through it the 123rd/122nd/121st/118th-k6 chains) is
third-host confirmed, and the 133rd host kit 4's second-host
verification of the same kit is independently re-verified on a
second host.

## Files

- `scripts/verify-125k1-third-host.py` - the offline deterministic
  verifier (layers [0]-[4], FAILURES counter, UNKNOWN footer).
- `output/third-host-verification.txt` - its output on this host.
- `output/run1-unchanged-rerun.out`, `output/run2-unchanged-rerun.out`
  - retained stdout of the two unchanged 125th kit 1 re-executions.
- `output/133k4-verifier-unchanged-rerun.out` - retained stdout of
  the 133rd k4 verifier re-run unchanged on this host.
- `MANIFEST-sha256` - sha256 of every published file in this kit.
