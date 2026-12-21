# n11 157th host kit 2: second-host verification of the 150th host kit 1 (second-host verification of the 148th host kit 6, the create-then-repair pair 5ec13ec2 + 7696dafb, itself the SH verification of the 149th kit 1 / 147th kit 2 / repaired 139th kit 1, w3q-both-sides-spectrum-20261206, K1716/K1717)

Experiment date: 2026-12-06. Long-term lane, 157th host execution, second
kit of the session (kit 1: second-host verification of the 148th host
kit 4, commit 9633f565). Audit-only profile. No game-theoretic
measurement was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the chain
owner, nodes/wall_s are df-pn bookkeeping.**

## Scope

The 150th host kit 1 (published at commit 63976e47) verified the
148th host kit 6 - the create-then-repair pair 5ec13ec2 + 7696dafb
(after the initial push serialized the file-read envelope instead of
the raw content) - and thereby closed the 148th kits 6-10 second-host
gap (kits 7-10 were closed by the 149th host kits 11-14). This kit
re-verifies the 150th kit 1 itself on a second host. Until this kit,
the 150th kits 1-2 had no second-host verification of their own; with
kit 1 of this session (148th kit 4) and this kit, the deepest nested
verification chain in the repo - 139th kit 1 -> 147th kit 2 -> 148th
kit 4 (157th kit 1) and 139th kit 1 -> 147th kit 2 -> 149th kit 1 ->
148th kit 6 -> 150th kit 1 (this kit) - is second-host covered at
every link.

## What was verified

1. **Mirror + unchanged re-run**: the 150th kit 1 payload (4 files), the
   148th kit 6 payload (4 files), the 149th kit 1 payload (4 files),
   the repaired 139th kit (33 files) and the 147th kit 2 payload
   (8 files) were mirrored from main; every sha256 and git blob sha1
   pin embedded in the unchanged 150th driver source was re-derived
   and matched. The 150th kit 1 driver was run twice unchanged:
   rc=0 both runs, the two outputs byte-identical, and byte-identical
   with the 150th host's published output/second-host-verification.txt
   (sha256 49dac98c26f7cbe4fe362d9757ce73d507476d1ebbabbd4b988c4e2fbd663abb),
   all 22 gate lines PASS, ~230 s per run on this host class.
2. **Host counting**: one live 150th-driver run internally re-executes
   the unchanged 148th kit 6 driver twice (live + tamper control),
   each 148th-driver run re-executes the unchanged 149th kit 1 driver
   twice, each 149th-driver live run re-executes the unchanged 147th
   kit 2 driver three times, and each 147th-driver run re-executes
   the unchanged 139th driver three times with scipy/HiGHS MIP
   re-solves. This host is therefore the second host to reproduce the
   150th capture, the third for the 148th kit 6 capture, the fourth
   for the 149th kit 1 capture, the fifth for the 147th capture, and
   the sixth host generation to re-derive the 139th post-repair
   capture byte-exactly.
3. **Chain facts re-derived**: the live output carries the 148th kit 6
   capture prefix (ece8dee4...) in its gate 3.2 detail; the 149th kit 1
   published capture (02b0dc29...) and the 147th kit 2 published
   capture (7ccf3372...) were re-derived from the mirrors, with the
   139th post-repair capture (18b25a79...) transitively pinned inside
   the byte-identical 147th capture (the same nesting disclosure as the
   150th driver's own gate 4.2).

## Negative controls (measured live on this host before pinning)

T2b: a tampered 149th kit 1 driver (syntax error appended, the same
rewrite as the 150th driver's own T1) is rejected by the unchanged
150th driver with rc=1 on exactly gates 2.1/2.2/3.1/3.2/3.3 - the
tampered driver fails at parse, so the nested 148th-driver spawns
abort in milliseconds and every layer that depends on them fails
closed (measured at 2.4 s). T1 and T2 are direct-expression controls,
a disclosed design judgment: a tampered 150th kit 1 mirror README and
a tampered 148th kit 6 mirror README are detected by the same
manifest-recompute and README-pin expressions the driver uses for its
gates 0.2/1.2/1.3 (the live variants would each cost a full ~230 s
nested-chain run; the 150th driver's own internal T1 control is
itself re-executed live inside gate [3]). T3: fail-closed
self-checks - each wrong-pin variant (all-zero sha256, all-zero/f
sha1) fails the same check expression that produces the PASS results.

## Files

| Path | Role |
|---|---|
| `scripts/verify-150th-kit1-second-host-one-hundred-fifty-seventh-host.py` | offline verification driver (checks [0]-[5], negative controls T1/T2/T2b/T3; embeds the sha256/git-blob-sha1 pins of the 150th kit 1 payload and the four chain-fact pins) |
| `output/second-host-verification.txt` | the driver's output (fixed-point runs byte-identical; sha256 d772ebd63954ac748e148f2abacfe1df2361e277adcfea4742a97a7aaf4f0738) |
| `MANIFEST-sha256` | sha256 of every payload file |

## Reproduction

```sh
# 1. mirror the 150th kit 1, the 148th kit 6, the 149th kit 1, the
#    repaired 139th kit and the 147th kit 2 payload from main with the
#    connector (get_file_contents, recursive)
# 2. run this kit's driver against the mirrors (scipy/HiGHS required)
. /home/user/skills/data-analysis/python/library/activate.sh && \
  python3 scripts/verify-150th-kit1-second-host-one-hundred-fifty-seventh-host.py \
      <mirror-of-150th-kit1> <mirror-of-148th-kit6> <mirror-of-149th-kit1> \
      <mirror-of-repaired-139th-kit> <mirror-of-147th-kit2-payload>
```

One live run of the 150th kit 1 driver takes ~230 s on this host class
(python 3.12.14, scipy 1.16.2, the same class as the 147th/148th/149th/
150th hosts), so this driver takes ~8 minutes (two clean runs plus one
cheap tamper run); run it detached and poll.

## Epistemic statement

This kit audits reproducibility of a W(3,q) incidence-counting and
ILP-feasibility experiment, the payload repair of its publishing kit,
and the nested second-host verifications of that repair through three
driver generations. It performs no game-theoretic measurement and
makes no claim about any verdict. The standard 11x11 empty board,
19 roots, two-stone root {60,27}, third move {100,108}, S2 and all
closure classes remain UNKNOWN at every point.
