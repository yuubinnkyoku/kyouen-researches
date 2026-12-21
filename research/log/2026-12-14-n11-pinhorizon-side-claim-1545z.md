# n11 pin-horizon forward side measurement claim (2026-12-14 long-term lane session 1545z)

This session (the 1450z reclaim session, same container as the three
relaunched fleet drivers) claims an 8-row forward side measurement
batch that discharges, ahead of their class lanes, eight cheap
future pin obligations selected from the 1515z dup-audit pin-horizon
decomposition (kit 454bcc55 / addendum 49d56e5a,
output/pin-horizon.json). Each target row is the UNMEASURED member
of an exactly-2-member duplicate-key group of the pinned probe
worklist whose partner is already measured with a full node-count
ledger (decisive gate + pair-identical third); measuring the
unmeasured side now turns eight "partial" dup groups into fully
cross-checked groups (verdict agreement AND node-exactness), without
waiting for the far-future class lanes 23777 / 22637 / 23034 / 21470
/ 6200 / 20175 / 33069 / 20080 (none staged).

Disjoint from the 1530z claim (b4e0172d: r52025 / r19133 / r3625)
by construction: those three rows are excluded from candidate
enumeration, and no candidate below belongs to classes 30563 /
16457 / 9211 / 5160.

## Pre-claim verification (this session, machine-checked 15:40-15:44Z)

- Pinned worklist probe-worklist.csv sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
  (copy in _n11-221st-class6239-lane/input/), 63,758 rows.
- Dup groups re-derived by python csv STRING comparison; each of
  the 8 groups has exactly 2 members; candidate keys equal partner
  keys verbatim (string compare, this session):
  - r23952 == r2096 — key 1152921504673955840:66576, legal 85,
    serving class 23777 (partner class 23960)
  - r23933 == r2046 — key 1152921504675004416:1040, legal 94,
    serving class 23777 (partner class 22637)
  - r40461 == r951 — key 1152921573628313600:16, legal 88,
    serving class 23034 (partner class 23482)
  - r30820 == r2071 — key 1152921504673955844:66560, legal 96,
    serving class 21470 (partner class 23960)
  - r34849 == r2262 — key 1152923737998229504:128, legal 84,
    serving class 6200 (partner class 6203)
  - r31507 == r927 — key 1152921573594759168:528, legal 92,
    serving class 20175 (partner class 23482)
  - r21162 == r1668 — key 1154047404513705984:71303168, legal 80,
    serving class 33069 (partner class 16008)
  - r48489 == r2012 — key 1155173304688971776:16, legal 96,
    serving class 20080 (partner class 22637)
- Partner ledgers re-read from the knowledge mount raws this session
  (15:44Z, values verbatim from r<row>.done / r<row>.third.done):
  - r2096 (212th-class23960): gate 2@1,156,298 @15M; third pair 2@1,286,819 @15M
  - r2046 (210th-class22637): gate 2@1,265,496 @15M; third pair 2@1,414,590 @15M
  - r951 (154th-class23482): gate 2@1,627,985 @15M; third pair 2@1,818,257 @15M
  - r2071 (212th-class23960): gate 2@1,655,796 @15M; third pair 2@1,869,045 @15M
  - r2262 (173rd-class6203): gate 2@1,663,169 @15M; third pair 2@1,863,639 @15M
  - r927 (154th-class23482): gate 2@1,767,547 @15M; third pair 2@1,996,836 @15M
  - r1668 (171st-class16008): gate 2@1,868,186 @15M; third pair 2@2,100,283 @15M
  - r2012 (210th-class22637): gate 2@1,883,580 @15M; third pair 2@2,138,153 @15M
  All 8 partners: result=2 (LOSS-form), decisive @15M, third
  pair-identical. Cheapest-first ordering by partner gate nodes.
- Unmeasured status basis: the 1515z full-mount ledger snapshot
  (15:20Z, 2,886 measured rows) plus queue exclusion — none of the
  8 candidate rows is in any active lane queue (4725 r2332-2387,
  6239 r2444-2499, 8247 r2556-2611, 5596 r2388-2443) or any staged
  lane queue (10237 r3060-3115, 7948 r4535-4591, 11566 r5622-5679,
  8522 r6318-6375, 8816 r2612-2667, 14102 r3284-3339, 16686
  r1946-2000).
- Source binaries re-pinned from _n11-175th-class4725-lane (fleet
  pins): bin/host_bin 36542394eb3f7ab0..., third/third_impl.js
  08ea958f... (full sha256 recorded in the kit at publication).

## Measurement design (claim-before-measure)

Per row: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8; third = pinned third_impl.js A/B pair @15M
node-identical on fields 1-8,10- (wallS excluded). Caps match the
partners' caps exactly (15M / 15M). HARDENED (1215z lesson:
empty/short/corrupt output is a hard error, never INDET) and
RESUME-SAFE (done rows/passes/sides skipped). The expected partner
ledgers above are pinned verbatim in the driver; agreement is
checked IN-DRIVER (GATE_PARTNER_MATCH / THIRD_PARTNER_MATCH) and any
disagreement is logged as PINHZ_CONFLICT (dup-pin conflict
candidate; WIN/LOSS conflict must be flagged at assembly) without
aborting the remaining rows. Bank:
_n11-pinhorizon-side-1545z-20261214-bank on the knowledge mount.

## CPU disclosure

Fleet at claim time: lane4725 / lane6239 / lane8247 (this container,
1450z relaunch) + lane5596 (1505z session container) = 4
single-threaded drivers, within the ~4-parallel guideline. This
batch adds a 4th process in THIS container for its duration
(fleet-wide briefly 5, as in the 1530z precedent); expected cost is
small (partner gate nodes 1.16M-1.88M, third nodes 1.29M-2.14M,
i.e. tens of minutes total, nice 19). No lane is preempted or
modified.

## Epistemic status (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; nodes are ledger
counts. All rows remain adoption-pending scratch; verdicts are NOT
consumed here; WIN/LOSS adjudication is chain-owner-only. Harvest,
kit publication and third-party xcheck follow per the side-kit
convention.
