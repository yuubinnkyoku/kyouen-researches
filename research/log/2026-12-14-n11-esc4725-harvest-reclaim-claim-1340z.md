# n11 esc4725 harvest orphan-reclaim claim (1320z xcheck session, 2026-12-14 ~13:44Z)

Session: 2026-12-14 long-term-lane session (1320z slot; the r2464 and
r2558 dup-pin xchecks, Addenda 18/19, are complete). Claim published
BEFORE any harvest action, per the 0845z claim protocol.

## Scope claimed

**Harvest and publication of the completed esc4725 battery** (bank
`_n11-4725-4137-residue-esc-0845z-20261214-bank/esc4725/`, rows
r2348-r2354 of the class-4725 residue, mode=full @60M).

Orphan basis (machine-checked read-only this session):
- The 1221z session claimed "esc4725 battery completion + harvest"
  (claim d905d6a6, 12:21:43Z). The battery completed 12:34:16Z
  (r2350 third pair 1 @53,482,469 @60M node-identical, ESC_DONE).
- No harvest kit has been published in the ~75 minutes since
  completion (main searched: no esc4725 harvest kit; the 1221z
  session's last commit is the claim itself, 12:21:43Z).
- The 1305z session reclaimed the lane4725 relaunch half of the same
  1221z claim after the driver died (claim 2035e4d4); the esc harvest
  half remained unclaimed and unexecuted.
- The raws are durable in the knowledge-mount bank; this harvest
  makes them independently verifiable on main (no re-measurement, no
  new computation — transport, verification and publication only).

## Battery state at claim (machine-checked read-only)

7/7 rows ESC_DONE two-impl row-closed, all third pairs node-identical,
all agreeing with their 60M gates (read from the bank this session):

| row | key:hi | legal | gate (4/4 @60M) | third pair (@60M) |
|-----|--------|-------|------------------|-------------------|
| r2348 | 1729945206880731136:0 | 101 | 1 @34,048,432 | 1 @40,628,988 (sec 20,548,264, ttOW 36,434,684) |
| r2349 | 1729945206880501760:0 | 95 | 1 @17,645,335 | 1 @21,298,718 |
| r2350 | 1729945206880600064:0 | 101 | 1 @45,536,595 | 1 @53,482,469 (sec 27,589,465, ttOW 49,288,165) |
| r2351 | 1729945206880534528:0 | 89 | 2 @2,905,006 | 2 @3,279,600 (sec 1,961,688, ttOW 73,194) |
| r2352 | 1729945211175436288:0 | 94 | 1 @11,205,156 | 1 @13,118,150 |
| r2353 | 1729945209027952640:0 | 95 | 1 @13,439,694 | 1 @15,791,476 |
| r2354 | 1729945206947577856:0 | 86 | 2 @2,682,463 | 2 @3,019,966 |

All 7 keys/legal match the pinned worklist rows 2348-2354 (file lines
2349-2355, sha256
202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa)
and the esc.log START lines.

## Harvest protocol (disclosed before the runs)

- Transport all 91 bank files (7 rows x 13: esc.log, 4x pp.out, 4x
  empty pp.err, third.A, third.B, esc.done, esc.gate) byte-identical
  into the kit; MANIFEST-sha256 pin every file.
- Self-contained verifier (verify_esc4725_harvest.py, modeled on the
  1215z 5rows kit verifier): per-row worklist re-derivation (key/legal
  from the pinned worklist), esc.log START-line agreement, gate 4/4
  node-exact on replay fields 4-8, third A/B pair node-identical
  (fields 1-8,10-, wallS excluded), esc.done/esc.gate marker
  agreement with the raws, gate-vs-third verdict agreement (WIN/LOSS
  conflict 0), log hygiene (no INDET smoothing: the 12:09Z bogus
  esc.done lesson), and battery-level accounting (7/7 ESC_DONE).
- Run the verifier twice, byte-identical; publish run logs.
- No re-measurement, no verdict consumption; all rows remain
  adoption-pending scratch. The 1305z lane4725 relaunch will
  re-measure r2348-r2354 lane-side in due order as independent
  confirmation (r2312 precedent).

## Provenance disclosure

- The battery was started by the 0845z session ~09:48Z without a
  published start claim (disclosed in the 1221z claim); the 1221z
  session resumed r2350 with a reconstructed hardened variant of the
  published esc_one4725.sh (1325z watcher kit) and completed it
  12:34:16Z. The 0845z variant script bytes are unrecoverable
  (kwork wipe, disclosed in the 1221z claim); the published
  watcher-kit script + the bank raws are the surviving primary
  evidence, and the kit verifier re-derives every numeric claim from
  the raws themselves.
- r2350's esc.log records the 1221z resume (12:22:09 gate
  content-validation of cached passes, third A 12:28:09, third B
  12:34:06, DONE 12:34:16); rows r2348-r2344... (r2348-r2354 except
  r2350) completed under the 0845z variant by 11:0xZ (per-row esc.log
  timestamps).

## Epistemic state

Standard 11x11 empty board UNKNOWN. Per-row df-pn gate results only;
nodes are ledger counts, not distances; all rows adoption-pending
scratch; verdicts NOT consumed; WIN/LOSS adjudication chain-owner
only. check.py/build.py not run (no repo checkout in sandbox; n11-lane
convention). User's computer unreachable (scheduled task run).
