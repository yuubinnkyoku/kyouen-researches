# n11 published-winchild registry addendum-5

- Session: 1720z long-term lane, 2026-12-22 (self-label 1720z; the
  parallel 1750z-b session published the canonical addendum-4 merge at
  18:05Z, and this kit is the next addendum in that numbering).
- Purpose: incorporate the two battery closures published after
  addendum-4, plus the first measured keys of the in-flight 29004
  battery, into the published-winchild registry:
  - 28750 closure (1720z session, ck1 b39b0b5171 18:22:45Z): 5 rows
    (WIN 873751 / 873840; LOSS 395857 / 561715 / 855096).
  - 23763 closure (1750z session, ck1 93592a6815 18:28:30Z): 9 rows
    (WIN 753380; LOSS 549345 / 684015 / 716705 / 739699 / 760060 /
    760112 / 760113 / 760114).
  - 29004 in-flight raws-derived (1750z-b session battery, 4 done keys
    at 18:30Z): 4 rows (562437 / 840450 / 858742 / 870734, all LOSS(2)
    two-impl), per the 1450z raws-read convention (16831 precedent in
    addendum-3/4).
- Baseline: addendum-4 post-state, 2,064 pair-unique rows (0900z
  registry 1,927 + 1450z addendum 66 + addendum2 57 + 16246 closure 4
  + addendum-4 merged delta 10) / 2,019 unique kids / 94 WIN rows /
  100 kit names / 99 verdict-CSV kits.
- New rows (output/new-verdict-rows-addendum5.csv): **18 rows**,
  0 overlapping (kid, kit_class) pairs within the delta, 0 duplicates
  vs the baseline (machine-checked in-session against the published
  files via the GitHub API; re-derivable in-repo by the stage-2
  assertions of scripts/build_addendum5.py).
- Post-state: **2,082 pair-unique rows / 2,032 unique kids / 97 WIN
  rows** (all adoption-pending scratch, verdicts NOT consumed) /
  103 distinct kit names of which **101 with a published verdict CSV**
  (16831 and 29004 are raws-derived only). New kids: 13.
- Dual-service notes (read-only; incorporation is each lane owner's):
  855096 LOSS(2) is a node-exact re-measurement of the 28003-battery
  published row; 716705/739699 are the pre-measured 23763 keys
  consistent with the 22150/22886 published rows; 840450/858742 are
  pre-measured 29004 keys; 873840 WIN also serves 29231 (in flight)
  and 873751 WIN also serves 29046 (earlier band).
- In-flight at build time: 16831 (4 done, incorporated in
  addendum-3/4), 17180 (0 done), 29004 (4 done, incorporated here),
  29828 (staked 18:35:29Z by the 1830z session, 0 measured).
  23763 and 28750 are closed (STOP_AT_WIN terminal, closure published).
  The 14 legacy in-flight kits were re-verified this session via
  directory listings: done counts unchanged vs the addendum-4 sweep,
  0 stop-first-win markers (output/inflight-kit-sweep-addendum5.csv).
- Reproduce: `python3 scripts/build_addendum5.py` (stdlib only, 2-run
  deterministic). Stage 1 is self-contained (parses this kit's inputs,
  derives the 29004 rows from the raws with uniformity / A-B
  pair-identity / legal cross-check assertions, writes the outputs).
  Stage 2 runs when the sibling addendum-4 kit is present (in-repo):
  it sha256-verifies the four baseline files against the published
  addendum-4 MANIFEST pins and asserts the full chain
  2,054 -> 2,064/2,019/94/100/99 -> 2,082/2,032/97/103/101 plus the
  13 new kids. The same numbers were machine-checked in-session
  against the published files before this kit was published.
- Inputs are byte-exact copies of the published sources (see
  MANIFEST-sha256; CRLF preserved in the CSVs). The 256 KB baseline
  registry CSV is not duplicated in this kit: it is referenced in
  place at the sibling addendum-4 kit path and sha256-pinned
  (dc0be814...) in the build script's stage 2.
- Epistemic state: **11x11 empty board UNKNOWN (unchanged). Verdicts
  NOT consumed.** WIN/LOSS adjudication is the chain owner's alone.
