# registry addendum-5 (1720z, 2026-12-22)

## context

- Continuing the long-term lane after the 28750 battery closure
  (ck0 73621d61f2 / ck1 b39b0b5171 / ck2 71d8257646, all fetch-back
  byte-exact).
- Race check at 18:30Z found the parallel sessions ahead of the
  compaction-time plan: the 1750z-b session had already published the
  canonical addendum-4 (7f7b57ca8c / c016cf78cf / 03600f1c2b, 18:05Z,
  merging both addendum-3 kits per the 1720z reconciliation), the
  1750z session had closed the 23763 battery (93592a6815 /
  126362aeef, 18:28Z), 29004 (viable_rank 134) was staked and in
  flight with 4 done keys (1750z-b), and 29828 (rank 135) was staked
  by a new 1830z session (a51fa01932, 18:35Z). Per the reconciliation
  precedent the planned addendum-4 was NOT re-published; this session
  built addendum-5 instead.

## work

- Machine-checked the full registry chain in-session against the
  published files via the GitHub API: baseline chain 1,927 + 66 + 57
  + 4 = 2,054 pair-unique; addendum-4 post-state 2,064 / 2,019 / 94 /
  100 / 99 reproduced exactly.
- Independent xcheck: 23763 closure rows 9/9 node-exact vs the
  published raws (gate pp1-pp4 uniform 4/4, third A/B pair-identical,
  third==gate); 29004 raws-derived rows for the 4 done keys derived
  with the same assertions plus legal cross-checks vs legal-<kid>.txt
  (4/4 PASS); 855096 (28750) node-exact re-measurement of the
  28003-battery published row confirmed earlier in this session.
- Built and published
  research/experiments/n11-published-winchild-registry-addendum5-1720z-20261222:
  delta 18 rows (0 internal (kid,kit_class) overlaps, 0 duplicates vs
  baseline), post-state 2,082 pairs / 2,032 kids / 97 WIN / 103 kits /
  101 verdict-CSV kits, 13 new kids. build_addendum5.py is 2-run
  deterministic; stage 2 re-derives the full chain in-repo (baseline
  files sha256-pinned to the addendum-4 MANIFEST; the 256 KB baseline
  registry CSV referenced in place rather than duplicated).
- In-flight sweep re-verified 18:30-18:41Z: 14 legacy kits unchanged
  (0 stop-first-win), 16831 (4 done), 17180 (0 done), 29004 (4 done,
  incorporated), 29828 (staked, 0 measured), 23763 and 28750 closed.

## epistemic state

- 11x11 empty board UNKNOWN (unchanged). Verdicts NOT consumed. All
  registry rows are adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's alone.
- u61 band queue after this session: 131 = 23763 (closed), 132 =
  26782 (citation-closable skip), 133 = 28750 (closed), 134 = 29004
  (in flight, 1750z-b), 135 = 29828 (staked, 1830z), next unclaimed
  136 = 32892.
