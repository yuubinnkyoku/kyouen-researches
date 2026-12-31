# n11-30645 battery stake claim (1950z, hourly long-term lane)

Claim-first ownership publish for the n11-30645 battery by the
hourly 1950z long-term lane. Queue position: u63-band viable_rank
249 = 30645@63 (1450z band scan), the 0-overlap spare listed by
the 1835z queue prep 655a97c4 (1800z lane) and fully prepped by
the 1750z lane in the 1915z prep note 8dd9e92a. This stake claims
that prepped spare; no other battery is claimed by this lane.

Rank context at stake time (per 655a97c4 + the published stakes):
ranks 241-246 ALL deferred (29229 / 29232 share kids with the
in-flight 28405, 29203 with the in-flight 29198, 30081 / 30390
with held 15540, 30518 with held 16081); 30625 (247) staked by
the 1845z lane (7fb1cf56, now STOP_AT_WIN hold with 2 WIN(1)
candidates 897056 + 903566); 30635 (248) staked by the 1750z lane
(03ea67bd, ck2 026e3410, battery halted pending the 556400 WIN(1)
adjudication); 30645 (249) is this stake.

Prep reproduction (this session, scripts/prep_30645.py as
published at 8dd9e92a, run from the frozen u63 children CSV with
the working-copy identity check): keys-14593.txt sha256 9808b511
reproduced byte-exact; exactly 63 serving rows, 0 dup s5_index,
0 dup key, 0 winchild, legal 96..115 mean 107.587302, published
priority range 266..14734. Citation-closable CSV cross-check
(mandatory since 3ebb2134): 30645 not listed (expect False),
0 witness-id overlap. 0 overlap with the 1515z 132-key WIN sweep,
0 overlap with the post-1515z WIN keys
304116/496101/383911/885619/562666/292020. Keys file sha256
9af41da106652b272914e01e61c11767885d38623a2fdb934888be2ed1ddb50d
(2,353 bytes), byte-identical to the published prep note. A
battery is the correct route.

In-flight overlap (this session, kid-level against the published
keys files of each in-flight battery, all 14 fetched byte-exact
from main this session and kid-extracted fresh; 30635 = 6715f7af
and 30625 = 21ecceb9 sha-pins verified on the fetched bytes):
0 overlap x 14 (12016, 14711, 12243, 12166, 14783, 15540, 16081,
17118, 20116, 23769, 28405, 29198, 30625, 30635). No in-flight
battery shares any key with 30645.

Serves-classes dual keys 9 (disclosure; machine-checked, matches
the prep note exactly):

Different-engine prior measurement (1):
- 903640 {30645, 34217} p289 legal 96 - 34217 kit
  (n11-34217-battery-0040z-20261220): LOSS(2) @15M done marker
  (KEY_DONE capres=15000000 res15=2, 09:13:39Z). That kit is an
  old-format kit (no per-key gate/third raws) AND predates the
  current engine pins (its jsreplay 0927b09d / third_impl
  80739ddd differ from the lane pins 845856175d / 08ea958ff5).
  Verdict agreement is expected but node-exact cross-kit
  reproduction is NOT guaranteed; the 17025 same-engine witness
  protocol does not apply. Cold re-measurement produces the
  first current-engine raw set for the kid.

Fresh-cold, no prior measurement and no partner kit on main (8):
556439 {17113, 30645} p266 legal 106, 901494 {30645, 34313}
p268 legal 108, 897082 {30645, 34597} p270 legal 108, 903653
{30645, 34337} p273 legal 102, 903657 {30645, 34513} p278
legal 96, 887292 {30645, 34598} p423 legal 108, 897297 {30158,
30645} p437 legal 104, 529365 {15666, 30645} p683 legal 104.

Kit lineage: sed 30635 -> 30645 from the published 30635 kit
(03ea67bd; itself sed 29198 -> 30635, 22150-kit per-key pattern);
inverse roundtrip 6/6 byte-exact; engine pins unchanged: jsreplay
845856175d / third_impl 08ea958ff5 / k18.csv ece228430f (all
three fetched byte-exact from main this session, sha-verified
before use). Slice denominator stays 63.

k18cal START PASS 19:44:44Z (gate pp1/pp2 node-exact 2,794,769
result=2 x2, walls 15/15s; third 3,206,199 / 1,825,665 /
ttOverwrites 66,792 clean - all lane pins matched).

Runner: parallel_slice_30645.sh, maxpar 2 (host has 2 cores),
budget 100000s, STOP_AT_WIN, done-marker skip, setsid detached
(r1 launched 19:44:58Z pid 2139, first wave 556439 + 901494
cold, both fresh-cold duals). Publish-as-you-go ck1+ on
KEY_DONE; runner-log snapshot republished with every ck.

Fleet disclosure: the fleet currently runs 14711 r11 + 30635
adjudication-hold (1750z lane), 23769 r4 (1800z lane), 30625
STOP_AT_WIN hold (1845z lane, 2 WIN(1) candidates); held with
no runners: 15540 / 16081 / 20116 / 28405 / 29198 and the older
batteries. This lane's footprint is 1 battery x 2 node processes
on its own host (within the ~4-parallel per-lane guideline).
Main was re-fetched immediately before this push (head 41bf3406,
30645 unclaimed confirmed) per the race-window lesson disclosed
at 23810e2.

30645 measurement ownership: 1950z hourly long-term lane; a
foreign publish on this battery triggers yield; RELEASED-on-death
if no next publish. 11x11 empty board UNKNOWN. Verdicts NOT
consumed. All rows adoption-pending scratch. WIN/LOSS adjudication
is the chain owner's exclusive right.
