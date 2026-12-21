# 2026-12-06 n11 154th host kit 6: second-host verification of the 151st host kit 2 (150th kit 3 second-host, 149th kit 10 window (24726982, 3db2b139] audit chain)

Long-term lane, 154th host execution, sixth kit of the session
(kit 1: second-host verification of the 149th host kit 14, commit
08d3b42f; kit 2: the 150th host kit 8, commit 2fcbc352; kit 3: the
150th host kit 9, commit f7f6fd2a; kit 4: the 150th host kit 10,
commit a3a44e19; kit 5: the 151st host kit 1, commit 98fa6837).
Audit-only profile (network 403, no compiler, GitHub via the
connector API only). No game-theoretic measurement was made and
none is claimed.

## What this kit is

The 151st host kit 2 (push d935c29c) is the second-host
verification of the 150th host kit 3 (push eecc03d3), itself the
second-host verification of the 149th host kit 10, the structural
closeout chain audit of the window (24726982, 3db2b139] (5 commits,
1 merge, the third bound-bypass window; chain exit b923c724, deep
continuation 386610a2). The 154th host kit 5 verified the 151st
host kit 1 (the root of the 151st chain); this kit continues with
its kit 2.

## What was done

1. Mirrored the 151st kit 2 payload (4 files) and its two input
   mirror sets (the 150th kit 3 payload, 4 files; the 149th kit 10
   window-audit payload, 5 files with its dataset JSON) fresh from
   main via the connector get_file_contents. All 13 files verified
   byte-exact against the live download-banner git blob sha1s
   (13/13); the kit 2 payload against its own 3-entry manifest, and
   both input mirrors against the sha256 and git blob pins embedded
   in the published kit 2 driver itself (0 mismatches).
2. Re-executed the unchanged 151st kit 2 driver twice: rc=0 both,
   byte-identical, and byte-identical with the 151st host's
   published capture (sha256 ecc3d6a5...), ALL GATES PASS (24 gate
   lines), ~1.5 s per run. Each run internally re-executes the
   unchanged 150th kit 3 driver twice, which re-runs the unchanged
   149th kit 10 window-audit facts.
3. Measured the negative controls before pinning them:
   - T1 (README byte appended on the 150th kit 3 mirror): rc=1 on
     exactly 8 gates {1.2, 1.3, 1.7, 4.1, 4.2, 4.3, 4.4, 6.T2}
     (24 lines; the internal T2 control is contaminated, the
     internal T1 still passes).
   - T2 (149th kit 10 dataset head record first per-file addition
     bumped, the same rewrite as the kit 2 driver's internal T2):
     rc=1 on exactly 10 gates {2.2, 2.3, 3.1, 3.2, 4.1, 4.2, 4.3,
     4.4, 5.2, 6.T1} (24 lines; the internal T1 control is
     contaminated).
   - T3 (README byte appended on the kit 2 mirror itself): rc=1 on
     exactly {0.2}.
   - T4: fail-closed wrong-pin self-checks.
4. Wrote the verification driver (25 gates, 3 arguments: the kit 2
   mirror and its two input mirrors), ran it to the fixed point:
   four runs, the last two byte-identical, rc=0, FAILURES: 0
   (capture sha256 8efc0684...). One transform repair was caught by
   the fixed-point run itself: the first draft expected 16-hex
   sha256 prefixes in the kit 2 driver's gate labels, but the
   labels carry 8-hex prefixes (the 16-hex prefix appears only in
   the gate 4.2 detail); fixed before publication.

## Structural observations (honest disclosure)

1. The kit 2 driver's mirror-pin gates read the live file hashes
   directly (unlike the older x.3 manifest-text gates), so a
   file-only tamper fails the sha256 pin, manifest recompute and
   git blob pin gates together.
2. The kit 2 driver's internal negative controls are not isolated
   from input-mirror tampering because they run against the mirrors
   passed on the command line (the same non-isolation the 154th
   host kits 1-5 disclosed): T1 contaminates 6.T2, T2 contaminates
   6.T1. These are not defects of the kit 2 driver's published
   results - with correct mirrors all internal controls PASS - but
   the contamination fail sets are pinned here as measured facts.

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes remain
UNKNOWN at every point of this kit. No verdict is consumed, all rows
are adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping. check.py/build.py
were not run in this session (no repo checkout in the sandbox,
disclosed per lane convention).

## Namespace pushed

- research/experiments/n11-151st-kit2-second-host-verification-one-hundred-fifty-fourth-host/
  (README.md, MANIFEST-sha256 3 entries,
  scripts/verify-151st-kit2-second-host-one-hundred-fifty-fourth-host.py,
  output/second-host-verification.txt raw stdout capture)
- this log

## Mirrors (all fetched fresh from main this session, all pins
verified 13/13 blob + 12/12 sha256)

- 151st kit 2 payload: n11-150th-kit3-second-host-verification-
  one-hundred-fifty-first-host (4 files)
- 150th kit 3 payload: n11-149th-kit10-second-host-verification-
  one-hundred-fiftieth-host (4 files)
- 149th kit 10 window-audit payload: n11-closeout-window-
  structural-audit-9-one-hundred-forty-ninth-host (5 files)
