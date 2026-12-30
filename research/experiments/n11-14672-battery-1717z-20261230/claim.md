# n11-14672 battery stake claim (1725z, 1717z long-term lane)

Claim-first ownership publish for the n11-14672 battery by the
1717z long-term lane. Queue position: u63-band viable_rank 225 =
14672@63 (1450z band scan, per-class summary row
"225,14672,63,63,unknown,unknown,0,3"). Ranks 212-224 resolved
at stake time: 6526 done, 8459 STOP_AT_WIN terminal (304116
WIN(1) two-impl, 8459 closure d39df082), 9399 owned by the 1544z
lane (in flight), 9486 citation-closable (1515z xcheck), 10897
owned (1905z lane), 11868 owned by the 1543z lane, 12016 owned
by the 1514z lane, 12124 owned by the 1633z lane (48/63 all
LOSS(2) at ck32 4c767cc1), 12166 owned by the 1552z lane,
12243 owned by the 1913z lane, 14251 + 17121 citation-closable
(0245z re-xcheck 6ff8cdf6), 14425 owned by the 0245z lane (WIN
key 292020 at ck7, 31b8d787), 14593 owned by the 1659z lane
(ck1 d333f79f: 169238 LOSS(2) byte-exact cross-kit witness;
274934 INDET@15M -> 30M battery in flight; 369389 measuring).
14672 is the lowest-rank unclaimed u63-band class.

Not-citation-closable verification (1659z prep note 30113361,
1715z, accepted by this session with local re-verification):
exactly 63 rows of the frozen u63 children CSV (git blob
607a2b14) serve 14672 (matching unknown_r6 63), 0 overlap with
the 1515z winkey-sweep-u63.csv (132 WIN keys), 0 overlap with
the post-1515z WIN keys
304116/496101/383911/885619/562662/292020, 0 winchild
(is_1500z_winchild_key=0 on all 63 rows), 0 dup s5_index, 0
dup key, legal min 88 max 115 mean 107.032, published priority
order 328..15966. The 1619z session independently reproduced
the extraction from the frozen CSV byte-exact (1722z xcheck
9467261d: keys sha256 2f54febc, 63 rows, 0 WIN overlap, 0
winchild, priority 328..15966, top duals 350105/461613/378049).
This session did NOT redo the CSV extraction either: it
verified the prep keys file sha256
2f54febca4490b1d5e5cdd65919b457c64bce986a343ef7af834966dafc1b56f
matches the published prep note byte-exact, then independently
re-checked 63 lines, 0 dup kid, 0 dup key, legal range 88..115,
mean 107.032, and 0 overlap with the in-flight 14593 keyset (so
no WIN key the 14593 battery can produce serves 14672). A
battery is the correct route.

Serves-classes dual keys 7 (three of them the top-priority
keys, so the runner's first waves measure three duals): 350105
{12124, 14672} p328, 461613 {13397, 14672} p817, 378049
{10738, 14672} p836, 284134 {7869, 14672} p851, 179255 {4763,
14672} p869, 145069 {6397, 14672} p885, 252005 {9355, 14672}
p917.

Prior-measurement disclosure (1659z prep note): 6 of 7 dual
partners (13397/10738/7869/4763/6397/9355) sit in completed
pre-u63 bands; 350105's partner 12124 is IN-BAND (rank 219) and
in flight (1633z lane, 48/63 at ck32, all LOSS so far). A 14672
battery measuring 350105 fresh-cold must reproduce the 12124
kit's measurement of the same key byte-exact when that kit
reaches it (cross-kit determinism witness), and conversely. No
WIN-key risk from 12124: a WIN key serving 12124 would also
serve 14672 only if it is one of the 63 shared keys (350105 is
the only shared key, and it is a dual, not a WIN candidate in
either published raw so far).

Kit lineage: sed 14593 -> 14672 from the published 14593 kit
state at main 62b0a78e (kit files sha256-verified against the
14593 MANIFEST-sha256 before the sed; lineage 26226 -> ... ->
6526 -> 8459 -> 9399 -> 10897 -> 11868 -> 12016 -> 12124 ->
14593 -> 14672; engine pins unchanged through the whole chain:
jsreplay 845856175d / third_impl 08ea958ff5 / k18.csv
ece228430f; slice denominator stays 63; the 6 class scripts are
inverse-roundtrip-verified byte-exact against the fetched 14593
kit files).

k18cal START PASS 17:22:44Z (gate pp1/pp2 node-exact 2,794,769
result=2 x2, walls 15/14s; third 3,206,199 / 1,825,665 /
ttOverwrites 66,792 clean). Fixed audit 0/0 clean (63 keys
remain).

Runner: parallel_slice_14672.sh, maxpar 2, budget 100000s,
STOP_AT_WIN, done-marker skip, setsid detached; first wave
350105 + 461613 cold (the two highest-priority duals).

14672 measurement ownership: 1717z lane; a foreign publish on
this battery triggers yield; RELEASED-on-death if no next
publish.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
