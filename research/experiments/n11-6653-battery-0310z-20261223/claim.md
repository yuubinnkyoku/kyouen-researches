# Claim: n11 class-6653 battery stake (0310z, 2026-12-23) — u62 band rank 145

**STATUS: CLOSED (62/62 complete 11:25:53Z, all LOSS(2), no WIN child;
verdict CSV + fixed audit 62/62 PASS + k18cal START/END brackets in the
kit README Closure section; adoption stays with the chain owner).**

## Claim

Class 6653 (viable_rank 145 in the published u62 band queue,
groups_served 3, unknown_now = 62 exactly) is staked as a from-scratch
62-key STOP_AT_WIN battery under the n11 lane protocol. Kit:
research/experiments/n11-6653-battery-0310z-20261223/. Measurement
starts on the staking host after this publication; per-key raws
publish as keys complete.

## Basis

- keys-6653.txt: 62 keys machine-extracted from the published u62
  children CSV (git blob 121584c039ce3b9c... byte-exact after CRLF
  restoration); the extraction filter reproduces keys-3984/4508/4933/
  6126/6536/6538 byte-exact (21st consecutive extraction). legal mean
  107.0000 (min 90, max 113), 0 dup kid, 0 dup key, 0 winchild. sha256
  c681e71acabc552075fa58ba2bc8c8916bc7fad98f30ad658e2a09c126567e38.
- Serves-classes closure {3502, 6653, 9609, 12359}; registry
  cross-check against the addendum-7 post-state (rebuilt on this host
  from the published 9 chain files, all pins matching: 2,182
  pair-unique / 2,132 kids / 101 WIN / 110 kits): **0 pre-measured
  keys**, 0 WIN rows among the 62 -> not citation-closable.
- In-flight sweep (3502 battery 8 done, 12359 battery 12 done, no 9609
  battery): 0 additional pre-measured keys. **62 first cold-starts.**
- Kit staged from the published 4933 kit by sed 4933->6653 (inverse
  roundtrip byte-exact 5/5, engines unchanged sha-pinned);
  audit_6653.py from the published fixed audit_6538.py by sed
  6538->6653 (inverse roundtrip byte-exact) — fixed audit from stake
  time, verified 12/12 PASS on the published 4933 done keys before
  staging.
- k18cal START bracket PASS 03:53:31Z (gate 2,794,769 node-exact both
  passes; third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 /
  clean / quads 95,670 / memoPower 22).

## Epistemic state

- **11x11 empty board: UNKNOWN** (unchanged). Verdicts NOT consumed.
  All measurements are adoption-pending scratch; WIN/LOSS adjudication
  is the chain owner's alone.
- No WIN child is claimed. A WIN found by this battery is a projection
  input under ifadopted_r6, not an adjudicated verdict.
- Lane context at stake time: 4933 (rank 141) measurement owned by a
  parallel host (12/62, ck13 6f3fb21a43), 6126 (rank 142) measurement
  started by the 0247z host, 6536 (rank 143, 0100z) and 6538 (rank
  144, 0247z) in flight / queued. This stake does not touch any of
  those kits.
