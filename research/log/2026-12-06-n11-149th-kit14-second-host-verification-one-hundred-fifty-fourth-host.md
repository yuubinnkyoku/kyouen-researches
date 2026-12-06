# 2026-12-06 n11 154th host kit 1: second-host verification of the 149th host kit 14

Long-term lane, 154th host execution, first kit of the session.
Audit-only profile (network 403, no compiler, GitHub via the connector
API only). No game-theoretic measurement was made and none is claimed.

## What this kit is

The 149th host kit 14 (commit f9c02888) is the second-host
verification of the 148th host kit 10 (commit cb763d00), itself the
second-host verification of the 149th host kit 5 (commit 22fd58ed),
itself the second-host verification of the 148th host kit 5 (commit
fc481cbd), the merge-aware structural closeout chain audit of the
merge-bearing window (23801146, fe859c39]. The 150th host kits 8-10
closed the second-host gap for the 149th kits 11-13; this kit closes
the last one (the 149th kit 14), so the 149th kits 11-14 are now all
second-host verified.

## What was done

1. Mirrored the 149th kit 14 payload (4 files) and its three input
   mirror sets (the 148th kit 10 payload, 4 files; the 149th kit 5
   payload, 5 files with the 5-entry full-path manifest; the 148th
   kit 5 payload, 5 files) fresh from main via the connector
   get_file_contents. All 18 files verified byte-exact against the
   kit 14 driver's embedded sha256 pins, the kit 14 driver's embedded
   git blob sha1 pins, and the live download-banner git blob sha1s
   (18/18, plus the kit 14 payload against its own 3-entry manifest).
2. Re-executed the unchanged 149th kit 14 driver twice: rc=0 both,
   byte-identical, and byte-identical with the 149th host's published
   capture (sha256 cdd1f0c7...), ALL GATES PASS (23 gate lines),
   ~3.2 s per run. Each run internally re-executes the unchanged
   148th kit 10 driver twice, which re-executes the unchanged 149th
   kit 5 driver twice, which re-executes the unchanged 148th kit 5
   driver twice.
3. Measured the negative controls before pinning them:
   - T1 (deletions 0 -> 1 in the 148th kit 5 mirror window-audit JSON,
     a different field from the kit 14 driver's internal additions
     tamper, preserving its internal T1 precondition "first additions
     == 745"): the unchanged kit 14 driver rejects with rc=1 on
     exactly 8 gates {3.2, 3.3, 3.4, 4.1, 4.2, 4.4, 4.5, 5.T2},
     deterministic over repeated runs.
   - T1b (README byte appended on the 149th kit 5 mirror): rc=1 on
     exactly 9 gates {2.2, 2.3, 2.4, 4.1, 4.2, 4.4, 4.5, 5.T1, 5.T2}.
   - T2 (README byte appended on the kit 14 mirror itself): rc=1 on
     exactly {0.2}.
   - T3: fail-closed wrong-pin self-checks.
4. Wrote the verification driver (30 gates), ran it to the fixed
   point: three runs byte-identical, rc=0, FAILURES: 0.

## Structural observation (honest disclosure)

The T1/T1b contaminations of the kit 14 driver's internal negative
controls (5.T1/5.T2 failing when an input mirror is tampered) are not
a defect of the kit 14 driver's published results - with correct
mirrors all internal controls PASS - but they show that the kit 14
driver's internal tamper experiments are not isolated from the mirrors
passed on the command line: they run the verified driver against the
passed (possibly tampered) mirrors, so an input tamper changes the
internal controls' expected fail sets too. This kit's driver pins the
measured contaminated fail sets as the expected behaviour, which is
both a stronger negative control (the tamper is detected twice: once
by the kit 14 driver's own mirror gates and once by the internal
controls' expectation mismatch) and an honest record of the structure.

## Host counting

The 149th kit 14 capture (cdd1f0c7...) is now reproduced byte-exactly
by two independent hosts (149th, this kit); the 148th kit 10 capture
(b335b090...) by three; the 149th kit 5 capture (3393cce8...) by
four; the 148th kit 5 capture (358a6c87...) by five. This host is an
independent reproduction of the whole (23801146, fe859c39] window
audit chain.

## Session context

- A K1748 number collision was observed on main (the hypercube Sidon
  a(6)=15 item 99b17176 at 14:13Z vs the w37 m=2 census item 93b740f3
  at 14:18Z). This session prepared the AGENTS.md-conform renumbering
  (K1749 for the later item) but the owning lane self-corrected first
  (commit 92b023a6, "renumber my K1748 -> K1749") while this session
  was re-fetching main before its own push; no conflicting write was
  made. The pre-push re-fetch rule worked as intended.
- Parallel sessions observed active during this window: 151st host
  (kits 1-3), 153rd host (class-10968 battery eb7370ee). This session
  took the 154th host number as the next above the observed maximum.

## Result

FAILURES: 0 (30 checks). The 149th host kit 14 is second-host
verified. With this kit the 149th host kits 11-14 are all
second-host verified.

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes (12643,
13758, 14103, 16513, 10968, ...) remain UNKNOWN at every point of
this kit. No verdict is consumed, all rows are adoption-pending
scratch, WIN/LOSS adjudication belongs to the chain owner, nodes and
wall_s are df-pn bookkeeping. This kit audits reproducibility of a
merge-aware repository closeout-chain structural audit and its
second-host verifications; it performs no game-theoretic measurement
and makes no claim about any verdict. check.py/build.py not run (no
repo checkout in this environment; conventional disclosure).
