# 2026-12-07 n11 201st host: second-host verification of the 197th kit (r818+r847 100M battery)

Long-term lane session (~15:4x-16:1xZ). Latest main re-checked at
session start and again immediately before push. Earlier in this
session: 196th host kit (194th-kit SHV, `178962bd`), 6040 lane launch
(15:05:13Z), 199th host kit (186th-kit third-host verification,
`60050b26`), 200th host kit (184th-kit SHV, `78bc4de2`), and a
disclosed duplicate-staging incident on the 174th class-11641 lane
(already staged+launched by the parallel session at 15:12:32Z; my
regeneration was content-equivalent, no corruption; recorded as an
independent verification of their staging facts).

## Work item: 197th kit SHV + fresh live cross-check vs the 158th kit

The 197th kit re-measured the class-16901 segment's two fully-INDET
rows at a 100M budget. This session re-verified it on an independent
host without re-running any search:

- Mirror fetch from live main (zero manual transcription): 25 kit
  files, MANIFEST-sha256 24/24 sha256 exact, MANIFEST self-hash
  pinned, input pins exact.
- Re-derivation from the raw transcripts: k18cal 2-pass exact
  (`88,0,15000000,2,2794769`) + third prefix; r818 gate 4/4
  node-exact `97,0,100000000,2,31239701`; r847 gate 4/4
  `91,0,100000000,1,33154651`; key/legal agreement with the pinned
  inputs; r818 third A/B node-identical result=2 @ 36,984,239
  (ttOverwrites=32789935); r847 third A/B node-identical result=1 @
  38,788,872 (ttOverwrites=34594568); two-implementation agreement on
  both results; battery log carries k18cal OK, both rows, the
  disclosed reset incident (2 START lines) and ALL_COMPLETE.
- Fresh live cross-check (the new layer): the 158th kit's
  exploratory-100m transcripts (12 files) re-fetched from live main;
  gate fields 4-8 agree 8/8 node-exact; third fields 3-8,10- (row
  label excluded) agree 4/4 including ttOverwrites/quads/memoPower.
  Third-host confirmation of the 197th README's cross-kit agreement
  claim. Cross-check records shipped as
  `output/crosscheck-158-exploratory-data.json` (per-file sha256).
- 17-gate driver, 3 runs byte-identical, ALL PASS, rc=0; capture
  convention stdout + `rc=0` line. Tamper controls live-measured
  then pinned: T1 {1.2}; T2 (append after last line) {1.2} only,
  semantically inert, disclosed; T2b (interior node bump) {1.2, 2.2,
  2.6, 3.2}; T3 {1.2, 2.4, 2.6, 3.3}; T4 {3.2}; T5 (substring
  tamper) {1.2} only, disclosed; T5b (line dropped) {1.2, 2.7}; T6
  {1.2, 1.3}; T7 {1.2, 2.8}.

## Parallel-session state (not interfered with)

The parallel 194th-host session owns the 5535 lane, the 174th
class-11641 lane (launched 15:12:32Z, running) and the 197th/198th
battery publications. The 6040 lane launched by this session continues
on this host (r1734 at 15:41Z).

## Epistemic state (unchanged)

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and all closure classes UNKNOWN at all
times. Verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is chain-owner only; nodes/wall_s are df-pn
bookkeeping. This kit is a reproducibility verification only; no
verdict follows from it. check.py/build.py not run (sandbox has no
repo clone; customary disclosure).
