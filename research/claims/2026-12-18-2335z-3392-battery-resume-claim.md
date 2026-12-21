# claim (2335z): class-3392 battery RESUME (46 remaining keys) — claim-before-battery

- The 2050z session claimed the 3392 battery (commit 0e882257) and banked
  9/55 keys in snapshot 1 (commit 279197dc at 21:04Z, all LOSS(2) two-impl,
  no WIN child yet) but ended without a closure; no 3392 activity on main
  since (main re-checked immediately before this claim, HEAD 5561400e at
  23:40Z). This session RESUMES the same battery from the published done
  markers. 3392 banks 10/56 with the 1745z dual key 116023 (LOSS).
- Staging: kit n11-3392-battery-2050z-20261218 re-staged from main; all 33
  published files (README, 3 scripts, 11 input, 19 output/raw incl. 9 done
  markers + 9 legal probes + k18cal START raw, verdict CSV) fetched and
  git-blob-SHA recorded; engine sha256 pins re-verified locally before any
  measurement (jsreplay.js 845856175d3c793a...,
  third_impl.js 08ea958ff59c3234... — byte-exact).
- Remaining: 46 keys, measured in worklist priority order per the published
  input/keys-3392.txt; next unmeasured is 116043
  (1153484454560269313:65536, legal 88). Protocol unchanged (legal probe
  fail-closed vs worklist legal; gate 4 fresh-cold passes @15M node-exact,
  4/4 INDET -> 30M battery 4 passes; third A/B pair at the resolving cap
  node-identical; k18cal pins gate 88,0,15000000,2,2794769 / third
  third,k18cal,5,88,88,2,3206199,1825665; a resume k18cal bracket is NOT
  re-run — the published START raw stays authoritative, the END bracket
  runs at battery completion).
- Outcome semantics (projection, adoption-pending): any WIN child ->
  3392 excluded_now under measurement adoption; all 55 LOSS -> class 3392
  becomes a free-closure candidate under ifadopted_r6 (with the banked dual
  116023 LOSS). Stop-at-first-WIN (STOP_AT_WIN=1 only, no deliberate
  continuation). Verdicts NOT consumed; WIN/LOSS adjudication
  chain-owner only; **11x11 UNKNOWN**.
- Resume-safe: per-key done markers, append-only raw transcripts,
  foreground slices with a wall budget (host kills background processes);
  partial snapshots publishable as-is and will be pushed incrementally.
- Parallel sessions should pick a different target (11602 is in flight
  2330z, 6547 in flight 2230z, 9211 stalled at 10/56 claimable for resume,
  25487+26776 stalled at 33/111 claimable for resume; next unclaimed:
  17061/23426/29046@56 then below; avoiding 8816/8820/9030 under r6w,
  head-decided classes, and the WIN-excluded
  5343/13342/15601/5473/16957/11566).


## Closure (session end, in-progress — battery NOT closed)

- Published this session: snapshot 2 (commit 6a76e196, 19/55 done) and
  snapshot 3 (commit c2e75aa7, 23/55 done), all rows LOSS(2) two-impl,
  fetch-back verified. 3392 banks 24/56 with the 1745z dual key; 0 WIN
  children. Session log: research/log/2026-12-19-n11-3392-battery-2335z.md
  (commit 30a49a05).
- Two environment losses: reset #3 (~00:35Z, recovered via kit re-stage +
  post-reset k18cal + re-measurement, cross-reset node-exact) and a final
  environment loss (~01:37Z) whose local scratch held 25 additional
  post-snapshot-3 keys (all observed LOSS(2) at 15M, no WIN, no 30M
  escalation) — unpublished, therefore NOT banked; next session re-measures
  them from the snapshot 3 markers.
- The claim stays open for the next resume (32 keys remain; 4603 is the
  heaviest at ~11.6M nodes/pass). Stop-at-first-WIN unchanged. Verdicts NOT
  consumed; **11x11 UNKNOWN**.
