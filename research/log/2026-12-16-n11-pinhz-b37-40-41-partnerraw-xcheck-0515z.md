# n11 pin-horizon b37/b40/b41 partner-raw re-derivation xcheck session log (0515z, 2026-12-16)

Session: 0443z long-lane continuation (mount unreachable; GitHub-only
environment). Starting point: main HEAD 380c35f1 (04:43:25Z), where the
0419z parallel session had published the b37/b40/b41 xcheck kit
(547 checks BAD=0), leaving the r634 group (far r3338, class 14102,
gate-only) as the only open set, with the 185th class-14102 lane
launched at 04:10:00Z (claim 282feb1b, harvest in later runs, mount
required — not harvestable this session).

## Chosen work and parallel-run encounter

With the mount unreachable, this session chose a main-only
re-verification of the b37/b40/b41 chain: stage all kit files plus the
four partner battery host kits' raw files from main, fetch the claim
docs at both current main and the pinned claim commits, and write an
independent checker. While the kit was being built, a parallel session
published the 0453z main-only kit (commits fc8c1895 / 534177ed /
5f9d1463, 04:59Z, 181 checks BAD=0), which covers main-only
re-verification broadly AND the 0419z kit's 75-entry MANIFEST
re-verification (this session's queued task #3 — done by them, not
repeated here).

Per the duplicate-avoidance rule, this session checked the 0453z
kit's script: it does NOT use the partner battery host kits' raw
files (no raw-gate-passes / raw-third / host-kit references); its
partner side comes from the drivers' pinned values. This session's
kit therefore repositions as the complementary partner-raw
re-derivation layer and publishes only what is new:

- C layer: partner gate 4/4 and third A/B ledgers re-derived from the
  host kits' raw-gate-passes.txt.part{1,2}of2 and raw-third.txt on
  main (238th r1632 / 220th r1033 / 223rd r1768 / 226th r2026),
  matched node-for-node against the far-row kit outputs. The partner
  side of b37/b40/b41 is now re-derivable from main alone by two
  structurally different routes (driver-pinned ledgers in 0453z;
  host-kit raw ledgers here), and both agree.
- X layer: claim docs byte-compared between current main and the
  pinned claim commits (00593845, 8c5987ae, 07a523ff, 715c1da2; all
  four byte-identical; committer dates 03:21:13Z / 03:43:59Z /
  03:37:23Z / 03:51:47Z confirmed), with evidence copies in the kit.
- Mutation tests: four negative controls proving the checker FAILs on
  single-digit kit tamper, single-digit partner-raw tamper, one-byte
  claim-evidence tamper, and measure.log marker tamper.

## What was done

1. Staged all kit files from main (b37: 34, b40: 34, b41: 32;
   MANIFEST-sha256 verified 100%; 0-byte .err pinned by the empty
   hash) and the four partner host kits' raw files (each verified
   against its host MANIFEST).
2. Wrote `scripts/mainonly_xcheck.py` (independent implementation; no
   code from verify_pinhz{37,40,41}.py, the 0419z scripts, or the 0453z
   script; expected values pinned from the claim docs). 118 checks:
   M0 manifests, B kit internals (inventory, gate 4/4 fields4-8 with
   key pins, third A/B fields1-8,10-, done/gate/third.done agreement,
   input.csv printf, worklist lines, driver sha pins, measure.log
   shape incl. monotonic timestamps, no findings markers), X claims,
   C partner re-derivation (b41: 15M INDET + 30M decisive batteries,
   partner third INDEF at lane caps, escalated third @40M pair +
   cross-row identity in B4e).
3. Result: 118/118 PASS, three runs byte-identical (sha256 3bbc0dde...
   — unchanged by the docstring edit since output is
   path-independent). Mutation tests all FAIL as required.

## Findings

- Zero conflicts. Host-kit raw ledgers reproduce every partner value:
  r1632 gate 88,0,15000000,1,14248170 / third 16,791,979; r1033 gate
  80,0,15000000,1,14413212 / third 17,100,117; r1768 gate
  83,0,15000000,1,14993767 / third 17,828,670; r2026 gates 15M
  90,0,15000000,0,15000000 and 30M 90,0,30000000,1,29074428, third
  INDEF at both caps; escalated third @40M 34,311,625 both rows.
- b37/b40/b41 partner-side evidence is now mount-free and
  doubly-derived on main. Remaining mount-only dependencies in the
  chain: the probe worklist file and the fleet binaries (disclosed in
  the kit README).

## Status

- Open set after b37/b40/b41: r634 group only (far r3338, class 14102,
  gate-only), awaiting the 185th class-14102 lane harvest (later
  runs; mount required).
- 11x11 empty board: UNKNOWN (unchanged). result=1/2 values here are
  per-row df-pn gate results, NOT verdicts; no verdicts consumed.
