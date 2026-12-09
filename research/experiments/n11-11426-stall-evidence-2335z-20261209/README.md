# n11 class-11426 lane stall evidence + reclaim readiness (2335z, 2026-12-09)

Machine-verified evidence that the class-11426 lane driver (187th lane,
pid 470, launched 20:33:58Z per claim `e61a5a7d`) **stalled at
21:31:10Z** after completing r7805's gate pass 1, and a pinned
reclaim plan for the next mount-side session.

## Stall evidence (all machine-checked, see the checker sections)

- Last artifact in the lane output dir: `r7805.15000000.pp1.out`
  @ **21:31:10Z** (315-file inventory, `input/stall-inventory-2335z.csv`).
- **r7805 pp2/pp3/pp4 do not exist**: `lane11426.sh` creates each
  pass's `.out` at launch (normally seconds after the previous pass);
  the driver shell never reached the pp2 launch.
- No r7806..r7839 artifacts, no `LANE11426_DONE`, and the lane log's
  last line is `21:31:03 START r7805` — a clean stall, not an error
  abort (no DEADLINE_STOP / FACTS_READ_FAIL / MISMATCH lines).
- The sync pipeline was proven live during the stall window (the
  owner session's r7784 battery files written 21:34-21:37Z and the
  23:15Z KNOWLEDGE.md update both arrived in the synced knowledge
  root), so the gap is driver-side, not sync-side. The owner
  session's prereg (`71cf1999`, 21:34:19Z) described the driver as
  concurrently running; that claim was stale.
- The 2150z frozen scope is **unchanged during the stall**: all 311
  frozen files re-hash to the `0d38eafc` freeze manifest
  (S6.1: 311/311), and the virtual frozen-row log-lines hash is
  reproduced byte-exact from the live lane log (S6.2). A reclaim
  loses nothing.

## Result

`STALL11426_OK=26 BAD=0`, run1 == run2 byte-identical
(`verify/run1.txt`, `verify/run2.txt`), both exit 0.

## Reclaim plan (mount-side session; pinned)

1. On the mount, check pid 470 liveness first; if it is somehow
   alive and producing artifacts, let it run. Otherwise reclaim:
   re-run `lane11426.sh <deadline-epoch>` in the lane dir. The script
   is resume-safe: rows r7781-r7804 (gate `.done` + `third.done`)
   are SKIPped; r7805's pp1 (has `# replay_done`) is skipped; the
   lane resumes at **r7805 gate pp2**, then third, then r7806..r7839.
2. Pace reference: 24 rows took ~57.5 min (~2.4 min/row); the
   remaining 35 rows are ~85 min of driver time.
3. On `LANE11426_DONE`: run the pinned
   `verify_closeout_ranks35.sh 11426` twice (one run > 120 s, use a
   300 s window; P11 predictions-pin), then assemble, then the
   census delta. r7784's lane-side third row stays `indef` at 30M;
   the 60M battery resolution is chain-owner adoption (kit
   `n11-r7784-third60m-battery-2330z-20261209`, third-party verify
   `98d0e19b`).
4. Only after LANE11426_DONE: launch the 11779 lane (queue order),
   whose 6 obligations (4 backward-dup + pair A r7904==r7679 + pair C
   r7931==r7822) are pinned in the 2110z census kit.

## Provenance

- Primary data: the synced knowledge root lane dir
  `_n11-187th-class11426-lane/` (the mount session's own outputs).
  Staged byte-exact with `cp` (log, r7805 pp1, queue, lane script)
  and a fresh 315-file sha256 inventory generated this session.
- The 2150z freeze manifest is staged byte-exact from the repo blob
  (git blob SHA-1 `8611b6b2...`, enforced by checker S5.1).
- `scripts/stall_evidence_11426.py` is a fresh checker (pure stdlib,
  deterministic by construction; shares no code with the 2150z
  census `midflight_census_11426.py` or any published kit script).
  Re-run: `python3 scripts/stall_evidence_11426.py`
  (`--knowledge-root` defaults to `$KYOUEN_KR` or the synced
  knowledge-root path; without it S6 prints SKIP).

## Epistemic state

11x11 empty board **UNKNOWN**. The 24 completed rows are
adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn ledger values, not
distances. check.py / build.py not run (no repo checkout, per
convention); user's computer unreachable (scheduled task run).
