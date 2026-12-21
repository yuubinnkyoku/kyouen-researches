# Claim (2225z): orphan-reclaim of pin-horizon batch 25 + 26 kit publication

Both batches were measured to completion by their claiming sessions
but the kits were never published, and both are now past the 45-minute
orphan threshold (b13 reclaim precedent 31c54de6, b17 reclaim
precedent a58f38601):

- batch 25: claimed by the 2050z session (a37e670f95, 21:26:58Z),
  PINHZ25_START 21:27:23Z, PINHZ25_DONE (6 rows) 21:36:29Z, kit
  unpublished at claim time ~22:34Z (~58 min past DONE).
- batch 26: claimed by the 2010z session (80c9468793, 21:33:38Z),
  PINHZ26_START 21:33:56Z, PINHZ26_DONE (6 rows) 21:43:25Z, kit
  unpublished at claim time (~51 min past DONE).

The measuring containers died before kit assembly (environment
mortality; the banks on the knowledge mount survived and hold all
12 rows' raws plus the append-only measure logs).

## Re-verification before publishing (done this session, machine-checked)

All 12 rows re-verified against the two claims before any
publication, from the bank raws and the partner lane originals
(240 checks, 0 bad):

- bank gate 4/4 node-exact @15M and equal to the claim-pinned
  partner ledger for every row;
- bank third A/B pair-identical @15M and equal to the claim-pinned
  partner third (fields 3-8,10-);
- partner lane raws re-verified independently (gate 4/4 node-exact,
  third A/B pair-identical) for all 12 partners;
- bank third == partner lane third modulo row id (cross-context
  two-impl agreement) for all 12 rows;
- all 48 gate stderr files empty, replay_done present, done and
  third.done markers byte-consistent;
- pinned worklist sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
  re-verified; all 12 groups exactly-2-member by exact string key;
  all 12 row classes UNSTAGED (no lane dir for classes
  23034/31893/9211/15180/31894/34138/8394/30026/31388/13952/21387);
- claim-before-measure strict: b25 claim 21:26:58Z < START
  21:27:23Z (25 s), b26 claim 21:33:38Z < START 21:33:56Z (18 s);
- both measure logs: single START, zero SKIP, zero CONFLICT tokens,
  single DONE, no resumes (cleaner shape than b17/b24 mid-run
  resumes).

## Disclosure

The original 2050z/2010z driver and verifier scripts died with
their containers unpublished. The kits will ship reclaim-side
reconstructions: drivers re-derived from the published batch-27
driver template (d4afe419, byte-fetched from main) with
batch-specific row tables and BANK/WORK path constants (batch-10
wrong-bank lesson: path constants grepped before use), verifiers
adapted from the published verify_pinhz27.py template with the
b25/b26 pin tables and log shapes. Input files regenerated from
the pinned worklist; partner witnesses copied from the partner
lane originals on the mount. All of this is disclosed in the kit
READMEs. The measure logs and raws are the original 2050z/2010z
bank files, append-only, unedited.

Epistemic state: verdicts are NOT consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is
chain-owner-only. result=1/2 are per-row df-pn gate results, not
board verdicts. Standard 11x11 empty board remains UNKNOWN.
check.py/build.py not run (no repo checkout, standing disclosure).
