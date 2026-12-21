# n11 150th host kit 1 (audit-only): second-host verification of the 148th host kit 6 (149th kit 1 / 147th kit 2 / 139th kit 1 w3q chain, repair pair 5ec13ec2 + 7696dafb)

Experiment date: 2026-12-06. Long-term lane, 150th host execution, first
kit of the session. Audit-only profile identical to the recent hosts
(no compiler toolchain, no git binary, direct network 403, python3 +
node only, GitHub via the connector API; scipy/HiGHS via the bundled
data-analysis environment, scipy 1.16.2, python 3.12.14, byte-for-byte
the same class as the 147th/148th/149th hosts). No game-theoretic
measurement was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the chain
owner, nodes/wall_s are df-pn bookkeeping.**

## Scope

The carried-over item "148th kit 6 second-host verification" (named open
by the 149th host kit 14 log: kits 7-10 of the 148th host were closed by
the 149th host kits 11-14, leaving kit 6 as the single remaining gap of
the 148th kits 6-10). The 148th host kit 6
(research/experiments/n11-149th-kit1-second-host-verification-
one-hundred-forty-eighth-host, published as the create-then-repair pair
5ec13ec2 + 7696dafb) is the heaviest of the five: its driver re-executes
scipy/HiGHS MIP re-solves through three nested driver generations
(148th driver -> 149th kit 1 driver -> 147th kit 2 driver -> 139th kit 1
driver, w3q-both-sides-spectrum-20261206, K1716/K1717, after the payload
repair commit 105e91b0). This kit re-verifies the 148th kit 6 itself on
a second host and thereby closes the 148th kits 6-10 second-host gap
completely.

## What was verified

1. **Mirror + pins**: the 148th kit 6 payload (4 files) was mirrored
   from main; its 3-entry MANIFEST-sha256 matched, the README/driver/
   capture sha256 pins and the manifest sha256 + git blob sha1 pins all
   matched, and all 4 git blob sha1s equal the live main tree pins
   (MANIFEST b81645a7..., README 065fbf3c..., driver 6dba51b2...,
   capture ca0fe4ba...). The input mirrors (the 149th kit 1 payload,
   4 files, 2-entry manifest, all sha256 and blob pins; the repaired
   139th kit, 33 files, 31-entry manifest, manifest sha256 af37ee00.../
   blob 9241f77c...; the 147th kit 2 payload, 8 files, 6-entry
   manifest, driver and published-capture pins) were re-verified
   against their own manifests and the embedded pins.
2. **Live unchanged re-execution** of the 148th kit 6 driver: rc=0,
   ALL GATES PASS (23 gate lines), and byte-identical with the 148th
   host's published capture
   (sha256 ece8dee4baba2ef2bc383eee9e22b266297c025714abf0ed0e60be1d8c2d4281).
   One live run internally re-executes the unchanged 149th kit 1 driver
   twice (one live run plus its 5.T1 tamper control), each 149th-driver
   run re-executing the unchanged 147th kit 2 driver three times, each
   of those re-executing the unchanged 139th driver three times with
   scipy/HiGHS MIP re-solves. Measured wall time on this host: 3m37s
   per 148th-driver run; two full runs were executed and were
   byte-identical with each other and with the published capture.
