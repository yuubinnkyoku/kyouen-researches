# 2026-12-06 n11 154th host kit 5: second-host verification of the 151st host kit 1 (window (63976e47, 337bffb8] structural audit)

Long-term lane, 154th host execution, fifth kit of the session
(kit 1: second-host verification of the 149th host kit 14, commit
08d3b42f; kit 2: the 150th host kit 8, commit 2fcbc352; kit 3: the
150th host kit 9, commit f7f6fd2a; kit 4: the 150th host kit 10,
commit a3a44e19). Audit-only profile (network 403, no compiler,
GitHub via the connector API only). No game-theoretic measurement
was made and none is claimed.

## What this kit is

The 151st host kit 1 is the structural closeout chain audit of the
window (63976e47, 337bffb8]: 2 commits, fully linear (the first
linear window since the 149th host kit 7), a create-then-repair pair
in one namespace - 01d3d992 published the 150th host kit 2 payload
(the audit-10 window audit of (3db2b139, 63976e47]) with a truncated
driver blob (syntactically valid, functionally incomplete), and
337bffb8 repaired it by appending exactly the missing 508 lines
(byte-prefix preserved) plus an 18-line repair note to the session
log. The 151st host's kits 2-3 are second-host verifications of the
150th host kits 3-4. This kit re-verifies the root of the 151st
host's chain, which no host had second-host verified.

## What was done

1. Mirrored the 151st kit 1 payload (5 files: MANIFEST-sha256,
   README.md, scripts/closeout-window-structural-audit-11-one-
   hundred-fifty-first-host.py, output/structural-audit.txt,
   output/window-audit-data-151-kit1.json) and its session log
   fresh from main via the connector get_file_contents. All 5
   payload files verified byte-exact against the live
   download-banner git blob sha1s (5/5), the 3-entry manifest
   (README/driver/data; capture and MANIFEST are disclosed
   non-entries), and the session log re-pinned by sha256.
2. Re-executed the unchanged 151st kit 1 driver twice: rc=0 both,
   byte-identical, and byte-identical with the 151st host's
   published capture (sha256 e3c32803...), ALL GATES PASS (36 gate
   lines), ~0.06 s per run. The driver is fully self-contained (no
   arguments, no network; the collected window facts are embedded in
   the driver and cross-checked against the shipped data JSON in its
   gate 0.4), so the whole audit reproduces offline from the mirror
   alone.
3. Measured the negative controls before pinning them:
   - T1 (README byte appended on the mirror, run from the tampered
     copy): rc=1 on exactly {0.2} (the driver's own manifest
     check), 36 gate lines.
   - T2 (data JSON window aggregate adds_sum 3710 -> 3711): rc=1 on
     exactly {0.2, 0.3, 0.4} (manifest, pinned sha256 constant,
     shipped == embedded).
   - T2b (consistent data+manifest tamper, manifest re-pinned to
     the tampered JSON): rc=1 on exactly {0.3, 0.4} - the embedded
     DATA and the pinned constant close the net against a
     self-consistent rewrite.
   - T3: fail-closed wrong-pin self-checks.
4. Wrote the verification driver (19 gates, 2 arguments: the
   mirror and the session log), ran it to the fixed point: four
   runs, the last two byte-identical, rc=0, FAILURES: 0 (capture
   sha256 c278db4c...). One transform repair was caught by the
   fixed-point run itself: the first draft read window aggregates
   from the wrong JSON level (adds_sum/dels_sum live inside the
   "window" object and "merges" is a top-level list), crashed at
   gate 4.1, and was fixed before publication.

## Structural observations (honest disclosure)

1. The 151st kit 1 driver's fourteen internal negative controls
   (10.N1-10.N14) operate on the embedded DATA, not on command-line
   mirrors, so they are isolated from input tampering - unlike the
   second-host verification drivers' internal controls, whose
   command-line non-isolation the 154th host kits 1-4 disclosed.
   All fourteen PASS inside every live run of this kit.
2. The data JSON is triple-pinned (manifest sha256, pinned constant,
   embedded comparison); the README and driver are pinned by
   manifest sha256 plus this kit's own live git blob pins (gate
   1.4), so a consistent file+manifest tamper of those is still
   caught here.

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes remain
UNKNOWN at every point of this kit. No verdict is consumed, all rows
are adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping. check.py/build.py
were not run in this session (no repo checkout in the sandbox,
disclosed per lane convention).

## Namespace pushed

- research/experiments/n11-151st-kit1-second-host-verification-one-hundred-fifty-fourth-host/
  (README.md, MANIFEST-sha256 3 entries,
  scripts/verify-151st-kit1-second-host-one-hundred-fifty-fourth-host.py,
  output/second-host-verification.txt raw stdout capture)
- this log

## Mirrors (all fetched fresh from main this session, all pins
verified 5/5 blob + 3/3 sha256 + log sha256)

- 151st kit 1 payload: n11-closeout-window-structural-audit-11-
  one-hundred-fifty-first-host (5 files)
- session log: research/log/2026-12-06-n11-closeout-window-
  structural-audit-11-one-hundred-fifty-first-host.md
