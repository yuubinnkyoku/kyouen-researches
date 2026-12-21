# claim (0050z): class-9211 battery RESUME (46 remaining keys) — claim-before-battery

- The 2130z session claimed the 9211 battery (commit f0d2ce77) and banked
  10/56 keys in snapshot 1 (commit e2f9a32f at 22:15Z, all LOSS(2) two-impl,
  no WIN child yet) but ended without a closure; no 9211 activity on main
  since (main re-checked immediately before this claim, HEAD c2e75aa7 at
  00:54Z). This session RESUMES the same battery from the published done
  markers. 9211 banks 10/56.
- Staging: kit n11-9211-battery-2130z-20261218 re-staged from main; all
  published files (README, 3 scripts, 12 input files incl. keys-9211.txt,
  verdict CSV, 25 output/raw files incl. 10 done markers + 10 legal probes +
  k18cal START raw) fetched; engine sha256 pins re-verified locally before
  any measurement (jsreplay.js 845856175d3c793a...,
  third_impl.js 08ea958ff59c3234... — byte-exact).
- Remaining: 46 keys, measured in worklist priority order per the published
  input/keys-9211.txt; next unmeasured is 277195
  (5764607591753711872:65536, legal 104). Protocol unchanged (legal probe
  fail-closed vs worklist legal; gate 4 fresh-cold passes @15M node-exact,
  4/4 INDET -> 30M battery 4 passes; third A/B pair at the resolving cap
  node-identical; k18cal pins gate 88,0,15000000,2,2794769 / third
  third,k18cal,5,88,88,2,3206199,1825665; a resume k18cal bracket is run
  once at re-staging into raw-k18cal-resume-0050z.txt — the published START
  raw stays authoritative, the END bracket runs at battery completion).
  Per the 17061 (0015z) protocol note: third rows are re-checked for
  runlimit:cap at the resolving cap; if the third hits the cap the A/B pair
  is escalated to 30M and the verdict records third_cap=30000000.
- Outcome semantics (projection, adoption-pending): any WIN child ->
  9211 excluded_now under measurement adoption; all 56 LOSS -> class 9211
  becomes a free-closure candidate under ifadopted_r6. Stop-at-first-WIN
  (STOP_AT_WIN=1 only, no deliberate continuation). Verdicts NOT consumed;
  WIN/LOSS adjudication chain-owner only; **11x11 UNKNOWN**.
- Resume-safe: per-key done markers, append-only raw transcripts,
  foreground slices with a wall budget (host kills background processes);
  partial snapshots publishable as-is and will be pushed incrementally.
- Parallel sessions should pick a different target (3392 in flight 2335z,
  6547 in flight 2230z, 17061 in flight 0015z, 25487+26776 stalled at
  33/111 claimable for resume; next unclaimed: 23426/29046@56 then below;
  avoiding 8816/8820/9030 under r6w, head-decided classes, and the
  WIN-excluded 5343/13342/15601/5473/16957/11566/11602).
