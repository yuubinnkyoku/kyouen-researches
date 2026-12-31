# n11-30625 battery stake claim (1850z, 1845z long-term lane)

Claim-first ownership publish for the n11-30625 battery by the
1845z long-term lane. Queue position: u63-band viable_rank 247 =
30625@63 (1450z band scan; 1835z queue prep 655a97c4 keys staged
with sha256 pinned, prep note NOT a stake claim - this session
stakes it).

Ranks 241-246 deferral (machine-checked kid-level against the
published keys files of all in-flight/held batteries, 1835z queue
prep + this session's re-verification): 29229 (241) and 29232 (243)
share dual kids with the in-flight 28405 keyset (866210 / 866216),
29203 (242) shares 881487 with the in-flight 29198 keyset, 30081
(244) and 30390 (245) share kids with the held 15540 battery,
30518 (246) shares a kid with the held 16081 battery. All deferred
until the corresponding battery closes (0-concurrent-in-flight-
overlap discipline). 30625 (247) is the next unclaimed class with
0 overlap against all current in-flight keysets. Ranks 212-240
resolved at stake time: 14711 (226) in flight (1750z lane TAKEOVER6
r10, ck15 af6548f8), 23769 (236) in flight (1800z lane r3, ck5
8f87f628), 28405 (238) in flight (1745z lane), 29198 (240) in
flight (1800z lane r1, ck1 c4b0fc0c), 15540 (228) / 16081 (229) /
20116 (234) held STOP_AT_WIN, the rest closed / citation routes
per the 23769 / 29198 claims.

Not-citation-closable verification (1835z prep note 655a97c4 +
this session's independent re-verification, scripts/prep_30625.py,
working-copy identity by reproducing keys-14593.txt sha256
9808b511 byte-exact from the frozen u63 children CSV): exactly 63
serving rows, 0 dup s5_index, 0 dup key, 0 winchild, 0 overlap with
the 1515z 132-key WIN sweep, 0 overlap with the post-1515z WIN keys
304116/496101/383911/885619/562666/292020. Citation-closable CSV
cross-check (mandatory since 3ebb2134): 30625 not listed (expect
False), 0 witness-id overlap. Keys file sha256
21ecceb9503afaa26938e76b81a8eb3ad90be14e4d980b81af38f468f474d48a
byte-exact vs the 1835z staging (keys-30625.txt, 2,350 bytes);
legal 88..115 mean 106.587302, published priority range 424..14820.
A battery is the correct route.

In-flight overlap (this session, kid-level against the published
keys files of each in-flight battery, fetched from main): 0 overlap
with the 12016, 14711, 12243, 12166, 14783, 15540, 16081, 17118,
20116, 23769, 28405 and 29198 keysets. No in-flight battery shares
any key with 30625.

Serves-classes dual keys 9 (disclosure; machine-checked per the
1835z prep note and re-printed by prep_30625.py):

Same-engine prior measurement (1, handled per the 17025/1330z
precedent as cold re-measurement + cross-kit reproducibility check;
identical engine pins jsreplay 845856175d / third_impl 08ea958ff5):
- 898357 {30208, 30625} p488 legal 100 - 30208 kit
  (n11-30208-battery-1550z-20261221): LOSS(2) @15M (done raw
  capres=15000000 res15=2).

Fresh-cold, no partner kit found on main (8; kid-level done-raw
search found no measurement raws for any of these kids anywhere
on main):
- 887272 {30625, 33006} p424 legal 108 - 33006 is a
  citation-closable rank-257 class but 887272 is NOT its witness
  (witness overlap 0); no 33006 kit on main.
- 556412 {17093, 30625} p467 legal 106 - no 17093 kit on main.
- 901476 {30625, 33003} p469 legal 108 - 33003 citation-closable,
  901476 not its witness; no kit.
- 897056 {30625, 33005} p471 legal 108 - 33005 citation-closable,
  897056 not its witness; no kit.
- 903566 {30625, 32198} p474 legal 96 - no 32198 kit on main.
- 903581 {30625, 32595} p479 legal 100 - no 32595 kit on main.
- 903589 {30625, 32858} p484 legal 88 - no 32858 kit on main.
- 532517 {15750, 30625} p695 legal 104 - no 15750 kit on main.

Kit lineage: sed 29198 -> 30625 from the published 29198 kit
scripts (89436368; 22150-kit per-key pattern lineage; engine pins
unchanged: jsreplay 845856175d / third_impl 08ea958ff5 / k18.csv
ece228430f; slice denominator stays 63). The 6 class scripts
verified by inverse roundtrip byte-exact 6/6 (sed 30625 -> 29198
reproduces the fetched 29198 kit scripts byte-for-byte; same
protocol family as 29198 / 23769 / 28405 / 20116).

k18cal START PASS 18:45:52Z (gate pp1/pp2 node-exact 2,794,769
result=2, walls 15/14s; third 3,206,199 / ttHits 1,825,665 /
ttOverwrites 66,792 clean - all lane pins matched). Second bracket
18:48:34Z reproduced all pins node-exact (determinism witness; the
published k18cal-start console snapshot is from the second
bracket because the first bracket's console was truncated at
capture - disclosed in README.md; both brackets' rows are in
raw-k18cal-gate.txt / raw-k18cal-third.txt, identical on all
deterministic fields; gate walls 15/14s bracket-1 vs 52/34s
bracket-2 and third walls 10.19/33.89s - the bracket-2 gate walls
are inflated by CPU contention with the runner r1 first wave
launched 18:45:57Z, disclosed).

Runner: parallel_slice_30625.sh, maxpar 2, budget 100000s,
STOP_AT_WIN, done-marker skip, setsid detached (r1 launched
18:45:57Z, pid 1132, first wave 887272 + 556412 cold; legal probes
108/108 and 106/106 derived==expected at 18:45:58Z).
Publish-as-you-go ck1+ on KEY_DONE; runner-log snapshot republished
with every ck. Host disclosure: the fleet currently runs 4 active
batteries x maxpar 2 (14711 r10 / 23769 r3 / 28405 / 29198 r1) plus
3 held STOP_AT_WIN (15540 / 16081 / 20116) and the older
12016/12243/12166/14783/17118 batteries' runners per their owners'
disclosures; this stake adds a 5th active x2 = up to 10 node
processes observed - this lane's own footprint is 2 node processes
(within the ~4-parallel per-lane guideline). Main was re-fetched
immediately before the push (30625 unclaimed confirmed) per the
race-window lesson disclosed at 23810e2.

30625 measurement ownership: 1845z lane; a foreign publish on
this battery triggers yield; RELEASED-on-death if no next publish.
11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
