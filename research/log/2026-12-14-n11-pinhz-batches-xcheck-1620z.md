# n11 pin-horizon batches third-party xcheck session log (2026-12-14 long-term lane, 1620z)

## Summary

Claimed (c88f2388, claim-before-work) and executed the independent
third-party xcheck of the four pin-horizon forward-side kits
published 15:39-16:03Z (1530z 2aa7bc5a, 1540z 23739adc,
1545z b27c5094+b79714e4, 1600z 18763d70). Result:
**XCHECKPINHZ_OK checks=465 BAD=0** (independent implementation,
3 runs byte-identical), all four published verifiers re-run clean
and byte-identical to their published outputs, transport 260/260
MANIFEST rows byte-exact after one FINDING repair. Zero WIN/LOSS
conflicts, zero node mismatches. Kit:
`research/experiments/n11-pinhz-batches-xcheck-thirdparty-1620z-20261214/`
(commit cdf314d2, fetch-back 12/12 byte-identical).

## FINDING (repaired): 1545z MANIFEST stale pins

The 1545z kit MANIFEST (published in b27c5094) pinned README.md as
6f21eae5... and scripts/fwdpin1545.sh as 24febccc..., but the
published bytes hash to 817cf22a... (git blob bce2d1ea) and
a482d014... (git blob 5e589aed) respectively — stable across two
independent fetches, git blob SHAs cross-checked locally. Root
cause: MANIFEST generated from pre-reset staging copies; the README
(incident section) and driver were rebuilt after the ~15:53Z
container reset and republished with different bytes without
regenerating the MANIFEST. Doc-level only (fwdpin_verify.py reads
bank/partner raws + worklist, not README/driver — verified by
reading the verifier). Repair: repinned both rows to the actual
published bytes, commit 392db783, fetch-back byte-verified. Third
incident in the stale/typo-pin series (C13 g-reconfig, b4t30
e47c6c): reinforces the machine-generate-MANIFEST-at-publication
lesson.

## Xcheck layers (details in the kit README)

- X0 transport: full fetch of all 203 non-zero-byte files + 60
  zero-byte .err via empty-sha pin + commit presence; sha256 vs
  MANIFEST: 1530z 53/53, 1540z 101/101, 1600z 101/101, 1545z 5/5
  post-repin.
- X1 verifier re-runs: PINHZ_OK 213 / PINHZ2_OK 405 / PINHZ3_OK 405
  / fwdpin1545 report 115 checks — each 2 runs byte-identical and
  byte-identical to the published verify outputs (the re-run files
  hash equal to the kits' own published pins ae924df7/3bb47d39/
  ae2f8a56/8c44a4bf).
- X2 independent: 465 checks BAD=0 — dup keys both directions from
  the pinned worklist (202992f5...), partner ledgers re-read from
  the partner LANE mounts (not kit witness copies), gate 4-pass
  node-exact, third A/B pair-identical, partner third node-exact,
  two-impl verdict agreement, claim-before-measure ordering for all
  four batches (1540z tightest: claim 15:41:26 < start 15:41:29),
  in-driver GATE/THIRD_PARTNER_MATCH counts exact, zero
  PINHZ_CONFLICT.
- X3 cross-kit overlap: 1540z and 1545z concurrently measured the
  same 6 rows (r23952/r23933/r40461/r30820/r34849/r31507), 1545z
  and 1600z both measured r21162/r48489 — unplanned parallel-claim
  overlap, all 8 cross-kit values agree node-exactly (two-context
  confirmation, duplicate work converted into independent
  corroboration). 1545z bank 32 stderr files all 0 bytes as
  disclosed.
- X4 obligation map: all 15 unique discharged rows present in the
  1515z pin-horizon map (154 classes / 220 rows) with matching key,
  partner, and gate; obligation count 208 -> 193.

## Self-disclosure

Two bugs in the independent xcheck script were caught during
development (worklist sha256 pin constant transcription typo —
caught by the pin check itself; replay regex group count 11 vs 10)
and fixed before publication; neither produced a false PASS. The
first published run of the final script is in the kit.

## Fleet observation (16:12Z, no action needed)

All four lane drivers alive and progressing on the shared mount:
lane4725 r2359 gate, lane6239 r2458 gate pp2-3, lane8247 r2578
gate pp2, lane5596 r2413 done + third.A (relaunched by the 1615z
session per its reclaim log 3e39e485). No reclaim was needed by
this session.

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no
repo checkout; standing disclosure).

## Next resume

1. The 1615z batch-4 kit (r9629==r759, r15030==r1615, r8024==r1341,
   r16683==r1062, r54091==r929) was still being rebuilt by its own
   session at 16:06Z; once published it is the next xcheck target
   (same X0-X4 layer structure).
2. Fleet: 4 drivers running (2 containers); r2499==r2560 mutual
   pair 3context closure still pending lane6239's r2499 arrival.
3. Remaining future pin obligations: 193 (map rows) minus the 1615z
   batch's 5 when published.
4. 11x11 empty board stays UNKNOWN.

## Batch 5 (same session, second deliverable, 16:38-16:52Z)

After the xcheck, claimed (ece93268, claim-before-measure) and
measured the next-cheapest 6 future pin obligations
(r24342==r2173, r32524==r2198, r44971==r2198,
r40247==r935, r13404==r2245, r12655==r2197; partners measured by
the 172nd-class1016 / 154th-class23482 / 173rd-class6203 lanes).
All 6 rows: gate 4/4 node-exact AND third pair node-identical,
every value reproducing the partner ledger node-exactly
(in-driver GATE_PARTNER_MATCH + THIRD_PARTNER_MATCH on all 6
rows, zero PINHZ_CONFLICT). The r2198/r32524/r44971 3-member dup
group (key 1297071877054791808:8) is now fully cross-checked with
three decisive members. Kit:
`research/experiments/n11-pinhorizon-side-1620z-20261214/`
(commits 2e592f10 + dd6f50d1, 101 files): verifier
**PINHZ5_OK checks=423 BAD=0**, 3 runs byte-identical; fetch-back
77/77 non-zero files byte-exact (git blob SHA comparison) + 24/24
zero-byte .err via error-type + commit presence. Obligation count
193 -> 187 (map rows); 5 dup groups partial -> fully
cross-checked. Resume-safe re-run SKIPs all rows (recorded in the
published measure.log tail).

Self-disclosure (batch 5): the first kit push contained 100 of
101 files — scripts/verify_pinhz5.py was dropped by a push-side
omission, caught immediately by the files-count check (100 vs the
101-file MANIFEST) and republished byte-identical in dd6f50d1
before fetch-back verification. No file was ever published with
wrong bytes; the MANIFEST was correct from the start.

Fleet observation (16:45Z): a 1645z session published an
orphan-reclaim claim of the 1615z batch-4 kit (3431f9ca, owner
container dead 16:03Z, bank verified PINHZ4BANK_OK 130 checks).
The batch-4 kit xcheck should coordinate with that session to
avoid duplicate work.

## Updated next resume

1. Remaining future pin obligations: 187 (map rows) minus the
   1615z batch's 5 when published; next-cheapest selection
   continues from the 1515z pin-horizon map.
2. Batch-4 kit xcheck: coordinate with the 1645z orphan-reclaim
   session (3431f9ca) before starting.
3. Fleet: r2499==r2560 mutual pair 3context closure still pending
   lane6239's r2499 arrival.
4. 11x11 empty board stays UNKNOWN.
