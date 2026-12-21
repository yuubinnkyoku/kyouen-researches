# n11 r6687 two-impl 60M battery third-party fresh re-run (0900z, 2026-12-12)

Independent third-party **fresh re-measurement** of the **r6687
two-impl 60M escalation battery**, executed by the 2026-12-12 ~08:45Z
repo-side long-term-lane session (scheduled task; user's computer
unreachable). This kit verifies the two published kits with a **third
session, a third host, and fresh-cold engine runs** -- as opposed to
re-hashing published bytes -- closing the last single-measurement
axis of the r6687 closure:

- **0820z host_bin gate kit**
  `research/experiments/n11-r6687-gate60m-hostbin-0820z-20261212/`
  (commit `9f8dca29`) -- gate side, actual fleet binary.
- **0830z twoimpl60m battery**
  `research/experiments/n11-r6687-twoimpl60m-battery-0830z-20261212/`
  (commits `3c9cc2d3`/`ef5e2658`/`173fbe22`+`a6b6ed7b`+`6102ceb2`) --
  gate side via the jsreplay.js replica + third side via pinned
  third_impl.js.
- **0850z document-level thirdparty xcheck**
  `research/experiments/n11-r6687-twoimpl60m-thirdparty-xcheck-0850z-20261212/`
  -- the parallel session's kit-level verification (MANIFEST re-hash,
  published-verifier rerun, value re-derivation from the PUBLISHED
  raws). Complementary to this kit: they verify the kit bytes; this
  kit re-measures the phenomenon with the actual fleet engines on a
  fresh host. Both were in flight simultaneously; values agree.

Before this kit, the **third side (third_impl A/B @60M) had been
measured by exactly one session** (0830z), and the host_bin gate by
exactly one session (0820z). This container has the knowledge mount
with the lane dirs, so both fleet engines were available locally;
every value below was re-measured fresh-cold from the pinned engines,
not copied from the published kits.

## Result: every field reproduces node-exactly (0 BAD)

r6687 (class-18683, key `1152922054363713536:32`, legal 103, the only
two-impl-open row of LANE18683_DONE):

| check | this kit (0850z, host_bin + third_impl) | published pin | match |
|---|---|---|---|
| k18 gate 2/2 @15M | `88,0,15000000,2,2794769` | same (fleet expectation) | OK |
| k18 third prefix | `third,k18cal,5,88,88,2,3206199,1825665`, ttOverwrites=66792 | same (r3005/r5961/11779 primary records) | OK |
| r6687 gate 1 pass @30M | `103,0,30000000,0,30000000` | lane INDET form `0 30000000 30000000 indef` | OK |
| r6687 gate 4/4 @60M | `103,0,60000000,1,30861702` (walls 62/63/62/63 s) | 0820z host_bin AND 0830z jsreplay, same | OK |
| r6687 third A/B @60M | pair-identical (fields 1-8,10-), `result=1, nodes=36948460`, clean, ttOverwrites=32754156, memoPower=22 (walls 104.11/104.38 s) | 0830z kit, same | OK |

**Cross-implementation agreement holds on the third axis: fleet
binary (gate) == published host_bin (gate) == published jsreplay
replica (gate) == pinned third_impl (third), all WIN(1) @60M, zero
conflicts.** The r6687 closure is now measured by three independent
sessions on three hosts (plus the 0850z document-level xcheck of the
published bytes); the 0830z kit's disclosed substitution (jsreplay
for host_bin) and the 0820z kit's single-session host_bin
measurement are both superseded by independent replication, and the
third side now has its first independent replication.

If the chain owner adopts, the class-18683 verdict mix becomes
3 WIN / 55 LOSS / 0 INDET (adoption-pending scratch; lane markers
stay at their 30M records per the r3005/r7784 precedents).

## Provenance

- **Gate engine**: the actual fleet binary `host_bin`, sha256
  `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`
  (fleet pin), copied read-only from the knowledge-mount lane dir
  `_n11-182nd-class20417-lane/bin/host_bin` (the 18683/19299/20417
  lane dirs share the identical binary; verified against the staged
  README pins). NOT republished here (14,559,624 bytes,
  pinned-but-unpublished per the established convention).
- **Third engine**: pinned `third_impl.js`, sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`
  (fleet pin; republished in `third/`).
- **Inputs**: `input/k18.input.csv` (sha256 `40a6aa78...`, fleet pin)
  and `input/r6687.input.csv` (sha256 `082b2bab...`, byte-identical
  to the 0830z kit input), both copied read-only from the
  knowledge-mount lane dirs and sha-verified against the pins.
- **Driver**: `scripts/xcheck60m_r6687.sh` -- strictly sequential,
  single process at a time, `nice -n 19`, calibration gates ABORT
  before any r6687 pass (k18 gate 2/2, k18 third prefix, and the
  30M INDET-form reproduction on the target row itself). All gates
  passed on the first launch; no ABORT line in the log.
- **Host**: this session's upgraded remote sandbox (node v22.23.5,
  linux; same node version family as the 0830z battery host).
  Battery window 08:47:06Z-08:56:11Z (`XCHECK60M_R6687_ALL_COMPLETE`).
  All stderr captures are published; they contain only the harmless
  node UNDICI EnvHttpProxyAgent environment warning (no engine
  diagnostics); the host_bin stderr captures are empty.

## Verification

`scripts/verify_xcheck60m_r6687.py` (pure stdlib, deterministic,
shares no code with the driver) re-parses only this kit: engine/input
sha256 pins, the input target line, k18 gate 2/2, k18 third prefix +
ttOverwrites, the 30M INDET-form reproduction, the gate 4-pass
node-exactness and decisive form at 60M, the third A/B pair identity
(fields 1-8,10-, wallS excluded) and form, key/legal echoes on every
raw, and the driver log structure:
**VERIFY_OK=31 VERIFY_BAD=0**, run twice, byte-identical
(`output/verify-run1.txt` == `output/verify-run2.txt`).

Re-run: `python3 scripts/verify_xcheck60m_r6687.py` (defaults to this
directory's parent).

## Epistemic status

No verdict is consumed: r6687 remains adoption-pending scratch;
WIN/LOSS adjudication is chain-owner only; nodes are df-pn ledger
values, not distances. The 11x11 empty board is **UNKNOWN**; no
empty-board claim is implied by any row outcome. check.py / build.py
not run (no repo checkout; customary disclosure). User's computer
unreachable (scheduled task run).
