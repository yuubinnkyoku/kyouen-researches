# n11 11426 lane mid-flight third-party dup audit (2350z, 2026-12-11)

Third-party (repo-side scheduled task) mid-flight audit of the IN-FLIGHT
class-11426 lane (`_n11-187th-class11426-lane`, rows r7781-r7839, 59 rows,
reclaim claim b3a0639c 23:10Z, engine pins unchanged from the R6 prereg).
Scope: the verification gap left open by prior kits — the 0500z advance
(r7805-r7808) and the just-landed backward-dup obligation r7819 had never
been third-party verified, and cross-pair C (r7822 pins r7931) had not been
registered from primary raws. This kit is NOT a closeout: the owning
session's completion kit owns LANE11426_DONE and the final census.

One-time snapshot taken 2026-12-11T23:54:15Z (read-only; the owning lane
dir was never written by this audit). Verifier:
`scripts/midflight_audit_11426.py` (pure stdlib, deterministic, no
timestamps/wall_s in output). Result: **MIDFLIGHT11426AUDIT_OK=60 BAD=0
STATE=0**, exit 0, stderr empty, run1 == run2 byte-identical
(sha256 `9e446a4b41c1947d5ab04331e9b00e0aa44402e570c7120945501c692729adfe`).

## What is verified (S0-S6)

- **S0 pins**: 4 engine pins (host_bin `36542394...`, third_impl `08ea958f...`,
  probe-worklist `202992f5...`, lane11426.sh `230a86c3...`) match the R6
  prereg pins and were re-hashed live at ~23:58Z (all 4 unchanged);
  freeze manifest sha256 `ca0ee60a...`; preanalysis pins
  `a61123b2...`; lane predictions == preanalysis pins for all 4 backward
  rows; cross-pairs r7788=r7721 (B) and r7822=r7931 (C) registered.
- **S1 frozen-scope immutability**: 312/312 manifest entries (305 row
  files r7781-r7804 + 6 k18cal + the frozen-row log-line hash, derived as
  log lines 3-76) byte-identical to the 2335z freeze manifest — the frozen
  scope is proven unchanged across the 0500z advance AND the 2310z
  reclaim AND up to this 23:54Z snapshot.
- **S2 0500z advance r7805-r7808** (never third-party verified before):
  all 4 rows internally consistent (gate pp1-pp4 node-exact per budget
  rung, done == raws, third A/B pair-identical, third.done == raws, log
  lines == raws, START key == raw key). r7808's 15M 4/4 INDET -> 30M
  escalation structure verified on gate AND third (A.15M `runlimit:cap`,
  A/B.30M clean pair-identical). **r7805's pp1 is byte-identical
  (sha256 `4d60a752...`) to the stalled raw published in the 2335z
  stall-evidence kit** — the 0500z resume correctly reused the completed
  stalled pp1 instead of rewriting it.
- **S3 post-claim landed rows r7809-r7829**: 21/21 gate-consistent;
  r7811 and r7820 also escalated 15M INDET -> 30M decisive (gate+third),
  structure verified; r7829 gate done (2 7628949 @15M), third in flight
  at snapshot (STATE, not FAIL); LANE11426_DONE absent.
- **S4 dup obligations, primary raws, both sides — ALL node-exact MATCH**:
  - r7783 == r1682 (gate `2 15410484 30000000`, third `2 17725822 30000000
    pair-identical`, pinned 30M escalation, 15M rung 4/4 INDET)
  - r7785 == r1779 (`2 5507293` / `2 6252973` @15M)
  - r7786 == r6389 (`2 4003276` / `2 4657487` @15M)
  - **r7819 == r1901 (`1 4103300` / `1 4729846` @15M) — the last open
    backward-dup obligation, landed 23:31:14Z-23:32:13Z, matches the pin
    exactly; with this, ALL 4 preanalysis backward-dup obligations of
    class 11426 are closed node-exactly**
  - r7788 == r7721 (pair B, `2 4990242` / `2 5835523` @15M)
  Partner-side raws read directly from the completed partner lane dirs
  (5535/6040/8583/14338/9001); keys cross-checked lane-vs-partner.
- **S4c cross-pair C registration**: r7822 (gate `2 5089195 15000000`,
  third `2 5940971 15000000 pair-identical`, key 1224979236083728384:131073)
  measured first; this REGISTERs the node-exact expectation for r7931
  (class 11779). Registered, NOT consumed; 11779 is not launched (queue
  order 9001 -> 11426 -> 11779).
- **S5 mid-lane census delta at snapshot**: 49/59 rows done (r7781-r7829),
  48/59 third-done, 49 distinct keys, intra-class dup = 0, new keys = 44
  (49 distinct - 5 dup rows), ledger verdict distribution result=1 x4 /
  result=2 x45 (ledger-only, NOT consumed).

## Freeze-manifest reconstruction disclosure

The published freeze manifest (stall-evidence kit input) was fetched via
its raw URL; transport wrapping corrupted 13 line breaks and 12 hex
digits in transit. The manifest used here was reconstructed by joining
the wrapped lines and re-deriving each row's size+sha256 from the
snapshot files themselves, then **byte-verified: sha256 of the
reconstructed file == the published pin `ca0ee60a...` exactly**. Because
the reconstruction was validated by the manifest-level sha256 (not by
per-row trust), the S1 immutability result is non-circular: any snapshot
mutation would have broken either a row hash or the final manifest
hash.

## Provenance

Primary data is the synced knowledge-root copy of the mount session's
own lane output (`/home/user/knowledge/kyouen-research/_n11-187th-class11426-lane`),
NOT repo-published blobs (2030z-kit convention, disclosed). Partner
raws were read read-only from the completed partner lane dirs
(`_n11-172nd-class5535-lane`, `_n11-173rd-class6040-lane`,
`_n11-179th-class8583-lane`, `_n11-205th-class14338-lane`,
`_n11-186th-class9001-lane`); r1682's decisive 30M pp1 and third.A were
additionally collected from the 5535 lane output (completed lane). The
owning 2310z lane session was active during the whole audit and its dir
was only read, never written.

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. Verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only;
nodes are df-pn ledger counts, not distances. check.py/build.py not run
(no repo checkout in sandbox; n11-lane convention). Mount unreachable
(scheduled task).
