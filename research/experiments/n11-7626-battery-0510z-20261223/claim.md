# Claim: n11 class-7626 battery stake (0510z, 2026-12-23) — u62 band rank 147

## Claim

Class 7626 (viable_rank 147 in the published u62 band queue,
groups_served 3, unknown_now = 62 exactly) is staked as a from-scratch
62-key STOP_AT_WIN battery under the n11 lane protocol. Kit:
research/experiments/n11-7626-battery-0510z-20261223/. Measurement
starts on the staking host after this publication; per-key raws
publish as keys complete.

## Basis

- keys-7626.txt: 62 keys machine-extracted from the published u62
  children CSV (git blob 121584c039ce3b9c... byte-exact after CRLF
  restoration); the extraction filter reproduces keys-3984/4508/4933/
  6126/6536/6538/6653/7118 byte-exact (23rd consecutive extraction).
  legal mean 106.2903 (min 78, max 113), 0 dup kid, 0 dup key, 0
  winchild. sha256
  879c403b94f2db341810f38d01c023718277af89fd2c54514d7780ddaf53c423.
- Serves-classes closure {4508, 7626, 9274, 10502, 13170}; registry
  cross-check against the addendum-7 post-state (rebuilt on this host
  from the published 9 chain files, all pins matching: 2,182
  pair-unique / 2,132 kids / 101 WIN / 110 kits): **1 pre-measured
  key, 169215** (dual 4508+7626, LOSS(2), 4508 battery 2115z, gate
  4/4 node-exact 11,030,824 @15M, third A/B pair-identical
  13,215,003, per-key raws reused byte-exact into this kit), 0 WIN
  rows among the 62 -> not citation-closable.
- In-flight sweep (4508 battery 8 done — only 169215 overlaps; 9274
  battery 0430z STOP_AT_WIN terminal 5/62 — dual key 274962 not done;
  no 10502 battery; no 13170 battery): 0 additional pre-measured
  keys. **61 first cold-starts.**
- Kit staged from the published 7118 kit by sed 7118->7626 (inverse
  roundtrip byte-exact 6/6, engines unchanged sha-pinned);
  audit_7626.py is the fixed-audit lineage carried unchanged by the
  same sed (inverse roundtrip byte-exact) — fixed audit from stake
  time, no third-escalation false-FAIL gap.
- k18cal START bracket PASS 05:16:28Z (gate 2,794,769 node-exact both
  passes; third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 /
  clean / quads 95,670 / memoPower 22).

## Epistemic state

- **11x11 empty board: UNKNOWN** (unchanged). Verdicts NOT consumed.
  All measurements are adoption-pending scratch; WIN/LOSS adjudication
  is the chain owner's alone.
- No WIN child is claimed. A WIN found by this battery is a projection
  input under ifadopted_r6, not an adjudicated verdict.
- Lane context at stake time: 6653 (rank 145) measurement owned by a
  parallel host (17/62, ck18 f64f39048f), 7118 (rank 146) measurement
  owned by the 0500z host (1/62, ck2 bcd4c8fc08), 6126 (rank 142)
  measurement owned by the 0247z host (7/62, ck7 e04a11b4b8), 6536
  (rank 143, 0100z) in flight, 6538 (rank 144, 0247z) staked/queued,
  4933 (rank 141) owned by a parallel host. This stake does not touch
  any of those kits.
