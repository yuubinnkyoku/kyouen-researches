# n11 pin-horizon X5R36: post-discharge open-set re-derivation (0250z, 2026-12-16)

Re-derivation of the open pin-obligation far-row set after completion of
batch 34 (15M side, 6 rows, orphan reclaim), batch 35 (15M side, 3 rows)
and the 30M-side batch (8 rows), all published on main. Produced by the
0145z long-lane session continuation.

## Contents

- `x5r36.py` - the re-derivation script. Primary sources only: a
  point-in-time whole-mount marker walk, the pinned probe worklist and
  partner lane raws. No kit code, no table input, no in-flight exclusions
  (b34 reclaim, b35 and the 30M side were all published before the walk).
- `walk-all-0250z.txt` - point-in-time walk of the whole mount (ALL
  `_n11*` directories, 6,453 lines, taken 02:50Z; includes the append-only
  b34 bank directory).
- `x5r36-run1.log` / `x5r36-run2.log` - two independent runs,
  byte-identical (same sha256). Result: `X5R36_OK checks=16 BAD=0`.
- `partner-files-0250z.txt` - inventory of partner lane raw files for the
  10 excluded groups' partners, as re-read during the run.
- `MANIFEST-sha256` - sha256 of every file above (MANIFEST itself excluded).

Pinned inputs (not included, unchanged on main):
`_n11-154th-class23482-lane/input/probe-worklist.csv`,
sha256 `202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
63,759 lines.

## Results

- Marker totals: done 3,291 / third 3,146 / esc 13; distinct marked rows
  3,203 (3,274 pre-b34 + b34 6 + b35 3 + 30M 8 done markers).
- All b34 (r44301 r15854 r48688 r61005 r9147 r11142), b35
  (r11371 r37658 r17382) and 30M-side (r41097 r57155 r48689 r57244 r31481
  r37333 r44392 r59388) rows are marked.
- Qualifying (same-cap) open groups == 0: the post-b33 pin-horizon
  qualifying obligation set (15M 9 rows + 30M 8 rows) is FULLY
  DISCHARGED.
- Remaining: exactly the 10 standing exclusions / 13 far rows:
  - 8 cross-cap groups (partners r740 r1020 r1033 r1632 r1749 r1768
    r2037 r2055): partner gate @15M + clean third @30M, 15M third INDEF.
  - 1 gate-only group (r634, gate @15M res=2 nodes=7,230,832; far r3338,
    serving class 14102, staged=YES).
  - 1 INDEF-third group (r2026, gate @30M res=1 nodes=29,074,428; thirds
    INDEF at both 15M and 30M; far r30015).
  - Full per-row detail table (key, legal, s5_index, serving class,
    staged flag) in the run logs.

## Relation to prior art

The b35 xcheck kit
(`research/experiments/n11-pinhz-b35-xcheck-0215z-20261216`) contains a
point-in-time walk (6,419 lines) taken while the b34 reclaim measurement
was in flight; its X5 section reports the pre-completion state. The walk
in this kit (6,453 lines, 02:50Z) is post-completion and certifies the
fully discharged end state, with the 13 remaining far rows enumerated for
the next batch's planning.

## Disclosure

- The walk includes the append-only bank
  (`_n11-pinhorizon34-side-2345z-20261216-bank`). `r61005.15000000.pp2.out`
  / `.err` in the bank are regenerated copies: the originals were lost
  from the mount shortly after the b34 reclaim measurement completed
  (~02:30Z, cause unknown); they were regenerated with the identical
  driver command and verified 4/4 against the surviving passes (see
  `research/log/2026-12-16-n11-pinhorizon34-reclaim-0145z.md` and the
  b34 reclaim kit).
- No verdicts were consumed. This kit makes no win/loss claims.
- The 11x11 empty board remains UNKNOWN.
