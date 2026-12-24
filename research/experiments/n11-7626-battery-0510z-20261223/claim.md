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

## Closure (1940z) - STOP_AT_WIN TERMINAL, WIN WITNESS

- Terminal at 47/62 (STOP_FIRST_WIN 56097 21:12:47Z; runner r9 clean
  exit 21:14:48Z). Measured set: 45 LOSS(2) (43 @15M + 274960 @30M
  battery), **1 WIN (56097)**, 1 INDET@30M (274934, third still
  INDET at the 30M cap, 60M supplement not needed for the terminal);
  15 unmeasured (completeness not claimed, STOP_AT_WIN terminal per
  the 3984 1/62 precedent).
- WIN witness 56097 (u62 children CSV priority 4861,
  serves_classes {7626} only - no dual-closure partner): gate pp1-pp4
  4/4 fresh-cold WIN node-exact 5,007,531 result=1 @15M; third A/B
  pair-identical WIN 5,814,136 / ttHits 3,247,607 / ttOverwrites
  1,646,861 / clean; legal 78 (derived==expected); done marker
  21:12:47Z; stop-first-win.txt single STOP_FIRST_WIN line.
  56097 is a WIN costchild witness for class 7626, adoption-pending
  scratch, a projection input under ifadopted_r6, NOT an adjudicated
  verdict; adjudication is the chain owner's alone. Cross-host xcheck
  pending per the 1500z convention.
- The 4 dual-service keys (169215/274962/250354/272612) all measured
  LOSS(2): no second-class closure via them.
- k18cal brackets all pins matched: START 05:16:28Z (stake), 19:54:06Z
  (1940z takeover), 20:58:58Z (post-reset), END 21:18:15Z (gate
  2,794,769 node-exact both passes, third 3,206,199 ttOv 66,792
  clean on every bracket).
- merge_raw 196 gate / 102 third rows priority order (sandbox-side
  byte-exact concatenation of the published per-key raws, git blob
  sha1 verified); costchild-verdict-7626.csv 47 rows 0 mismatches
  (45 LOSS + 1 WIN + 1 INDET@30M), 4 third-escalation notes
  (274524/274926/274934/274958).
- audit_7626.py closure-side WIN-validation fix disclosed (sha256
  e9b776e58b21... stake -> 71439c7118dc... terminal; the 0057z
  closure-side fix precedent): accepts a WIN key iff res15 == resfin
  == third result == 1, gate 4/4 WIN-uniform node-exact at the
  resolving cap, third A/B pair-identical, and exactly one
  STOP_FIRST_WIN line naming the key; WIN rows on any other key FAIL.
  Fixed audit on the terminal set 47/47 PASS 0 FAIL.
- Epistemic state: 11x11 empty board **UNKNOWN** (unchanged);
  verdicts NOT consumed; all rows adoption-pending scratch.
