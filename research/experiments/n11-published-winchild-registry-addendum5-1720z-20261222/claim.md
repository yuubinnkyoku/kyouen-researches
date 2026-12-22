# claim (1720z): published-winchild registry addendum-5 - 28750 + 23763 closures and 29004 first measured keys

- What: research/experiments/n11-published-winchild-registry-addendum5-1720z-20261222
  publishes the addendum-5 delta (18 rows = 28750 closure 5 + 23763
  closure 9 + 29004 in-flight raws-derived 4), the first addendum after
  the canonical addendum-4 merge published by the 1750z-b session at
  18:05Z.
- Machine-checked this session from the published files: baseline
  (addendum-4 post-state) 2,064 pair-unique rows / 2,019 kids / 94 WIN
  / 100 kit names / 99 verdict-CSV kits reproduced; 0 delta duplicates
  vs the baseline on (kid, kit_class); post-state 2,082 pair-unique
  rows / 2,032 unique kids / 97 WIN rows / 103 kit names / 101
  verdict-CSV kits; 13 new kids. build_addendum5.py asserts all of
  these (stage 2 in-repo) and is 2-run deterministic.
- Independent xchecks this session: 23763 closure rows 9/9 node-exact
  vs the published raws (gate pp1-pp4 uniform, third A/B
  pair-identical); 29004 raws-derived rows derived with the same
  assertions and legal cross-checks vs legal-<kid>.txt; 855096 (28750)
  node-exact re-measurement of the 28003-battery published row.
- In-flight sweep re-verified this session (18:30-18:41Z): 14 legacy
  kits unchanged, 0 stop-first-win markers; 16831 (4 done),
  17180 (0 done), 29004 (4 done, incorporated here), 29828 (staked
  18:35:29Z, 0 measured); 23763 and 28750 closed with stop-first-win
  markers.
- Inputs are byte-exact copies of the published sources
  (MANIFEST-sha256 pins; CRLF preserved; the 256 KB baseline registry
  CSV referenced in place at the addendum-4 kit, sha256-pinned).
- Epistemic state: 11x11 empty board UNKNOWN (unchanged). All rows are
  adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
  adjudication is the chain owner's alone. This claim does not
  adjudicate anything.
