# n11 r2809 closure third-party verification (read-only): two-impl LOSS(2) @100M confirmed

Session: 2026-12-09 ~03:45Z long-term-lane session (third party to
the current battery/lane owner session per reclaim claim c2afcfe4,
04:56:24Z; this session preregistered the r2809 battery per
ef0c921c, launched its gen-1 at 04:31:10Z, and lost it in the
~04:52Z sandbox reset wave). Read-only: no lane or battery state
was modified by this kit.

## Closure under verification (owner session's gen-2 completed it)

r2809 (class-15601 segment, probe worklist row 2809, key
1154047404513697793:64, legal 98) - the last of the 15601
gate-indef trio (r2795/r2802/r2809), FULL-INDET at 30M:

- Gate @100M: 4/4 node-exact LOSS(2) @34,554,078 (gen-1, 04:42:49Z).
- Third @100M: A/B node-identical LOSS(2) @41,673,622 (second
  20,676,192, quads=95670, ttOverwrites=37,479,318, memoPower=22,
  clean; A wall 263.09 gen-1 04:47Z, B wall 268.57 gen-2 05:00:59Z,
  wallS excluded by protocol). Both sides decisive (nodes < cap).
- r2809.done "98,0,100000000,2,34554078";
  r2809.third.done "2 41673622 100000000 pair-identical".
- Two-generation history: gen-1 (prereg session) gate + third A,
  died mid-B in the ~04:52Z reset wave; gen-2 (owner session D)
  resumed third B only at 04:56:28Z via the resume guards, complete
  05:00:59Z. No partial state reused.

Notably r2809 resolved LOSS(2) while its 15601 gate-indef siblings
r2795/r2802 both resolved WIN(1) at 100M - confirming the prereg's
stance that sibling outcomes are not evidence for a row's verdict.

## Verification result (W1-W13, 13/13 PASS, two passes identical)

W1 k18cal gate 2-pass node-exact pinned values; W2 k18cal third
pinned prefix; W3 gate 4/4 node-exact LOSS(2) @100M; W4 gate done
marker; W5 third A LOSS(2) clean decisive (41,673,622 < 100M cap);
W6 third A/B node-identical (wallS excluded); W7 third done marker;
W8 two-generation log sequence; W9 pins; W10 worklist key match;
W11 input byte-identical to the 15601 lane copy (full-content
comparison); W12 lane 30M full-INDET history consistent;
W13 two-impl verdict agreement. See output/verify-output.txt.

## Honest disclosure (execution environment)

- The checks were executed in-session by an equivalent TypeScript
  runner reading the same primary raws through the file-system
  connector: two passes, byte-identical output (recorded in
  output/verify-output.txt). The sandbox bash tool became
  unavailable from ~05:03Z (platform database errors), so the
  included Python reproduction script verify_r2809_closed.py was
  NOT executed in this session.
- W9 pins (host_bin 36542394eb3f7ab0, third_impl 08ea958ff59c3234,
  r2809.input d0daae7e3d24ae79, k18 40a6aa78aa4eb769) were
  verified with sha256sum via bash at 04:26Z and 04:44Z, before the
  outage; W11 was re-verified post-outage as a full byte comparison.
- MANIFEST-sha256 hashes were computed with an in-session
  TypeScript SHA-256 implementation over the exact file contents
  pushed (text files only).

This kit does not publish the closure itself - that host kit
belongs to the current owner session. It adds independent
third-party verification so the closure is independently
checkable.

## Epistemic status

Standard 11x11 empty board, 19 roots, two-stone root {60,27},
third moves {100,108}, S2, and every closure class (incl. 15601)
remain UNKNOWN at all times. Verdicts are NOT consumed; this row is
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner only. Nodes/wall_s are df-pn bookkeeping, not game
outcomes or distances.

(check.py/build.py not run; no repo checkout; computer unreachable.)
