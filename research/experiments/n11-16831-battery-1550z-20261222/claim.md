# claim (1550z): class-16831 battery from-scratch (u61 band rank 127, next unclaimed after the 14568 closure and the parallel 16246 stake)

- Session context: 1550z long-lane session (the same session that closed
  the class-14568 battery from scratch: stake ck0 819497c3ea, STOP_AT_WIN
  terminal 2/61, WIN child 392668, closure claim
  2026-12-22-1550z-14568-closure.md, stale-tree incident repair ck4
  63b11cc8a5). The parallel 1550z session staked rank 126 = 16246 (ck0
  15:58:30Z, in flight) and repaired the 96a5a1fc37 stale-tree deletions
  (restore commits 325760c25e/20cdf02c83/e76e0e3b48/20bf3d093c). This
  session resumes queue consumption and stakes the next unclaimed class.
- The u61 band queue head is consumed in published viable_rank order:
  ranks 110-124 as listed in the 14568 claim (8825/6503/14568 closed,
  7486/9435 skipped as citation-closable, the rest in flight), rank 125 =
  14568 closed by this session (STOP_AT_WIN 2/61, WIN child 392668
  WIN(1) two-impl @15M gate 4/4 node-exact 11,207,327, third A/B
  pair-identical 13,273,523), rank 126 = 16246 staked by the parallel
  1550z session (in flight). **This session stakes viable_rank 127 =
  16831@61 (groups_served 3)**, the next unclaimed class needing a
  battery, as a from-scratch STOP_AT_WIN battery. Stake race disclosure:
  claims listing re-fetched immediately before this push (0 matches for
  16831); if a parallel stake lands within the push window, earlier ck0
  timestamp wins per the 9809 precedent and the later session yields.
- Keys: 61 (unknown_r6 = 61 exactly), machine-extracted from the published
  u61 children CSV; the extraction filter reproduces the published
  keys-8825.txt, keys-12200.txt and keys-14568.txt byte-exact (18th
  consecutive, verified this session). legal mean 104.4098 (min 90, max
  113), priorities 26..7805, 0 dup s5_index, 0 dup key, 0 winchild.
  keys-16831.txt sha256
  e88ab1a494e7091d1b7652df4fb6e260efa4bca97722070476dfa70355ee999c.
- Full-registry cross-check (2,050-row combined registry: 1,927-row 0900z
  published-verdict-rows.csv + 66-row 1450z addendum + 57-row 1500z
  addendum-2): 0 pre-measured keys among the 61; all 61 are first
  cold-starts under this lineage. Dual-service 2 keys: 559751 (16831 +
  32892, priority 26, the both-new dual pair of the 0900z band scan) and
  495097 (16831 + 33072, priority 96), both first cold-starts (0 registry
  rows); partner status at staging: 32892 has no battery yet (rank 136),
  33072 closed with 3 published rows (495097 not among its measured keys).
- Kit staged from the closed 14568 kit (1550z, same-session lineage,
  fetch-back verified on main) by machine sed (14568 -> 16831); the sed
  roundtrip diff is 0 other changed lines on all
  6 derived scripts, and the staging is deterministic. Engines sha-pinned
  byte-exact (jsreplay 845856175d3c..., third_impl 08ea958ff59c..., k18.csv
  ece228430fce...). Protocol unchanged: gate 4 fresh-cold @15M, 4/4 INDET
  -> 30M battery, third A/B at resolving cap, A30/B30 escalation,
  STOP_AT_WIN.
- k18cal START bracket PASS at 16:21:08Z: gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769`, third nodes 3,206,199 ttHits 1,825,665
  (host value; environment-sensitive field -- pin judgment is nodes
  3,206,199 + ttOverwrites=66,792, per the 1450z lesson) ttOverwrites=66792,
  clean.
- Kit: research/experiments/n11-16831-battery-1550z-20261222/
  (MANIFEST-sha256 13 lines, self-line empty-hash convention).
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain owner's.
  16831 is a projection input class under ifadopted_r6, not an adjudicated
  verdict.
- **11x11 empty board: UNKNOWN (unchanged).**
- status: OPEN (measurement in flight; checkpoints published as keys
  complete; takeover by a later session per convention if this session
  goes silent past the takeover threshold)
