# 2027-01-02 0543z: n11-12166 battery env-death recovery (takeover8, r17 -> r18)

Env reset disclosure for the takeover8 drive (stake c0f4cec2, ck29
32d69cfe / ck30 74794b49 / ck31 923ac794).

## What happened

- The sandbox environment reset between 05:36:32Z and 05:41:31Z
  (last healthy poll / first failed `cd`), wiping the local kit
  state and killing runner r17 mid-flight. This is the same
  env-death pattern the lane has hit before (12166 r3/r5/r6
  waves, 12243 takeover9 pre-ck44, 30645 drive timeouts).
- Lost with the environment, NEVER PUBLISHED to main:
  - 413007: r17 measured it to KEY_DONE (capres=15000000
    res15=2, LOSS(2), gate 4/4, KEY_DONE 05:35:47Z observed in
    the last healthy poll) but the ck32 publish never happened.
    From main's perspective 413007 is unmeasured; r18 reopens it
    fresh-cold per the takeover5 stake precedent (in-flight
    partial rows never published -> reopen cold).
  - 413313: r17 partial (3 gate rows observed at 05:36:32Z),
    never published -> reopens cold.
  - 413572: launched by r17 at 05:35:47Z, no rows observed,
    never published -> reopens cold.
- NOT lost: all 44 published done keys (38 bridge + ck29..ck31
  batches: 413800 413839 413864 413890 412221 412636) are on
  main with their full per-key raws; the k18cal REPRO START
  bracket rows are published (ck29).

## Recovery (this session, 05:41Z-05:44Z)

- Kit re-bridged repo-fresh from main @ 923ac794: base bundle
  (scripts 8 + keys + k18.csv + MANIFEST + the 38 original
  per-key raws, re-decoded from the session's transfer artifacts
  with engine pins re-verified: jsreplay 845856175d /
  third_impl 08ea958ff5 / keys b10d177c) + the 6 ck29..ck31
  kids' raws + the bracket-appended k18cal raws fetched
  byte-exact from main (20 files).
- Fixed audit 44/44 PASS FAIL=0 on the re-bridged raws
  (audit-recover2-0542z.log, published with the next ck);
  REMAINING 19 keys: 413007 413313 413572 31566 409270 410028
  410665 411262 411788 404408 405566 406631 407609 408501
  403033 333061 10320 233377 125089.
- k18cal RECOVER bracket PASS 05:43:33Z: gate pp1/pp2
  node-exact (2,794,769, result=2), third 3,206,199 / 1,825,665
  ttOverwrites=66,792 clean - all pins matched (appended to the
  k18cal raws, published with the next ck).
- Runner r18 relaunched 05:43:50Z (parallel_slice_12166.sh,
  maxpar 2, budget 100000s, STOP_AT_WIN, done-marker skip, setsid
  detached), first wave 413007 + 413313 cold.

## Lesson (already the lane convention, reconfirmed)

Publish-as-you-go cadence is the only protection: the reset cost
at most one completed-but-unpublished key (413007) and two
in-flight partials. ck batches of 2 keys at ~10-15 min cadence
keep the loss window bounded; keep that cadence.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
