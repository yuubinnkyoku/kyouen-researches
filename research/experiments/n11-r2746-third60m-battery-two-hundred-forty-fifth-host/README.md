# n11 245th host: r2746 third-60M battery (class-14171 segment third-INDET row) resolved LOSS(2) two-impl

Experiment date: 2026-12-08 (battery 22:40:50-22:44:04Z; preregistration
49ce0d8a pushed BEFORE launch at ~22:55Z plan time; kit, verify and
publication by the 2026-12-08 long-term-lane session). Host ordinal
re-checked against main immediately before push (244th = class-15453
closeout by the lane-owner session 22:20Z; 245th checked free at push
time).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (including
14171) are UNKNOWN at all times. No verdict is consumed by this
experiment; r2746 remains adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes/wall_s are df-pn bookkeeping,
not win/loss distance.**

## Row and problem

- r2746 (key 1152921504607109152:70368744177666, legal 93), a
  class-14171 segment row (rows 2724-2779, 218th staging; lane driver
  owned by the 20:59Z reclaim session lineage, claim 11a6e947, alive
  and progressing at r2763+ during the battery).
- Gate (14171 lane raws, independently re-derived in the in-flight
  preverify `ad398fa2`, PREVERIFY_BAD=0): 15M 4/4 INDET -> 30M
  escalation -> 30M 4/4 node-exact **LOSS(2) @28,655,829**.
- Third (lane): pinned third_impl.js A-side `runlimit:cap` at BOTH
  caps (15,000,001 @15M; 30,000,001 @30M); B skipped per lane
  protocol on deterministic runlimit; `.third.done` =
  `0 30000001 30000000 indef`. The lane's one third-INDET row so far.
- No dupkey partner exists for this key (preverify P7: intra 0,
  backward 0, forward 0 for r2746), so no other row's measurement
  can resolve it.

## Battery (prereg 49ce0d8a, BEFORE launch; 234th-host r1564 precedent)

- Pinned third_impl.js `08ea958ff59c3234...` (fleet), A/B independent
  runs at the **60M cap**, launched 22:40:50Z with
  `setsid nohup nice -n 19` (shared-CPU courtesy).
- **A done 22:42:27Z: LOSS(2) @33,906,560** (second 17,717,861,
  ttOverwrites 29,712,256, clean, wall 96.92s).
- **B done 22:44:03Z: LOSS(2) @33,906,560** (same node fields; wall
  95.85s, excluded).
- Pair node-identical; THIRD60M_R2746_DONE 22:44:04Z.

## Result: r2746 = LOSS(2) two-impl

- gate LOSS(2) @28,655,829 @30M (df-pn first implementation)
- third LOSS(2) @33,906,560 @60M (pinned third_impl.js second
  implementation)
- **cap-asymmetry pair**: verdict-only cross-cap comparison per the
  ledger-v2 pair rule (the 30M third attempt runlimited; the 60M pair
  is this key's first decisive third measurement).
- Both .err files are the benign node EnvHttpProxyAgent warning only
  (same class as the 234th kit's .err files).

## Kit contents

- `README.md`, `r2746.input.csv` (lane input copy),
  `MANIFEST-sha256` (all kit files pinned; the manifest itself
  excluded), `verify-output.txt` (verify run, 2 runs
  byte-identical).
- `output/`: r2746.third.A.60000000 (+.err), r2746.third.B.60000000
  (+.err), third60m.log (full battery log), third-60m-summary.txt.
- `scripts/`: third60m.sh (battery driver, resume-safe),
  third_impl.js (pinned engine), verify-third60m-245th.py
  (from-scratch verifier: V1-V6 ALL PASS, VERIFY_BAD=0, py_compile
  clean, exit 0).

check.py / build.py were not run (the repo was not fully fetched;
convention disclosure as in prior kits). No knowledge item was
created or changed by the kit itself; the session log records the
operational facts. The 14171 lane directory and its driver were NOT
touched (outputs live in the battery dir on the knowledge mount,
`_r2746-third60m-battery/`). User's computer unreachable (scheduled
task run).
