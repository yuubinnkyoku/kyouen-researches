# n11 r6687 twoimpl60m fresh re-run third-party xcheck (0910z, 2026-12-12)

Independent third-party verification of the **0900z fresh re-run kit**
`research/experiments/n11-r6687-twoimpl60m-thirdparty-freshrerun-0900z-20261212/`
(commits `c54c68e0` + `2cac292f` + `06236b0a`, published 2026-12-12 09:00Z),
which re-measured the r6687 two-impl 60M escalation battery fresh-cold with
the actual fleet engines on a third host. This xcheck was executed by the
~09:05Z repo-side long-term-lane session (scheduled task; user's computer
unreachable; **no lane dirs and no fleet binary in this container**, so this
is a document-level + cross-kit verification, not a re-measurement).

Position in the verification stack of r6687 (class-18683, key
`1152922054363713536:32`, legal 103, the only two-impl-open row of
LANE18683_DONE):

| kit | axis |
|---|---|
| 0820z host_bin gate kit (`9f8dca29`) | gate side, fleet binary, host A |
| 0830z twoimpl60m battery (`173fbe22`+`a6b6ed7b`+`6102ceb2`) | gate side jsreplay replica + third side, host B |
| 0850z thirdparty xcheck (`2a40942c`) | document-level re-hash + published-verifier rerun of the 0830z kit |
| 0900z fresh re-run (`c54c68e0`+`2cac292f`+`06236b0a`) | gate side fleet binary + third side, host C, fresh-cold |
| **this kit (0910z)** | document-level + cross-kit verification of the 0900z kit, host D, repo-only |

## What this kit adds beyond the 0900z kit's own verifier

The 0900z verifier (`verify_xcheck60m_r6687.py`) checks the kit against
**pinned constants**. This kit's verifier
(`scripts/xcheck_freshrerun_0910z.py`, shares no code with it):

1. **X1 -- full MANIFEST rehash**: all 29 entries of the 0900z
   `MANIFEST-sha256` are recomputed against byte-exact copies
   (`input/kit0900/`, flat). The published verifier only re-hashes 4 pins.
2. **X2 -- comparison-input pins**: the cross-kit comparison raws are
   sha256-pinned. `input/cmp0830/` pins are the **published 0830z kit
   MANIFEST** values (verified 9/9 at authoring time);
   `input/cmp0820/` pins were verified against the **repo git blob SHAs**
   of the 0820z kit output tree at authoring time (7/7).
3. **X3 -- cross-kit node-exactness**: the gate 60M core fields
   (legal, is_or, budget, result, nodes, key_lo, key_hi) are compared
   field-by-field across **12 raws from 3 kits** (0900z pp1-4, 0820z
   host_bin pp1-4, 0830z jsreplay pp1-4). All identical:
   `103,0,60000000,1,30861702` (result=1 WIN, nodes=30,861,702).
4. **X4 -- 30M INDET form** identical across the three kits
   (`103,0,30000000,0,30000000`).
5. **X5 -- third side**: A/B pair-identical in the 0900z kit (wall_s
   excluded) AND cross-identical vs the 0830z kit third raws
   (nodes=36,948,460, clean, ttOverwrites=32754156, memoPower=22).
6. **X6 -- k18 calibration** cross-derived from the 0820z/0830z raws
   (gate `88,0,15000000,2,2794769`; third prefix
   `third,k18cal,5,88,88,2,3206199,1825665`, ttOverwrites=66792).
7. **X7 -- new cross-host fact**: the k18 gate calibration raw is
   **byte-identical between the 0820z host_bin run and the 0900z fresh
   re-run** (git blob `3b81297b7fc89c646449e05c5ed430aec201f7af`, wall_s=6
   included) -- two different fleet-binary hosts produced the same bytes.
8. **X8 -- input target line** key/legal echo consistency.
9. **X9 -- driver log** structure and per-pass line consistency (both the
   0900z xcheck log and the 0820z hostbin log).
10. **X10 -- published transcripts**: verify-run1.txt == verify-run2.txt.
11. **X11 -- arithmetic**: 30,000,000 < 30,861,702 <= 60,000,000 (the 60M
    escalation was necessary: the 30M lane form is INDET) and sufficient.

## Result

`XCHECK0910Z_OK=84 XCHECK0910Z_BAD=0`, exit 0, **two runs byte-identical**
(`output/xcheck-run1.txt`, `output/xcheck-run2.txt`).

Additionally the **published verifier was re-run twice** from the fetched
0900z kit: both runs byte-identical to the published transcripts
(`VERIFY_OK=31 VERIFY_BAD=0`, sha256 `83e77bd2...`), recorded in
`output/their-verifier-rerun.txt`.

## Provenance of the copies

- `input/kit0900/`: byte-exact flat copies of all 29 files listed in the
  0900z kit `MANIFEST-sha256` (README, scripts, inputs, third_impl.js,
  23 output records) plus that `MANIFEST-sha256` itself (30 files). Transport integrity was double-checked: every file's
  git blob SHA reported by the GitHub API matched the local copy
  (computed with the standard `blob <size>\0<bytes>` sha1 pipeline).
- `input/cmp0830/`: 9 primary raws of the 0830z battery kit, sha256 ==
  published 0830z MANIFEST pins (9/9).
- `input/cmp0820/`: 7 primary raws of the 0820z host_bin kit, git blob
  SHA == repo listing (7/7). The 0820z kit has no MANIFEST-sha256 at its
  root, so the repo blob SHAs are the pin source.

## Reproduce

```sh
python3 scripts/xcheck_freshrerun_0910z.py   # twice; byte-identical, exit 0
```

Pure stdlib, deterministic, no clock, no randomness, no network, no lane
dirs. The kit is fully self-contained (all compared bytes are in
`input/`).

## Epistemic status

- **11x11 empty board remains UNKNOWN.** r6687's result=1 (WIN) at 60M is
  a class-row value in the df-pn ledger; it is NOT the 11x11 empty-board
  verdict and NOT a distance.
- **Verdicts are NOT consumed** by this kit. Adoption of the r6687 60M
  WIN into the 18683 closeout (verdict mix 3 WIN / 55 LOSS / 0 INDET) is
  the chain owner's exclusive call, pending their census.
- Nodes are df-pn ledger counts, not plies.
- check.py/build.py not executed (no repo checkout; standing disclosure).
- User's computer unreachable (scheduled task execution).
