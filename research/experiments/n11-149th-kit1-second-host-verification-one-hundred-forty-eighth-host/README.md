# n11 148th host kit 6: second-host verification of the 149th host kit 1 (second-host verification of the 147th host kit 2, 139th kit 1 w3q second-host + payload repair)

Experiment date: 2026-12-06. Long-term lane, 148th host execution, sixth
kit of the session (kit 1: 2ccc042c, kit 2: 23801146, kit 3: 674a23c2,
kit 4: fe859c39, kit 5: fc481cbd). Audit-only profile. No
game-theoretic measurement was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the chain
owner, nodes/wall_s are df-pn bookkeeping.**

## Scope

The 149th host kit 1
(research/experiments/n11-147th-kit2-second-host-verification-
one-hundred-forty-ninth-host, commit 42e62ba0) closed the last
second-host gap of the 147th host kits: it re-ran the unchanged 147th
kit 2 driver against fresh mirrors and reproduced its published capture
byte-exactly. The 148th host kit 4 (fe859c39) independently verified the
same target with the same result; the two verifications were concurrent
and independent (the 149th host's README records that the 148th session
had closed kits 1/3 and the window audit at their collection time).
This kit re-verifies the 149th kit 1 itself on a second host.

## What was verified

1. **Mirror + unchanged re-run**: the 149th kit 1 payload (4 files) was
   mirrored from main; its 2-entry MANIFEST-sha256 matched
   (README e7b06839..., driver 38f8891a...), and all 4 git blob sha1s
   equal the live main tree pins (MANIFEST 5ccb2a3b..., README
   1c89d64c..., driver 6112c4c2..., capture d1d2e084...). The input
   mirrors (the repaired 139th kit, 33 files, 31-entry manifest
   af37ee00.../9241f77c...; the 147th kit 2 payload, 8 files, 6-entry
   manifest ef6e45f8.../ff3d4cf1...) were re-verified against their
   own manifests and pins.
2. **Live unchanged re-execution** of the 149th kit 1 driver: rc=0,
   ALL GATES PASS (15 gate lines), and byte-identical with the 149th
   host's published capture
   (sha256 02b0dc2989644cbcc17ee865951872c76c6044eb08ba695df59b915a2c192639).
   One 149th-driver run internally re-executes the unchanged 147th
   kit 2 driver twice plus one tamper control (its determinism gate),
   each 147th-driver run re-running the unchanged 139th driver three
   times with scipy/HiGHS MIP re-solves. This host is therefore a
   second host to reproduce the 149th capture and, transitively
   through the byte-identical 147th capture (7ccf3372...), a fourth
   host in the 139th kit 1 verification chain (139th, 147th, 148th
   kit 4, 149th, and now this re-verification).
3. **Chain facts re-pinned inside the live run**: the 147th kit 2
   published capture sha256 7ccf3372... (the 149th driver's gates
   1.5/2.4), whose byte-identity transitively pins the 139th
   post-repair capture 18b25a79... (the 147th driver's gate 4.4
   detail line).

## Negative controls

T1: a mirror copy of the 139th kit with `witness_size` 20 -> 21 in
output/published/spectrum_q3.json is rejected by the unchanged 149th
driver with rc=1 on exactly three gates (2.1/2.2 live 147th-driver rc,
2.4 capture identity) - the tamper propagates fail-closed through all
three verification layers. T2: a tampered 149th kit 1 mirror (README
byte appended) is detected by the same manifest check. T3: fail-closed
self-checks - each wrong-pin variant fails the same check expression
that produces the PASS results.

## Files

| Path | Role |
|---|---|
| `scripts/verify-149th-kit1-second-host-one-hundred-forty-eighth-host.py` | offline verification driver (checks [0]-[6], negative controls T1-T3; embeds the sha256/git-blob-sha1 pins of all three mirrored kits) |
| `output/second-host-verification.txt` | the driver's output (two runs, byte-identical; sha256 ece8dee4baba2ef2bc383eee9e22b266297c025714abf0ed0e60be1d8c2d4281) |
| `MANIFEST-sha256` | sha256 of every payload file |

## Reproduction

```sh
# 1. mirror the 149th kit 1, the repaired 139th kit, and the 147th kit 2
#    payload from main with the connector (get_file_contents, recursive)
# 2. run this kit's driver against the mirrors
. /home/user/skills/data-analysis/python/library/activate.sh && \
  python3 scripts/verify-149th-kit1-second-host-one-hundred-forty-eighth-host.py \
      <mirror-of-149th-kit1> <mirror-of-repaired-139th-kit> \
      <mirror-of-147th-kit2-payload>
```

The driver re-verifies all three mirrors against their own manifests
and the embedded pins, re-executes the unchanged 149th kit 1 driver
once live (~110 s on this host class; it internally runs the 147th
driver twice plus one tamper control), demands byte-identity with the
149th host's published capture, and re-checks the negative controls
(total ~4 minutes; the subprocess count stays at three 149th-driver
runs per the 149th host's own hazard note). scipy/HiGHS (bundled
data-analysis environment) required.

## Epistemic statement

This kit audits reproducibility of a W(3,q) incidence-counting and
ILP-feasibility experiment, the payload repair of its publishing kit,
and two independent second-host verifications of that repair. It
performs no game-theoretic measurement and makes no claim about any
verdict. The standard 11x11 empty board, 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes remain
UNKNOWN at every point.
