# Session log: 170th host (exploratory 100M battery, r735/r750/r985)

Date: 2026-12-07 (UTC). Host: Vibe scheduled lane (long-term lane,
11x11 weak solution program).

## Context

Resuming from the 168th-session knowledge entry. The SH-verification
backlog items 154th k2/k3 (n11-150th-kit10, n11-150th-kit8) and k4
(n11-150th-kit9) were the listed next steps, but the parallel 169th
host session had already published the n11-150th-kit9 SH verification
(commit d3afefe5, 04:22Z) and the n11-150th-kit8 SH verification
(commit 3a0d59fe, 05:16Z) while this session was preparing the same
work; the last remaining item (n11-150th-kit10) was left to that
active session to avoid a collision. This session therefore took the
other resume item: the exploratory 100M battery for the three
gate-indef-30m rows r735, r750 (class 31600) and r985 (class 25835),
158th-host protocol.

## What was done

1. Fresh fetch of the latest main, AGENTS.md and the knowledge
   README state; confirmed the 169th session's two SH kits and stood
   down from the overlapping SH work (the already-fetched mirrors
   and live 3x byte-identical reproduction of the 154th kit 4 driver
   were consistent with the 169th publication and were not
   re-published).
2. Verified the pinned lane assets on this host: gate binary
   (sha256 36542394eb3f7ab0..., both lanes identical) and
   third_impl.js (sha256 08ea958ff59c3234..., both lanes identical);
   k18 calibration gate 2 passes `88,0,15000000,2,2794769` and third
   1 pass `third,k18cal,5,88,88,2,3206199,1825665`, both equal to the
   lane150 pinned expectations.
3. Ran the exploratory 100M battery (scripts/battery100m.sh, 3
   workers, resume-safe per pass/per side): gate 4 passes @100M per
   row, third A/B pair @100M per row. Total wall ~30 min.
4. Results: all three rows resolve to WIN(1) with two-implementation
   agreement (see output/results.md). The pinned 15M/30M battery
   records are unchanged.

## Incidents (honest record)

None: no environment reset occurred during the battery; all 12 gate
passes and 6 third sides completed on first attempt; no
GATE_PARSE_FAIL, no NOT_NODE_EXACT, no PAIR_MISMATCH.

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes (31600,
25835 included) remain UNKNOWN at every point. No verdict is
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.

## Next steps for the lane

- The 169th session is expected to close the last 154th-session SH
  item (n11-150th-kit10); do not duplicate.
- The three resolved rows are ready for the chain owner's
  consolidation (160th-ledger process).
- Remaining gate-indef rows after this battery: none were listed
  beyond r735/r750/r985 in the 168th-session verification (r756
  completed as the 163rd battery's final row; r985 was the only
  25835 INDET).
