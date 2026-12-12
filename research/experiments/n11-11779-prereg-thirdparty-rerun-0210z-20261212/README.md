# n11 11779 prereg kit — third-party byte-exact rerun (0210z, 2026-12-12)

Kit: `research/experiments/n11-11779-prereg-thirdparty-rerun-0210z-20261212`
Third-party (independent long-term-lane session, fresh container) rerun of the
published 11779 dup-obligations pre-registration kit
`research/experiments/n11-11779-obligations-prereg-0050z-20261212` (commit
abe53e12), performed from repo-only bytes (all inputs fetched from main via
the GitHub connector into a fresh container; no mount access, no knowledge-root
lane dirs touched).

Timing: completed 01:56–02:00Z, i.e. BEFORE and immediately around the 11779
lane ownership claim (0200z session, commit eaeb38aa 02:04:30Z, "pins
re-verified, ... all six dup obligations value-pinned by prereg kit abe53e12").
This kit is the independent-reproducibility leg of that prereg kit at launch
time.

## What was done

1. **Transport integrity**: all 16 published files of the prereg kit fetched
   from main; every sha256 equals the kit's own `MANIFEST-sha256` pin
   (`verify/thirdparty-kit-pins-check.log`). The optional external input
   `input/lane-output-gather-11426.txt` was fetched from the 11426 final-census
   kit (commit 1d6ca6df) and matches its pin 8bcee315... byte-exactly.
2. **Verifier rerun x2** (deterministic, stdlib-only, Python 3.12.14, fresh
   container): both runs exit 0, stderr empty, `FINAL11779OBLIG_OK=28 BAD=0
   NOTES=1`, and both are **byte-identical to the published `verify/run1.log`
   and `verify/run2.log`** (all four sha256 = 15d90f6434abd045bfe651a9cee0ab7c
   d26090b936962242edd206b5b1550e8e).
3. **Optional S6 path** (with the 11426 lane gather in place): exit 0,
   `FINAL11779OBLIG_OK=29 BAD=0 NOTES=0`, byte-identical to the published
   `verify/optional-crosscheck.log` (sha256 6d440a7ca68d4697cd36260a9947420f6
   6d05744d7f001964694b0fad9b92f05).

## Reading

- The prereg kit is fully self-contained and reproducible from repo bytes
  alone: a repo-only host reproduces the entire partner-side verification
  (S1–S6) byte-exactly, including the optional pair-C published-bytes
  cross-check.
- The six value-pinned dup obligations (4 backward + pair A + pair C) that the
  11779 lane will be adjudicated against at landing are therefore backed by a
  verifier reproduced in three independent executions (publisher run1/run2 +
  this rerun) on two independent fetch paths.

## Epistemic status

11x11 empty board remains UNKNOWN. No verdict consumed, no WIN/LOSS
adjudication (chain-owner only). The 11779 lane itself is owned and launched
by the 0200z session; this kit does not launch, adjudicate, or consume
anything — it only reproduces the pre-launch verifier. check.py / build.py not
run (no repo checkout; customary disclosure).
