# n11 pin-horizon forward side batch #2 (1545z, 2026-12-14)

Long-term-lane session (the 1450z reclaim session). Claim 370db849
(research/log/2026-12-14-n11-pinhorizon-side-claim-1545z.md),
claim-before-measure. This batch discharges, ahead of their class
lanes, eight cheap future pin obligations selected from the 1515z
dup-audit pin-horizon decomposition (kit 454bcc55 / addendum
49d56e5a). Each target row was the UNMEASURED member of an
exactly-2-member duplicate-key group of the pinned probe worklist
(sha 202992f5...) whose partner was already measured with a full
node-count ledger. Disjoint from the 1530z claim (b4e0172d:
r52025 / r19133 / r3625) by construction.

## Result (FWDPIN1545_OK, 115 checks BAD=0)

All 8 rows: gate 4/4 node-exact @15M AND third A/B pair-identical
@15M, BOTH node-exact against the partner ledger re-read from the
partner lane raws, AND two-implementation verdict agreement. All 8
dup groups are now FULLY-VERIFIED (two-implementation,
two-context). WIN/LOSS conflict: 0. PINHZ_CONFLICT: 0.

| row | key | gate | third | partner |
|-----|-----|------|-------|---------|
| r23952 | 1152921504673955840:66576 | 2@1,156,298 | 2@1,286,819 | r2096 (212th-class23960) |
| r23933 | 1152921504675004416:1040 | 2@1,265,496 | 2@1,414,590 | r2046 (210th-class22637) |
| r40461 | 1152921573628313600:16 | 2@1,627,985 | 2@1,818,257 | r951 (154th-class23482) |
| r30820 | 1152921504673955844:66560 | 2@1,655,796 | 2@1,869,045 | r2071 (212th-class23960) |
| r34849 | 1152923737998229504:128 | 2@1,663,169 | 2@1,863,639 | r2262 (173rd-class6203) |
| r31507 | 1152921573594759168:528 | 2@1,767,547 | 2@1,996,836 | r927 (154th-class23482) |
| r21162 | 1154047404513705984:71303168 | 2@1,868,186 | 2@2,100,283 | r1668 (171st-class16008) |
| r48489 | 1155173304688971776:16 | 2@1,883,580 | 2@2,138,153 | r2012 (210th-class22637) |

All results are result=2 (LOSS-form) per-row df-pn gate results.
Serving classes of the discharged far-future pin obligations:
23777 (x2), 23034, 21470, 6200, 20175, 33069, 20080 — none staged.

## Incident (honest record)

A hosting-container reset at ~15:53Z (second reclaim claim
216cbf76) killed the batch driver mid-flight after 6 full rows +
c21162 gate. Zero measurement loss: all per-pass .out and .done
files survived (written once and closed); only the append-mode
driver log's pre-reset portion was lost. The driver was resumed
(15:56:54Z, SKIP scan re-verified done rows) and completed r21162
third + r48489. The published log (output/fwdpin1545-log.txt) is
the surviving post-reset portion; the pre-reset portion's content
is recoverable from the .done/.out raws and is fully re-derived by
the verifier. The verifier (scripts/fwdpin_verify.py,
output/fwdpin1545-report.txt) re-derives every check from the raw
files only — bank per-pass .out files, .done / .third.done, third
A/B raws, partner lane raws, and the pinned worklist — and is
deterministic (2 runs byte-identical, sha256-pinned in
MANIFEST-sha256).

## Protocol

Per row: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8 (host_bin 36542394...); third = pinned
third_impl.js (08ea958f...) A/B pair @15M node-identical on fields
1-8,10- (wallS excluded). Caps match the partners' caps (15M/15M).
HARDENED (empty/short/corrupt output = hard error, never INDET)
and RESUME-SAFE (done rows/passes/sides skipped). Partner ledgers
pinned verbatim in the driver; agreement checked IN-DRIVER
(GATE_PARTNER_MATCH / THIRD_PARTNER_MATCH); disagreement would be
logged PINHZ_CONFLICT without aborting remaining rows (none
occurred). Bank: _n11-pinhorizon-side-1545z-20261214-bank on the
knowledge mount (all raws; 32 .err files all 0 bytes). All 32
gate/third stderr files are empty (0 bytes total).

## Epistemic state (unchanged)

result=1/2 values are per-row df-pn gate results for specific probe
positions, NOT board verdicts; verdicts are NOT consumed; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner-only. Standard 11x11 empty board remains UNKNOWN.
check.py/build.py not run (no repo checkout; standing disclosure).

## Reproduction

python3 scripts/fwdpin_verify.py — reads the bank and partner lane
raws from the knowledge mount plus the pinned worklist;
deterministic, byte-identical on re-run.
