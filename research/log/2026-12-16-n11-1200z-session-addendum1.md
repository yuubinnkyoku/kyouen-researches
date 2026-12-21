# 2026-12-16 n11 1200z session log addendum 1: driver mortality + relaunch

## Container restart ~13:00-13:02Z killed both first launches

Both resumed drivers (4725 launched 12:06:53Z, 6239 launched
12:18:12Z) died in an infrastructure container restart at
~13:00-13:02Z (evidence: /tmp driver logs wiped, processes gone,
last lane-log writes 13:01:09Z r2372 third done / 13:02:23Z r2479
third done; a "Failed to execute Koyeb remote command" infra error
was observed at ~13:00Z). Progress before death: 4725 r2366..r2372
complete (7 fresh rows incl. the r2365 third escalation), 6239
r2472..r2479 complete (8 fresh rows). Both lanes resume-safe.

Relaunched 13:18Z with the same README-pinned commands (new
deadline +14400 s): guards SKIP all completed rows; 4725 resumed
at r2373 (pp1/pp2 kept, replay_done markers honored), 6239 resumed
at r2480. k18cal re-verified on both relaunches. Claims 7693cccd /
7dcac114 anticipated mortality ("resume-safe relaunch on any
mortality"); no new claim needed.

## Disclosure: assembler dry-run wrote derived files into lane outputs

The 12:29Z assemble --dry-run invocations (session-log work) wrote
`results-gate-{4725,6239}.csv` and `verify-report-{4725,6239}.txt`
into the two lane output dirs (the --dry-run flag does not suppress
these writes). These were stale mid-flight snapshots (BAD=1 on the
then-in-flight rows), derived purely from raws. Removed at 13:18Z
before relaunch; lane outputs pristine again (raws only). The real
assemble at harvest regenerates them. Lesson: run assemble
--dry-run only in a staged copy, never against a live lane output.

## Mid-flight self-audit (ad-hoc, 12:35Z, auditor extended to the two live lanes)

PASS=5653 BAD=0 across all five lanes (4725 37 rows, 6239 30/29,
8816 21, 10237 18/17, 8247 41/40), two-impl verdict agreement 0
conflicts. Fresh dup results so far: 6239 r2464 == 167th r1430 pin
discharged EXACTLY (gate `1 3826299 15000000` + third
`1 4445847 15000000 pair-identical`, key
1153485622791372800:128 legal 84); 6239 r2468 measured
(gate `1 5718584 15000000` + third `1 6631506 15000000
pair-identical`, key 8070450600967405568:65536 legal 88) creates
the forward pin obligation for r3627 (class 9211, unmeasured).

Standard 11x11 empty board UNKNOWN. Verdicts NOT consumed.
