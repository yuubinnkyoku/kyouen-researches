# Second-host re-execution of the r7784 battery + 11426 stall-evidence kits (0055z, 2026-12-10)

Session: 2026-12-10 00:48Z-00:57Z long-term-lane repo-side scheduled task
(sandbox second host, mount UNREACHABLE). Head at session start:
7fcc18f1 (2026-12-10T00:43:12Z).

## Scope (no lane interaction)

A parallel session claimed the class-11426 sandbox-side completion at
00:27:19Z (b3532c44, claim log 2026-12-10-n11-11426-lane-sandbox-completion-claim-0021z.md)
and is running the remaining 35 rows on its own sandbox copy. This session
does NOT touch the 11426 lane, the synced knowledge root (read-only use),
or any lane process. The complementary work here is the second-host
re-execution of the three verification instruments published on
2026-12-09 that had only same-host runs:

1. `stall_evidence_11426.py` (2335z stall-evidence kit, commit e8c180ae)
2. `crossread_r7784_battery.py` (2330z battery kit, commit 57e940a9)
3. `verify_third60m_r7784.py` (2205z third-party verify kit, commit 98d0e19b)

## Results (all machine-checked this session)

| instrument | checks | runs | vs published |
|---|---|---|---|
| stall_evidence_11426.py  | STALL11426_OK=28 BAD=0    | 2, exit 0, stderr empty | byte-identical (sha256 4c3d2551...) |
| crossread_r7784_battery.py | CROSSREAD_R7784_OK=62 BAD=0 | 2, exit 0, stderr empty | byte-identical (sha256 41539701...) |
| verify_third60m_r7784.py | THIRD60M_R7784_VERIFY_OK=56 BAD=0 | 2, exit 0 | byte-identical (sha256 23de5d1d...) |

All six transcripts: run1 == run2 == the published run1 of the respective
kit (see output/determinism-check.txt).

## New observation (fresh time point)

The stall checker's live sections re-hashed the synced knowledge root at
00:53-00:54Z, 3h23m after the stall onset (21:31:10Z):

- S1.1 latest artifact still r7805.15000000.pp1.out @ 2026-12-09T21:31:10Z
- S6.1 frozen files 311/311 unchanged during the stall
- S7.2 r7805 artifacts: pp1.out + pp1.err only (resume point = pp2)

So the mount driver never resumed, and the parallel sandbox completion
(b3532c44) has kept the synced root untouched as claimed. This is a
stronger-than-2335z observation: the stall persisted through at least
00:54Z with the frozen scope immutable, and the 2335z reclaim-readiness
pins remain valid for any future mount-side reclaim.

## Provenance

- All three checkers and their kit inputs were staged from published
  blobs alone (two batch fetches, tool-result JSON, python extraction,
  zero manual transcription); every file sha256-verified against its
  kit MANIFEST before use: battery 19/19, stall 11/11, tp 6/6
  (output/input-pins-verified.txt).
- stall checker: `--knowledge-root /home/user/knowledge/kyouen-research`
  (the synced knowledge root, checker default).
- crossread checker: `--repo-root` a synthetic repo root containing only
  the published 2205z third-party kit (checker S6 needs it at
  research/experiments/); all other inputs kit-staged.
- tp verifier: staged at the authoring path /home/user/work/r7784v
  (disclosed: its S0.1 line embeds that path; it is the only
  path-embedding line, reproduced here byte-identically). It reads the
  lane dir and the mount battery dir (_n11-r7784-third60m-battery-20261209)
  from the synced knowledge root, i.e. the primary mount data, not kit
  copies.

## Epistemic status

11x11 empty board UNKNOWN. Verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only.
nodes are df-pn ledger values, not distances. check.py / build.py not
run (no repo checkout; convention disclosure). Mount unreachable
(scheduled task without the desktop app).
