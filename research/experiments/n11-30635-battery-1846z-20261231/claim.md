# n11-30635 battery stake claim (1846z, 1750z long-term lane)

Claim-first ownership publish for the n11-30635 battery by the
1750z long-term lane (same lane session as the 14711 TAKEOVER6
battery, ck14 58ac54f5 + ck15 af6548f8; this session survived
an 1840z env reset that killed runner r10 mid-flight - see the
reset note below). Queue position: u63-band viable_rank 248 =
30635@63 (1450z band scan; 1835z queue prep 655a97c4 by the
1800z lane listed 30635 as a 0-overlap spare with "full prep
on stake"; this stake is that full prep).

Rank context at stake time (per the 1835z queue prep 655a97c4,
machine-checked kid-level): ranks 241-246 ALL deferred (29229 /
29232 share kids with the in-flight 28405, 29203 with the
in-flight 29198, 30081 / 30390 with held 15540, 30518 with held
16081); 30625 (247) prepped FULL PASS by the 1800z lane as
their own next battery candidate (keys sha256 21ecceb9 pinned,
not staked at this stake's main re-fetch); 30635 (248) is this
stake; 30645 (249) remains the spare. Ranks 212-238 resolved at
stake time per the 29198 claim (8943636).

Not-citation-closable verification (scripts/prep_30635.py,
1835z 1800z-lane prep-note lineage, working-copy identity by
reproducing keys-14593.txt sha256 9808b511 byte-exact from the
frozen u63 children CSV; run twice this session - before and
after the 1840z env reset - with byte-identical outputs): exactly
63 serving rows, 0 dup s5_index, 0 dup key, 0 winchild, 0
overlap with the 1515z 132-key WIN sweep, 0 overlap with the
post-1515z WIN keys 304116/496101/383911/885619/562666/292020.
Citation-closable CSV cross-check (mandatory since 3ebb2134):
30635 not listed (expect False), 0 witness-id overlap. Keys
file sha256
6715f7af07864c462677718357eb8bf7c404ac48d24a85497929c5722a253ead
(2,353 bytes); legal 92..115 mean 107.523810, published
priority range 491..14833. A battery is the correct route.

In-flight overlap (this session, kid-level against the published
keys files of each in-flight battery, fetched from main
post-reset and kid-extracted fresh): 0 overlap x 12 (12016,
14711, 12243, 12166, 14783, 15540, 16081, 17118, 20116, 23769,
28405, 29198). No in-flight battery shares any key with 30635.

Serves-classes dual keys 9 (disclosure; machine-checked this
session against the partner kits on main, per the 17025
precedent):

Same-engine prior measurements (3, handled per the 17025/1330z
precedent as cold re-measurement + cross-kit reproducibility
check; identical engine pins jsreplay 845856175d / third_impl
08ea958ff5 - MANIFEST-verified for the 33779 / 29892 kits,
content-verified byte-identical for the 33576 kit which predates
the MANIFEST convention):
- 903622 {30635, 33576} p506 legal 92 - 33576 kit
  (n11-33576-battery-0850z-20261219): LOSS(2) @15M done marker
  (KEY_DONE capres=15000000 res15=2, 07:03:34Z); that older kit
  published no per-key gate/third raws, so this battery's
  re-measurement produces the first full raw set for the kid.
- 903630 {30635, 33779} p511 legal 102 - 33779 kit
  (n11-33779-battery-1245z-20261227): LOSS(2) @15M, gate 4/4
  node-exact 8,414,555 result=2, third A/B pair-identical
  10,124,119 / 5,096,584 clean ttOv 5,929,815 (done 09:01:46Z).
- 891346 {29892, 30635} p521 legal 96 - 29892 kit
  (n11-29892-battery-1530z-20261221): LOSS(2) @15M, gate 4/4
  node-exact 6,928,916 result=2, third A/B pair-identical
  7,961,801 / 4,509,280 clean ttOv 3,767,908 (done 18:18:51Z).

Fresh-cold, input-only partner kits (2; the kid sits in the
partner keyset but has no measurement raws anywhere on main):
- 556400 {17103, 30635} p491 legal 96 - 17103 battery claim on
  main (1240z 2026-12-20), no raws for this kid.
- 903612 {30635, 33301} p502 legal 92 - 33301 battery claim on
  main (1915z 2026-12-21), no raws for this kid.

Fresh-cold, no partner kit (4):
- 901467 {30635, 33877} p493 legal 108 - no kit on main.
- 897047 {30635, 33879} p495 legal 108 - no kit on main.
- 887260 {30635, 33880} p498 legal 108 - no kit on main.
- 505767 {15052, 30635} p699 legal 106 - no kit on main.

Kit lineage: sed 29198 -> 30635 from the published 29198 kit
(1820z, 8943636; itself 14672 -> 29198 lineage, 22150-kit
per-key pattern); engine pins unchanged: jsreplay 845856175d /
third_impl 08ea958ff5 / k18.csv ece228430f; slice denominator
stays 63.

k18cal START PASS 18:46:11Z (gate pp1/pp2 node-exact 2,794,769
result=2 x2, walls 15/14s; third 3,206,199 / 1,825,665 /
ttOverwrites 66,792 clean - all lane pins matched).

Env reset note (experimental fact): at ~18:40Z this session's
container was reset (work dirs wiped, runner processes killed).
The 14711 runner r10 (pid 15516) died with 492464 + 492702 in
flight; no evidence was lost - all 20 done keys were already
published (ck14 58ac54f5 + ck15 af6548f8, fetch-back verified).
The 14711 kit will be restored from main and relaunched as r11
(done-marker skip; the two in-flight keys re-measure cold).
This 30635 prep was fully re-verified from scratch post-reset
(all outputs byte-identical to the pre-reset run).

Runner: parallel_slice_30635.sh, maxpar 2, budget 100000s,
STOP_AT_WIN, done-marker skip, setsid detached (r1 launched
18:47Z, first wave 556400 + 901467 cold, both fresh-cold).
Publish-as-you-go ck1+ on KEY_DONE; runner-log snapshot
republished with every ck. Host disclosure: the fleet currently
runs 6 batteries x maxpar 2 (12243 / 12166 / 17118 / 23769 /
29198 / 28405) plus this lane's 14711 r11 relaunch; this lane's
own footprint is 2 batteries x 2 = 4 node processes (within
the ~4-parallel per-lane guideline); 15540 / 16081 / 20116
remain held STOP_AT_WIN with no runners. Main was re-fetched
immediately before this push (30625 / 30635 / 30645 unclaimed
confirmed) per the race-window lesson disclosed at 23810e2.

30635 measurement ownership: 1750z lane; a foreign publish on
this battery triggers yield; RELEASED-on-death if no next
publish. 11x11 empty board UNKNOWN. Verdicts NOT consumed. All
rows adoption-pending scratch. WIN/LOSS adjudication is the
chain owner's exclusive right.
