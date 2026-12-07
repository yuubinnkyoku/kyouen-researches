# 2026-12-07 n11 202nd host: second-host verification of the 198th kit (class-8956 segment 1288-1341 battery)

Long-term lane session (continuation; ~15:55-16:4xZ). Latest main
re-checked at session start and again immediately before push.
Earlier in this session: 196th host kit (`178962bd`), 6040 lane
launch (15:05:13Z), 199th host kit (`60050b26`), 200th host kit
(`78bc4de2`), the disclosed 174th-lane duplicate-staging incident,
and the 201st host kit (197th-kit SHV, `aa1f6bbd`, fetch-back 6/6
byte-exact).

## Work item: 198th kit SHV (54-row segment battery re-verified)

The 198th kit measured rows 1288..1341 (serving_class 8956) at 15M
with 4 fresh-cold gate passes per row plus a pinned third_impl A/B
pair, resolving 54/54 (3 WIN r1292/r1321/r1332, 51 LOSS, 0 INDET,
two-impl 54/54). This session re-verified the publication on an
independent host without re-running any search:

- Mirror intake (zero manual transcription, sentinel pipe): 69
  files, MANIFEST-sha256 68/68 exact, README pinned hash exact,
  MANIFEST self-hash `3d553d35…` pinned.
- Environment-reset incident (disclosed): a platform reset at
  ~15:54Z destroyed the first mirror staged under the non-persistent
  work mount. The mirror was rebuilt under the persistent knowledge
  mount and re-verified 68/68 before any gate ran; both builds
  produced the identical MANIFEST self-hash. Lesson re-confirmed:
  stage verification working dirs under the persistent mount from the
  start.
- Re-derivation from raw transcripts (19 gates, ALL PASS, 3 runs
  byte-identical, rc=0): k18cal 2-pass exact + third prefix + k18
  input pin; 864 gate lines (54x4 passes, node-exact per row,
  keys/legal vs facts 54/54, no 30M escalation); 108 third lines
  (A/B node-identical 54/54, wallS excluded); two-impl 54/54;
  results CSV re-derived byte-exact (55 lines); verify-report
  re-derived field-exact (win=3 loss=51 indef=0, win_rows pinned,
  BAD=0); bookkeeping sums exact (gate 304,834,840 / third
  352,512,952); WIN rows node-exact vs README pins; r1331 pp1
  restoration record (wall_s=28, `97,0,15000000,2,5651361`, third 2
  @ 6,635,096) and r1324 duplicate-overwrite record (third wallS
  67.59/69.61, node fields identical) both confirmed from the
  shipped records; lane log 4 banners (pids 4199/3397/12513/372,
  pins on every banner), 54+54 per-row lines == transcripts, 54
  STARTs == facts, 90 SKIP, DONE 14:58:12Z; queue/facts/inputs
  consistent 54/54; README protocol pins present.
- Re-derivation record shipped as output/rederivation-data.json
  (deterministic JSON, compared byte-exact on every run, gate 4.1).
- Tamper controls live-measured, all fail-closed, no false PASS:
  T1 {1.2}; T2 (byte-identical duplicate line appended, semantically
  inert, disclosed) {1.2, 2.2}; T2b {1.2, 2.2, 2.5, 2.7, 3.1, 4.1};
  T3 {1.2, 2.3}; T3b {1.2, 2.3, 2.5, 2.7, 3.1, 4.1}; T4 {1.2, 2.5};
  T5 {1.2, 2.6}; T5b {1.2, 2.6}; T6 {1.2, 3.1}; T7 {1.2, 2.2, 2.3,
  2.5, 3.1, 3.2, 4.1}; T8 {1.2, 3.2}; T9 {1.2, 3.3}; T10 {4.1}.
- Kit MANIFEST bootstrap fixed point: capture re-pinned after the
  ALL-PASS version was placed (c1 -> c2 -> c3), 3 runs byte-identical
  `897b851f…`, kit MANIFEST self-hash `98f15605…`.

## Lane state (not interfered with)

- 6040 lane (this host, launched 15:05:13Z): alive and progressing
  through the ~15:54Z platform reset (log advancing in the lingering
  environment; /proc-invisible). r1739 hit the lane's first 15M
  INDET -> 30M escalation at 15:55:29Z. No relaunch attempted
  (duplicate-driver lesson).
- 174th class-11641 lane and the 199th-class14295 staging belong to
  the parallel session; untouched.

## Epistemic state (unchanged)

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and all closure classes (8956 included)
UNKNOWN at all times. Verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only;
nodes/wall_s are df-pn bookkeeping. This kit is a reproducibility
verification only; no verdict follows from it. check.py/build.py not
run (sandbox has no repo clone; customary disclosure).
