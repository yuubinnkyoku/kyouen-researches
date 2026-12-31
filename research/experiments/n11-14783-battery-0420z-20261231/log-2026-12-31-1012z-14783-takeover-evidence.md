# 2026-12-31 1012z n11-14783 takeover evidence (0915z long-term lane)

Bar-expired orphan takeover: last touch ck4 e72053f2 06:03:54Z
(0420z lane, runner r2 died with its container), 120-min bar
expired 08:03:54Z, ~3h55m silent, no competing claim
(re-checked at main 876fc0ea). State 7/63 = 7 LOSS(2)
adoption-pending scratch, WIN 0. Wave-lost in-flight: 251838
{9486,14783} p908 in-band dual (15M gate 4/4 INDET budget-exact
-> 30M battery b1 result=2 node-exact 15,426,774 disclosed,
rows unpublished; cold re-measure must reproduce node-exact,
230029 cross-wave precedent). 56 keys remaining, 251838 first.
Plan: functional re-bridge from main -> pin verify -> k18cal
TAKEOVER bracket -> fixed audit 7/7 -> runner r3 (maxpar 2,
STOP_AT_WIN, budget 100000s, setsid) -> evidence publish ->
publish-as-you-go ck5+. Host co-runs the 12243 runner r11
(0915z lane): 4 nodes on 2 cores, within the lane guideline
(0420z co-host precedent). Ownership: 0915z lane; foreign
publish triggers yield; RELEASED-on-death. 11x11 UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.


Evidence follow-up (published a01ac379): bridge 43/43
functional files blob-exact, MANIFEST-sha256 41/41 verified;
pins jsreplay 845856175d / third_impl 08ea958ff59c /
keys-14783 be215c32 / k18.csv ece228430f. k18cal TAKEOVER
bracket PASS 09:57:59Z (gate pp1/pp2 node-exact 2,794,769
result=2, walls 51/57s co-hosted, nodes unchanged; third
3,206,199 / 1,825,665 / 66,792 clean, identical to START;
rows appended to the raw-k18cal pair, republished). Fixed
audit 7/7 PASS 0 FAIL. Runner r3 launched 09:58:08Z (pgid
46570, maxpar 2, budget 100000s, STOP_AT_WIN, setsid,
/proc single-family verified; 251838 wave-lost cold first
+ 492927). Co-host with the 12243 runner r11: 4 nodes on 2
cores, within the lane guideline. 11x11 UNKNOWN; verdicts
NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is the chain owner's exclusive right.