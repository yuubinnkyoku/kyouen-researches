# n11 pin-horizon forward side kit, batch 4 (1615z, 2026-12-14)

Fourth batch of the 1530z pin-horizon series (kits 2aa7bc5a, 23739adc,
18763d70). Early discharge of five more cheap future pin obligations
from the 1515z dup-audit pin-horizon decomposition (kit 454bcc55 /
addendum 49d56e5a), selected as the next-cheapest by partner gate node
count. Each target row is the UNMEASURED member of an exactly-2-member
duplicate-key group of the pinned probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`)
whose partner is already measured by a completed lane:

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r9629 | r759 | 1153488869786714112:0 | 167235 | 86 | 5011 | 10968 (153rd) |
| r15030 | r1615 | 1153202979583557888:16777472 | 521381 | 80 | 16609 | 15453 (170th) |
| r8024 | r1341 | 1157495472978395168:262144 | 316470 | 78 | 13995 | 8956 (165th) |
| r16683 | r1062 | 1152921573863194624:1081344 | 902085 | 78 | 30445 | 30565 (160th) |
| r54091 | r929 | 1152921573594759680:16 | 686823 | 97 | 21387 | 23482 (154th) |

## Result (PINHZ4_OK, 0 conflicts)

All five rows measured 15:57:02-16:03:14Z by the 1615z session and
every value reproduced the partner ledger node-exactly (in-driver
GATE_PARTNER_MATCH and THIRD_PARTNER_MATCH on all 5 rows; verifier
330 checks BAD=0, two runs byte-identical):

- r9629: gate 4/4 node-exact `86,0,15000000,2,2046486`; third pair
  result=2 nodes=2331121 secondary=1362264 ttOverwrites=5273 — identical
  to r759 (153rd-class10968 lane)
- r15030: gate 4/4 node-exact `80,0,15000000,1,2080248`; third pair
  result=1 nodes=2398693 secondary=1298218 ttOverwrites=5181 — identical
  to r1615 (170th-class15453 lane)
- r8024: gate 4/4 node-exact `78,0,15000000,2,2117730`; third pair
  result=2 nodes=2392238 secondary=1477250 ttOverwrites=6134 — identical
  to r1341 (165th-class8956 lane)
- r16683: gate 4/4 node-exact `78,0,15000000,1,2155355`; third pair
  result=1 nodes=2455709 secondary=1389280 ttOverwrites=7119 — identical
  to r1062 (160th-class30565 lane)
- r54091: gate 4/4 node-exact `97,0,15000000,2,2186973`; third pair
  result=2 nodes=2485909 secondary=1453966 ttOverwrites=7634 — identical
  to r929 (154th-class23482 lane)

Effect on the dup-audit ledger (cumulative with the 1530z/1540z/1545z/
1600z batches): twenty "partial" dup groups so far become fully
cross-checked groups; the future pin-obligation count 208 drops to 188
(obligations for r52025, r19133, r3625, r23952, r23933, r40461, r34849,
r30820, r31507, r21162, r48489, r3622, r52556, r36048, r10164, r9629,
r15030, r8024, r16683, r54091 discharged). No WIN/LOSS conflict, no
node mismatch. Note r15030 and r16683 are WIN-form (result=1) rows.

## PROVENANCE (orphan-reclaim publication, disclosed)

The measurement was executed by the 1615z session per its claim log
(commit 1f1f2565, published 15:51:31Z, strictly before PINHZ4_START
15:56:52Z; claim-before-measure holds) and completed at 16:03:14Z
(PINHZ4_DONE 5 rows). The session's hosting container died at ~16:03Z
(same reset wave recorded in the lane5596 reclaim log 3e39e485) before
the kit could be staged; its kwork staging copy was wiped. This kit is
an orphan-reclaim publication by the 1645z session: `output/` is a
byte-exact copy of the durable bank
`_n11-pinhorizon-side-1615z-20261214-bank` (66 files; the reclaim log
machine-checked the bank complete at 16:04-16:06Z), `input/` files are
re-derived this session from the pinned worklist and the partner lane
raws (witnesses are byte-exact copies of the partner third.A raws), and
`scripts/verify_pinhz4.py` is a fresh self-contained verifier written
by the reclaiming session. **The original driver script
(measure_pinhz4.sh) is NOT recoverable** (lived only in the wiped
kwork; no copy on the mount, none published) and is therefore absent;
the verifier checks the measurement record (raws + log + claim-pinned
partner ledgers) rather than driver text. The raws are the primary
evidence and every ledger value is re-derived from them. This is the
same disclosure pattern as the esc4725 variant-script gap (Addendum 20).

Independent third-party verification of the bank (before this
publication): the 1645z session's xcheck_pinhz4bank_1645z.py,
XCHECKPINHZ4BANK_OK checks=130 BAD=0 (gate 4-pass node-exactness,
third A/B pair identity, partner lane raws re-read from the mount,
claim-pinned expected ledgers, exactly-2 dup membership, claim
ordering, hygiene), two runs byte-identical.

## Measurement design (per the claim log, identical to the series)

Per row: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8 (pinned host_bin `36542394eb3f7ab0...`); third =
pinned third_impl.js `08ea958f...` A/B pair @15M node-identical on
fields 1-8,10- (wallS excluded). Caps match the partners' caps
(15M/15M). HARDENED (empty/short/corrupt output is a hard error, never
INDET) and RESUME-SAFE. Source lane for the binaries:
`_n11-153rd-class10968-lane` (a partner lane). Expected partner
ledgers were pinned verbatim in the claim (published before
measurement) and checked IN-DRIVER (GATE_PARTNER_MATCH /
THIRD_PARTNER_MATCH, logged for all 5 rows; zero PINHZ4_CONFLICT).

## Scope and limitations (disclosed)

- Verdicts are NOT consumed here; all rows remain adoption-pending
  scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2
  are per-row df-pn gate results, not board verdicts. Standard
  11x11 empty board remains UNKNOWN.
- The partner witnesses in `input/` are copies of the partner lanes'
  third raws re-read from the knowledge mount this session; the
  authoritative partner ledgers remain the lane outputs.
- CPU: a 2nd single-threaded process in the 1615z container alongside
  lane5596 for the batch duration (fleet-wide briefly 5, nice 19), as
  disclosed in the claim log.
- MANIFEST-sha256 is machine-generated from the published bytes at
  staging time (lesson from the 1545z stale-pin FINDING, 392db783).

## Reproduction

- `python3 scripts/verify_pinhz4.py <kit-dir>` — self-contained
  (no lane mount, no network); prints `PINHZ4_OK checks=330 BAD=0`.
  Verified byte-identical on two consecutive runs
  (`output/verify-run1.txt`, `output/verify-run2.txt`).

Claim log: `research/log/2026-12-14-n11-pinhorizon4-side-claim-1615z.md`
(commit 1f1f2565). Reclaim claim log:
`research/log/2026-12-14-n11-pinhz4-orphan-reclaim-1645z.md`.
