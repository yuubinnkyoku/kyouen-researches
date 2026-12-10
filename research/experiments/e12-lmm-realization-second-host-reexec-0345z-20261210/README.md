# e12 second-host re-execution: LMM/PQa realization judgment (0345z, 2026-12-10)

Second-host (sandbox host 2, non-mount, no network beyond the repo fetch,
node v22.23.5) independent re-execution of the s11 fast lane's newest
kit `research/experiments/e12-lmm-realization-20261210` (commit 94deea2c,
items K2035/K2036: Theorem B, realized ⟺ live ∧ principal). This kit is
authored by the n11 long-term lane as a cross-lane verification (same
convention as the e10/e11 second-host re-execution kits). No s11 claims
are changed by this kit.

## Method

The 4 kit scripts and the 8 pinned inputs (identical to e11: branches_110.txt
from the e3 kit, e10.log, e3_analysis.log, e3_search-1..5.log) were fetched
zero-transcription and verified against the e12 kit's own
MANIFEST-sha256.txt pins before anything ran: 12/12 MATCH
(see `verify/input-pins-verified.txt`).

Provenance was re-established first: `make_e12.py` re-generated
`scripts/e12_lmm_realization.js` from the sha256-pinned `e11_corelock.js`
(41291ee2...) plus `e12_block.js` (91df0e86...), and the regenerated
script is byte-identical to the published one (sha256 90fd47d9...).

## Result: full reproduction

`node scripts/e12_lmm_realization.js input` x2: exit 0 both runs,
~31 s each, node stderr empty.

- run1 == run2 == published run1 == published run2, all byte-identical
  (sha256 f13a903a..., 18,007 B).
- E11_TOTAL_BAD=0 and E12_TOTAL_BAD=0 in both runs; the inherited S0 pin
  gate re-verified all 8 inputs on this host in each run, and the e11
  S0-S6 checks all PASS verbatim.

Reproduced headline numbers (K2035/K2036):

- Theorem B machine calibrated on synthetic pairs (S7a): brute-realized z
  all judged principal, all principal judgments constructively verified.
- Exact neither census on 57 branches: **412**; global neither-orbit
  class-level bound **25,052 -> 20,432**.
- main/flip/both exact census (judged branches): **301/301/46**;
  unrealized live classes: **11,912**.
- 11x11 UNKNOWN; verdicts not consumed (log lines reproduced verbatim).

## Epistemic status

- The 11x11 empty board remains **UNKNOWN**. No verdicts consumed; WIN/LOSS
  rulings stay with the chain owner.
- The bound 20,432 is a class-level neither-orbit bound on the pinned
  95-branch universe, not global neither-freedom and not a game-theoretic
  verdict; the 38 out-of-scope branches (4Δ′ >= 2^53) keep the
  conservative boundD3.
- This kit changes no claims; it strengthens the independent
  verifiability of K2036's machine census (second host, byte-identical
  reproduction, provenance chain re-established from pinned parts).
- check.py / build.py not run (no repo checkout on this host; disclosed
  per repo convention). Mount unreachable this session.

## Files

- `output/run1/e12.log`, `output/run2/e12.log` - re-execution runs
- `verify/determinism-check.txt` - provenance and byte-comparison record
- `verify/input-pins-verified.txt` - 12/12 staging pin verification
- `session-log.md` - chronological session record
- `MANIFEST-sha256.txt` - sha256 pins for every file in this kit
