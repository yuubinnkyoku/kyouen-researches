# n11 r5778 third-60M battery pre-registration (BEFORE launch)

Session: 2026-12-09 ~00:10Z long-term-lane session (owner of the
14161 lane per the reclaim claim `04f5c9e1` 00:09:29Z; driver
relaunched 00:09Z and 00:22Z, running at r5779+ at prereg time).
This pre-registration is pushed BEFORE the battery launch,
following the r2746 prereg `49ce0d8a`, the r1564 prereg
`7f2633bc`, the r5919/r5931 prereg `acc00d42` and the 237th
(59b7128c) / 239th (69f265d7) / 245th (923a8882) kit precedents.

## Main re-check BEFORE prereg (acc00d42 process lesson applied)

Latest main scanned for any existing r5778 resolution immediately
before this push: none exists (the row was first measured by this
session's driver at 00:16:17Z; no other session has published any
r5778 result - the only main mention of "5778" is this session's
own 246th-kit closeout lane-state note). No duplication.

## Why (machine-derived facts, all from the 14161 lane raws)

**r5778** (key 1153062242095202336:66, legal 105, class 14161):
gate 15M 4/4 INDET -> 30M escalation -> 30M 4/4 node-exact
**WIN(1) @29,379,147** (r5778.done 00:16:17Z); third A-side
exhausted both caps (`runlimit:cap`, nodes=30,000,001
second=15,105,256 @30M, 447.12s; the 15M side also runlimit);
B skipped per lane protocol on deterministic runlimit;
r5778.third.done records `0 30000001 30000000 indef`.

The 30M signature (runlimit:cap, field8 ~15.1M, ttOverwrites
~25.8M) is identical to r1016 (class 25835) and r5919 (class
14170) before their batteries; both resolved WIN(1) at the 60M cap
(r1016 @30,333,867, 236th kit fa8e3e81; r5919 @30,483,305, 237th
kit 59b7128c, replicated by the 246th kit). r5778's gate resolved
at 29,379,147 nodes, so the family pattern (third ~1.2x gate
nodes) suggests resolution near ~35M - within the 60M cap.

No dupkey partner exists for key 1153062242095202336:66 (14161
preverify b2f8ca92 P7 groups: [636,5779], [583,5772],
[1272,5755], [2771,5793]; r5778 is in none; lane README carries
no r5778 obligation), so no other row's measurement can resolve
it; only an external higher-cap battery can.

## Battery plan (pinned)

- Re-run the pinned third_impl.js pair (A/B independent runs) at
  the **60M cap**, following the 237th/239th/245th-host and
  246th-replication precedents.
- Engine: fleet pin 08ea958ff59c3234... (byte-exact 237th-kit
  scripts copy, sha256-verified after copy). Invocation identical
  to the lane's own third block: `node third_impl.js
  --lo=1153062242095202336 --hi=66 --stones=5 --legal=105
  --row=5778 --cap=60000000`.
- Outputs on the knowledge mount at `_r5778-third60m-battery/`
  (per-side output + .err + battery log), resume-safe (a side is
  skipped iff its output already carries a valid verdict line).
- Expected wall: the 30M A-side took 447s under the 4-driver load;
  a 60M-side resolving near ~35M nodes should take ~10-12 min per
  side under the same sharing; <=~25 min for the A/B pair.
  Launched with nice 19 (shared-CPU courtesy), deadline-guarded.
- Success criterion: A/B pair node-identical (fields 1-8,10-,
  wallS excluded) with a decisive verdict; two-impl agreement
  check vs the gate verdict (WIN(1)). If the pair is INDET again
  at 60M, record honestly and escalate the decision to the chain
  owner.
- The lane driver keeps running untouched; the lane dir is not
  modified by this battery (external battery dir only).

Epistemic state: 11x11 UNKNOWN; class-14161 UNKNOWN; verdicts NOT
consumed; the row remains adoption-pending scratch; WIN/LOSS
adjudication chain-owner only.
