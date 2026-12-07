# n11 201st host: second-host verification of the 197th kit (r818+r847 pinned-protocol 100M battery) - with a fresh live cross-check against the 158th exploratory transcripts

Experiment date: 2026-12-07. Long-term lane. Host ordinal re-checked
against main immediately before push (200th was the last used n11 host
ordinal, published by this session).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed; both rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only; nodes/wall_s are
df-pn bookkeeping.**

## What is verified

The 197th host kit
(`research/experiments/n11-indef100m-battery-class16901-r818-r847-one-hundred-ninety-seventh-host/`)
re-measured the class-16901 segment's two fully-INDET rows (r818,
r847) under the full pinned battery protocol at a 100M budget. This
kit re-verifies it on an independent host without re-running any
search:

1. Mirror fetch from live main (zero manual transcription): 25 kit
   files, MANIFEST-sha256 24/24 sha256 exact, MANIFEST self-hash
   pinned, input pins exact (gates 0.3-1.3).
2. Re-derivation from the raw transcripts: k18cal (2-pass
   `88,0,15000000,2,2794769` + third prefix exact); r818 gate 4/4
   node-exact `97,0,100000000,2,31239701` and r847 gate 4/4
   `91,0,100000000,1,33154651`, key/legal agreement with the pinned
   inputs; r818 third A/B node-identical result=2 @ 36,984,239 nodes
   (ttOverwrites=32789935, clean) and r847 third A/B node-identical
   result=1 @ 38,788,872 (ttOverwrites=34594568); two-implementation
   agreement on both results; battery log carries k18cal OK, both
   rows, the disclosed environment-reset incident (2 START lines) and
   BATTERY100M_ALL_COMPLETE (gates 2.1-2.8).
3. Fresh live cross-check (the new layer): the 158th kit's
   exploratory-100m transcripts (12 files) re-fetched from live main;
   gate replay fields 4-8 agree 8/8 node-exact with this battery's
   transcripts; third fields 3-8,10- (row label excluded, the two run
   sets use different row labels) agree 4/4 including ttOverwrites,
   quads and memoPower. This confirms on a third host the 197th
   README's claim of node-exact agreement with the published
   exploratory runs. The extracted cross-check records ship as
   `output/crosscheck-158-exploratory-data.json` (with per-file
   sha256) so a later host can re-fetch the 158th kit and compare
   (gates 3.1-3.4).

## Tamper controls (live-measured, then pinned)

- T1 (mirror README +1 byte): rc=1, gates {1.2}
- T2 (gate pp1 +1 byte appended after the last line): rc=1, gates
  {1.2} only - the appended byte is outside the replay line and
  semantically inert; detected by the sha256 intake. Disclosed.
- T2b (gate pp1 interior node bump): rc=1, gates {1.2, 2.2, 2.6, 3.2}
- T3 (third A interior node bump): rc=1, gates {1.2, 2.4, 2.6, 3.3}
- T4 (own cross-check data record bump): rc=1, gates {3.2}
- T5 (log ALL_COMPLETE -> ...X substring): rc=1, gates {1.2} only -
  the tampered string still contains the pinned substring; detected
  by the sha256 intake. Disclosed.
- T5b (log ALL_COMPLETE line dropped): rc=1, gates {1.2, 2.7}
- T6 (mirror MANIFEST entry hash rewritten): rc=1, gates {1.2, 1.3}
- T7 (input r818 +1 byte): rc=1, gates {1.2, 2.8}

## Reproduction

```
python3 scripts/verify-r818r847-battery-shv-shv-two-hundred-first-host.py <mirror-197>
```

Mirror is the 197th kit fetched from main (25 files, kit layout).
17 gates, offline, fail-closed. Capture convention: stdout + a
trailing `rc=0` line; 3 runs byte-identical.

## Honest limits

- The 100M searches are NOT re-run on this host (that would take
  hours); the verification is transport-integrity + re-derivation
  from the raw transcripts + the live cross-check against the 158th
  kit's independent run set.
- check.py/build.py not run (sandbox has no repo clone; customary
  disclosure).
