# 2026-12-30 1755z correction of framing: 16211/16865/20114 already published citation-closable (1717z long-term lane)

Correction to this lane's 1750z (21c19752) and 1815z (d4e1b542)
queue-prep notes: the citation-closable findings for 16211
(rank 230), 16865 (rank 231) and 20114 (rank 235) are NOT new
discoveries of this session. All three are already published in
the 1515z citation-closable sweep
(research/experiments/n11-u63-citation-xcheck-1515z-20261228/
output/citation-closable-u63.csv):

- rank 230, 16211: win_witnesses 528015;546106
  (registry-baseline-0900z). 528015 WIN(1) two-impl @15M
  identical, kit n11-34917-battery-2150z-20261221 (closed), gate
  6,506,574 / third 7,737,930. 546106 WIN(1) two-impl @30M
  identical, kit n11-34934-battery-2330z-20261220 (closed), gate
  16,906,252 / third 20,343,948. Double WIN witness.
- rank 231, 16865: win_witnesses 560171. WIN(1) two-impl @30M
  identical, kit n11-33511-battery-1955z-20261220 (closed), gate
  16,343,142 / third 19,835,410.
- rank 235, 20114: win_witnesses 655216. WIN(1) two-impl @15M
  identical, kit n11-19659-battery-0815z-20261219 (closed), gate
  3,285,055 / third 3,791,610.

What this session's prep actually adds: an INDEPENDENT
reproduction of those three classes' citation-closability from
the frozen u63 children CSV + the 1515z winkey sweep (same
witness key ids, same serves_classes), i.e. a confirmation, not
a discovery. The same sweep also already lists ranks 237 (23768,
witness 753379), 257 (33006, 943170) and 263 (33879, 954144) as
citation-closable - beyond this session's prep range (226-235),
so future queue preps should cross-check that CSV first.

No conclusion changes: the battery queue 14711 (226) / 14783
(227) / 15540 (228) / 16081 (229) / 17118 (232) / 20116 (234)
is unaffected (none of these classes appears in the
citation-closable CSV), and 16211/16865/20114 stay on the
adjudication route exactly as the 1515z sweep established.

Also disclosed: the z-labels in this lane's ck1/ck2 log file
names (1758z/1820z) overstate the actual publish times by
roughly 16/30 minutes (container clock was behind the drafting
assumption); the GitHub commit timestamps are authoritative
(ck1 c2abfcc1 at 17:42:15Z, ck2 3c6bd932 at 17:49:30Z).

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
