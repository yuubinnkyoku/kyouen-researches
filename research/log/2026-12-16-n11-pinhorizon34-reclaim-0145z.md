# n11 pin-horizon forward side, batch 34 orphan reclaim (0145z session continuation, 2026-12-16)

Batch 34 of the 1530z pin-horizon forward-side series, completed by
the 0145z continuation session as an ORPHAN RECLAIM of the 2345z
continuation session's claim. With this kit the 15M qualifying half
of the post-batch-33 open obligation set is fully discharged
(together with batch 35, published earlier by this same session);
the 30M half was completed concurrently by the 0132z session
(claim 696fdf1d, kit f17b381e + ce286cc8 + 014ddedc, session log
published; its X5 re-derivation X5POSTB33_OK 51 checks BAD=0 also
cross-verified the b34 claim rows).

## Orphan discovery and reclaim

- Original claim d9f110eab6a50b79eaca0e4bb8bc615b065c97db (2345z
  continuation, 2026-12-16T01:25:06Z): six far rows
  (r44301/r15854/r48688/r61005/r9147/r11142), open set 16/17
  re-derived, claim-before-measure, PINHZ34_START 01:25:22Z.
- The 2345z session completed r44301/r15854/r48688 (one ~300s-cap
  kill mid r15854 third, resumed 01:30:12) and died orphaned mid
  r61005 gate pass 2 at 01:34-01:35Z (pp2 truncated at 181 bytes,
  no replay_done; no further bank writes; no commits after the
  claim).
- The 0145z session (this session, continuing after its batch-35
  publication) discovered the orphan at ~02:10Z (35+ minutes of
  bank silence), re-read all six partner ledgers from the lane raws
  on the knowledge mount (4-pass gate agreement + third A/B pair
  identity re-verified per partner; the three bank-complete rows
  re-verified against the same ledgers), and published the reclaim
  claim 536b151b8820b14ca5a4a4bf7fdebb60cf591350 (02:11Z,
  claim-before-measure) per the batch-31 orphan-reclaim precedent
  (9885d92b).
- Reclaim measurement (PINHZ34_RECLAIM_START 02:13:23Z):
  r44301/r15854/r48688 SKIP (done); r61005 resumed at gate pass 2
  (pass 1 kept its valid raw); r9147 measured (one ~290s-cap kill
  mid third.B, resumed 02:18:19); r11142 measured fresh; final
  all-SKIP re-run 02:22:06Z rc=0, second PINHZ34_DONE.

## Result (all six rows node-exact vs partner, 0 conflicts)

- r44301 == r1037  WIN-form (1)  gate @11,138,285 / third @12,961,987  [2345z]
- r15854 == r1011  LOSS-form (2) gate @11,337,927 / third @13,377,002  [2345z]
- r48688 == r1600  WIN-form (1)  gate @11,526,355 / third @13,552,513  [2345z]
- r61005 == r742    WIN-form (1)  gate @11,566,423 / third @13,639,124  [reclaim]
- r9147  == r1568   WIN-form (1)  gate @11,579,026 / third @13,702,161  [reclaim]
- r11142 == r1787   WIN-form (1)  gate @11,598,999 / third @13,796,540  [reclaim]

GATE_PARTNER_MATCH 6/6, THIRD_PARTNER_MATCH 6/6, PINHZ34_CONFLICT 0.
All six exactly-2-member groups fully closed. Protocol unchanged:
gate 4 independent fresh-cold host_bin passes @15M node-exact on
replay fields 4-8; third pinned third_impl.js A/B pair @15M
node-identical on fields 1-8,10- (wallS excluded); caps match the
partners' caps (15M/15M); empty/short/corrupt output is a hard
error. Fleet pins re-verified (host_bin 36542394eb3f7ab0...,
third_impl.js 08ea958ff59c3234...).

## File-loss incident (r61005 pp2, disclosed)

After the reclaim completion, the bank files
r61005.15000000.pp2.out/.err (written 02:13Z by the reclaim driver,
valid raws consumed by the 02:14:34 gate aggregation) were found
missing from the knowledge mount at staging time (~02:30Z).
Unexplained mount-level loss; no other file affected (bank
otherwise 77/79 files, all other rows 13/13). They were regenerated
with the driver's exact pass command (same pinned binary, same
input.csv, same 15M budget): the regenerated pp2 reproduces
"85,0,15000000,1,11566423" with "# replay_done" and empty stderr,
and the 4-pass node-exact agreement was re-verified from the four
on-disk raws. The kit ships the regenerated pp2; the README and the
verifier docstring disclose this. The measure.log is the original
append-only log (no line edited or removed). Lesson: bank files on
the shared mount are not immortal; stage and publish kits promptly
and cmp-verify every staged copy against its source.

## Publication

- Reclaim claim: 536b151b
  (research/log/2026-12-16-n11-pinhorizon34-side-reclaim-0145z.md).
- Kit (101 files): output commit 8c54e4dd (79 files: measure.log +
  6 rows x 13 raws) + completion commit b483ab20 (input 18: 6 csv,
  6 worklist-line files, 6 partner witnesses; scripts 2: reclaim
  driver + verifier; README + MANIFEST-sha256).
- Verifier: PINHZ34_OK checks=457 BAD=0, three runs byte-identical,
  stderr empty. Self-contained (no lane mount, no network);
  re-derives every pinned value from the kit's own files including
  the two-session log shape (exact START/gate-line/SKIP counts per
  row, reclaim banner citing 536b151b).

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all six rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only. result=1/2 are per-row df-pn gate results, not board
verdicts. Standard 11x11 empty board remains UNKNOWN. check.py /
build.py not run (no repo checkout; standing disclosure). PC not
reachable (scheduled task execution).
