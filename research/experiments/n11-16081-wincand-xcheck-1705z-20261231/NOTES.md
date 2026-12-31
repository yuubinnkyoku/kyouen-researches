# n11-16081 WIN-candidate third-party xcheck (1700z long-term lane, 2026-12-31)

Independent re-verification of the published n11-16081 battery WIN(1)
candidate, key 542699 (dual {16081, 16562} p563), from published main
raws only. Precedents: the 15540 524576 win-candidate xcheck (105/105,
1455z lane), the 14711 144692 win-candidate xcheck (130/0, 1555z lane),
the 9399 closure xcheck (126/126), and the 287074 win-xcheck pattern.
The 16081 battery is STOPPED at 3/63 (STOP_AT_WIN fired on its second
key, ck1/ck2 published by the 1610z lane, f33d4b1b / aac4524f);
chain-owner adjudication of the WIN candidate is pending. This xcheck
does NOT consume the verdict: it re-verifies the published evidence
package so the adjudication decision can rest on independently
checked raws.

## Scope and result

- Inputs: 25 published files of
  `research/experiments/n11-16081-battery-1610z-20261231`, fetched
  byte-exact from main (kit claim.md, ck1/ck2 logs, keys file, all 3
  done keys' per-key raw sets gate/third/legal/done/slice,
  stop-first-win.txt, audit-ck1/ck2 logs, runner-r1 log, the
  raw-k18cal pair). No local/unpublished state used. The 16081 kit
  MANIFEST-sha256 is START-era and does not pin the ck1/ck2 raws;
  input fidelity is therefore verified by fetch-back against the
  main tree at publish time (see the log entry).
- `xcheck_542699_wincand.py` (stdlib only, fail-closed): 204 checks,
  0 issues, exit 0 (`output/xcheck.stdout.txt`).
- Verified, all PASS:
  - keys rows: 63 keys; 542699 / 542409 / 542602 each exactly once,
    legal 104 / 108 / 106, key fields pinned on every raw row;
  - legal probes: legalDerived == expected for all 3 keys,
    runlimit:cap;
  - gate 542699: pp1-pp4 @15M 4/4, budget-exact, result=1 (WIN at
    15M, no 30M battery rows), node-exact 4,752,296, legal 104 every
    row, one replay row per pass;
  - third 542699: A/B @15M pair-identical excluding tag and wall_s,
    result=1, nodes 5,588,678, ttHits 2,844,198, ttOverwrites
    1,437,075, clean, legalA=legalB=104;
  - gate-third WIN concordance at the resolving cap 15M;
  - done marker capres=15000000 res15=1; stop-first-win single line,
    timestamp-identical to KEY_DONE 16:17:08Z (STOP_AT_WIN protocol
    honored);
  - slice log 542699: complete ONE_START -> LEGAL -> GATE pp1..pp4 ->
    THIRD A/B -> KEY_DONE -> STOP_FIRST_WIN -> ONE_END sequence,
    ordered, no BATTERY30M / no third escalation (consistent with
    res15=1);
  - runner log: SLICE_START -> first wave 542409 + 542699 -> race
    launch 542602 in the stop-marker second 16:17:08Z ->
    STOP_AT_WIN_PRESENT -> SLICE_END 16:42:28Z done=3/63, maxpar 2;
    the ck1 race disclosure is concordant with the runner raw
    (15540 ck1 524382 precedent);
  - audit tripwire: ck1/ck2 FAIL is exactly the 542699
    WIN-gate-row/WIN-third-row tripwire; ck1 1 key PASS=0 FAIL=1;
    ck2 3 keys PASS=2 FAIL=1 with exact PASS lines for both LOSS
    context keys;
  - context key 542409: 15M gate 4/4 INDET budget-exact 15,000,000
    -> 30M battery b1-b4 node-exact 15,319,908 result=2; third A/B
    @30M pair-identical result=2 nodes 18,623,012 ttHits 9,233,628
    ttOverwrites 14,428,708 clean; done capres=30M res15=0; slice
    sequence with BATTERY30M, no escalation;
  - context key 542602: 15M gate 4/4 node-exact 14,198,646 result=2;
    third A/B @15M INDET budget-exact 15,000,001 runlimit:cap
    pair-identical -> A30/B30 @30M pair-identical result=2 nodes
    17,307,810 ttHits 8,705,669 ttOverwrites 13,113,506 clean
    (third-escalation record, A30 result == gate result); done
    capres=15M res15=2; slice sequence with THIRD_INDET_AT_CAP;
  - WIN scan: in the 3-key published raw set, result=1 rows belong
    to 542699 only (4 gate + 2 third);
  - k18cal START bracket: gate pp1/pp2 node-exact 2,794,769
    result=2 legal 88; third 3,206,199 / ttHits 1,825,665 /
    ttOverwrites 66,792 clean;
  - narrative concordance: the ck1 log's numbers (4,752,296 /
    5,588,678 / 2,844,198 / 1,437,075 / legal 104 / 16:17:08Z /
    dual {16081, 16562} p563) and the ck2 log's numbers (15,319,908 /
    18,623,012 / 9,233,628 / 14,198,646 / 17,307,810 / 8,705,669 /
    SLICE_END 16:42:28Z / 3/63) all match the raws;
  - file hygiene: every input ends with a newline, no NUL bytes
    (publish-truncation guard, 6526-D1 class).
- Wall_s observation (no evidentiary impact): the ck2 log's wall_s
  figures contain 3 typos vs the raw replay rows (542409 pp4 213 vs
  raw 229; 542409 b1 221 vs raw 216; 542602 pp4 205 vs raw 213).
  Wall_s is a non-deterministic host-timing field, excluded from
  narrative concordance by the 15540 xcheck precedent; every
  deterministic field (nodes/results/legal/ttHits/ttOverwrites/
  timestamps) is concordant. Noted for the record only.
- Negative tests (`output/negtest-summary.txt`): WIN injection
  (542602 A30 result 2->1), node mutation (gate pp2 4752296->
  4752297), dropped pp4 replay row, mid-line truncation of
  gate-542699, third pair-identity break (B ttHits), stop-marker
  timestamp mutation, done-marker capres swap, k18cal node drift,
  audit tripwire text removal: 9/9 caught, FAIL as designed.
- Dual-key disclosure: 542699 also serves 16562 (p563 pair, rank
  230-class partner; per the 16081 stake claim the citation-closable
  route for 16211-class partners applies on adoption). If the chain
  owner adopts 542699 as WIN(1), the partner route becomes
  available; this xcheck covers the evidence side of that decision.
- Result: 204/204 PASS, 0 issues. The WIN(1) candidate's published
  evidence package is internally consistent, concordant across
  gate/third/audit/slice/runner/narrative, and independently
  re-verifiable from main alone.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain owner's
exclusive right.
