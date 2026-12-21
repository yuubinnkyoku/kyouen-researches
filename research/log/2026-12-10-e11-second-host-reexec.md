# e11 second-host re-exec (0158z, 2026-12-10)

n11 long-term-lane repo-side session (fourth host for the 11426
instruments, second host for the e11 kit). Cross-lane service following
the e10 precedent (5229a6e6): the s11 lane's newest kit
`e11-corelock-realization-20261210` (71cdb006, K2030/K2031) was
re-executed from published blobs only, on a different sandbox host.

- Staging: zero-transcription batch fetch (pad-forced tool-result save,
  byte-exact extraction, sha256 gate before use); script
  e11_corelock.js 41291ee2... and all 8 pinned inputs (branches_110.txt
  e9935149..., e10.log b464a9b9..., e3_analysis.log 92a3d66c...,
  e3_search-1..5.log) 9/9 pin MATCH at staging; the script's in-run S0
  gate re-verified every input at execution time.
- Execution: `node scripts/e11_corelock.js` x2 (node v22.23.5), <1 s per
  run, exit 0 both runs; stderr carries only the benign UNDICI-EHPA node
  runtime warning (not script output).
- Result: **E11_TOTAL_BAD=0 x2**, run1 == run2 == the published
  run1/run2 **byte-identical** (sha256 c3e86188...).
- Reproduced headline numbers (K2031): neither-orbit bound
  37,932 -> **25,052** (Delta3 = 13,190, DEAD2-intersection 310 excluded
  per-branch, net 12,880), live-class bound 73,142 -> **45,692**,
  heavy-core branches 20/95, 412 window points core-lock violations 0,
  neither ⟹ MIXED ∧ hardFpp 4/4, e10 census reproduction 95/95, total
  classes 117,170.

No s11 claims are modified; this strengthens the independent
verifiability of the K2031 machine census only. The 11x11 empty board
remains **UNKNOWN**; verdicts NOT consumed; WIN/LOSS adjudication
chain-owner only; nodes are df-pn ledger values, not distances.
check.py / build.py not run (no repo checkout; convention disclosure).
Mount unreachable (scheduled task without the desktop app).

Kit: `research/experiments/e11-corelock-second-host-reexec-0158z-20261210/`
