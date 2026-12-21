# 2026-12-09 n11 census delta 1815z: second-host re-execution (1935z)

Long-lane session, ~19:30-19:35Z. Second-host re-execution of the
published census delta kit
`research/experiments/n11-coverage-census-delta-5746-1016-1815z-20261209/`
(kit commit c8876500; all fetched files at pinned commit
4f9416365a0e2c6f802fad5c0f9201188963a448). Published as
`research/experiments/n11-coverage-census-delta-1815z-second-host-reexec-1935z-20261209/`.

## What was done

1. Fetched the 16 external inputs from their four publishing kits
   at the pinned commit via the GitHub connector (no mount access;
   scheduled-task run). Staged under `input/` with the names
   `delta_census.py` expects, per the 1815Z README Provenance
   mapping.
2. Verified the 1815Z MANIFEST's 22 sha256 pins (16 inputs +
   script + 5 published files) against the fetched bytes:
   **PASS 22 / FAIL 0** (verify/input-pins-shv.txt).
3. Re-executed the published `scripts/delta_census.py` twice in
   the upgraded environment (python3):
   - run1: exit 0, `SUMMARY DELTA_CENSUS_OK=104 BAD=0`, stderr empty
   - run2: exit 0, same summary, stderr empty
   - run1.log == run2.log byte-identical, and both equal the
     published `verify/run1.log` (sha256
     `eb2ac47c2af15c3a8bf8e7336b38b65900d5ceae9836c226ca6c88ff7f4bfc03`)
4. Compared all three published outputs byte-for-byte:
   `delta-census-report.txt`, `delta-summary.csv`,
   `closeout-queue-delta.csv` -- **all identical**
   (verify/shv-reexec-checks.txt).

## Result

The census delta values are now confirmed by independent
re-execution on a second host, not only by cross-reading the
published report:

- raw gate 2,202 / raw third 2,069 / ledger-only 674
- measured rows 2,876 / measured keys 2,681
- row-secured 51 / key-secured 51 / closed dup groups 49
- DELTA_CENSUS_OK=104 / BAD=0

Every row remains adoption-pending scratch; no verdict consumed;
11x11 empty board UNKNOWN; WIN/LOSS adjudication belongs to the
chain owner. nodes figures are df-pn bookkeeping.

## Implementation lesson (CRLF, complements 6d46d2f4)

The Vibe sandbox `file_system.write_file` normalizes CRLF to LF on
new-file creation. The 1445Z `class-planner.csv` (36,521 B, 790
lines) and `closeout-queue.csv` (19,026 B, 740 lines) are CRLF in
the repo; naive fetch->write corrupts them (36,521 chars ->
35,731 bytes, exactly the 790 line endings; detected via strLen vs
bytes_written). Restoration `\n` -> `\r\n` (verified by line count
== byte delta) makes the pins verify. The other 20 inputs are LF
and pass as-is. Corollary: **normalize on push AND restore on
fetch; always re-verify sha256 pins after any byte transport.**

## Conventions

check.py / build.py not run (no repo checkout; standing convention
disclosure). No branch/PR; direct main push after re-fetching
latest main. Kit published with MANIFEST-sha256 over the exact
pushed LF-only content.
