# n11 k06/k07/k08 adoption owner-status pre-measurement at BASE d1d68c24

Follow-up to
`research/log/2026-11-28-n11-k05-15m-escalation-independent-verification-and-adoption-premeasure.md`
(same machinery, same disclosed single local modification of the
published k04 941211 reaudit refresh `26db9b6a...`, same sha-verified
pins: graph `54f9c364...`, CACHE `d1d68c24...` (6,912 rows WIN 230 /
LOSS 6,682), update8 `b658290a...`, Board `954d3a10...`, policy
`78655e94...`, quarantine `81d23160...`).  Read-only measurement of
PUBLISHED bytes; the k05 WIN 3-pillars Part remains single-owner
(`a4ac3b2d`); no chain file written.  11x11 verdict status: UNKNOWN
everywhere.

## Measured owner-class statuses at the head of record `d1d68c24`

Owner unions (graph-invariant, inherited from the published
twenty-fourth remainder escalation kit `065bc595`): k06 [34207,
34269, 34912] / k07 [34255, 34266, 34269] / k08 [34269, 34912].

- 34207: base UNKNOWN, win_hit false, status **unknown** (cost 102)
- 34912: base UNKNOWN, win_hit true, status **excluded_now**
  (pre-excluded at d1d68c24)
- 34255: base UNKNOWN, win_hit false, status **unknown** (cost 96)
- 34266: base UNKNOWN, win_hit false, status **unknown** (cost 108)
- serving 34269: excluded_now (win_hit), unknown_now = [956329
  (k05), 957713 (k06), 958080 (k07), 958143 (k08)]

## Conditional naive graph-derived flip predictions (pre-registered)

Each adoption's flip set is, by the win-hit mechanism, a subset of
that key's owner union; the k05..k07 owner unions are pairwise
disjoint on the non-serving classes measured here (k06/k07/k08 share
only pre-excluded classes), so these BASE-side statuses at
`d1d68c24` remain the operative statuses at each later adoption
unless a class already measured excluded_now changes (it cannot flip
back: adoption only adds WIN rows).

- **k06 (s5 957713) IF it resolves WIN at 15M, passes 3 pillars and
  is adopted: exactly ONE flip [34207] unknown -> excluded_now**
  (34912 and serving 34269 pre-excluded on both sides).
- **k07 (s5 958080) IF adopted WIN: exactly TWO flips [34255, 34266]
  unknown -> excluded_now** (serving 34269 pre-excluded).
- **k08 (s5 958143) IF adopted WIN: ZERO flips** - its entire owner
  union [34269, 34912] is ALREADY excluded_now at d1d68c24
  (shared-owner pre-exclusion on both sides; first potential
  zero-flip adoption in this chain).

Each prediction is conditional on the key first resolving WIN under a
fresh 15M declaration (WIN-stop order k06 -> k08; k06-k08 are
currently 2M UNKNOWN parked) plus the C++ gate, third_impl
corroboration and canonical adoption.  The owning lane's reaudit
measurement of record may deviate; these are pre-registered naive
predictions only.  Chain-geometry consequence if all of k05-k08 land
WIN and are adopted: the serving class 34269 ladder unknown_now
4 -> 0, i.e. the class would EXIT the closure ladder and the next
fresh closure-ladder-top selection becomes due.

## Non-claims / status guard

NO verdict consumed. The standard 11x11 empty board, the 19
central-reply roots, the two-stone root {60,27}, the third-move pair
{100,108} and every closure class (34269, 34207, 34912, 34255, 34266
included) stay UNKNOWN.  Nodes and wall_s are bookkeeping, never
verdicts.  This lane runs without access to the user's computer
(scheduled task); publication is via the GitHub API only.
