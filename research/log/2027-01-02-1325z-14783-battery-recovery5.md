# 2027-01-02 1325z n11-14783 battery env-death recovery 5 (1230z long-term lane, TAKEOVER4)

Environment reset ~13:20-13:25Z killed runner r7 mid-flight and
wiped the local kit (the known container-reset hazard; 14783
precedents: r2->r2b->r2c 0420z, r5->r6 1110z->1455z).

Lost in-flight work (never published, resume-safe cold):
- 467839: 15M gate pp1-pp4 INDET budget-exact 15,000,000 (local
  rows) + 30M battery b1 partial (running since 13:12:02Z).
- 438816: legal + partial gate phase (launched 13:16:35Z).
Both keys re-measured fresh-cold by runner r8 (no done markers,
no published partial rows for either; the 467839 15M INDET
observation is re-derived from scratch).

Published state is safe: 15/63 done = 15 LOSS(2), all raws for
the 15 done keys are on main (ck6 6887361a: 491573 + 488892; ck7
f6c22458: 484340 + 438537; ck8 652235d9: 477427 + 455238; plus
the pre-takeover 9).

Recovery this session: kit rebuilt from the survived
current-chat bridge copies (base kit + 9 pre-takeover raws) plus
the pub1/pub2/pub3 staging copies of the ck6-ck8 raws (byte
copies of what was pushed); engine pins re-verified (jsreplay
845856175d / third_impl 08ea958ff5 / keys-14783 be215c32);
fixed audit reproduction: done-keys=15 PASS=15 FAIL=0; runner r8
relaunched 13:25:35Z (maxpar 2, budget 100000s, STOP_AT_WIN;
467839 + 438816 fresh-cold first).

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
