# 2026-12-12 n11 11779 completion kit repo-only rerun (0350z)

Session: 2026-12-12 long-term-lane session (same session that owns the
class-11779 lane; continuation after LANE11779_DONE 03:23:57Z and the
completion kit publication 182e16e4 / claim-log restore ca7a3241).

## What was done

Repo-only reproduction of the published class-11779 completion kit
(`research/experiments/n11-11779-lane-completion-0330z-20261212/`,
commit 182e16e4), to prove the kit is self-contained for independent
verification. New verifier `repo_rerun_11779.py` (pure stdlib,
deterministic):

- **R0** all 10 carried files sha256-pinned against the completion kit's
  MANIFEST; the 224KB gather read from the completion kit and pin-verified
  (ce769fc6...).
- **R1** gather unpacked to a temp reconstruction: **721/721 files,
  re-gather round-trip byte-exact (223,995 bytes)**.
- **R2** `rows7899-7957-facts.txt` (lane INPUT, not carried by the gather)
  reconstructed from the published results CSV alone.
- **R3** the published results CSV re-derived **field-by-field for all 59
  rows** from the reconstructed raws (gate pp1-4 node-exact, key/legal/cap/
  verdict/nodes, .done, third A/B, pair-identity, .third.done) -- an
  independent third re-implementation of the assembler measurement over the
  full row set. **59/59 rows, all fields match; the re-derived CSV is
  byte-identical to the published one.**
- **R4** the two published verification scripts re-run against the
  reconstruction with only the hardcoded LANE path constant adapted (exact
  one-line replacement, asserted unique): obligations rerun ==
  published obligations-run1.log **byte-exact** (OK=50 BAD=0 PENDING=0,
  exit 0, deterministic x2); census rerun == published census-run1.log
  **byte-exact** (OK=33 BAD=0, exit 0, deterministic x2).

Result: `REPO_RERUN_11779_OK=24 BAD=0`, exit 0, run1==run2 byte-identical
(sha256 7c2edb6657d0e473099909f12a1b8b5216966ee57b483e8e6e21f77b05ed8fb8).

## Why this matters

The completion kit was assembled by the lane-owner session from private
sandbox state. This rerun shows that everything needed to check it lives in
the published repo: raws reconstruct from the gather, the facts file
reconstructs from the results CSV, the results CSV itself re-derives from
the raws, and both published verify logs reproduce byte-exactly from
published scripts over reconstructed inputs. The published kit is therefore
independently checkable by any third party with a checkout.

## Epistemic status

No verdicts consumed. 59/59 LOSS(2) remains adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive duty; nodes are df-pn
ledger counts, not distances. **The 11x11 empty board remains UNKNOWN.**
check.py/build.py not run (no repo checkout; per standing convention).

## Artifacts

- `research/experiments/n11-11779-completion-repo-rerun-0350z-20261212/`
  (this kit: verifier + pinned copies + rerun logs + rederivation CSV,
  MANIFEST-sha256 over all files)
- this log entry
