# n11-14711 WIN-candidate third-party xcheck (1555z long-term lane, 2026-12-31)

Independent re-verification of the published n11-14711 battery WIN(1)
candidate, key 144692, from published main raws only. Precedents: the
9399 closure xcheck (126/126), the 6526 / 14672 / 12124 closure
xchecks, the 287074 win-xcheck pattern, and the 15540 WIN-candidate
xcheck (105/105, 1510z). The 14711 battery is owned by the 1350z
lane; at fetch time it stood at 16/63 done keys (15 LOSS(2) + the
144692 WIN(1) candidate) with runner r9 in flight. The candidate
arose through supp60 escalation: the battery itself closed the key
INDET at its 30M cap (done capres=30000000 res15=0), and the
supplementary 60M gate/third runs returned WIN. Chain-owner
adjudication is pending. This xcheck does NOT consume the verdict:
it re-verifies the published evidence package so the adjudication
decision can rest on independently checked raws.

## Scope and result

- Inputs: 43 published files of
  `research/experiments/n11-14711-battery-2025z-20261230`, fetched
  byte-exact from main (keys-14711.txt, the ck12 battery log, and
  the 41 per-key raws:
  16 done keys' gate/third sets, 144692's
  legal/done/supp60/slice, audit-ck10/ck11/ck12 logs, and the
  raw-k18cal pair). No local/unpublished state used.
- `xcheck_144692_wincand.py` (stdlib only, fail-closed): 130
  checks, 0 issues, exit 0 (`output/xcheck.stdout.txt`).
- Verified, all PASS:
  - keys row: 144692 exactly once, legal 98, key
    1153484454560268320:35218731827200 pinned on every raw row;
  - legal probe: legalDerived 98 == expected, runlimit:cap probe;
  - gate escalation: 15M pp1-pp4 4/4 INDET budget-exact
    (result=0, nodes 15,000,000), 30M b1-b4 4/4 INDET
    budget-exact, 60M c1-c4 4/4 WIN node-exact 30,940,884
    result=1, legal 98 every row;
  - cross-wave supp60: c1 done 08:07:59Z (0630z wave) then
    SUPP60_RESUME 14:09:38Z with c2/c3/c4 at 14:17:54Z / 14:24:54Z
    / 14:31:54Z (1350z lane), timestamps strictly monotone, quads
    95670 constant across every supp60 segment;
  - third: A/B + A30/B30 @30M pair-identical INDET
    runlimit:cap 30,000,001 nodes 14,843,405; A60/B60 @60M
    pair-identical WIN result=1 nodes 37,732,365 ttHits
    18,652,102 ttOverwrites 33,538,061 clean;
  - gate-third WIN concordance at the same resolving cap 60M;
  - done marker capres=30000000 res15=0 (battery INDET at its own
    cap, consistent with the supp60 escalation route);
  - slice log: ONE_START -> LEGAL -> BATTERY30M -> 30M
    gate/third -> KEY_DONE -> ONE_END sequence ordered, supp60
    segments ordered, no stray rows;
  - audit tripwire: ck10 12 keys PASS=11 FAIL=1 with the single
    FAIL exactly the 144692 "WIN-gate-row" tripwire; ck11/ck12
    FAIL exactly "WIN-gate-row; WIN-third-row" (expected
    0-WIN-rows tripwire on the WIN-candidate intermediate state,
    unchanged checker);
  - context keys: 490062 LOSS(2) @15M node-exact 11,164,227 /
    third 13,426,601 pair-identical legal 115; 490627 LOSS(2)
    @15M node-exact 7,502,487 / third 9,247,382 pair-identical
    legal 111; the ck12 narrative matches the raws on every
    number;
  - k18cal pins: 18 gate rows node-exact 2,794,769 result=2, 9
    third rows 3,206,199 / ttHits 1,825,665 / ttOv 66,792
    (engine calibration pinned at measurement time);
  - WIN scan: in the 16-key published raw set, result=1 rows
    belong to 144692 only (4 gate c-rows + 2 third 60M rows);
  - file hygiene: every input ends with a newline, no NUL bytes
    (publish-truncation guard, 6526-D1 class).
- Negative tests (`output/negtest-summary.txt`): c-row result
  flip (1->2), A60 node mutation (37732365->37732366), legal
  count flip (98->99), done res15 flip (0->2), a non-monotone
  supp60 timestamp, a foreign WIN row injected into another
  key's gate file, and a stripped trailing newline are each
  caught; 7/7 FAIL as designed.
- Result: 130/130 PASS, 0 issues. The WIN(1) candidate's
  published evidence package is internally consistent, concordant
  across gate/third/supp60/slice/audit/narrative, and
  independently re-verifiable from main alone.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
