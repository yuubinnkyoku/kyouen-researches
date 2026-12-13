# n11 4137 frozen-state raw-level audit (2120Z, 2026-12-13, third-party session)

Third-party, read-only, raw-level audit of the FROZEN class-4137 lane
state (174th lane, probe-worklist rows 2276-2331). The lane driver died
some time after 14:28Z (the knowledge-mount snapshot boundary; last
measured row r2312 froze mid-third with its 30M escalation pending),
and the lane's extended deadline (21:04Z) passed with no completion kit
published. This kit grounds the frozen state so that the evidence is
independently verified regardless of whether the lane is ever resumed:

- **FROZEN4137_OK=1544 FROZEN4137_BAD=0** (exit 0; two consecutive runs
  byte-identical - `output/audit-run1.txt` == `audit-run2.txt`).

## What is audited (all from the mount, read-only; no lane writes)

1. **36 done rows r2276..r2311** (the frozen state's complete rows):
   - gate 4-pass batteries node-exact at every cap present (15M; 30M
     escalations for r2279/r2280/r2281/r2285/r2287/r2288/r2289/r2292/
     r2294/r2295/r2301/r2302/r2308), each pass `# replay_done`-complete
     with legal/budget/key matching the facts file and the row input
     csv;
   - 15M escalation prefixes 4/4 INDET (nodes=cap) where a 30M cap
     exists;
   - `.done` markers == the final-cap pass signature (INDEF form
     `0 <cap> <cap> indef` for r2281/r2288/r2301/r2302);
   - third A/B pairs node-identical (fields 1-8,10-; field 9 wallS
     excluded) at the final cap - 29 pairs: 20 at 15M, 9 at 30M after
     15M runlimit escalation (r2279/r2283/r2284/r2285/r2287/r2294/
     r2295/r2297/r2308); `.third.done` == pair; the 7 rows whose
     third stayed INDET at 30M carry the INDEF form
     `0 30000001 30000000 indef` (r2280/r2281/r2288/r2289/r2292/
     r2301/r2302);
   - two-impl agreement 29/29 fully-resolved rows;
   - per-row verdicts (frozen state): WIN-form 9 (r2280, r2285, r2287,
     r2292, r2303, r2304, r2306, r2307, r2308), LOSS-form 23, gate
     INDEF @30M 4 (r2281, r2288, r2301, r2302). Third INDET with gate
     resolved: r2280 (WIN-form @25,791,918), r2289 (LOSS-form @
     26,342,630), r2292 (WIN-form @26,006,514).
2. **k18cal calibration** == the standard pin (gate 88 legal, 15M,
   result=2 @ 2,794,769 x2 passes; third result=2 @ 3,206,199 /
   ttHits 1,825,665 clean; gate.ok), same values the 20423 rawlevel
   closure kit and the 4725 frozen-state audit pinned.
3. **Lane log** per-row START/gate/third lines == the markers,
   including the **r2280 triple-START** (all three
   `key=1729945206863696384:0 legal=94`: the original 08:20:21Z start,
   the 08:23:39Z double-driver relaunch, and the 08:29:36Z
   post-quarantine relaunch), the 0822z relaunch log header
   (`LANE4137_START`), and the gate-indef-30m / third-INDET log lines
   for r2281/r2288/r2301/r2302.
4. **Cross-kit**: the r2288/r2289 lane30m raws + input csvs re-hash
   22/22 == the published watcher-kit MANIFEST pins
   (n11-4137-r2288-r2289-60m-esc-watcher-1002z-20261213), i.e. the
   mount snapshot equals the publication for those rows.
5. **r2312 partial state**: gate 15M 4/4 node-exact result=1 @
   13,734,851 with `.done` = `1 13734851 15000000` complete, third A
   15M runlimit:cap (`0,15000001,runlimit:cap`), NO `.third.done` and
   no 30M third yet - documented as frozen mid-third, 30M escalation
   pending, no adjudication.
6. **0829z quarantine artifact**
   (`quarantine/r2280.30000000.pp2.out.doublewrite-0829z`): present
   and confirmed headers-only partial (no `# replay_done`, no replay
   lines) - the doublewrite victim of the 0822z-0829z double-driver
   incident; the live `r2280.30000000.pp2.out` parses as a valid
   complete 4/4 pass (not the doublewrite).

## Off-lane side resolutions already published (context, not re-run here)

Four of the seven unresolved-or-third-INDET rows are already
side-resolved off-lane by published kits; the frozen lane markers are
consistent with all of them:

- r2280: 60M third battery
  (n11-4137-r2280-winform-60m-third-battery-0840z-20261213) -
  WIN-form, third @30,786,090.
- r2281: 60M escalation
  (n11-4137-r2281-winform-60m-escalation-0900z-20261213) - WIN-form
  gate @30,929,258, third pair @36,424,190.
- r2288/r2289: watcher kit
  (n11-4137-r2288-r2289-60m-esc-watcher-1002z-20261213).

Still-unresolved esc triggers in the frozen state: **r2292** (gate
WIN-form resolved, third INDET - thirdonly mode), **r2301/r2302**
(gate INDEF @30M - full mode). r2312 is not esc-able until the lane
resumes (its 30M third escalation never ran).

## Scope and caveats

- The mount is a snapshot: if the live lane progressed past 14:28Z,
  that progress is not visible here and not audited. This kit grounds
  only the frozen view (36/56 segment rows done, r2312 partial,
  r2313-r2331 pending).
- Nothing here consumes a verdict or adjudicates WIN/LOSS; all rows
  remain adoption-pending scratch. Nodes are df-pn ledger counts.
- The audit script is deterministic (no timestamps, sorted listings)
  and re-runnable against the same frozen state.

**Standard 11x11 empty board: UNKNOWN. 19 roots, the two-stone root
{60,27}, and every closure class (including 4137) UNKNOWN at all
times.** check.py / build.py not run (no repo checkout in sandbox;
standing convention). The user's computer (live lane container) was
unreachable this session (scheduled task run).

## Files

- `scripts/frozen_4137_audit.py` - the audit script (pure Python 3,
  read-only, deterministic).
- `output/audit-run1.txt`, `output/audit-run2.txt` - the two
  byte-identical transcripts (1544 OK lines + summary).

## Reproduce

With the knowledge mount present at the conventional path:

    python3 scripts/frozen_4137_audit.py

Expect exit 0 and a last line
`FROZEN4137_OK=1544 FROZEN4137_BAD=0`.
