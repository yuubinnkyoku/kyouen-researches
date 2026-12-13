# n11 4725 frozen-state raw-level audit (2135Z, 2026-12-13, third-party session)

Third-party, read-only, raw-level audit of the FROZEN class-4725 lane
state (175th lane, probe-worklist rows 2332-2387). The lane driver died
some time after 14:17Z (the knowledge-mount snapshot boundary; last log
line: `14:16:29 START r2347`), and the lane deadline (16:24:22Z) passed
with no completion kit published. This kit grounds the frozen state so
that the evidence is independently verified regardless of whether the
lane is ever resumed:

- **FROZEN4725_OK=706 FROZEN4725_BAD=0** (exit 0; two consecutive runs
  byte-identical - `output/audit-run1.txt` == `audit-run2.txt`).

## What is audited (all from the mount, read-only; no lane writes)

1. **15 done rows r2332..r2346** (the frozen state's complete rows):
   - gate 4-pass batteries node-exact at every cap present (15M; 30M
     escalations for r2336/r2337/r2340/r2341/r2344/r2346), each pass
     `# replay_done`-complete with legal/budget/key matching the facts
     file and the row input csv;
   - 15M escalation prefixes 4/4 INDET (nodes=cap) where a 30M cap
     exists;
   - `.done` markers == the final-cap pass signature (INDEF form
     `0 <cap> <cap> indef` for r2340/r2341);
   - third A/B pairs node-identical (fields 1-8,10-; field 9 wallS
     excluded) at the final cap, `.third.done` == pair, 15M third
     prefixes runlimit:cap where the third escalated to 30M
     (r2336/r2337/r2339/r2343/r2344/r2346);
   - two-impl agreement 13/13 resolved rows;
   - per-row verdicts (frozen state): WIN-form 4 (r2333, r2336, r2337,
     r2344), LOSS-form 9 (r2332, r2334, r2335, r2338, r2339, r2342,
     r2343, r2345, r2346), gate+third INDET 2 (r2340, r2341).
2. **k18cal calibration** == the standard pin (gate 88 legal, 15M,
   result=2 @ 2,794,769 x2 passes; third result=2 @ 3,206,199 /
   ttHits 1,825,665 clean; gate.ok), same values the 20423 rawlevel
   closure kit pinned.
3. **Lane log** per-row START/gate/third lines == the markers (18
   STARTs incl. the 13:24:24Z resume SKIPs; gate-indef-30m and
   third-INDET log lines for r2340/r2341).
4. **Cross-kit**: the r2340/r2341 lane30m raws + input csvs re-hash
   26/26 == the published watcher-kit MANIFEST pins
   (n11-4725-60m-esc-watcher-1325z-20261213), i.e. the mount snapshot
   equals the publication. Both INDET rows are additionally
   side-resolved off-lane: r2340 by the watcher itself (WIN-form @60M
   gate/third), r2341 by the third-host re-execution addendum
   (LOSS-form @60M gate, @90M third; commit 860aecbb).
5. **r2347 partial state**: 15M pp1.out complete (replay_done, key/
   legal == facts), no `.done` - documented as in-progress at the
   snapshot boundary, no adjudication.
6. **Stale 13:29Z consolidate artifacts** (results-gate-4725.csv,
   verify-report-4725.txt, written by the completion-toolchain rcfix
   dry run): a 12-row snapshot in which r2343 was mid-measurement
   (`BAD: r2343: 15M passes incomplete`) and the INDET thirds of
   r2340/r2341 appear as `None`. Machine-reconciled here: the 11
   complete CSV rows match the frozen markers; r2343's None row is
   superseded by its frozen `.done` (result=2 @ 14,178,373, 4/4 at
   15M); the INDET-third `None` convention matches the frozen
   `.third.done` INDEF forms. The stale report's `BAD=1` is a
   snapshot artifact, not a lane defect.
7. **Dupkey notes carried from the stale report** (pending rows, no
   action here): backward r2377==r363 (class 5830, ledger-measured
   WIN; lane re-measures fresh, agreement expected, conflict must be
   flagged), forward r2380==r7038 (partner unmeasured, no pin
   obligation yet).

## Scope and caveats

- The mount is a snapshot: if the live lane progressed past 14:17Z,
  that progress is not visible here and not audited. This kit grounds
  only the frozen view (15/56 segment rows done, r2347 partial,
  r2348-r2387 pending).
- Nothing here consumes a verdict or adjudicates WIN/LOSS; all rows
  remain adoption-pending scratch. Nodes are df-pn ledger counts.
- The audit script is deterministic (no timestamps, sorted listings)
  and re-runnable against the same frozen state.

**Standard 11x11 empty board: UNKNOWN. 19 roots, the two-stone root
{60,27}, and every closure class (including 4725) UNKNOWN at all
times.** check.py / build.py not run (no repo checkout in sandbox;
standing convention). The user's computer (live lane container) was
unreachable this session (scheduled task run).

## Files

- `scripts/frozen_4725_audit.py` - the audit script (pure Python 3,
  read-only, deterministic).
- `output/audit-run1.txt`, `output/audit-run2.txt` - the two
  byte-identical transcripts (706 OK lines + summary).

## Reproduce

With the knowledge mount present at the conventional path:

    python3 scripts/frozen_4725_audit.py

Expect exit 0 and a last line
`FROZEN4725_OK=706 FROZEN4725_BAD=0`.