3. **Chain facts re-pinned inside the live run**: the 149th kit 1
   published capture sha256 02b0dc29... (the 148th driver's gate 3.2
   detail), the 147th kit 2 published capture sha256 7ccf3372...
   (this kit's gate 2.5, transitively pinned by the byte-identity of
   the 149th capture), and the 139th post-repair capture 18b25a79...
   (transitively pinned inside the byte-identical 147th capture, at
   the 147th driver's gate 4.4 detail line).

## Negative controls

T1: a mirror copy of the 149th kit 1 with a syntax error appended to
its driver script is rejected by the unchanged 148th driver with rc=1 on
exactly nine gates (1.2 manifest match, 1.4 driver sha pin, 1.7 blob
pins, 3.1 subprocess rc, 3.2 byte-identity, 3.3 gate count, 4.1/4.2
chain facts, 5.T1 internal control) - the tamper fails closed through
every layer that depends on the driver, and both 149th-driver spawns
inside the tampered run abort at parse time, which keeps the control
cheap. The fail set was measured on this host before being pinned
(the kit 11 lesson). The deep tamper control of the 148th kit 6
(tampered 139th payload rejected by the unchanged 149th driver on
gates 2.1/2.2/2.4) is re-executed inside the live [3] run as the 148th
driver's own gate 5.T1. T2: a tampered 148th kit 6 mirror (README byte
appended) is detected by the same manifest recompute mechanism. T3:
fail-closed self-checks - each wrong-pin variant fails the same check
expression that produces the PASS results.

## Host counting

The 148th kit 6 capture (ece8dee4...) is now reproduced by two hosts
independently (the 148th host and this verification). The 149th kit 1
capture (02b0dc29...) by three hosts. The 147th kit 2 capture
(7ccf3372...) by four hosts. This host is a further host in the 139th
kit 1 verification chain (139th, 147th, 148th kit 4, 149th, 148th kit 6,
and now this re-verification), all through byte-identical captures.

## Hazards (recorded as experimental facts)

- One [3] run of the 148th kit 6 driver takes ~220 s on this host class;
  the T1 control is cheap (parse-time abort), so the whole driver
  (one live run + one tampered run) stays under the 300 s command cap.
  A second full 148th-driver run inside one driver execution would not
  fit; the cross-run determinism evidence (two full runs byte-identical)
  was collected at session level, and the driver keeps its subprocess
  count at two 148th-driver runs, per the 149th host's hazard note.
- py_compile inside the kit scripts directory creates __pycache__,
  which the kit_payloads() manifest-coverage check would count as a
  payload file (gate 0.1). Compile checks must run outside the kit dir
  or clean up.

## Files

| Path | Role |
|---|---|
| `scripts/verify-148th-kit6-second-host-one-hundred-fiftieth-host.py` | offline verification driver (checks [0]-[6], negative controls T1-T3; embeds the sha256/git-blob-sha1 pins of all four mirrored kits) |
| `output/second-host-verification.txt` | the driver's output (two runs, byte-identical; sha256 pinned in MANIFEST-sha256) |
| `MANIFEST-sha256` | sha256 of every payload file |

## Reproduction

```sh
# 1. mirror the 148th kit 6, the 149th kit 1, the repaired 139th kit,
#    and the 147th kit 2 payload from main with the connector
#    (get_file_contents, recursive)
# 2. run this kit's driver against the mirrors
. /home/user/skills/data-analysis/python/library/activate.sh && \
  python3 scripts/verify-148th-kit6-second-host-one-hundred-fiftieth-host.py \
      <mirror-of-148th-kit6> <mirror-of-149th-kit1> \
      <mirror-of-repaired-139th-kit> <mirror-of-147th-kit2-payload>
```

The driver re-verifies all four mirrors against their own manifests and
the embedded pins, re-executes the unchanged 148th kit 6 driver once
live (~220 s; it internally runs the 149th driver twice, the 147th
driver six times, and the 139th driver eighteen times with scipy/HiGHS
MIP re-solves), demands byte-identity with the 148th host's published
capture, and re-checks the negative controls (~4 minutes total).

## Epistemic statement

This kit audits reproducibility of a W(3,q) incidence-counting and
ILP-feasibility experiment, the payload repair of its publishing kit,
and the nested second-host verifications of that repair. It performs no
game-theoretic measurement and makes no claim about any verdict. The
standard 11x11 empty board, 19 roots, two-stone root {60,27}, third move
{100,108}, S2 and all closure classes remain UNKNOWN at every point.
