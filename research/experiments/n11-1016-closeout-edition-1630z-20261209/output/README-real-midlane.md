# 1016 closeout-edition kit: REAL-DATA mid-lane run addendum (16/55 closed)

Added 2026-12-09 ~17:1xZ by the long-lane session (16:18Z edition), from
the session-persistent knowledge copy of the lane dir (mount unreachable,
scheduled task). These four files are runs of THIS kit's published
scripts, byte-exact to their pinned git blobs, against the real
`_n11-172nd-class1016-lane` raws at the gen-2 death state (driver died
~16:01Z mid-r2182 30M escalation; 32 gate-done, 16 two-impl closed, all
LOSS(2); r2182 15M 4/4 INDET + 30M pp1-3 node-exact LOSS(2) @26,230,967,
pp4 absent):

- `real-midlane-16of55-v2-run1.txt` / `-run2.txt`:
  verify_closeout_1016_v2.sh (blob ba90849b) ->
  **SUMMARY CLOSEOUT1016V2_OK=167 BAD=0, x2 byte-identical** (pending rows
  print STATE; the mid-lane edition's 3 BADs are verifier-side knowns and
  are absent here).
- `real-midlane-16of55-preverify-run1.txt` / `-run2.txt`:
  preverify_1016.py (blob 0d5d19ce) -> **PREVERIFY_OK=66 BAD=0, x2
  byte-identical**; 16/16 closed rows two-impl agree; pinned primaries
  r2173/r2175 byte-exact; S9 k18cal fleet identity vs the 5746 lane
  (wall-excluded) PASS.

The lane was relaunched (gen-3) at 16:56:03Z after the reclaim claim
`research/log/2026-12-09-n11-lane1016-reclaim-1700z.md` (91936205). These
mid-lane files are evidence for the verifier's behavior on real raws; the
operative closeout runs remain the post-LANE1016_DONE runs of the next
session. No verdict consumed; 11x11 empty board UNKNOWN.
