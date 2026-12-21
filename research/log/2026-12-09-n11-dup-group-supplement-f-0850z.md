# n11 session log: dup-group supplement F (r649==r5954 GATE+1THIRD) — 08:50Z

Session: 2026-12-09 ~08:45Z long-term-lane session (third party).
Earlier this session: r2774 re-parse kit published (`b068bc91`),
pinned row-level scan rerun (groups=40 conflicts=0 unchanged, rows
with markers 2083 -> 2099 mid-flight), pinned dup-group verifier
rerun (25 PASS / 1 expected obsolete-line FAIL; r5960/r5967
obligations still open, r5969 still unmeasured on 14170), 14165 lane
reclaimed and relaunched (claim `4c3f8189` BEFORE relaunch; driver
resumed at r5821 third pair, deadline 10:45Z).

## Supplement F

Supplement E deferred the r649==r5954 third upgrade ("third raws
pending on owner lane"). The 14170 owner's interim closures #3
(`81bb3866`) closed r5954; its third raws are now on the 14170
mount. This kit verifies them from primary files and upgrades the
group to GATE+1THIRD (supplement D precedent):

- gate both sides WIN(1) @ 4,207,891 @ 15M, 4/4 node-exact across
  independent drivers;
- third on the 14170 side WIN(1) @ 4,916,116 @ 15M, A/B
  pair-identical (walls 29.56/30.03), clean;
- two-impl agreement on the 14170 side; 143rd gate lane has no
  r649 third raws (gate-only pin, no obligation);
- F1-F7 7/7 PASS, SUPPF_BAD=0, 2 runs byte-identical (sha256
  `3bae196e5d19889f...`).

One script bug caught by its own run before publication: F1
compared the wrong worklist column as s5_index (field 6 instead of
field 1); fixed, no kit defect found.

Census effect: no group-count change (still 40 closed groups for
the next gather); one group upgraded in verification depth.

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2, all closure classes UNKNOWN at
all times. No verdict consumed; nodes/wall_s are df-pn bookkeeping,
not win/loss distance. check.py / build.py not run (no repo
checkout; customary disclosure). User's computer unreachable
(scheduled task run).
