# Stake claim: class-33003 battery (u63 rank 255) - 0245z long-term lane

Claim-first stake of the u63-band rank 255 spare, prepped by the
1845z lane in the 1945z queue prep note (fe4b3f14; queue position per
the 1450z band scan per-class-summary-r6-u63.csv, 281 classes),
classified deferral-resolved at blocker level by the 0145z re-check
(5a1a9925), and fully prep re-verified THIS session to the current
20-battery landscape (scripts/prep_33003.py,
output/prep-33003-0245z.log, fail-closed, all checks PASS).

## Deferral-then-unblock timeline

At the 1845z prep (fe4b3f14) 33003 (rank 255) was DEFERRED: exactly 1
in-flight kid overlap with the then-held 30625 battery (kid 901476
{30625,33003}, STOP_AT_WIN hold, unpublished at prep time). 30625 ck3
(audit-30625-ck3.log) then published 901476 LOSS(2) @15M (gate 4/4
node-exact 12,997,264 result=2; third A/B @15M INDET runlimit:cap
nodes 7,614,836 -> A30/B30 @30M escalation result=2 nodes 7,818,377
ttOv 11,212,709 pair-identical), removing the deferral reason and
turning it into a DONE-published same-engine prior (the same
transition that unblocked 31764, 2a9e6a5c). The 0145z re-check
(5a1a9925) classified 33003 as deferral-resolved at blocker level and
required the full current-landscape prep re-verification before
stake; that re-verification is done this session (20 batteries, see
below). 33005 (256) is recommended-deferred (WIN-candidate prior
897056, adjudication-pending); 33006 (257) is citation-closable
(adjudication route, witness 943170); 30650 (250) and the 33806/33894/
33896/33897/34919/34942 group remain blocked (unpublished blocker
kids in held batteries). 33003 (255) is therefore the lowest-rank
stakable spare and this stake claims it.

## On staking while holds are active (interpretation disclosure)

Same interpretation as the 31764 stake (13b9600c): the discipline
forbids restarting the HELD battery's own runner while its
stop-first-win.txt exists - not staking unrelated spares. Recorded
precedents: 30688 staked 21:59Z during the 30653 hold; 31762 staked
22:57:31Z during the 33673 hold plus seven further active holds;
31764 staked 00:49Z during the 31762 hold. Active holds at this
stake include 31762 (916580), 33673 (903423), 23769 (760030),
30653 (556436), 30625 (897056/903566), 30635, 15540 (524576),
16081 (542699), 20116 (556613), 28405 (561681). This session does
not touch any held battery, its runner, or its stop-first-win.txt.
If the chain owner disagrees, this battery can be halted with zero
published-evidence loss (done-marker resume, no verdict consumed).

## Same-engine prior: 1 (17025 protocol)

In-band (published by a current u63-band battery; raws re-fetched
byte-exact from the 30625 kit this session and staged as
output/raw/xkit-30625-prior-gate-901476.txt /
xkit-30625-prior-third-901476.txt):

- 901476 {30625,33003} p469 legal=108: 30625's published measurement
  (ck3, audit-30625-ck3.log row "PASS 901476 capres=150000000
  res15=2 result=2 nodes=12997264" - the capres value in that audit
  line has a digit-count typo vs the done marker's capres=15000000,
  disclosed here; the gate raws are 4/4 @15M) is gate 4/4 @15M
  result=2 nodes=12,997,264, third A/B @15M INDET runlimit:cap
  nodes 7,614,836 -> A30/B30 @30M result=2 nodes 7,818,377 ttOv
  11,212,709 pair-identical.

Per the 17025 protocol 901476 gets a cold re-measurement in this kit
(third in published priority order), and the ck covering it MUST
include a cross-kit comparison against the xkit prior raws
(node-exactness expected on gate and third replay fields, including
the third-escalation structure per the 916578/31764-ck5 precedent).

## Keys provenance

