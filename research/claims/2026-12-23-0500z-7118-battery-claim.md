# Claim: n11 class-7118 battery stake (0500z, 2026-12-23) — u62 band rank 146

## Claim

Class 7118 (viable_rank 146 in the published u62 band queue,
groups_served 3, unknown_now = 62 exactly) is staked as a from-scratch
62-key STOP_AT_WIN battery under the n11 lane protocol. Kit:
research/experiments/n11-7118-battery-0500z-20261223/. Measurement
starts on the staking host after this publication; per-key raws
publish as keys complete.

## Basis

- keys-7118.txt: 62 keys machine-extracted from the published u62
  children CSV (git blob 121584c039ce3b9c... byte-exact after CRLF
  restoration); the extraction filter reproduces keys-3984/4508/4933/
  6126/6536/6538/6653 byte-exact (22nd consecutive extraction). legal
  mean 107.9194 (min 90, max 113), 0 dup kid, 0 dup key, 0 winchild.
  sha256
  43e70457d75f49cea0cae6b9a48b36cc85b23e98379761a800225b4e09c72ad3.
- Serves-classes closure {3984, 6439, 7118, 10056, 12741}; registry
  cross-check against the addendum-7 post-state (rebuilt on this host
  from the published 9 chain files, all pins matching: 2,182
  pair-unique / 2,132 kids / 101 WIN / 110 kits): **0 pre-measured
  keys**, 0 WIN rows among the 62 -> not citation-closable.
- In-flight sweep (3984 battery done {145989} + partials
  {142892, 145579}; 6439 battery done {223358} + partial {200185};
  10056 battery 7 done; no 12741 battery): 0 additional pre-measured
  keys. **62 first cold-starts.**
- Kit staged from the published 6653 kit by sed 6653->7118 (inverse
  roundtrip byte-exact 6/6, engines unchanged sha-pinned);
  audit_7118.py is the fixed-audit lineage carried unchanged by the
  same sed (inverse roundtrip byte-exact) — fixed audit from stake
  time, no third-escalation false-FAIL gap.
- k18cal START bracket PASS 05:03:59Z (gate 2,794,769 node-exact both
  passes; third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 /
  clean / quads 95,670 / memoPower 22).

## Epistemic state

- **11x11 empty board: UNKNOWN** (unchanged). Verdicts NOT consumed.
  All measurements are adoption-pending scratch; WIN/LOSS adjudication
  is the chain owner's alone.
- No WIN child is claimed. A WIN found by this battery is a projection
  input under ifadopted_r6, not an adjudicated verdict.
- Lane context at stake time: 6653 (rank 145) measurement owned by the
  0310z host (14/62, ck15 bfc6ef3e92), 6126 (rank 142) measurement
  owned by the 0247z host (7/62, ck7 e04a11b4b8), 6536 (rank 143,
  0100z) in flight, 6538 (rank 144, 0247z) staked/queued, 4933
  (rank 141) owned by a parallel host. This stake does not touch any
  of those kits.
