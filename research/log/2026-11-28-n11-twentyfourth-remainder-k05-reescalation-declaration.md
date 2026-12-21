# Declaration: n11 k05-k08 15M WIN-stop re-escalation (single-owner, publish-then-execute)

Single-owner declaration by the long-term 11x11 lane. Published BEFORE
the fresh escalation runs of this Part. Any parallel lane must not
escalate k05-k08 until this Part's completion log appears.

## Scope

Fresh 15M WIN-stop re-escalation of the four still-parked
class-34269 keys k05-k08 of the twenty-third ladder-top selection,
in the registered WIN-stop order **k05 -> k06 -> k07 -> k08**
(stage-1 2M UNKNOWN, published twentieth escalation kit `44290797`
standing record; k04 was resolved WIN at the previous Part
`83af80a8`).  A key resolved WIN stops the batch; keys after the
WIN stay parked.
Declaration HEAD pin:
`d16be21bc6fb1083f273f8bf233736129e4be356` (current main HEAD at
declaration time, re-fetched immediately before publication).

## Registered protocol

- Runner: jsreplay replica sha256 `84585617...` (fetched fresh from
  main, sha-verified on this host), fresh cold solver per row,
  budget-pinned `--only=5 --memo=22`, per-key cold pair (two
  sequential fresh runs) at budget 15,000,000.
- Input rows byte-identical to the published twenty-third remainder
  reescalation kit `83af80a8` (MANIFEST sha match: k05 `cda90fe6`,
  k06 `c852ac2a`, k07 `6ab85ee0`, k08 `9413c81e`); calibration
  `cal-u01` `52d79efc`.
- Pre-declaration scratch calibration (disclosed): u01
  `1153485622925590528:0` @2M on this host: result 0, nodes
  2,000,000, forbidden quadruples 95,670 - VALUES identical to the
  published twenty-third remainder kit calibration raw (raw sha
  `05ce2090...` byte-identical to the published raw; wall_s 9).
- Stage-1 is NOT repeated: the published twentieth escalation kit
  `44290797` stage-1 2M cold pairs remain the standing stage-1
  record for all four keys.
- Keys (graph-invariant facts inherited from the published
  twenty-third remainder escalation batch-summary, not recomputed
  here): k05 `1152921504624672770:68719476736` (s5 956329, legal
  84, owner union [34080, 34081, 34269, 34903]) / k06
  `1152921504624676864:68719476736` (s5 957713, legal 88, [34207,
  34269, 34912]) / k07 `1152921508919640064:68719476736` (s5
  958080, legal 76, [34255, 34266, 34269]) / k08
  `1152921504607899648:73014444032` (s5 958143, legal 76, [34269,
  34912]).
- Head basis: `merged-exact-s5-chain-plus-k04-941211-15m-20261128.cache`
  sha256 `d1d68c24...` (6,912 rows WIN 230 / LOSS 6,682, k04
  adoption kit `7112f647`, reaudited `4b2dff1e`).
  Concurrently-owned lanes may move the head in parallel; this Part
  is path-independent of them.

## Non-claims / status guard

- NO verdict consumed here even if a key resolves: a WIN(1) or
  LOSS(2) row from this single-implementation replica is
  bookkeeping until the C++ second-implementation scrutiny gate
  plus a third-implementation corroboration accept it in a later
  Part.  The standard 11x11 empty board, the 19 central-reply
  roots, the two-stone root {60,27}, the third-move pair
  {100,108} and every closure class (34269 included) stay UNKNOWN.
  Nodes and wall_s are bookkeeping, never verdicts.
- This lane runs without access to the user's computer (scheduled
  task); publication is via the GitHub API only.
