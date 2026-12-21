# Declaration: n11 k07 958080 15M WIN-stop re-escalation (single-owner, publish-then-execute)

Single-owner declaration by the long-term 11x11 lane.  Published
BEFORE the fresh escalation runs of this Part.  Any parallel lane
must not escalate k07/k08 until this Part's completion log appears.

## Scope

Fresh 15M WIN-stop re-escalation of k07
`1152921508919640064:68719476736` (s5 958080, legal 76, owner
union [34255, 34266, 34269]), the next parked key of the
twenty-third ladder-top selection in the registered WIN-stop
order (k06 was resolved WIN(1) at the k06 957713 15M reescalation
kit `62de7a88`; k06 pillars `fc1b17a9`, canonical adoption
`bba7f133`, reaudit `a6730f67`, completion logs `14770743` /
`e4b09c9ac` / `8aef9f2b`; the new canonical head of record is
`30c2e418...`, 6,914 rows WIN 232 / LOSS 6,682).  A k07 resolved
WIN stops the batch; k08 stays parked at the published stage-1 2M
UNKNOWN (twentieth escalation kit `44290797` record stands).
Declaration HEAD pin:
`8aef9f2b36a62384dd48c57f8facd9fd7bc6def7` (current main HEAD at
declaration time, re-fetched immediately before publication).

## Registered protocol

- Runner: jsreplay replica sha256 `84585617...` (byte-identical on
  this host to the sha pinned in the published twenty-fourth
  remainder kit MANIFEST and republished byte-identically in the
  k06 reescalation kit `62de7a88`, verified on this host), fresh
  cold solver per row, budget-pinned `--only=5 --memo=22`,
  per-key cold pair (two sequential fresh runs) at budget
  15,000,000.
- Input row byte-identical to the published k06 reescalation kit
  input (MANIFEST sha match: k07 `6ab85ee0`, verified on this
  host).
- No new calibration run: the runner sha is identical to the
  twenty-fourth remainder kit's pinned runner, whose @2M
  calibration raw `05ce2090` (fq 95,670) stands.
- Pre-declaration scratch (disclosed): TWO k07 @15M scratch runs
  on this host (a scratch cold pair) returned **WIN(1) at nodes
  4,701,704 (31.3% of the 15M budget), forbidden quadruples
  95,670, both passes node-identical, raws differing only in
  wall_s (scratch raws `d19a7d15...` / `51942f2c...`)**.  The
  fresh post-publication cold pair MUST reproduce result 1 /
  nodes 4,701,704 / fq 95,670 exactly and be byte-identical to
  the scratch raws except wall_s.  If the fresh pair reproduces
  the WIN, WIN-stop fires at k07 and k08 stays parked; any
  deviation aborts the Part (no adoption-side use).
- Owner union [34255, 34266, 34269] inherited from the published
  twenty-third remainder escalation batch-summary (graph-invariant
  from the frozen graph `54f9c364`), not recomputed here.  The
  published k06/k07/k08 owner-status premeasure (commit `192331f3`,
  measured at BASE `d1d68c24`) says k07's non-serving owners 34255
  and 34266 are unknown -> the adoption-side naive 2-flip
  prediction [34255, 34266] stands registered for a LATER
  adoption Part, to be re-measured at the then-current head (the
  k06 reaudit moved the ladder: 34912 entered at rank 46, 721
  exited; 34255/34266 are unaffected by that churn but their
  statuses MUST be re-measured fresh before any k07 adoption
  declaration).
- Head basis: `merged-exact-s5-chain-plus-k06-957713-15m-20261129.cache`
  sha256 `30c2e418...` (6,914 rows WIN 232 / LOSS 6,682, k06
  adoption kit `bba7f133`, reaudited kit `a6730f67`, completion
  log `8aef9f2b`).  Concurrently-owned lanes may move the head in
  parallel; this Part is path-independent of them.

## Non-claims / status guard

- NO verdict consumed here: a WIN(1) row from this
  single-implementation replica is bookkeeping until the C++
  second-implementation scrutiny gate plus a third-implementation
  corroboration accept it in a later Part.  The standard 11x11
  empty board, the 19 central-reply roots, the two-stone root
  {60,27}, the third-move pair {100,108} and every closure class
  (34269, 34255, 34266 included) stay UNKNOWN.  Nodes and wall_s
  are bookkeeping, never verdicts.
- This lane runs without access to the user's computer (scheduled
  task); publication is via the GitHub API only.
