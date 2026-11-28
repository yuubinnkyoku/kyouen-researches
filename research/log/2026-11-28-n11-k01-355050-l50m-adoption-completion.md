# 2026-11-28 n11 k01 355050 L50M canonical adoption COMPLETE

Completion of the declared Part (declaration commit `45225e06`,
publish-then-execute, single-owner).  The k01 WIN row
(`1152921504624738304:68719476736`, s5 index 355050, legal 85,
WIN(1) nodes 18,182,847 @50M) is adopted into the s5 chain head.

## Results

- Head of record advances: BASE `56586289...`
  (6,909 rows WIN 227 / LOSS 6,682) -> new head
  `merged-exact-s5-chain-plus-k01-355050-l50m-20261128.cache`
  sha256 `3b83d82a67ec4ab2bf1f7e5b8919ae30ca9575d2e9e3267bc5d2fade4672ca74`
  (**6,910 rows WIN 228 / LOSS 6,682**), pre-registered shape
  confirmed exactly.
- Kit `research/experiments/n11-k01-355050-l50m-adoption-20261128/`
  published in a single push (commit `5d31ea52`), fetch-back
  **11/11 byte-identical** (every MANIFEST entry sha-verified against
  the fetched bytes; merged cache length-verified).
- Maker `make_adoption_k01_355050.py`: MAKER-PASS x2, kitout
  byte-identical across runs (increment
  `a5f89d6b80336b2c20faa116e04481650dd0239b217bd30d89fa35272f755e09`,
  merged `3b83d82a...`, 3 merge audits identical `a2ad5f03...`).
  G0 pins (merger 90711961 / policy 78655e94 / quarantine 81d23160 /
  base 56586289 / gate source 9193f5b6 + hpp 5976935d/2e36d694) -
  G1 live re-run of the published gate_runner.sh on a scratch copy:
  GATE-PASS `85,50000000,1,18182847`, live raw == published raw -
  G2 pillar re-parse (replica pair node-identical at50m-k01-p{1,2},
  gate pair, third-impl pair x2 identical, TI expansions 21,476,776) -
  G3 freshness (absent, no conflict) - G4 quarantine-free +
  canonical-safe - G5 increment - G6 merger x3 byte-identical.
- Tamper battery: no-repin 3/3 (G0 kit MANIFEST mismatch) + repinned
  T1-T5 5/5 (G2 replica pair / G2 third-impl pair / G1 live raw !=
  published / G4 quarantined key / G3 freshness) ALL FAIL-CLOSED;
  clean control re-PASS with kitout byte-identical.  Consolidated
  transcript in `scripts/tamper-battery-stdout.log`.

## Disclosures

- Mid-battery host execution-environment reset: the working tree was
  lost mid-battery.  Recovery: all kit inputs re-fetched from
  published bytes, re-pinned byte-identically (3 kits re-MANIFEST-
  verified 8/20/6), gate_bin rebuilt from the pinned source
  9193f5b6 (zig 0.13.0 tarball sha d45312e6... verified, build clean,
  anchor-at2m GATE-PASS node-exact re-verified before resuming), the
  maker re-run x2 reproducing the identical increment/merged shas as
  the pre-reset runs, and the battery executed case-by-case (one
  case per process, host per-command time cap), each case on its own
  fresh copy.  The completion is therefore post-reset reproduced
  end-to-end, which strengthens rather than weakens the record.
- Owner-union precheck: [10153, 10691, 34269] recomputed on this host
  from the frozen dependency graph AND inherited from the published
  twenty-second escalation batch-summary, exact agreement.  Measured
  at BASE: 10153 and 10691 unknown, 34269 already excluded_now
  (pre-exclusion).  Naive flip prediction for the follow-up
  flip-census reaudit: exactly 2 flips (10153, 10691
  unknown -> excluded_now); serving class 34269 stays on the
  closure ladder rank 1 with unknown_now 7 -> 6 (NO class exit);
  s5 355050 is inside the update8 baseline requirement set, so the
  update8 resolved accounting is unchanged.  The measured census
  replaces the naive prediction.

## Claim status

Adoption bookkeeping only: NO root verdict is claimed or consumed.
The standard 11x11 empty board, all 19 central-reply roots, the
two-stone root {60,27}, the third-move pair {100,108} and every
closure class (including 34269, 10153, 10691) stay **UNKNOWN**.
Nodes and expansions are bookkeeping, never verdicts.

## Resume pointer

- Next head-serial candidate for this lane: the k01 adoption
  flip-census reaudit (BASE 56586289 -> SCEN 3b83d82a, owner union
  [10153, 10691, 34269], naive 2-flip prediction; the published
  twenty-third reaudit kit is the structural template).
- The concurrent k03 adoption lane was waiting on this completion;
  it should re-derive its BASE from the new head 3b83d82a
  (6,910/228/6,682) before executing.
