# n11 orphan-lane pre-verify: class-14165 + class-15453 + class-14168 (independent read-only re-derivation, 2026-12-08 ~16:10Z)

Independent pre-reclaim verification of the three orphaned lanes
whose owning sessions went silent (14165 last lane-log 14:22:00Z,
15453 14:21:53Z, 14168 13:34:46Z; all three still unclaimed on main
at 16:10Z). Run by the 16:0xZ long-term-lane session (owner of the
14171 + 14161 drivers, claim f9eb6e98; both drivers log-active
during this verification).

A from-scratch parser (`scripts/preverify_lane.py`, byte-derived
from the 15:25Z session's 1228f1f1 script with one bug fix, see
ERRATUM below; parameterized by lane dir; the lanes' own
assemble/consolidate scripts were NOT used) re-derived every
completed row's verdict from the raw pass transcripts on the
knowledge mount:

- gate: 4/4 fresh-cold passes node-exact on replay fields 4-8
  (legal,is_or,budget,result,nodes), escalation logic re-checked,
  agreement with the r*.done markers;
- third: A/B pair node-identical on fields 1-8,10- (wall_s field 9
  excluded), agreement with r*.third.done; protocol-correct A-only
  INDEF thirds accepted only when the marker says indef;
- key consistency: every transcript's key_lo:key_hi equal to the
  pinned worklist row (string-compared; worklist sha256
  202992f5434aeeaa... verified identical in all three lanes);
- two-implementation agreement gate vs third on every row where
  both resolved.

Read-only: no lane directory was written by this verification.

## Results (BAD entries: 0 on all three lanes)

### class-14165 (rows 5796-5853, 58 rows; snapshot 16:10Z)

- 18 rows fully complete: 5 WIN / 13 LOSS. 40 pending (r5814-5853).
- All 18: gate 4/4 node-exact, third pair node-identical, keys
  consistent, two-impl agreement (BAD=0).
- Resume point for a reclaimer: r5814 (driver died mid-gate;
  partial 15M pp files only, replay_done-guarded; ZERO third
  partials in the lane).

### class-15453 (rows 1561-1615, 55 rows; snapshot 16:10Z)

- 38 rows fully complete: 11 WIN / 26 LOSS / 1 gate+third INDET@30M
  (r1572). r1599 is gate-complete (LOSS @10,246,417 @15M, 4/4
  node-exact, .done consistent - manually re-checked) with third
  PENDING: the driver died immediately after the r1599 gate
  (14:21:53Z). 16 pending (r1600-1615).
- All measured rows: BAD=0.
- **Closeout obligations discovered** (from raws, for whoever
  finishes this lane):
  - r1564 (key 5764888998010945792:16777216): gate-only WIN
    (result=1 @26,023,001 @30M, 4/4 node-exact) but third A-only
    INDET at 30M (runlimit:cap @30,000,001, marker indef). Same
    pattern as 25835 r989 -> needs an external third battery
    (60M/100M, precedent: 221st third-60M kit / r1538+r1560
    third-60M batteries) or gate-only carriage with disclosure.
  - r1572 (key 1153202979583557896:16777216): gate INDET@30M
    (budget-exhausted) AND third A-only INDET@30M (runlimit:cap)
    -> needs an external 100M battery (precedent: 25835 r985/r1009
    indef-100M batteries).
- Resume point for a reclaimer: r1599 third (no third partial
  file exists; gate never re-run), then r1600-1615.

### class-14168 (rows 5854-5911, 58 rows; snapshot 16:10Z)

- 13 rows fully complete: 3 WIN / 10 LOSS. 45 pending (r5867-5911).
- All 13: BAD=0.
- Resume point for a reclaimer: r5867 (driver died mid-gate;
  partial 15M pp1/pp2 only, replay_done-guarded; ZERO third
  partials in the lane).

## ERRATUM: gate-cap discovery bug in the published preverify_lane.py (1228f1f1)

The 15:25Z session's published script derives a row's gate caps via
`caps_with("r%d." % row)`, which matches trailing-`.digits`
filenames - i.e. it only ever finds caps that ALSO have third
transcripts (`r*.third.A.<cap>`). A row that is gate-done but
third-pending therefore yields "no gate verdict derivable" (false
BAD). Observed live: 15453 r1599 (gate-done, third-pending) was
reported BAD by the unmodified script; manual inspection of the
raws showed a perfectly valid 4/4 node-exact LOSS gate.

- The published 25835 (43-row) and 23966 (52-row) reports of
  1228f1f1 are UNAFFECTED: at their snapshot times neither lane
  had a gate-done-third-pending row (25835's r1014 was then fully
  pending; both reports show third-pending = 0 for done rows).
- CAUTION for re-runs on 25835's CURRENT state: r1014 has been
  gate-done (LOSS) with third-pending since 15:45Z, so the
  UNMODIFIED published script would now false-BAD r1014. The fixed
  script in this kit (gate caps discovered from
  `r<row>.<cap>.pp1.out` filenames directly) reports r1014
  correctly as gate-LOSS / third-PENDING.
- Fix: scripts/preverify_lane.py lines ~100-101 (2-line change);
  sha256 707a762c1d509302dfc4267527f6ee286600e824b1f77aaf0c8b4b05397fdbf9.

## 25835 claim-log tally correction (machine-verified)

The 16:06Z reclaim claim (9cb2f16e) states "35 WIN / 9 LOSS / 2
gate-INDET-30m" for the 46 gate-done rows. The authoritative
tally re-derived from the 46 r*.done markers is **34 WIN (result=1)
/ 10 LOSS (result=2) / 2 INDET (result=0: r985, r1009)**. r1014
is LOSS (r1014.done = "2 21081979 30000000"; result=2 = LOSS by
the same code table that makes r1011 LOSS, confirmed by the 15:25Z
preverify's LOSS list). The claim's WIN bucket appears to have
absorbed r1014. No verdict is consumed by a claim log, but
closeout READMEs should use 34/10/2.

## Incident disclosure: 14161 parking + accidental duplicate launch (zero damage)

At 16:09Z this session killed its own 14161 driver (then at
r5753 gate) intending to reclaim 25835, not having seen the
16:04:51Z claim 9cb2f16e (the other session's relaunch banner
16:04:57 was written to the lane log after this session's last
main fetch). On re-fetch the claim was found; 14161 was
relaunched at 16:07:26Z, but a shell grouping error launched TWO
drivers for ~3 minutes; the duplicate was killed at 16:10Z.

- r5753's gate ran inside the overlap window (two writers on the
  same pp files). Verified clean afterward: all four
  r5753.15000000.pp*.out are complete 275-byte transcripts, 4/4
  node-exact (result=1 WIN @14,414,910), keys match the worklist,
  wall_s fields normal (69/75/66/67). The lane's own node-exact
  gate is the integrity guarantee and it passed.
- No third partials existed at any kill point (the r1508 lesson
  guard). The 14161 lane log carries two extra START banners
  (16:07:26, 16:07:37 generation) - cosmetic only.
- 14161 is now single-driver again (18:xx relaunch generation,
  banner 16:07:26Z line), progressing normally; 14171 untouched
  throughout.

## Status

- Verdicts are NOT consumed here; all rows remain adoption-pending
  scratch. 11x11 empty board: UNKNOWN.
- check.py / build.py not run this session (standing convention
  disclosure).
