# 2026-12-06 n11 154th host kit 2: second-host verification of the 150th host kit 8

Long-term lane, 154th host execution, second kit of the session
(kit 1: second-host verification of the 149th host kit 14, commit
08d3b42f). Audit-only profile (network 403, no compiler, GitHub via
the connector API only). No game-theoretic measurement was made and
none is claimed.

## What this kit is

The 150th host kit 8 (commit 75407528) is the second-host
verification of the 149th host kit 11 (commit 509a8d22), itself the
second-host verification of the 148th host kit 7 (commit 7918a4fd),
itself the second-host verification of the 149th host kit 2 (commit
4055f2a9), itself the second-host verification of the 148th host kit
2 (commit 23801146), the structural closeout chain audit of the
window (a630ca6c, 451ff71a]. The 154th host kit 1 closed the
second-host gap for the 149th host kits 11-14; this kit starts on
the 150th host's own kits (its kits 9-10 remain open gaps).

## What was done

1. Mirrored the 150th kit 8 payload (4 files) and its four input
   mirror sets (the 149th kit 11 payload, 4 files; the 148th kit 7
   payload, 4 files; the 149th kit 2 payload, 5 files; the 148th kit
   2 payload, 5 files) fresh from main via the connector
   get_file_contents. All 22 files verified byte-exact against the
   kit 8 driver's embedded sha256 pins, the kit 8 driver's embedded
   git blob sha1 pins, and the live download-banner git blob sha1s
   (22/22, plus the kit 8 payload against its own 3-entry manifest).
   The local working tree was discarded once by an execution-
   environment reset mid-session; all 22 files were re-fetched and
   re-verified byte-identical (22/22 sha256, 22/22 git blob sha1),
   so every pin was confirmed against live main twice.
2. Re-executed the unchanged 150th kit 8 driver twice: rc=0 both,
   byte-identical, and byte-identical with the 150th host's
   published capture (sha256 78ffee1a...), ALL GATES PASS (28 gate
   lines), ~14 s per run. Each run internally re-executes the
   unchanged 149th kit 11 driver twice, which re-executes the
   unchanged 148th kit 7 driver twice, which re-runs the unchanged
   149th kit 2 driver twice, which re-runs the unchanged 148th kit 2
   driver twice.
3. Measured the negative controls before pinning them:
   - T1a (README byte appended on the 148th kit 7 mirror, an input
     of the kit 8 driver's internal kit 11 driver): the unchanged
     kit 8 driver rejects with rc=1 on exactly 10 gates {2.2, 2.4,
     5.1, 5.2, 5.4, 5.5, 5.6, 6.T1, 6.T1b, 6.T2}, all 28 gate lines
     printed, deterministic over repeated runs.
   - T1b (README byte appended on the 149th kit 11 mirror): rc=1 on
     exactly 9 gates {1.2, 1.4, 5.1, 5.2, 5.4, 5.5, 6.T1, 6.T1b,
     6.T3}.
   - T2 (README byte appended on the kit 8 mirror itself): rc=1 on
     exactly {0.2}.
   - T3: fail-closed wrong-pin self-checks.
4. Wrote the verification driver (34 gates), ran it to the fixed
   point: three runs byte-identical, rc=0, FAILURES: 0 (capture
   sha256 acff81e5...). One pre-publication fix during the fixed-
   point search: gate 7.2 originally checked that the 148th kit 7
   capture sha prefix appears in the kit 8 driver's stdout, but the
   kit 8 driver checks that fact against its internal run without
   printing it; the gate was changed to re-derive the fact directly
   (mirror capture sha256 == the pin, and the live run's 5.6 gate
   PASS line present).

## Structural observations (honest disclosure)

1. The kit 8 driver's gates x.3 ("sha256 pins") compare the mirror's
   MANIFEST text against the embedded pins rather than the live file
   hashes, so a file-only tamper passes x.3 (measured: T1a keeps 2.3,
   T1b keeps 1.3). The net is still closed: a file-only tamper fails
   the manifest-match gate x.2 and the git-blob gate x.4, and a
   consistent file+manifest tamper fails x.3 and x.4. This kit's own
   driver pins the live file hashes directly (gates 1.3-5.3).
2. The kit 8 driver's internal negative controls are not isolated
   from input-mirror tampering because they run against the mirrors
   passed on the command line (the same non-isolation the 154th host
   kit 1 disclosed for the 149th kit 14 driver): T1a contaminates
   6.T1/6.T1b/6.T2, T1b contaminates 6.T1/6.T1b and flips 6.T3 (its
   wrong-pin self-check reads the tampered kit 11 mirror). These are
   not defects of the kit 8 driver's published results - with
   correct mirrors all internal controls PASS - but the contamination
   fail sets are pinned here as measured facts.

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes remain
UNKNOWN at every point of this kit. No verdict is consumed, all rows
are adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping. check.py/build.py
were not run in this session (no repo checkout in the sandbox,
disclosed per lane convention).

## Namespace pushed

- research/experiments/n11-150th-kit8-second-host-verification-one-hundred-fifty-fourth-host/
  (README.md, MANIFEST-sha256 3 entries,
  scripts/verify-150th-kit8-second-host-one-hundred-fifty-fourth-host.py,
  output/second-host-verification.txt raw stdout capture)
- this log

## Mirrors (all fetched fresh from main this session, all pins
verified 22/22 twice)

- 150th kit 8 payload: n11-149th-kit11-second-host-verification-
  one-hundred-fiftieth-host (4 files)
- 149th kit 11 payload: n11-148th-kit7-second-host-verification-
  one-hundred-forty-ninth-host (4 files)
- 148th kit 7 payload: n11-149th-kit2-second-host-verification-
  one-hundred-forty-eighth-host (4 files)
- 149th kit 2 payload: n11-148th-kit2-second-host-verification-
  one-hundred-forty-ninth-host (5 files)
- 148th kit 2 payload: n11-147th-kit3-second-host-verification-
  one-hundred-forty-eighth-host (5 files)
