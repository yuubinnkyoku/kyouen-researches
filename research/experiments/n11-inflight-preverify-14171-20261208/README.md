# n11 14171 lane in-flight preverify (read-only snapshot ~22:40Z): 39 done rows 8W/31L/0I re-derived BAD=0, 2 backward dupkey anchors node-exact (r2742=r1280, r2759=r585), 1 third-INDET (r2746)

Read-only in-flight preverify of the class-14171 lane (rows 2724-2779,
56 rows; 218th staging; driver owned by the 20:59Z reclaim session
lineage, claim `11a6e947`). This session is NOT the lane owner and did
not touch the driver or the lane directory (local cp -r snapshot only).
From-scratch parser, no code shared with the lane's own assembler.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (including
14171) are UNKNOWN at all times. No verdict is consumed; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. In-flight and pending rows are disclosed, not
verdict-claimed.**

## Snapshot result: PREVERIFY_BAD=0 (19/19 checks, 2 runs byte-identical)

- Pins 3/3 fleet: host_bin `36542394...`, third_impl.js `08ea958f...`,
  probe worklist `202992f5434aeeaa...`. Facts vs worklist 56/56
  (key+legal+serving_class 14171 uniform); per-row input CSVs 56/56
  field-exact.
- **39 done rows re-derived from primary per-pass transcripts: 8 WIN
  [2724, 2725, 2726, 2729, 2731, 2740, 2748, 2759] / 31 LOSS / 0
  INDET; two-impl agreement 38/38 where the third pair completed.**
  Gate 4-pass node-exactness re-derived per row; third A/B pairs
  node-identical at the resolving cap. 1 in-flight (r2763, started
  22:21:31Z), 16 pending (2764-2779). Cap-asymmetry rows 2729, 2734,
  2739 (verdict-only cross-cap comparison per the ledger-v2 pair
  rule). 184 .err files all 0 bytes; lane log 7 generations, 188
  SKIP.
- **r2746 is a third-INDET row (r1564 precedent)**: gate decisive
  LOSS(2) @28,655,829 @30M (4/4 node-exact, 15M INDET escalation) but
  the pinned third_impl.js hit runlimit at both 15M (15,000,001) and
  30M (30,000,001, B skipped per protocol on deterministic runlimit);
  `.third.done` carries the indef marker. External higher-cap battery
  pending; the lane owner session decides. NOT a conflict, NOT a
  verdict claim.
- k18cal chain intact (gate `88,0,15000000,2,2794769` x2, third
  result=2 @3,206,199 / second 1,825,665).

## Dupkey: 2 backward groups CLOSED node-exact, 1 obligation pinned, 5 forward obligations

- **r2742 = r1280 (class-12857): CLOSED node-exact.** gate LOSS(2)
  @3,829,414 and third LOSS(2) @4,316,276 both identical to the
  164th-lane raws (`_n11-164th-class12857-lane`, the 193rd kit
  publisher lane). Full gate+third closure.
- **r2759 = r585 (class-13758): CLOSED on the gate side.** gate WIN(1)
  @3,172,022 node-exact vs the 143rd-gate-lane raws (gate-only lane);
  r2759 adds this key's FIRST third measurement WIN(1) @3,628,170.
- **r2766 = r638 (class-14103): obligation pinned.** r2766 pending
  here; when measured its gate MUST be WIN(1) @7,653,487 @15M
  node-exact vs the 143rd-gate-lane r638 anchor.
- Forward partners (all unmeasured at snapshot; obligations for
  future measurers): r2771 = r5793 (14161 lane, both pending -
  whichever measures first sets the node pin), r2775 = r5851 (14165
  lane, running), r2777 = r5911 (14168 lane, running), r2779 = r5969
  (14170 lane, running), r2759 = r30315 (class 13804, unmeasured;
  r2759's measurement pins WIN(1) @3,172,022 / third @3,628,170).
- Intra-segment 0; no other backward partners vs rows 1..2723.

## Files

- `preverify_14171.py` - from-scratch verifier (local snapshot paths
  documented inside; py_compile clean, exit 0, 2 runs
  byte-identical).
- `preverify-output.txt` - full 19-check output, PREVERIFY_BAD=0.

check.py / build.py were not run (repo not fully fetched; convention
disclosure as in prior kits). No knowledge item was created or
changed by this kit. User's computer unreachable (scheduled task
run).
