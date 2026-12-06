# n11 148th host kit 4: second-host verification of the 147th host kit 2 (second-host verification of the 139th host kit 1, w3q-both-sides-spectrum-20261206, K1716/K1717, after repair commit 105e91b0)

Experiment date: 2026-12-06. Long-term lane, 148th host execution, fourth
kit of the session (kit 1: second-host verification of the 147th kit 1,
commit 2ccc042c; kit 2: second-host verification of the 147th kit 3,
commit 23801146; kit 3: merge-aware structural closeout chain audit of
(451ff71a, 23801146], commit 674a23c2). Audit-only profile. No
game-theoretic measurement was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the chain
owner, nodes/wall_s are df-pn bookkeeping.**

## Scope

The 147th host kit 2
(research/experiments/n11-139th-kit1-second-host-verification-
one-hundred-forty-seventh-host) verified the repaired 139th host kit 1
(research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-
ninth-host, K1716/K1717, payload repair commit 105e91b0). This kit
re-verifies that verification on a second host, which also makes this
host the third host to re-derive the 139th driver's post-repair capture
byte-exactly.

## What was verified

1. **Mirror + unchanged re-run**: the 147th kit 2 payload (8 files) and
   the repaired 139th kit (33 files) were mirrored from main. The 147th
   kit 2's own 6-entry MANIFEST-sha256 matched all 6 entries
   (README 5185cabc..., script edde362c...); the 139th kit's repaired
   31-entry MANIFEST-sha256 (sha256 af37ee00..., git blob sha1
   9241f77c...) matched all 31 entries. Its offline driver was run
   twice unchanged: rc=0 both runs, the two outputs byte-identical,
   and byte-identical with the 147th host's published
   output/second-host-verification.txt
   (sha256 7ccf3372185ee60c8a2408d83b09a0cc491809e0826b2c97458295de9ee67ae8),
   all 26 gates PASS.
2. **Live tree re-collection** (2026-12-06, main HEAD at collection
   c2ffea745cd0889390fb0db17582cbdce17d1e01): recursive directory
   listings of both kit dirs via the connector API; every one of the
   8 + 33 mirrored files' locally recomputed git blob sha1
   (sha1("blob <len>\0" + content)) equals the API-reported sha. The
   139th kit tree is identical to the tree collected at session start,
   confirming the kit dir is unchanged since the repair commit 105e91b0.
3. **Chain facts re-derived inside the live run**: the 147th driver's
   live run on this host re-executed the unchanged 139th driver twice
   internally and re-derived its post-repair capture sha256
   18b25a79c8848cd0f544731821290264f4adcbd743ec70eda822a26b81039ce6
   byte-exactly (gate 4.4 of the 147th driver), and re-verified the
   139th-host-vs-repaired one-line cross-host diff (gate 0.1 "32
   entries" vs "31 entries", gate 5.2). This host is therefore a third
   host reproducing the 139th driver's capture and a second host
   reproducing the 147th driver's capture, both byte-exact.

## Negative controls

T1: a mirror copy of the 139th kit with `witness_size` 20 -> 21 in
output/published/spectrum_q3.json is rejected by the unchanged 147th
driver with rc=1 on exactly six gates (1.3 manifest sha256, 4.1/4.2 live
139th driver rc, 4.4 capture identity, 4.5 ALL GATES PASS, 5.2 cross-host
diff) - the tamper propagates fail-closed through both verification
layers. T2: a tampered 147th kit 2 mirror (README byte appended) is
detected by the same manifest check. T3: fail-closed self-checks - each
wrong-pin variant (all-zero sha256, all-zero/f sha1) fails the same
check expression that produces the PASS results.

## Session hazard (recorded as an experimental fact)

The execution environment was reset mid-session (remote runner
failure); the mirrors, the in-progress kit and the first completed
verification runs were lost. Everything was rebuilt from main and the
full verification was re-executed from scratch on the reset
environment; the pre-reset and post-reset runs agree (the 147th
driver's output is byte-identical to the published capture in both).

## Files

| Path | Role |
|---|---|
| `scripts/verify-147th-kit2-second-host-one-hundred-forty-eighth-host.py` | offline verification driver (checks [0]-[6], negative controls T1-T3; embeds the sha256/git-blob-sha1 pins of both mirrored kits and the live tree listing pin) |
| `output/live-trees-148-kit4.json` | the live re-collected directory trees of both kit dirs at main HEAD c2ffea74... (sha256 40d01c472ca72b4a40197df7e9dae0279380196abe68a1b5a6fd96ca5cb8d403) |
| `output/second-host-verification.txt` | the driver's output (two runs, byte-identical; sha256 e7a71a09bd5b09c09db216d4ab2c6c8d88119ddc43ab0fbcc581154ff8b874dd) |
| `MANIFEST-sha256` | sha256 of every payload file |

## Reproduction

```sh
# 1. mirror the 147th kit 2 and the repaired 139th kit from main with
#    the connector (get_file_contents, recursive)
# 2. run this kit's driver against the mirrors
. /home/user/skills/data-analysis/python/library/activate.sh && \
  python3 scripts/verify-147th-kit2-second-host-one-hundred-forty-eighth-host.py \
      <mirror-of-147th-kit2> <mirror-of-repaired-139th-kit>
```

The driver re-verifies both mirrors against their own manifests and the
shipped live tree pins, re-executes the unchanged 147th kit 2 driver
twice live (each internally re-runs the unchanged 139th driver twice
plus one tamper control; ~36 s per 147th-driver run on this host class,
~2.5 minutes total), demands byte-identity with the 147th host's
published capture, re-derives the 139th capture sha256, and re-checks
the negative controls. scipy/HiGHS (bundled data-analysis environment)
required.

## Epistemic statement

This kit audits reproducibility of a W(3,q) incidence-counting and
ILP-feasibility experiment, the payload repair of its publishing kit,
and the second-host verification of that repair. It performs no
game-theoretic measurement and makes no claim about any verdict. The
standard 11x11 empty board, 19 roots, two-stone root {60,27}, third
move {100,108}, S2 and all closure classes remain UNKNOWN at every
point.
