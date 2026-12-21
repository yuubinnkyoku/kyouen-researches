# 2026-12-05 n11 134th host kit 2: third-host verification of the 125th kit 1

Long-term lane, 134th host execution, second kit. Audit-only host
profile (no compiler toolchain, no git binary, direct network 403,
node + python3 only, GitHub via the connector API). Kit 1 of this
session published the third-host re-execution of the 124th kit 4,
the sixth live re-collection, and the first independent
re-verification of the 133rd kit 3 (commit 8c539521). This kit
publishes the third-host verification of the 125th kit 1 (the
session closeout chain audit of the window (e8b07790, 334b38aa])
and the first independent re-verification of the 133rd host kit 4.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Parallel-lane collision and honest re-scoping

This session assembled a second-host verification of the 125th kit 1
(151-pin mirror build + two unchanged re-executions) in parallel
with the 133rd host, without knowledge of its in-flight kit 4. The
133rd host published its second-host verification first (commit
2e1cf9da, 17:02:56Z), before this session's kit was assembled. The
duplicate was not published: the already-completed work was
re-scoped additively as the third-host verification (the two runs
are byte-identical to both the 125th kit's published output and the
133rd host's published run captures), and the 133rd host kit 4
itself was independently re-verified here for the first time. This
is the same honest-additive-scoping pattern this session used for
kit 1 (v1 of that kit was also not published after a 133rd-host
collision).

## What was done

1. Mirror build from the pin list alone, pre-133rd-k4: 151/151
   files fetched via the connector and verified blob-sha1-exact on
   this host, before the 133rd host kit 4 existed.
2. Unchanged re-execution x2 (detached): both runs exit 0 and are
   byte-identical to the published output (md5
   607e038eaaa5f4c9b7a4e1816baafe16, 67 lines), to each other, and
   to the 133rd host's published run captures (sha256 12313e1e...
   both). Six byte-identical executions across three hosts.
   ~116 s and ~112 s wall per run on this profile.
3. 133rd host kit 4 fetch and verification: all published files
   fetched from main after its publication; MANIFEST-sha256 parsed
   (6 entries) and verified 6/6 sha256-exact; verifier script
   blob-sha1-verified (a581d746...). One transcription defect was
   caught and fixed during assembly: a first local copy of the
   133rd k4 verifier script dropped one "[" in the extract_pins
   regex (detected as a blob sha1/sha256 mismatch before any use);
   the copy was rebuilt from the fetched bytes and verified
   blob-exact.
4. 133rd k4 verifier re-run UNCHANGED on this host against this
   host's independently built mirror and runs: exit 0, FAILURES: 0,
   output byte-identical to its published output (sha256
   6b1fdeac...).
5. Kit verifier `verify-125k1-third-host.py` (offline,
   deterministic, layers [0]-[4] with negative controls) run twice:
   FAILURES: 0, byte-identical output.

## Observations

- The 125th k1 script has now produced six byte-identical
  executions across three independently operating hosts (125th,
  133rd, 134th), two of which built their mirrors from the pin
  list alone via the connector (the 133rd post-reset, this host
  pre-collision). The closeout chain audit of the window
  (e8b07790, 334b38aa] is now triple-host confirmed.
- The 133rd k4 verifier's output is host-independent (deterministic
  prints only), which makes its unchanged re-execution a strong
  cross-host check: it passes on a mirror built by a different host
  at a different time.
- Every second-host-verification item carried over by the 132nd
  host log is closed and now at least double-host confirmed where
  a third host has re-executed.

## Next

- Next closeout window: (82cd61b6, new HEAD] (131st measurement
  commits 0669f8dc/b97c0c6b, 132nd kit ad043942, K1701-K1709
  fast-lane commits, the 133rd session's kits 1-4, this session's
  kits 1-2). Heavy work, deferred to a later host.
- Measurement lane: rows 545-703 all resolved as third-impl scratch;
  gate confirmation requires a compiler (out of reach on this host
  profile); chain insertion belongs to the chain owner.

## Files

- `research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/`
  (README, output x4, scripts, MANIFEST-sha256)
- This log.
