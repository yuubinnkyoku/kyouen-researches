# session-log: 8583 closeout preverify kit (2026-12-09)

Session: 2026-12-09 long-term-lane session (~08:46Z onward), owner of
the 14165/14170/8583 lanes per reclaim claim `7d38da26` (08:57Z).

## Timeline (all UTC)

- ~08:00Z owner env-death; rows 6376-6429 already closed by
  pre-reclaim generations (interim closures in commit 81bb3866
  07:40Z).
- 08:57Z reclaim claim `7d38da26` (14170/8583); pins re-verified
  (host_bin 36542394eb3f7ab0, third 08ea958ff59c3234, worklist
  202992f5434aeeaa, k18 40a6aa78aa4eb769).
- 09:08Z dup-partner-verification.txt pinned in the lane output
  (verification record: r6378==r1694, r6379==r1780, r6409==r1898
  all node-exact MATCH from primary .done files).
- ~09:2xZ earlier preverify_8583.py draft run at the 56/58 mid-lane
  state: PREVERIFY_OK=178/BAD=0, 54/54 two-impl, S8 6/6 MATCH
  (draft lost with local scratch in the ~09:27Z env reset;
  session-record only).
- ~09:27Z execution-environment reset (session's 3rd) killed the
  in-flight r6433 gate pass; the resume-safe driver was relaunched
  09:29Z (same claim) and re-ran r6433 from scratch.
- 09:35:38Z r6433 closed (gate LOSS(2) @3,644,054 @15M; third
  LOSS(2) @4,210,558 @15M pair-identical); 09:35:39Z
  LANE8583_DONE, 58/58.
- ~09:44Z closeout preverify re-created (adapted from the published
  14171 closeout preverify b9e44c92 + S8 dup-partner machine check)
  and run twice at the 58/58 state: PREVERIFY_OK=194/BAD=0 both
  runs, byte-identical outputs. S8 additionally surfaced three
  dupkey rows with UNMEASURED partners (r6389/r6407/r6416 vs
  r7786/r7693/r7906 in classes 11426/9001/11779) recorded as
  pending cross-lane obligations.
- ~09:5xZ this kit assembled; MANIFEST-sha256 pins the 7 kit files.

## Result

The 8583 lane (179th lane, class 8583, 58 worklist rows) is fully
two-impl closed in-lane from primary raws: gate 5W/53L/0I, third
5W/53L/0I, 58/58 two-impl agreement, 0 WIN/LOSS conflicts, 3 dupkey
pairs byte-verified against partner lanes, 3 pending dupkey
obligations recorded. Class 8583 itself remains UNKNOWN (verdicts
not consumed; adoption-pending scratch; chain-owner adjudication).

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27},
third-move {100,108}, S2, and all closure classes (8583 included)
remain UNKNOWN at all times; verdicts not consumed; nodes/wall_s are
df-pn bookkeeping, not game outcomes or distances; check.py /
build.py not run (no repo checkout, customary disclosure); computer
unreachable (scheduled-task run).
