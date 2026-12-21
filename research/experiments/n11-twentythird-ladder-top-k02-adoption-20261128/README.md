# n11 twenty-third ladder-top k02 canonical adoption (2026-11-28)

Single-owner publish-then-execute adoption of the k02 WIN row
(`1152921573344149504:68719476736`, class 34269, s5 index 900276,
legal 82, WIN(1), nodes 3,036,572 @15M) into the s5 chain head.

- Declaration published at main HEAD `0453be3b` (commit `9e5ca1dd`
  content) before maker execution.
- Base head: `merged-exact-s5-chain-plus-twenty-second-k02-20261128.cache`
  sha256 `de640809...` (6,908 rows WIN 226 / LOSS 6,682).
- New head of record: `output/merged/merged-exact-s5-chain-plus-twenty-third-k02-20261128.cache`
  sha256 `56586289eef9fc4cf9f3996c93d73a97074d0ecf9d6cc5bf2c93453c63d802f0`
  (6,909 rows WIN 227 / LOSS 6,682), pre-registered shape confirmed.
- Maker `scripts/make_adoption_twentythird_k02.py`: MAKER-PASS x2
  byte-identical (increment sha `bc525128...`).
- Tamper battery `scripts/battery.py` + `scripts/tamper-battery-stdout.log`:
  no-repin 3/3 (G0) + repinned T1-T5 (G2/G2/G1/G4/G3) all FAIL-CLOSED,
  clean control maker re-PASS with kitout byte-identical (9/9).
  Notes: T5 fires at the G3 freshness sub-gate ("k02 present in BASE"),
  which subsumes the same-key WIN/LOSS conflict check; the clean-control
  byte comparison normalizes the battery workdir prefix embedded in the
  merge-audit JSON `file` fields (absolute host paths, provenance only).
- Full pins, gates G0-G6, and claim status: see DECLARATION.md.
- Claim status: adoption bookkeeping only; NO verdict consumed; the
  standard 11x11 empty board and every closure class stay UNKNOWN.
