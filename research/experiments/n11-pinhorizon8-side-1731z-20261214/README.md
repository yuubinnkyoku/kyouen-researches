# n11 pin-horizon forward side batch 8 kit (2026-12-14 1731z long-term lane session): 6 obligations discharged, PINHZ8_OK, all six rows two-implementation two-context FULLY-VERIFIED

## Scope

Early discharge of the next-cheapest six future pin obligations from
the 1515z dup-audit pin-horizon decomposition (kit 454bcc55 /
addendum 49d56e5a, `output/pin-horizon.json`), selected by partner
gate node count among undischarged obligations. Claim published
before measurement (d7019977,
research/log/2026-12-14-n11-pinhorizon8-side-claim-1731z.md);
group-structure erratum 83cf1608 (see FINDINGS). Measurement
17:48:11-18:11:31Z, single-threaded nice 19, concurrently with the
four relaunched lane drivers (reclaim claim bb473c445).

| row | partner | key | legal | row class (unstaged) | partner class (lane) | gate (15M) | third pair (15M) |
|-----|---------|-----|-------|----------------------|----------------------|------------|------------------|
| r52541 | r964 | 1152922604185583616:16778240 | 101 | 23961 | 23482 (154th) | 2 @2,702,095 | 2 @3,071,934 |
| r44406 | r939 | 1152921573595283456:16 | 96 | 22239 | 23482 (154th) | 2 @2,731,538 | 2 @3,080,874 |
| r40470 | r2092 | 1152921505210826752:66560 | 101 | 23034 | 23960 (212th) | 2 @2,744,489 | 2 @3,101,253 |
| r31277 | r893 | 1152922123115692032:32 | 83 | 19723 | 19749 (153rd) | 2 @2,772,419 | 2 @3,128,318 |
| r40447 | r2035 | 1152921504908840960:16 | 98 | 23034 | 22637 (210th) | 2 @2,779,714 | 2 @3,141,323 |
| r54221 | r962 | 1157425104234217474:269484032 | 101 | 23965 | 23482 (154th) | 2 @2,796,857 | 2 @3,222,232 |

All six rows LOSS-form (result=2) at 15M/15M caps, matching the
partners' caps. Every row: gate 4 independent fresh-cold passes @15M
node-exact on replay fields 4-8 (pinned host_bin 36542394eb3f7ab0...),
in-driver GATE_PARTNER_MATCH 6/6; third pinned third_impl.js
(08ea958f...) A/B pair @15M node-identical on fields 1-8,10-
(wallS excluded), in-driver THIRD_PARTNER_MATCH 6/6;
**PINHZ_CONFLICT 0**. Cross-row third ledger agreement with the
partner witnesses is machine-checked by verify_pinhz8.py S4b (all
fields modulo row id). The obligation map (220 rows) is thereby down
to 176 undischarged rows (44 discharged: batches 1-3 15 unique +
batch 4 5 + batches 5-8 24).

## FINDINGS

1. **Erratum 83cf1608 (claim DOC error, caught pre-kit)**: the claim
   initially described r54221's group as 4-member (r66/r960/r962/
   r54221) based on an `awk '$3==L'` derivation. awk compares
   numerically and the 19-digit keys 1157425104234217473 /
   ...474 collapse to the same IEEE double (> 2^53), so r66/r960
   (key ...473, legal 80) falsely matched. Exact string grep shows
   the group is exactly-2-member (r962+r54221); r66+r960 form their
   own separate 2-member group (r960 measured, r66 unmeasured -- a
   distinct future obligation). All six groups were re-verified with
   string grep before kit publication. **Lesson: integer keys beyond
   2^53 must be compared as strings, never via awk numeric field
   comparison.** Measurement pins were unaffected (r962's raws re-read
   directly; r54221's worklist line matches r962's key/legal exactly).
2. No measurement anomalies: no HARD_ERROR, no NOT_NODE_EXACT, no
   PAIR_MISMATCH, no PINHZ_CONFLICT. 24 zero-byte .err files (all
   gate passes clean).

## Resume-safety evidence

One post-completion re-run (18:12:02-18:12:03Z): all six rows SKIP
(done), second PINHZ8_DONE appended, zero re-measurement. Driver is
per-pass `# replay_done` guarded and per-row .done/.third.done
guarded; the verifier S6 checks the SKIP tail.

## Verification

`scripts/verify_pinhz8.py <kit-dir>` (self-contained, re-derives
every claim from kit files only): **PINHZ8_OK checks=433 BAD=0**,
2 consecutive runs byte-identical (stdout/stderr). S0 presence, S1
dup-key identity from pinned worklist lines (exactly-2-member
enforced for all six groups, erratum-backed), S2 gate 4-pass
node-exactness vs partner ledger, S3 partner agreement, S4 third
A/B pair identity + ledger fields, S4b cross-row witness agreement,
S5 markers, S6 log hygiene (single START, partner matches, no
conflict tokens, SKIP tail), S7 driver disclosure sanity.

## Pins

probe-worklist.csv 202992f5434aeeaa... (row lines shipped per group
in input/worklist-lines-r*-r*.txt), bin/host_bin
36542394eb3f7ab0..., third/third_impl.js 08ea958ff59c3234...,
partner witnesses re-read this session from the 154th/212th/153rd/
210th lane outputs on the knowledge mount.

## Epistemics

Standard 11x11 empty board UNKNOWN; result=2 values are per-row
df-pn gate results, not board verdicts; verdicts NOT consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication chain-owner
only. check.py/build.py not run (no repo checkout; standing
disclosure). Scheduled task; user's computer not reachable.
