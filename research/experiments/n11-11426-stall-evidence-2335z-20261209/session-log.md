# Session log: 11426 lane stall evidence + reclaim readiness (2335z, 2026-12-09)

Repo-side long-term-lane session (2330z-2335z). Computer unreachable
(scheduled task run); all work from the synced knowledge root and the
repo via the GitHub connector.

## Context

The 2250z session (KNOWLEDGE.md entry 6) recorded strong evidence that
the 11426 lane driver (pid 470) died or froze at ~21:31:10Z, and
instructed the next mount-side session to reclaim the lane. This kit
converts that observation into a machine-verified, repo-published
record so the reclaim session has a pinned checklist, and so the
"reclaim loses nothing" claim is itself verified rather than assumed.

## What was checked

- 315-file sha256 inventory of the lane output dir (staged as
  `input/stall-inventory-2335z.csv`): latest artifact
  `r7805.15000000.pp1.out` @ 21:31:10Z; no r7805 pp2-pp4; no
  r7806+ artifacts; no DONE marker.
- Mid-flight lane log staged (4882 B, frozen at the `START r7805`
  line): LANE11426_START pid=470 at 20:33:58Z, 25 row START lines,
  k18cal OK, no error-abort lines, no DONE.
- r7805 pp1 staged: replay result=2 nodes=3360587 wall_s=6 with
  `# replay_done` (the resume-safe skip marker).
- 2150z freeze manifest staged byte-exact from the repo blob
  (`8611b6b2...`, git blob SHA-1 gate) and re-hashed live against
  the lane dir: **311/311 frozen files unchanged during the stall**,
  virtual frozen-row log-lines hash reproduced (4648 B,
  `5a4f6365...`). The frozenrows virtual entry semantics were
  re-derived from the published census script before use.
- Lane script staged; resume-safety checks (SKIP done rows,
  replay_done pass skip, DONE emission) verified against its text.

## Checker bring-up

One checker-side bug: the replay-line regex initially read fields
6/7/10 as result/nodes/key; the actual field layout (per the
`# exact replay: id,stones,legal,is_or,budget,result,nodes,wall_s,
key_lo,key_hi` header) is 7/8/10. Caught by the trial run; data
checks never failed.

## Runs

MANIFEST v1 (non-verify) -> run x2: **STALL11426_OK=26 BAD=0**,
byte-identical; README/session-log added, MANIFEST regenerated,
fixed-point re-run x2: transcripts byte-identical, pins valid.

## Note for the reclaim session

Check pid 470 liveness on the mount before restarting the driver.
The lane script is resume-safe, but two concurrent drivers writing
the same pass `.out` would interleave; liveness first, reclaim
second. After LANE11426_DONE: pinned verifier x2 (300 s window),
assemble, census delta, then the 11779 launch (queue order).
