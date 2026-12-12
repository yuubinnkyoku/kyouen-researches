# 2026-12-12 n11 1110z xcheck third-party rerun (1115z, third-party)

Session: 1050z long-lane third-party session, third block (after the
1050z laneside addendum kit 4d6f8226/e074f3a9 and the 19299 full
livecheck kit fe575a70). Kit assembled and published 11:08-11:14Z.

## Published

- Kit: `research/experiments/n11-1110z-xcheck-thirdparty-rerun-1115z-20261212/`
  (commit 0f81f4508d7d2e64756d200d2bb48f75c44e6f94, 158 files,
  **fetch-back 158/158 git blob SHA byte-exact**).
- This session log (separate commit, per the 0950z MANIFEST convention).

## What the kit adds

**Independent reproduction of the 1110z session's verification of the
1050z kit** (the reciprocal loop: the 1110z session verified our kit;
we now verify theirs). Every executable check of theirs reproduces:

- **R1** their kit MANIFEST rehash 6/6; their two transcripts
  byte-identical.
- **R2** their 146 blob-SHA pins recomputed against our local 1050z
  kit copy (itself fetch-back verified 146/146 at publish time):
  **146/146** — an end-to-end repo -> publisher -> this-kit transport
  check with zero drift.
- **R3** their verifier rerun, twice: exit 0 both, run1 == run2
  byte-identical including headers, body == their published
  transcripts modulo path echoes and X4. X4 (1015z<->1050z shared
  input identity, their 128/128) SKIPs here (no 1015z kit transported);
  corroborated transitively via R2 + the 1050z build-time provenance
  pins.
- **R4** their `1050z-exactpath-rerun.txt` is byte-identical (sha256
  3531aaa1...) to our published
  `verify-run-1050z-selfcontained-1.txt` — their full-path
  byte-identity claim reproduces exactly.
- FINAL **`XCHECKRERUN1115Z_OK=8 BAD=0`**, exit 0, deterministic.

Their substantive findings all stand: FINAL 35/0/4, OB-e r6884==r912
discharged with raw-record identity on both axes, and their X2
mid-flight fetch-race catch (pin-table mechanism) is sound.

## Session totals (1050z session, all three blocks)

1. 1050z laneside addendum kit (4d6f8226, 146 files) + log 3a728499 +
   cross-reference addendum e074f3a9.
2. 19299 full-lane livecheck kit (fe575a70, 471 files) + log 3f66c3f7:
   FULLLIVECHECK19299_OK=181 BAD=0, census 58x result=2, first
   all-58-rows livecheck by any party.
3. 1110z xcheck rerun kit (0f81f450, 158 files) + this log.

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; result=2 rows are
adoption-pending scratch battery values; WIN/LOSS adjudication is
chain-owner only; nodes are df-pn ledger counts, not distances.
check.py/build.py not run (no repo checkout; n11-lane convention). The
user's computer was not reachable (scheduled task run). No lane output
was read or written by the rerun checks; no driver was launched.
