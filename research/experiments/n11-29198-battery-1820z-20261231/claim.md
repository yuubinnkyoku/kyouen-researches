# n11-29198 battery stake claim (1820z, 1800z long-term lane)

Claim-first ownership publish for the n11-29198 battery by the
1800z long-term lane (second battery attempt of this session,
after the 28405 stake race + yield disclosed at 23810e2).
Queue position: u63-band viable_rank 240 = 29198@63 (1450z band
scan; 1717z queue prep 236-240 note 3ebb2134 keys staged with
sha256 pinned).

Out-of-order note (rank 239 = 29226 deferred): this session
prepped 29226 first (scripts/prep_29226.py full PASS, keys
sha256 b8a24717 byte-exact vs the 1717z staging) but found
exactly 1 shared dual kid with the in-flight 28405 keyset:
866206 {28405, 29226} p158 legal 102 (machine-checked
kid-level against the published 28405 keys file, e4de700).
Staking 29226 while 28405 is in flight would measure the same
kid concurrently in two batteries. Every stake to date holds 0
concurrent in-flight overlap; to keep that discipline, 29226
is deferred until the 28405 battery closes, at which point
866206 becomes a standard same-engine prior-measurement dual
(17025 precedent, exactly like 854577 {28003} was for 28405).
29198 (rank 240) is the next unclaimed class with 0 overlap
against all current in-flight keysets. Ranks 212-238 resolved
at stake time: per the 23769 stake claim (1735z) and this
session's observations - 14711 (226) in flight (1750z lane
TAKEOVER6 r10, ck13 7cd3321), 23769 (236) in flight (1800z
lane r3, ck3 87b0d96), 28405 (238) in flight (1745z lane r1,
e4de700; this lane yielded the race 23810e2), 15540 (228) /
16081 (229) / 20116 (234) held STOP_AT_WIN, the rest closed /
citation routes per the 23769 claim.

Not-citation-closable verification (1717z prep note 3ebb2134 +
this session's independent re-verification, scripts/prep_29198.py,
working-copy identity by reproducing keys-14593.txt sha256
9808b511 byte-exact from the frozen u63 children CSV): exactly
63 serving rows, 0 dup s5_index, 0 dup key, 0 winchild, 0
overlap with the 1515z 132-key WIN sweep, 0 overlap with the
post-1515z WIN keys 304116/496101/383911/885619/562666/292020.
Citation-closable CSV cross-check (mandatory since 3ebb2134):
29198 not listed (expect False), 0 witness-id overlap. Keys
file sha256
ce95e6499bd236c80146e55a4d59fb5674dd8a0a9944b93ed9eca5c208b96ace
byte-exact vs the 1717z staging (keys-29198-prep.txt); legal
86..115 mean 107.015873, published priority range 772..14973.
A battery is the correct route.

In-flight overlap (this session, kid-level against the published
keys files of each in-flight battery, fetched from main and
checksum-verified): 0 overlap with the 12016, 14711, 12243,
12166, 14783, 15540, 16081, 17118, 20116, 23769 and 28405
keysets. No in-flight battery shares any key with 29198.

Serves-classes dual keys 9 (disclosure; machine-checked this
session against the partner kits on main, per the 17025
precedent):

Same-engine prior measurements (2, handled per the 17025/1330z
precedent as cold re-measurement + cross-kit reproducibility
check; identical engine pins jsreplay 845856175d / third_impl
08ea958ff5):
- 556339 {17061, 29198} p772 legal 94 - 17061 kit: LOSS(2) @30M
  battery (15M pp1-pp4 INDET budget-exact 15,000,000; 30M
  b1-b4 node-exact 16,972,924 result=2; third A30/B30 @30M
  pair-identical 20,489,626 result=2; done 20:45:45Z).
- 840503 {27514, 29198} p783 legal 96 - 27514 kit: LOSS(2)
  @15M, gate 4/4 node-exact 9,883,478 result=2, third A/B
  pair-identical 11,719,041 / 6,014,426 clean (done 13:01:37Z).

Fresh-cold, input-only partner kits (5; the kid sits in the
partner keyset but has no measurement raws anywhere on main):
- 881488 {29198, 29204} p779 legal 106 - 29204 kit
  (n11-29204-battery-0305z-20261227), no raws for this kid.
- 858817 {28120, 29198} p787 legal 96 - 28120 kit
  (n11-28120-battery-1345z-20261219), no raws for this kid.
- 870735 {28604, 29198} p792 legal 86 - 28604 kit
  (n11-28604-battery-1415z-20261219), no raws for this kid.
- 878533 {29004, 29198} p797 legal 102 - 29004 kit
  (n11-29004-battery-1750z-b-20261222), no raws for this kid.
- 510073 {15151, 29198} p802 legal 102 - 15151 kit
  (n11-15151-battery-0815z-20261221), no raws for this kid.

Fresh-cold, no partner kit (2):
- 881484 {29198, 29201} p774 legal 106 - no kit on main.
- 881487 {29198, 29203} p776 legal 108 - no kit on main.

Kit lineage: sed 14672 -> 29198 via this lane's local kit
(22150-kit per-key pattern lineage; engine pins unchanged:
jsreplay 845856175d / third_impl 08ea958ff5 / k18.csv
ece228430f; slice denominator stays 63). The 6 class scripts
verified byte-identical to the published 23769 kit scripts
after class-token normalization (same protocol family as
23769 / 20116 d5f97cd0 / 17118 5faa9d94 and the 1745z 28405
kit).

k18cal START PASS 18:20:22Z (gate pp1/pp2 node-exact 2,794,769
result=2 x2, walls 15/14s; third 3,206,199 / 1,825,665 /
ttOverwrites 66,792 clean - all lane pins matched).

Runner: parallel_slice_29198.sh, maxpar 2, budget 100000s,
STOP_AT_WIN, done-marker skip, setsid detached (r1 launched
18:20:32Z, pid 2216, first wave 556339 + 881484 cold; 556339
is the 30M-battery dual so its cold re-measure is expected to
take the 15M-INDET -> 30M-battery path, ~2x the standard wall).
Publish-as-you-go ck1+ on KEY_DONE; runner-log snapshot
republished with every ck. Host disclosure: the fleet
currently runs 6 batteries x maxpar 2 (12243 / 12166 / 17118 /
23769 / 14711 r10 / 28405 r1); this stake adds a 7th x2 = up to
14 node processes, above the day's observed max of 12 - this
lane's own footprint is 2 node processes (within the ~4-parallel
per-lane guideline); 15540 / 16081 / 20116 remain held
STOP_AT_WIN with no runners. Main was re-fetched immediately
before the runner launch (29226 / 29198 unclaimed confirmed,
18:20:28Z) per the race-window lesson disclosed at 23810e2.

29198 measurement ownership: 1800z lane; a foreign publish on
this battery triggers yield; RELEASED-on-death if no next
publish. 11x11 empty board UNKNOWN. Verdicts NOT consumed. All
rows adoption-pending scratch. WIN/LOSS adjudication is the
chain owner's exclusive right.
