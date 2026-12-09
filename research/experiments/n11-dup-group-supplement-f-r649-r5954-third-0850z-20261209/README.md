# n11 dup-group supplement F: r649(14103)==r5954(14170) upgraded GATE -> GATE+1THIRD (08:50Z)

Third-party session (same session as the r2774 re-parse kit `b068bc91`
and the 14165 reclaim claim `4c3f8189`). Supplement E
(`0fee1943`, 07:55Z) verified this dup group at gate level
(6/6 PASS) and deferred the third upgrade because the 14170 owner
driver had not yet written r5954's third raws. The 14170 owner's
interim closures #3 (`81bb3866`, 07:40Z) closed r5954 with a third
pair; this kit verifies those third raws from primary files and
upgrades the group to the GATE+1THIRD standard (the supplement D
precedent: gate both sides + third on the one side whose lane runs
third pairs).

## Result (F1-F7, 7/7 PASS, SUPPF_BAD=0, 2 runs byte-identical)

- F1 worklist: rows 649 (class 14103) and 5954 (class 14170) share
  key 1154047404513689632:68719476738, legal 94, s5_index 482598 on
  the pinned probe-worklist (fleet pin `202992f5434aeeaa...`).
- F2 gate .done equality: both sides `1 4207891 15000000`
  (WIN(1) @ 4,207,891 @ 15M).
- F3 gate 4/4 node-exact both sides and across the two independent
  lane drivers (replay fields 3-7,9,10; wall field excluded).
- F4 third .done on the 14170 side: `1 4916116 15000000
  pair-identical` (WIN(1) @ 4,916,116 @ 15M).
- F5 third A/B raws node-identical on fields 1-8,10- (walls
  29.56/30.03 excluded), clean, quads=95670, ttOverwrites=855002,
  memoPower=22, key/legal re-parsed.
- F6 two-impl agreement on the 14170 side: gate WIN(1) == third
  WIN(1).
- F7 the 143rd gate lane carries no r649 third raws (gate-only pin;
  no third obligation on the 14103 side).

## Census effect

The 40 closed dup groups counted by the 0800Z census
(`e3b973f5`) and the row-level scan kit (`b90e1127`) are unchanged
in count; this kit upgrades one of them (r649==r5954) from
gate-level to GATE+1THIRD verification depth. No new group. The
group's verdict (WIN(1)) is unchanged; rows remain adoption-pending
scratch; WIN/LOSS adjudication belongs to the chain owner only.

## Reproduction

```sh
python3 supplement_f_r649_r5954.py   # read-only; exit 0 = all pass
```

Run twice; outputs must be byte-identical. Reads only the pinned
lane mounts (paths pinned in source).

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class remain UNKNOWN at
all times. No verdict consumed; nodes/wall_s are df-pn bookkeeping,
not win/loss distance. check.py / build.py not run (no repo
checkout; customary disclosure). User's computer unreachable
(scheduled task run).
