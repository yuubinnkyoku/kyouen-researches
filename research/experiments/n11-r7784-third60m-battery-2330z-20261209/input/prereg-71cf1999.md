# n11 r7784 third-60M battery pre-registration (BEFORE launch)

Session: 2026-12-09 ~21:40Z long-term-lane session (mount-side
continuation of the 2100z census session; same sandbox that launched
the 11426 lane driver, claim e61a5a7d). This pre-registration is
pushed BEFORE the battery launch, following the r2182+r7695 prereg
`e02d8502` and the precedents it cites (r2746 `49ce0d8a`, 240th-host
`8163fa85`, r1572 `9aa57cd1`, r1564 `7f2633bc`, 180th-host r724/r730,
221st-host r989/r1814/r2026, 236th-host r1016, and the 2026-12-09
r5840/r5849/r5853/r5964/r5965/r5966 series).

## Why (machine-derived facts; re-derived this session from the lane raws)

### r7784 (class-11426 segment row, 187th lane, probe worklist rows 7781-7839)

- key 1731774794212376576:0, legal 97 (rows7781-7839-facts.txt row
  7784; worklist probe_order 7784, serving_class 11426; hi=0 mask
  population per the lane README, 29 of 59 rows).
- gate: 15M 4/4 INDET -> 30M escalation -> 30M 4/4 node-exact
  **WIN(1) @26,104,484** (r7784.done `1 26104448 30000000`, lane log
  20:56:10Z).
- third: pinned third_impl.js A-side exhausted both caps
  (`runlimit:cap`, nodes 15,000,001 @15M wall 45.87s and 30,000,001
  @30M wall 87.91s; r7784.third.A.15000000 / .30000000); B skipped
  per lane protocol on deterministic runlimit; r7784.third.done
  records `0 30000001 30000000 indef` (lane log 20:58:25Z "r7784
  third INDET at 30M").
- no dupkey partner (worklist occurrence count 1 for
  1731774794212376576; the lane README's cross map (5 backward:
  r7783/r7785/r7786/r7788/r7819, 1 forward: r7822) does not include
  r7784; the 2110z session's obligation map likewise excludes it).

## Battery plan (pinned)

- Re-run the pinned third_impl.js pair (A/B independent runs) at the
  **60M cap** for r7784, following the r2182+r7695 battery (prereg
  `e02d8502`, mount kit `4947f40b`, third-party verify `51ebcc4d`).
- Engine copied from the 11426 lane third/ pin (08ea958ff59c3234...,
  sha-verified after copy; identical bytes to the 1016/9001 lane and
  battery fleet engines).
- Invocation (per side): `node third_impl.js --lo=1731774794212376576
  --hi=0 --stones=5 --legal=97 --row=7784 --cap=60000000` from a
  scratch workdir, nice -n 19, sequential A then B.
- Concurrency disclosure: the 11426 lane driver (pid 470, deadline
  1796862837) is concurrently running its remaining rows on this
  host; total heavy-process load stays <= 2. The battery touches only
  the r7784 third escalation in a separate battery dir; the lane
  queue and the driver's own r7784 records are untouched. The lane
  closeout verification (verify_closeout_ranks35.sh 11426) is NOT
  attempted before LANE11426_DONE.
- Outputs on the knowledge mount:
  `_n11-r7784-third60m-battery-20261209/` (output/
  r7784.third.{A,B}.60000000 + .err + third60m.log), resume-safe per
  side (a side is skipped only if its .out already ends with a
  `third,` verdict line).

## Pre-registered expected forms (before any 60M run)

Exactly one of:

- decisive: field6 == the gate verdict (r7784: 1), field7 = node
  count <= 60,000,000, field12 `clean`, A/B pair-identical on
  fields 1-8,10-; or
- indef: field6 == 0, field7 == 60,000,001, field12 `runlimit:cap`
  (deterministic runlimit; A/B pair-identical on fields 1-8,10-).

Any other field6 value, any A/B mismatch on fields 1-8,10-, or any
deviation from the gate verdict on a decisive outcome is a BAD
finding to be disclosed verbatim, not adjudicated here. No verdict is
consumed by this battery; r7784 remains adoption-pending scratch;
WIN/LOSS adjudication is chain-owner only. 11x11 empty board UNKNOWN.

## Baseline pins (sha256, re-hashed this session from the lane dir)

- third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
- probe-worklist.csv 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
- r7784.done cfb0345c4344b98fd55c7fd9735138838d24987998efa17af6bd4adb058c5bd5
- r7784.third.done e77bc591f4353cabf5625c485f9aa68615a6fd6ae6e1c9dd9ad6b84263c74104
- r7784.third.A.15000000 eabd9452bdee4ef1a5dec3390c36619e2288984cd9ce1ef6a284efbf653ec8cb
- r7784.third.A.30000000 2715368be1b0db2de7ad79f14dd0e1aa3e46c3dc55936c17300269eceb0e711d

## Concurrency disclosure

A knowledge-mount claim file
`_claim-r7784-third60m-20261209.md` is written alongside this push so
any parallel session sees the ownership before starting its own
battery for r7784. At pre-registration time no battery dir or repo
kit covers the r7784 60M escalation.
