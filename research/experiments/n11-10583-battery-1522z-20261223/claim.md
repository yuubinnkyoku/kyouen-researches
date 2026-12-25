# claim (1522z): class-10583 battery from-scratch stake (u62 band rank 160, the fourteenth u62-band queue item) — STAKED

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone.
- Session context: 1522z long-lane instance. Self-label 1522z. The
  main tip was re-checked before any work. This instance prepared
  rank 159 = 10502 first, detected the 1523z host's stake
  (a744683b58, 15:33:18Z) at the pre-push tip re-check, killed its
  runner (22 s uptime, 0 raws published) and yielded (log
  2026-12-23-10502-battery-1522z.md, commit ae0a163f20). Active
  batteries: 9496 (1423z), 9609 (1300z), 7869/9498 (1400z), 10502
  (1523z). All foreign-owned; none was touched.
- Pre-stake re-checks (15:41Z-15:52Z): search_code 0 matches for
  n11-10583 and for 10583-battery anywhere; 0 mentions of 10583 in
  the last 20 commits; the experiment directory
  n11-10583-battery-1522z-20261223 did not exist. Ranks 139-159 are
  all claimed/closed (...; 9492 CLOSED 1300z; 9496 1423z; 9498
  1400z; 9609 1300z; 10502 1523z stake a744683b58). Rank 160 =
  10583@62 (groups_served 3) is the next unclaimed item
  (per-class-summary-r6-u62.csv row: viable_rank 160, unknown_r6 62,
  groups_served_count 3).
- 62 keys machine-extracted from the published u62 children CSV
  (git blob 121584c039ce...). The extraction filter re-reproduces
  the 1523z-published keys-10502.txt byte-exact against the same
  CSV on this host -> **keys-10583.txt is the 32nd consecutive
  extraction** (cross-host 10502 keys sha256 fb438e3d56f7...):
  62 keys, legal mean 105.306 (min 86, max 113), 0 dup kid, 0 dup
  key, 0 winchild, sha256
  97f38769195886e8d385b0198865f0eecc559eaaa51efba621b72dbb60069c57
  (pinned in MANIFEST-sha256).
- Serves-classes closure: **{4596, 6345, 7710, 9303, 10583, 13248,
  14620}**; 6 dual-service keys: 222332 (6345), 322347 (9303),
  348583 (13248), 272644 (7710), 166839 (4596), 372486 (14620).
- Registry cross-check: addendum-8 post-state rebuilt from the
  published 11 chain inputs = 2,244 pair-unique rows / 2,194 kids /
  111 kits, 0 conflicts (104 WIN rows = 101 pair-unique after 10
  in-chain dups; published pins matched exactly); plus the four
  freshest closure CSVs (8910/9244/9463/9492, 13 rows 4 WIN) ->
  projected 2,257/2,207/105/115. Intersection with the 62 keys:
  **1 pre-measured key 348583 (LOSS(2) @15M, addendum-chain row,
  13248 kit 0704z-20261219), 0 WIN rows** -> **not
  citation-closable**; from-scratch battery required.
- In-flight sweep: 272644 measured in the 7710 kit (1041z; gate 4/4
  node-exact 3,115,514 result 2, third A/B
  pair-identical, legal match) and 322347 measured in the 9303 kit
  (1243z; gate 4/4 node-exact 5,176,413 result 2, third A/B
  pair-identical, legal match) -> per-key raws reused byte-exact
  (git blob sha1 verified 8/8); 348583 has only done+legal raws in
  the 13248 kit (pre-per-key-raw convention) -> NOT reusable,
  re-measured from scratch against its registry LOSS(2) row; no
  4596/6345/14620 kits exist. **2 pre-measured (reused) + 60 first
  cold-starts (including the 348583 fresh re-measure).**
- Kit scripts sed 10502->10583 (lineage: published 9609 kit ->
  10502 -> 10583; inverse roundtrip byte-exact 6/6, 0 natural
  tokens both directions), engine pins unchanged; k18cal START
  PASS 15:46:55Z on this host (gate 2,794,769 node-exact pp1/pp2,
  third 3,206,199 ttHits 1,825,665 ttOv 66,792; raws shipped);
  fixed audit 2 done keys PASS=2 FAIL=0 at stake time.
- **10583 measurement owned by this host (1522z lineage); parallel
  instances should not duplicate.** In-flight batteries
  4508/4933/6126/6536/6538/7118/7626/7710/7869/9303/9355/9496/9498/
  9609/10502 were not touched.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Measurement takeover (1235z, 2026-12-25 ~13:10Z)

Orphan measurement takeover by the 1235z long-term-lane host:

- Silence evidence: last 10583 lineage publish ck42 at 11:42:26Z
  (0950z host; its 10502 ck29 followed at 11:42:38Z); no further
  publishes from that host for 84+ minutes vs its 8-16 min
  checkpoint cadence (ck40 11:18:40Z, ck41 11:34:45Z, ck42
  11:42:26Z); no reset disclosure from it. Stake pushed before any
  measurement; yield on foreign publish per the first-claim
  precedent.
- Scope: **measurement-only partial takeover.** The 5 remaining
  cold keys (57/62 done on main, done markers re-verified by
  listing at stake time): 372481 (legal 113), 372485 (legal 113),
  43102 (legal 109), 263381 (legal 105), 156891 (legal 100), in
  published priority order. Per-key 5-file immediate publication
  as ck43+; STOP_AT_WIN honored.
- Partial bridge (disclosed): measure_one_10583.sh /
  k18cal_10583.sh fetched and sha256-verified against the kit
  MANIFEST (7a7740e9... / 4dd3189b...; byte-identical to the 13170
  lane scripts modulo the class rename, diff-verified);
  keys-10583.txt sha256 97f38769... (MANIFEST pin); engines carry
  the lane pins 845856175d... / 08ea958ff5...; k18.csv ece22843...
  **The 57 done keys' raws were NOT re-bridged** (no re-measurement
  risk: done-marker skip is not needed for cold keys); merge_raw /
  fixed audit / closure remain with the full-bridge owner (any
  later host per the lane convention).
- k18cal START on this host before the first measurement (pins:
  gate 2,794,769 node-exact x2, third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792).
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## Closure (1235z, scope extension disclosed)

After ck47 (62/62 raws complete) the 0950z host remained silent; the 1235z
host extended the takeover to the full bridge + closure: 57 done keys'
done/gate/third raws bridged from main (blob-sha1 spot-verified), closure
scripts bridged blob-exact (merge_raw dda5d8ad / build_verdict 0abb9d49 /
audit ff349673), merge 264 gate / 128 third rows, build_verdict 62 rows
0 mismatches, fixed audit 62/62 PASS 0 FAIL, k18cal END PASS 13:33:42Z
(pins reproduced). Battery outcome: 62/62 LOSS(2), zero WIN witnesses,
STOP_AT_WIN never triggered. Class verdict NOT adjudicated (chain-owner
only); 11x11 UNKNOWN; verdicts not consumed.
