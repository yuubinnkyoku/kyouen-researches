# n11-6475 battery (0250z session, 2026-12-22) — class 6475@60 cost-child battery

Class 6475 (viable_rank 100 under ifadopted_r6, u60 band, groups_served 3;
per-class-summary row `100,6475,60,60` of the published u60 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u60).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-22-0250z-6475-battery-claim.md).

Selection note: u60 ranks 95-99 are in flight under other sessions (11605
under 2235z, 3717 under the 0045z takeover-resume session, 5947 under 2345z,
6397 under the 0155z takeover-resume session, 6419 under 0155z). Next
unclaimed in the published rank order is u60 rank 100 = 6475@60. Claims
listing re-checked at stake time: no 6475 claim exists.

## Host disclosure (new for this kit)

This battery runs on a remote execution sandbox (2 vCPU Intel Xeon 6985P-C,
node v22.23.5), not the usual local host. The n11 lane engines are
deterministic and cross-host determinism is established lane convention
(k18cal rr brackets in the 2015z session); the fail-closed k18cal bracket
pins are verified on THIS host before any measurement (see output/raw
rr-gate rows), so a pin mismatch aborts the battery before a single key
is measured.

## Keys

- input/keys-6475.txt: the 60 class-6475-serving rows of the published u60
  worklist CSV (next-bracket-children-r6-u60.csv, worklist priorities
  11..6163) extracted in priority order with the s5_index as key id.
- Machine-checked at staging (from the published CSV, not by hand): 60 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  104.8500 (min 90, max 112).
- Dual-service keys: 1 (223656 also serves 12914; the 12914 battery was
  claimed on 2026-12-19 (0300z) and is not in flight; the key is re-measured
  here per the dual-service convention; cross-battery determinism vs any
  published partner measurement is checked at audit time).

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_6475.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (same closed lineage as the
  6419/3717/13811/34917/34885/34106/27514/29892 kits): measure_one_6475.sh per
  key, parallel_slice_6475.sh launcher (maxpar=2 on a 2-vCPU host),
  merge_raw_6475.sh deterministic merged-raw rebuild in published priority
  order. Resume-safe per-key raw + done markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the published 6419 kit (closed lineage),
  sha-verified at staging and fail-closed in the drivers.
- build_verdict_6475.py includes the disclosed 60M supplementary-escalation
  rule from the 3502 closure (consumes an A60/B60 pair only when the 30M
  pair is INDET; third_cap=60000000). Inherited byte-exact from the 6419
  kit via the machine sed path (including its cosmetic mojibake in the
  60M note string, kept for lineage transparency).
- Publication policy (env-reset lessons): publish per-key raws at every key
  completion / small batch, and publish a WIN child's raws immediately at the
  stop marker before any supplementary measurement.

## Status

- **IN PROGRESS (0250z session; 27/60 keys done at slice2 SLICE_END
  04:32:51Z, all LOSS(2) two-impl, 0 WIN, 0 legal mismatch, all third
  A/B pairs identical; slice3 in flight from prio 29 = 40553).**
- Env reset ~03:31Z (Koyeb remote command failure) lost 5 unpublished
  keys locally; all 5 re-measured deterministically in slice2 (207744
  30M-resolved LOSS(2) reproduced). 12 + 15 keys published in
  ck1..ck16; resume from done markers per the log.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged).
