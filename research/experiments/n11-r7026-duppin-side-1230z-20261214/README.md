# r7026 dup-pin side measurement (r2328==r7026 forward pin discharged) — 2026-12-14 1230z

The 1105z class-4137 completion kit left exactly one obligation ARMED:
the **r2328==r7026 forward dup pin**. r2328 (class 4137, 174th lane) was
measured gate 1 @3,771,369 nodes (15M 4/4 node-exact) + third pair 1
@4,391,254 (pair-identical @15M); its unmeasured worklist duplicate
r7026 (serving_class 5842, probe worklist line 7027, same s5_index
153612, same key 3459327463775010816:68719476736, legal 90) must
reproduce those node-exact values at the same caps (r1717 precedent).
The class-5842 lane (rows 7014-7072) is not staged and is many lanes
away, so this kit discharges the pin early with a single-row side
measurement at the identical caps. Claim published before the
measurement: `research/log/2026-12-14-n11-r7026-duppin-side-measure-claim-1230z.md`
(commit 817dd678).

## Result: pin DISCHARGED, dup pair fully verified

- **gate**: 4 independent fresh-cold passes @15M, 4/4 node-exact,
  fields 4-8 = `90,0,15000000,1,3771369` — **identical to r2328's four
  lane passes, node-for-node** (result=1 @3,771,369).
- **third**: pinned third_impl.js A/B pair @15M, node-identical on
  fields 1-8,10- (wallS excluded), result=1 @4,391,254 — **identical
  to r2328's third pair on every field except the row id** (2328 vs
  7026) and wallS: same nodes 4,391,254, same secondary count
  2,308,943, same quads=95670, same ttOverwrites=488311, same
  memoPower=22, clean markers on both sides.
- Zero WIN/LOSS conflicts, zero node mismatches, on both
  implementations, in a different measurement context (side kit vs
  lane driver) on the same host class. The r2328==r7026 dup group is
  upgraded to **FULLY-VERIFIED** at the r5947==r597 standard; the
  class-4137 obligation list is now **empty** (residue closed by the
  1215z kit, pincheck obligations: r2317 backward pin CORROBORATED in
  the 1105z kit, r2328 forward pin discharged here).

## Protocol

Identical to the lane protocol at the same caps:
`scripts/measure_r7026.sh` (disclosed, hardened): gate
`host_bin --n=11 --memo=22 --only=5 --exact-order=count
--exact-replay=<input> --exact-replay-budget=15000000` x4 fresh-cold;
third `node third_impl.js --lo=3459327463775010816 --hi=68719476736
--stones=5 --legal=90 --row=7026 --cap=15000000` x2 (A/B). nice -n 19,
1 concurrent process. **Hardening (1215z r2325 lesson): empty, short,
or corrupt output is a HARD ERROR (exit 1), never an INDET or
escalation trigger.** The input CSV is derived from the pinned probe
worklist (r7026 line: probe_order=7026, s5_index=153612,
lo=3459327463775010816, hi=68719476736, legal=90) and is
byte-identical to the r2328 lane input CSV — the dup-key witness.

## Incidents (honest, no effect on results)

1. First launch attempt used `nohup bash measure_r7026.sh &`; the
   background process did not survive the end of the launching shell
   invocation in this sandbox and died during BIN staging, before any
   measurement output existed (no partial raws, no markers). The
   measurement was then run in the foreground (~56s wall total:
   12:38:27-12:39:23Z). Lesson: in this environment single-row
   batteries must run foreground, or be supervised by a persistent
   wrapper; the 1215z silent-death lesson (marker-based liveness
   supervision) applies to any future multi-row background battery.

## Verification

`scripts/verify_r7026_duppin.py <kit-dir>`: self-contained
re-derivation from the kit's own files (no lane mount, no network):
S0 presence, S1 dup-key identity from the pinned worklist lines
(both directions, s5_index equality, facts-line agreement,
input-CSV byte-identity with the r2328 lane input), S2 gate 4-pass
node-exactness + key-in-replay-line + empty stderr, S3 r2328
reference gate agreement, S4 third pair identity + all ledger
fields, S5 cross-row third agreement (row id and wallS excluded),
S6 marker consistency, S7 measurement-log hygiene (pin prefixes,
no HARD_ERROR/FINDING/NOT_NODE_EXACT/PAIR_MISMATCH tokens), S8
driver disclosure sanity.
**R7026DUPPIN_OK checks=92 BAD=0, two runs byte-identical**
(`output/verify-run1.txt`, `output/verify-run2.txt`).

## Files

- `input/r7026.input.csv` — worklist-derived engine input
  (byte-identical to the r2328 lane input).
- `input/worklist-lines-r2328-r7026.txt` — the two pinned
  probe-worklist lines verbatim (header + r2328 + r7026).
- `input/r2328-facts-line.txt` — the r2328 facts line from the 174th
  lane input (key/legal witness).
- `input/r2328-reference/` — r2328's lane raws copied verbatim from
  the 174th class-4137 lane mount (4 gate .out, third A/B, done
  markers, input CSV) for self-contained cross-checks.
- `output/` — r7026 raws (4 gate .out + .err, third A/B, done
  markers, gate fields file, measure.log) + verifier twins.
- `scripts/` — the measurement driver and the verifier.

## Pins

- gate engine `host_bin` sha256
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb
- third impl `third_impl.js` sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
- probe worklist sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
  (r2328 line 2329, r7026 line 7027)
- r2328 facts file (174th lane input) sha256
  51f7804aa331a130aad59a0c662f71ff6b9cd1c64530ff0baebee9952c569d4f

All four re-verified immediately before the measurement (claim log).

## Epistemic state

Standard 11x11 empty board UNKNOWN (unchanged). result=1 here is a
per-row df-pn gate result for one specific probe position, not a
board verdict; nodes are df-pn ledger counts, not distances; the row
remains adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
adjudication is chain-owner only. The class-5842 lane, when staged,
will still measure r7026 lane-side in due order; that future
measurement becomes a further independent confirmation (r2312
precedent), and the lane's own pincheck must keep checking r7026
against the r2328 ledger values. check.py/build.py not run (no repo
checkout in sandbox; n11-lane convention). User's computer
unreachable (scheduled task run).
