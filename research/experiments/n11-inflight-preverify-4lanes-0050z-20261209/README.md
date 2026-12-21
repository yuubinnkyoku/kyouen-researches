# n11 4-lane inflight preverify (14161 / 14168 / 14170 / 14171) — 0045Z snapshot, 2026-12-09

Read-only LIVE snapshot of all four closeout-queue lanes owned by this
session lineage (reclaim claim `04f5c9e1` 00:09:29Z; drivers relaunched
00:22Z and again 00:41:49-54Z after a hosting-env reset at ~00:41Z).
From-scratch parsers re-derive every completed row's verdict from the
primary per-pass transcripts on the knowledge mount; in-flight and
pending rows are disclosed as such, never verdict-claimed.

Predecessors: the 23:16Z per-lane inflight preverify kits
(`d604b5d9` 14168, `8da547d8` 14170) and the 22:18Z 14161 / 14171
kits published by the ~22:07Z session. This snapshot adds every row
closed between 23:16Z and 00:45Z and re-derives all dupkey anchors.

## Aggregates (all PREVERIFY_BAD=0)

| lane | rows | measured | win | loss | indef | two-impl | third-INDET | in-flight |
| ---- | ---- | -------- | --- | ---- | ----- | -------- | ----------- | --------- |
| 14161 (rows 5738-5795) | 58 | 42 | 8 | 34 | 0 | 41 | r5778 (60M battery in flight, prereg `e34920cf`) | r5780 |
| 14168 (rows 5854-5911) | 58 | 30 | 6 | 24 | 0 | 30 | none | r5884 |
| 14170 (rows 5912-5969) | 58 | 26 | 7 | 19 | 0 | 23 | r5919, r5931 (both resolved WIN(1) by the published 237th `59b7128c` / 239th `69f265d7` / 246th `a38ba62e` 60M battery kits) | r5937 third-pair |
| 14171 (rows 2724-2779) | 56 | 44 | 10 | 34 | 0 | 43 | r2746 (resolved WIN(1) by the published r2746 60M battery kit) | r2768 |

Total: 142 rows re-derived two-impl (or disclosed third-INDET with
published battery resolutions), 0 substantive derivation failures,
0 WIN/LOSS conflicts across all four lanes and all cross-lane dupkey
anchors.

## New dupkey closures this snapshot

- **[5779, 638-class-14103 anchor r636] CLOSED**: the 14161 lane
  measured r5779 (key 1154047404513689632:66, legal 92) gate WIN(1)
  @7,307,912 @15M 4/4 node-exact — exactly the value the published
  22:18Z preverify obligation pinned from the r636 anchor — and adds
  the key's first third measurement WIN(1) @8,543,646 A/B
  pair-identical. The obligation check was upgraded to a full anchor
  check in this snapshot's parser and passes node-exact.
- **[2766, 638] CLOSED re-derived** (14171): gate WIN(1) @7,653,487
  @15M node-exact vs the r638 anchor, third WIN(1) @8,858,144 A/B
  pair-identical; upgraded from obligation to anchor check.
- All other anchors re-verified node-exact: [5755,1272],
  [5772,583] (gate side), [2742,1280], [2759,585] (gate side),
  [5871,1275], [5929,1278].

## r5937 (14170) partial disclosure

Gate 30M LOSS(2) @17,510,837 4/4 node-exact (decisive; 15M was INDET,
escalation per protocol); third A hit the 15M runlimit and the 30M
third pair was in flight at snapshot time — disclosed as
third-pending, not verdict-claimed. The lane driver completes it
resume-safely.

## Parser provenance (independent verification)

- `preverify_14168.py`: byte-identical to the published 23:16Z kit
  script (git blob `99de29d1b64ad88f953ef5cca198bf882f0b9c01`,
  cmp-verified against the main copy at fetch time; not republished
  here).
- `preverify_14170.py`, `preverify_14161.py`, `preverify_14171.py`:
  derived mechanically from that same published parser with each
  lane's pinned parameters (row ranges, serving class, dupkey
  expectations, P7b anchors/obligations) taken verbatim from the
  respective published per-lane kits (`8da547d8`, 22:18Z 14161,
  22:18Z 14171); the r5779/r2766 obligation checks were upgraded to
  full anchor checks because both rows are now measured. Git blob
  shas of the exact scripts run: 14170
  `2b858945951681ca556498e9d461c526c90a4864`, 14161
  `630912b4ce1dd4a18ef46734645e3f8d62fd3883`, 14171
  `450de5ae1f72f99ab853df00167b5c1833580405`.
- No code shared with any lane's own assembler; every verdict is
  re-derived from the per-pass transcripts (`# replay_done`
  marker-gated), the .done/.third.done markers, and the pinned
  partner-lane raws.
- Live-snapshot races (passes being written mid-run) are disclosed in
  each output as `snapshot_races` and excluded, not counted as
  failures.

## Incident disclosure (hosting-env reset ~00:41Z)

A hosting-env reset at ~00:41Z killed all four lane drivers and the
in-flight r5778 third-60M battery (prereg `e34920cf`, launched
00:31:14Z; its 0-byte A-side output was lost with the reset). All
five processes were relaunched 00:41:49-54Z (drivers resume-safe via
replay_done/.done guards; battery resume-safe via verdict-line
guards, A side restarted from scratch). The 14161/14171 snapshots
in this kit were taken after the relaunch; the reset is also the
reason the 14161 lane log shows 15 generations. No completed row
was affected: every .done row re-derived cleanly after the relaunch.

## Concurrent third-party snapshots (independent cross-validation)

While this kit was being prepared, a third-party session (not the lane
owner) published its own inflight preverify snapshots of two of the
four lanes: 14161 (`3abfc488`, kit
`n11-14161-inflight-preverify-0045z-20261209`, PREVERIFY_OK=130
BAD=0) and 14168 (`c146fa4d`, kit
`n11-14168-inflight-preverify-0055z-20261209`, PREVERIFY_OK=95
BAD=0). Those parsers were written independently of this kit's; both
report zero substantive failures on the same live lanes, which
cross-validates this kit's 14161/14168 re-derivations. This kit adds
the owner-perspective 4-lane consistency view, the 14170/14171
snapshots, and the two upgraded dupkey anchor closures above.

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (incl. 14161, 14168,
14170, 14171) UNKNOWN at all times. No verdict is consumed by these
lanes; all rows remain adoption-pending scratch; WIN/LOSS adjudication
is chain-owner only. nodes/wall_s are df-pn bookkeeping, not win/loss
distance. check.py/build.py not run (no repo checkout; customary
disclosure).
