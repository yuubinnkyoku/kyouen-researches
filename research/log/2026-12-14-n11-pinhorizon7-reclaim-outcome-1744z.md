# n11 pin-horizon batch 7 orphan-reclaim outcome (2026-12-14 session 1744z, kit published ~18:3xZ)

Outcome of reclaim claim 765beff5 (18:11:42Z; claim log
`2026-12-14-n11-pinhorizon7-reclaim-claim-1744z.md`). Kit published at
`research/experiments/n11-pinhorizon7-reclaim-side-1744z-20261214/`
(104 files incl. 103-entry MANIFEST-sha256).

## Result

PINHZ7R_DONE 18:18:55Z. All six obligations measured and
partner-node-exact, zero conflicts:

| row | partner | gate (4/4 node-exact) | third pair |
|-----|---------|----------------------|------------|
| r36064 | r2094 | 103,0,15000000,2,2636256 | result=2 nodes=3000839 |
| r10559 | r1499 | 96,0,15000000,2,2642909 | result=2 nodes=3017063 |
| r30048 | r2081 | 90,0,15000000,2,2654298 | result=2 nodes=2989764 |
| r54025 | r2101 | 102,0,15000000,2,2667932 | result=2 nodes=3031034 |
| r27537 | r2255 | 86,0,15000000,2,2688370 | result=2 nodes=3040151 |
| r39956 | r2255 | 86,0,15000000,2,2688370 | result=2 nodes=3040151 |

All LOSS-form (result=2, per-row df-pn gate results, NOT board
verdicts). The r2255+r27537+r39956 3-member group is now fully
cross-checked (both unmeasured members measured against the r2255
partner ledger; r2198 precedent, batch 5).

Self-contained verifier: `PINHZ7R_OK checks=283 BAD=0` (fresh run on
the published kit; the two captured runs predate their own MANIFEST
entries and show 281 — see kit README check-count note).

## INCIDENT (disclosed in full)

Double-driver start on r36064: the first nohup launch survived the
bash boundary (binary copy + sha256 pinning takes ~1 min, so the
5-second bank probe falsely read "dead"), a setsid relaunch started
7 s later, both ran concurrently ~1 min, both SIGKILLed; 8 mixed
partial raws quarantined to `output/quarantine-doublestart/`; single
clean driver relaunched (resume-safe) and completed all six rows.
measure.log keeps the evidence (double START 18:13:20/18:13:27,
session-appended INCIDENT line, clean post-incident blocks). Lesson
recorded in the kit README: probe the process table, not the bank,
before relaunching.

## Obligation map arithmetic

220 far obligations - 32 (through batch 6) - 6 (batch 7, this kit) -
6 (batch 8, 1731z) - 6 (batch 9, 1808z) = 170 remaining at kit
publication time. Batch 10 (1808z claim 46db306af, 18:20:14Z, six
rows incl. one WIN-form partner r1613) was claimed after; when it
completes the count is 164. Map source:
`research/experiments/n11-dup-pair-crosslane-audit-1515z-20261214/output/pin-horizon.json`.

## Epistemic state (unchanged)

Standard 11x11 empty board UNKNOWN. result=1/2 are per-row df-pn gate
results, not board verdicts; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only.
check.py/build.py not run (no repo checkout; standing disclosure).
Scheduled task; user's computer not reachable.