- 63 keys, sha256
  d9e71dd0ba8ec25d988e47e0d4d18c4b1d94f37fe3fe5f8c04b01d62c4880194
  (2524 bytes), byte-exact vs the fe4b3f14 prep pin (fetch-back
  reproduction PASS this session).
- legal 86..115 mean 107.206349, priority 249..14821, 0 dup kid,
  0 dup key, 0 winchild, citation-closable not listed (battery
  route), 0 witness overlap, 0 WIN overlap, 0 post1515z overlap
  (all fe4b3f14 frozen-CSV findings, cited not re-derived; the
  fetch-back sha check this session is the re-verification).
- Fresh-cold status of the 8 no-kit duals re-verified this session
  by repo-wide filename search (done-/gate-/third-<kid> files):
  0 hits for 944702, 547219, 944703, 931026, 939227, 943172,
  898353, 532519; positive control 901476 found (30625 kit raw).

## In-flight / held set re-verified this session (20 batteries)

12016, 14711, 12243, 12166, 14783, 15540, 16081, 17118, 20116,
23769, 28405, 29198, 30625, 30635, 30645, 30653, 30688, 31762,
31764, 33673 -> 1 overlap total, exactly {'30625': ['901476']}, the
DONE-published same-engine prior above, not a deferral. (19 keysets
cited from the 0100z prep 2a9e6a5c inline pins, unchanged since; the
20th, 31764, fetched byte-exact this session, sha256 61fc8597...
verified.) Audit measured-set intersection (logical reduction
disclosed in prep_33003.py + direct parse of the fetched 30625
audit): exactly {901476}.

## Dual-service disclosure (9 duals: 1 same-engine prior, 8 fresh-cold)

- 944702 {33003,33006} p249 legal=108 (fresh-cold)
- 547219 {17093,33003} p468 legal=106 (fresh-cold)
- 901476 {30625,33003} p469 legal=108 (SAME-ENGINE PRIOR, in-band)
- 944703 {33003,33005} p472 legal=108 (fresh-cold)
- 931026 {32198,33003} p475 legal=98 (fresh-cold)
- 939227 {32595,33003} p480 legal=100 (fresh-cold)
- 943172 {32858,33003} p485 legal=86 (fresh-cold)
- 898353 {30208,33003} p489 legal=100 (fresh-cold)
- 532519 {15750,33003} p696 legal=106 (fresh-cold)

54 cold single-service keys + 9 duals = 63.

## Kit lineage

sed 31764 -> 33003 from the published 31764 kit (main state after
ck9 38bab482), 6 class scripts verified inverse-roundtrip
byte-exact, engine pins unchanged (jsreplay 845856175d /
third_impl 08ea958ff5 / k18.csv ece228430f), no content change
beyond the class rename. prep_33003.py is a DISCLOSED adaptation of
the 0100z prep_31764.py pattern (see prep docstring): 20-battery
KIDS incl. the 31764 fetch-back with sha pin; the audit
measured-set check by logical reduction (keyset-disjointness +
direct parse of the fetched 30625 audit log) instead of a 20-audit
glob; repo-wide filename-search evidence for the 8 fresh-cold
duals with a positive control.

## Calibration and runner

- k18cal START PASS 02:38:51Z: gate pp1/pp2 node-exact 2,794,769
  result=2 @15M, third 3,206,199 / 1,825,665, ttOverwrites=66,792,
  clean (lane pins reproduced exactly).
- Runner r1 launched 02:38:59Z, setsid detached, runner log
  P33003_SLICE_START budget=100000 maxpar=2 pid=1157, STOP_AT_WIN,
  done-marker skip. First wave 944702 + 547219; legal probes derived
  108 resp. 106 == expected.

## Epistemic state

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right. On a WIN(1) candidate the runner stops at
first win (STOP_FIRST_WIN marker) and the battery halts pending
adjudication (28405/561681 precedent).
