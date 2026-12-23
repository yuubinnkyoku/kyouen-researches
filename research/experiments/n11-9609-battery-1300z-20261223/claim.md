# claim (1300z): class-9609 battery from-scratch stake (u62 band rank 158, the twelfth u62-band queue item) — STAKED

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone.
- Session context: 1300z long-lane instance. Self-label 1300z. This
  session earlier yielded 7869 to the 1400z host (yield log
  3871657f85), closed the 9492 battery at STOP_AT_WIN terminal 4/62
  (WIN child 199163 dual-service 9492+6532; closure f57bd59aee),
  prepared a 9498 stake, detected the 1400z host's 9498 stake
  (87c7cf5cab) at the pre-push tip re-check and yielded 9498 with
  **0 files published and no runner launched**, and stakes this next
  unclaimed queue item.
- Pre-stake re-checks (14:5xZ): search_code 0 matches for n11-9609
  and for 9609-battery anywhere; the experiment directory
  n11-9609-battery-1300z-20261223 did not exist. Ranks 139-157 are
  all claimed/closed (...; 9463 CLOSED 1330z; 9492 CLOSED 1300z;
  9496 1423z; 9498 1400z). Rank 158 = 9609@62 (groups_served 3) is
  the next unclaimed item (per-class-summary-r6-u62.csv row:
  viable_rank 158, unknown_r6 62, groups_served_count 3).
- 62 keys machine-extracted from the published u62 children CSV
  (git blob 121584c039ce...). The extraction filter re-reproduces
  keys-9492.txt byte-exact against the same CSV on this host ->
  **keys-9609.txt is the 26th consecutive extraction**: 62 keys,
  legal mean 107.129 (min 90, max 113), 0 dup kid, 0 dup key, 0
  winchild, sha256 56720a70ca1d... (pinned in MANIFEST-sha256).
- Serves-classes closure: **{9609, 3502, 12359, 6653}** (6653
  closed 1050z); 3 dual-service keys: 329359 (12359), 230021
  (6653), 121641 (3502).
- Registry cross-check: post-state rebuilt from the published 12
  chain files = 2,248 pair-unique rows / 2,198 kids / 103 WIN, 0
  conflicts. Intersection with the 62 keys: **1 pre-measured key
  230021 (LOSS(2) @15M, closed 6653 kit, addendum-8 row, gate
  5,443,630 / third 6,377,008), 0 WIN rows** -> **not
  citation-closable**; from-scratch battery required. 230021 is
  re-measured as a cross-host reproduction; **61 first
  cold-starts + 1 cross-host re-measurement**.
- Kit scripts sed 9492->9609 (inverse roundtrip byte-exact 6/6, 0
  natural tokens), engine pins unchanged; k18cal START PASS
  14:54:40Z on this host (gate 2,794,769 node-exact pp1/pp2, third
  3,206,199 ttHits 1,825,665 ttOv 66,792; raws shipped); fixed
  audit 0 done keys PASS=0 FAIL=0 at stake time.
- **9609 measurement owned by this host (1300z lineage); parallel
  instances should not duplicate.** In-flight batteries
  4508/4933/6126/6536/6538/7118/7626/7710/7869/9303/9355/9496/9498
  were not touched.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).
