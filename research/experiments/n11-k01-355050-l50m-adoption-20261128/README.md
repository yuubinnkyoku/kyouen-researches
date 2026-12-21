# n11 k01 355050 L50M canonical adoption (2026-11-28)

Single-owner publish-then-execute adoption of the k01 WIN row
(`1152921504624738304:68719476736`, s5 index 355050, serving class
34269, legal 85, WIN(1), nodes 18,182,847 @50M) into the s5 chain head.

- Declaration published at main HEAD `9504469c` (commit `45225e06`
  content) before maker execution.
- Base head: `merged-exact-s5-chain-plus-twenty-third-k02-20261128.cache`
  sha256 `56586289...` (6,909 rows WIN 227 / LOSS 6,682).
- New head of record: `output/merged/merged-exact-s5-chain-plus-k01-355050-l50m-20261128.cache`
  sha256 `3b83d82a67ec4ab2bf1f7e5b8919ae30ca9575d2e9e3267bc5d2fade4672ca74`
  (6,910 rows WIN 228 / LOSS 6,682), pre-registered shape confirmed.
- Maker `scripts/make_adoption_k01_355050.py`: MAKER-PASS x2
  byte-identical (increment sha `a5f89d6b...`).
- Tamper battery `scripts/battery.py` + `scripts/tamper-battery-stdout.log`:
  no-repin 3/3 (G0) + repinned T1-T5 (G2/G2/G1/G4/G3) all FAIL-CLOSED,
  clean control maker re-PASS with kitout byte-identical.
  Disclosure: after a host execution-environment reset mid-battery,
  all kit inputs were re-fetched from published bytes, re-pinned
  byte-identically and re-MANIFEST-verified, gate_bin was rebuilt
  from the pinned source (9193f5b6, zig 0.13.0 d45312e6, anchor
  GATE-PASS node-exact), and the battery was re-run case-by-case
  (one case per process, host per-command time cap); each case used
  its own fresh copy, so no tampered state leaked between cases.
  T5 fires at the G3 freshness sub-gate ("k01 present in BASE"),
  which subsumes the same-key WIN/LOSS conflict check; the
  clean-control byte comparison normalizes the battery workdir
  prefix embedded in the merge-audit JSON `file` fields (absolute
  host paths, provenance only).
- Owner-union precheck: [10153, 10691, 34269] recomputed from the
  frozen graph AND inherited from the twenty-second escalation
  batch-summary, exact agreement; at BASE 10153/10691 unknown and
  34269 already excluded_now, so the naive flip prediction for the
  follow-up reaudit is exactly 2 flips (10153, 10691 -> excluded_now)
  with the serving class 34269 staying on the ladder (unknown_now
  7 -> 6, NO class exit).
- Full pins, gates G0-G6, and claim status: see DECLARATION.md.
- Claim status: adoption bookkeeping only; NO verdict consumed; the
  standard 11x11 empty board and every closure class stay UNKNOWN.
