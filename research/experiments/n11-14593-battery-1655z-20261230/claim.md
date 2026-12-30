# n11-14593 battery stake claim (1655z, 1619z long-term lane)

Claim-first ownership publish for the n11-14593 battery by the
1619z long-term lane. Queue position: u63-band viable_rank 224 =
14593@63 (1450z band scan, per-class summary row
"224,14593,63,63,unknown,unknown,0,3"). Ranks 212-223 resolved
at stake time: 6526 done, 8459 STOP_AT_WIN terminal (304116
WIN(1) two-impl, 8459 closure d39df082), 9399 owned by the 1544z
lane (in flight), 9486 citation-closable (1515z xcheck), 10897
owned (1905z lane), 11868 owned by the 1543z lane, 12016 owned
by the 1514z lane, 12124 owned by the 1633z lane (48/63 after
the 1619z lane's RECOVERY53 completion handoff b26f93b6), 12166
owned by the 1552z lane, 12243 owned by the 1913z lane, 14251 +
17121 citation-closable (0245z re-xcheck 6ff8cdf6), 14425 owned
by the 0245z lane (WIN key 292020 at ck7, 31b8d787). 14593 is
the lowest-rank unclaimed u63-band class.

Not-citation-closable verification (this session, pre-stake):
the 63 keys serving 14593 have 0 overlap with the 1515z
winkey-sweep-u63.csv (132 WIN keys) and with the post-1515z WIN
keys 304116/496101/383911/885619/562666/292020; all 5 dual
partners (4508/7626/10502/9274/13170) sit in completed pre-u63
bands, so no in-flight battery can produce a WIN key serving
14593. A battery is the correct route.

Keys provenance: 63 keys extracted from the frozen u63 children
CSV (git blob 607a2b14, 906,468 bytes CRLF). The 1619z bridge
fetched the CSV via the contents API (LF-normalized in transit,
890,438 bytes; CRLF restored with 16,030 CRs and the git blob
SHA-1 reverified byte-exact: 607a2b14e5a08b2588e45bf79c5e09f9621a6fde).
Exactly 63 rows serve 14593 (matching unknown_r6 63), legal mean
108.952 (min 88 max 115), 0 dup s5_index, 0 dup key, 0 winchild
(is_1500z_winchild_key=0 on all 63 rows), published priority
order 33..14663, keys sha256
9808b5111cf4c11fef82e3db3754c0f84fd4c35110b53496ff17774863ca12ed.

Serves-classes dual keys 5 (the first five of the keyset, so the
runner's first waves measure all five): 169238 {4508, 14593}
p33, 274934 {7626, 14593} p34, 369389 {10502, 14593} p36,
251576 {9274, 14593} p373, 453620 {13170, 14593} p807.

Prior-measurement disclosure (dual-partner-status-u63.csv of the
1530z thirdparty xcheck + commit cross-reference): 4 of 5 dual
keys are WARM with published partner-kit evidence - 169238
LOSS(2) in the 4508 kit (6f4f9342), 274934 in the 7626 kit with
60M/200M supplements (d7cfe6c4, 81310cb6), 369389 in the 10502
kit with a 60M supplement (bfa990da), 453620 in the 13170 kit
(closed 3706d5b6). 251576 sits in the 9274 kit keys file
(pre-window, status not re-verified by the 1530z xcheck). All 63
keys are measured fresh-cold here; the warm duals double as
cross-kit determinism witnesses (deterministic engine, different
lineages/hosts) - node counts must reproduce byte-exact.

Kit lineage: sed 12124 -> 14593 from the published 12124 kit
state at main b26f93b6 (the 1619z lane's RECOVERY53 bridge,
196/196 git-blob-SHA-1-exact; lineage 26226 -> ... -> 6526 ->
8459 -> 9399 -> 10897 -> 11868 -> 12016 -> 12124 -> 14593;
engine pins unchanged through the whole chain: jsreplay
845856175d / third_impl 08ea958ff5 / k18.csv ece228430f; slice
denominator stays 63; the 6 class scripts are
inverse-roundtrip-verified byte-exact against the fetched 12124
kit files).

k18cal START PASS 16:54:47Z (gate pp1/pp2 node-exact 2,794,769
result=2 x2, walls 15/16s; third 3,206,199 / 1,825,665 /
ttOverwrites 66,792 clean). Fixed audit 0/0 clean (63 keys
remain).

Runner: parallel_slice_14593.sh, maxpar 2, budget 100000s,
STOP_AT_WIN, done-marker skip, setsid detached; first wave
169238 + 274934 cold (the two highest-priority duals).

14593 measurement ownership: 1619z lane; a foreign publish on
this battery triggers yield; RELEASED-on-death if no next
publish.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
