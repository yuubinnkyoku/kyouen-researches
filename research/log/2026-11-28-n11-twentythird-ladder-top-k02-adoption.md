# 2026-11-28 n11 twenty-third ladder-top k02 canonical adoption - completion log

Completion of the single-owner publish-then-execute Part declared in
`9e5ca1dd` (DECLARATION content published at main HEAD `0453be3b`).
The k02 WIN row (`1152921573344149504:68719476736`, class 34269,
s5 index 900276, legal 82, WIN(1), nodes 3,036,572 @15M) is adopted
into the s5 chain head.  Adoption bookkeeping only: NO root verdict
is consumed; the standard 11x11 empty board, every central-reply
root, the two-stone root {60,27}, the third-move pair {100,108} and
every closure class (including 34269) stay UNKNOWN.

## Published kit

`research/experiments/n11-twentythird-ladder-top-k02-adoption-20261128/`
(DECLARATION.md, README.md, adoption-manifest.json,
MANIFEST-sha256.txt, output/increment-...cache,
output/merged/merged-exact-...cache + merge-audit-run{1,2,3}.json,
scripts/make_adoption_twentythird_k02.py, scripts/battery.py,
scripts/tamper-battery-stdout.log), plus this log, in a single
push_files commit.

- Increment sha256 `bc52512858a63b4d81d869133a8b56cf7eaf00e860b0a8e9be7e36925ae19650`
  (1 fresh WIN row).
- New head of record
  `output/merged/merged-exact-s5-chain-plus-twenty-third-k02-20261128.cache`
  sha256 `56586289eef9fc4cf9f3996c93d73a97074d0ecf9d6cc5bf2c93453c63d802f0`,
  289,516 bytes, 6,909 rows WIN 227 / LOSS 6,682 - the pre-registered
  expected merged shape, byte-reproduced from the published base
  (`de640809...`, 6,908 rows WIN 226 / LOSS 6,682) plus the k02 row
  under the exact merger rule (first-input comment block, unique rows
  sorted ascending by (lo,hi), trailing newline); the same
  reconstruction was verified locally against the maker's merged
  output byte-for-byte before publication.
- Maker `make_adoption_twentythird_k02.py`: MAKER-PASS x2
  byte-identical (all gates G0-G6, live C++ gate re-run
  `82,15000000,1,3036572`, merger x3 byte-identical audits).

## Tamper battery result (pre-registered, all fail-closed)

`scripts/battery.py` + `scripts/tamper-battery-stdout.log`:
no-repin 3/3 (N1 replica raw / N2 cppgate raw / N3 thirdimpl raw
byte tamper WITHOUT kit-MANIFEST repin -> G0 kit MANIFEST mismatch)
and repinned T1-T5 5/5 (T1 replica pair node tamper + repin -> G2
replica pair mismatch; T2 thirdimpl pair tamper + repin -> G2
third-impl pair mismatch; T3 published gate raw tamper + repin ->
G1 live raw != published raw; T4 fully valid quarantine entry for
the adopted key in registry schema + QUAR_SHA repin -> G4
quarantined key; T5 coherent freshness world: base extended with a
LOSS row for k02, BASE_SHA/rows/win/loss pins repinned -> G3
fail-closed).  Clean control: maker re-PASS with kitout
byte-identical.  Total 9/9.

### Battery disclosures (driver history)

- The FIRST battery run misdrove T1-T5: the driver passed a
  relative `GATE_BIN` path that resolved against the subprocess cwd,
  so the maker aborted at "GATE_BIN not executable" before the
  semantic gates were exercised, and the first clean-control byte
  comparison flagged the absolute battery workdir path embedded in
  the merge-audit JSON `file` fields (provenance only).  Driver
  fixed (absolute GATE_BIN; audit-path normalization for the
  clean-control comparison only - published audit bytes unchanged),
  battery re-run from scratch: 9/9 as above.  First-run T4 also
  crashed on a registry-schema mismatch (string key vs the
  `[lo, hi]` list schema) before the re-run used the correct schema.
- T5 note: the maker's G3 freshness sub-gate ("k02 present in BASE")
  fires before the same-key WIN/LOSS conflict line, so the coherent
  freshness world is closed at the freshness sub-gate; both are G3
  fail-closed and the declaration's "G3 WIN/LOSS conflict" intent is
  subsumed.
- During the battery's clean-control maker run the gaterun-k02
  stale guard fired once (normal, previously disclosed behavior).

## Session disclosures

1. Between the declaration's HEAD pin (`0453be3b`) and this
   completion, two amendment commits exist on main:
   `405be592` (restore `input/ raws/ output/ scripts/` path prefixes
   in the four kits' MANIFEST-sha256.txt; sha values unchanged) and
   `99ecdb13` (republish thirdimpl pillars-summary.json as flat
   v1).  Neither changes any pinned dependency sha used by the
   maker; the maker was re-run to PASS after both.
2. The FIRST maker run of this Part failed G0 on the escalation
   kit's MANIFEST path-prefix loss (the same defect fixed by
   amendment `405be592`); resolved by the amendment, then
   MAKER-PASS x2 byte-identical.
3. Parallel-run observation: at 15:05Z a parallel lane published the
   k01 355050 L50M escalation declaration (`fa1d39e6`), declared
   path-independent of this adoption lane; no file paths overlap and
   the latest main was re-fetched immediately before this push.
4. The merged head cache (~290 KB) is published via a single
   push_files call whose content was reconstructed in-sandbox from
   the published base cache plus the increment row and sha256-verified
   against `56586289...` (and byte-length 289,516) BEFORE the push;
   fetch-back after the push re-reads the published bytes and
   re-verifies sha and length.

## Resume pointer (next lane)

Follow-up Part: flip-census/reaudit against the new head of record
`56586289...` (BASE `de640809...` -> SCEN `56586289...`, owner
union [30322, 34269], serving class 34269 ladder-stay expected with
unknown_now 8 -> 7, shared-owner pre-exclusion caveat; template =
twenty-second reaudit kit `d1c2f02d`: refresh-adoption script +
measurer).  Thereafter: k03-k08 fifteen-million-node escalations
(2M parked states preserved in the twenty-third escalation kit).

## Claim status

11x11 remains UNKNOWN.  WIN/LOSS rows, node counts, ladder stay and
unknown_now movements are cache bookkeeping, never verdicts.
