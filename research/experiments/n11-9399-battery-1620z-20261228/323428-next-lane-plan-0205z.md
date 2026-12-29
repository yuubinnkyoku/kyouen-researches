# 323428 next-lane plan (0205z long-term lane, 2026-12-29)

Correction of the deferral record: the takeover3/takeover4 stakes called
323428 "prior INDET@30M+60M, full escalation ladder expected". The
published 12741-kit record is more precise and more favorable:

- gate pp1-pp4 @15M: INDET budget-exact (result=0, nodes=15,000,000,
  4/4) -- n11-12741-battery-0830z-20261225/output/raw/gate-323428.txt
- gate b1-b4 @30M: INDET budget-exact (result=0, nodes=30,000,000,
  4/4, wall ~562-584s/pass)
- third A/B + A30/B30 @30M: INDET runlimit:cap (nodes=30,000,001,
  pair-identical, wall ~278-312s/pass)
- supp third A60/B60 @60M: **LOSS(2) pair-identical clean,
  nodes=44,228,329, ttHits=21,523,835, wall ~316-318s/pass** --
  output/supp/third-323428-60m.txt +
  research/claims/2026-12-26-1845z-323428-supp60-addendum.md

So the ladder is NOT open-ended: the third implementation already
resolves LOSS(2) at the 60M cap on the published record. Per the
12741 addendum's epistemic reading, what is missing for a full
two-impl LOSS(2) is the GATE side at 60M (the 12741 closure left
323428 as its one INDET-at-30M terminal row; third-only resolution
is not a two-impl verdict).

## Recommended next-lane procedure (dedicated session-start run)

1. Session start (first 5 minutes, 956122 structural lesson):
   per-key invocation, NOT the slice runner:
   `bash scripts/measure_one_9399.sh 323428 1152921504608946208:262144 104`
   Cold ladder: legal + pp1-4 @15M + b1-b4 @30M + third A/B @30M +
   A30/B30 @30M -> INDET-at-30M done marker (audit accepts it as a
   third-escalation record, 810161 ck45 precedent). Projected ~70 min
   solo on 2 cores (~140 min co-hosted with another battery).
2. supp60 (the decisive rung, 956122 supp60 precedent,
   supp60-956122-resume.sh in the 34070 kit):
   gate c1-c4 @60M (4 passes, est. ~19 min/pass at full speed from
   the 30M wall ~570-585s; resolves early if LOSS confirms) +
   third A60/B60 @60M (~5.3 min/pass, prior resolved at 44.2M nodes).
   If gate c1-c4 @60M resolves result=2 node-exact 4/4: two-impl
   concordance with the 60M third -> full LOSS(2) resolution for the
   9399 raws (and the 12741 record's missing gate confirmation).
3. Publish: ck with the escalation note (third-INDET-at-30M
   escalated 60M supp, 496101/956122/810161 conventions); audit
   handles the A30/B30 escalation record; disclose the gate-60M
   battery rows in the ck message (audit_9399.py has no c-row branch
   yet, known limit, manual two-impl verification + disclosure per
   the 8459 convention).

Projections: full solo-session cost ~2.5-3h (cold ladder ~70 min +
gate60 ~76 min + third60 ~11 min + publish). Do not co-host with
another battery unless the session is long.

Epistemic state: 11x11 empty board UNKNOWN (unchanged); verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
is the chain owner's exclusive right.
