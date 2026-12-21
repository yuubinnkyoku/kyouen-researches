# 2026-11-28 n11 twenty-second ladder-top k02 canonical adoption completion

Completion log for the single-owner publish-then-execute Part
declared at `f263af6a`
(`research/log/2026-11-28-n11-twentysecond-ladder-top-k02-adoption-declaration.md`).

## Chain

- declaration `f263af6a`
- adoption kit `885eed7a`
  (`research/experiments/n11-twentysecond-ladder-top-k02-adoption-20261128/`):
  10 of 11 files fetch-back byte-exact on first verify; the merged
  head cache was accidentally published as a double-encoded chunk
  blob (296,389 bytes instead of 289,462) by this lane's chunked
  push helper; disclosed and republished byte-exact by amendment
  `46eee52b`.  Post-amendment fetch-back: **11/11 byte-exact**
  (merged head sha256
  `de640809a27f67572cb9390d7d2ab3721587ca07339e689120dca12cdc9e0eea`
  re-verified against the local kitout copy).
- this completion log.

## Result

- **New canonical head of record:
  `merged-exact-s5-chain-plus-twenty-second-k02-20261128.cache`
  sha256 `de640809a27f67572cb9390d7d2ab3721587ca07339e689120dca12cdc9e0eea`,
  6,908 rows WIN 226 / LOSS 6,682** (pre-registered shape exact).
- Adopted row: k02 `1152921504624705536:68719476736` (class 34269,
  s5 index 809575, legal 90, WIN(1) nodes 9,765,071 @15M).
  Increment sha256
  `25a7f908f66a587586ed809834841871b6bad33871eff133db45387306e3f68f`.
- BASE: `b6defe10...` (6,907 rows WIN 225 / LOSS 6,682).
- Maker `make_adoption_twentysecond_k02.py`: MAKER-PASS x2,
  kitout byte-identical (increment `25a7f908` / merged `de640809`
  reproduced exactly on both clean runs and on the post-battery
  clean control).
- External tamper battery: no-repin probes 3/3 fail-closed at the
  kit MANIFEST gate (replica result flip / third-impl expansions
  drift / gate raw quad flip); repinned T1-T5 5/5 fail-closed at
  their intended deeper gates (T1 replica pair mismatch, T2
  third-impl pair mismatch, T3 live gate raw != published raw, T4
  fully-valid quarantine entry injection -> G4 quarantined key, T5
  coherent freshness world -> G3 freshness).  All tampered inputs
  restored and byte-verified; post-battery clean control re-PASS
  byte-identical.  Process disclosures (in
  `tamper-battery-stdout.log`): the first PRE-T1/PRE-T3 attempt
  aborted at the maker's stale-scratch guard (gaterun-k02 left by
  the preceding clean maker run) and its replace pattern missed
  the budget field of the replay line; both fixed and re-run
  fail-closed.
- Owner-union precheck [25815, 25867, 26064, 34269] recorded in
  the adoption manifest for the follow-up flip-census reaudit;
  shared-owner pre-exclusion caveat applies (measured census
  replaces prediction).  This adoption resolves one cost-unknown
  of the serving class 34269 (unknown_now 9 -> 8 expected, ladder
  stay, NO class exit).

## Claim status

Adoption bookkeeping only: NO root verdict is claimed or consumed.
The standard 11x11 empty board: UNKNOWN. All 19 central-reply
roots: UNKNOWN. Two-stone root {60,27}: UNKNOWN. Third-move pair
{100,108}: UNKNOWN. Every closure class (34269 included): UNKNOWN.
Nodes are bookkeeping, never verdicts.
