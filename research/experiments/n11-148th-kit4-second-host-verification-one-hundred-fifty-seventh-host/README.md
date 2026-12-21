# n11 157th host kit 1: second-host verification of the 148th host kit 4 (second-host verification of the 147th host kit 2, itself the second-host verification of the repaired 139th host kit 1, w3q-both-sides-spectrum-20261206, K1716/K1717, after repair commit 105e91b0)

Experiment date: 2026-12-06. Long-term lane, 157th host execution, first
kit of the session. Audit-only profile. No game-theoretic measurement
was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the chain
owner, nodes/wall_s are df-pn bookkeeping.**

## Scope

The 148th host kit 4 (published at commit fe859c39, which is also the
head bound of the merge-bearing window (23801146, fe859c39] audited by
the 148th kit 5, the 149th kit 5 and the 156th kit 2) verified the
147th host kit 2, itself the second-host verification of the repaired
139th host kit 1. Until this kit, the 148th kit 4 was the only kit of
the 148th host kits 1-10 without a second-host verification of its own
(kits 1-3 by the 149th kits 4/2/3, kit 5 by the 149th kit 5 and the
156th kit 2, kits 6-10 by the 150th kit 1 and the 149th kits 11-14).
This kit re-verifies the 148th kit 4 on a second host, closing that
last gap: every kit of the 147th, 148th, 149th and 150th host sessions
that participates in the w3q K1716/K1717 verification chain now has
second-host coverage.

## What was verified

1. **Mirror + unchanged re-run**: the 148th kit 4 payload (5 files),
   the 147th kit 2 payload (8 files) and the repaired 139th kit
   (33 files) were mirrored from main. Every one of the 41 dependency
   files' locally recomputed git blob sha1 equals the live tree pins
   shipped inside the 148th kit 4 (output/live-trees-148-kit4.json,
   collected at main HEAD c2ffea745cd0889390fb0db17582cbdce17d1e01),
   and the 148th kit 4's own 4-entry MANIFEST-sha256 matched all
   4 entries. Its offline driver was run twice unchanged: rc=0 both
   runs, the two outputs byte-identical, and byte-identical with the
   148th host's published output/second-host-verification.txt
   (sha256 e7a71a09bd5b09c09db216d4ab2c6c8d88119ddc43ab0fbcc581154ff8b874dd),
   all 27 gates PASS.
2. **Chain facts re-derived on this host**: one extra live unchanged
   run of the 147th kit 2 driver re-derived the 139th driver's
   post-repair capture sha256
   18b25a79c8848cd0f544731821290264f4adcbd743ec70eda822a26b81039ce6
   at full length inside its gate 4.4 detail, making this host the
   fourth host to re-derive that capture byte-exactly (139th, 147th,
   148th, 157th), the third host to reproduce the 147th capture
   (147th, 148th, 157th), and the second host to reproduce the 148th
   kit 4 capture (148th, 157th). The 148th kit 4 driver source pins
   the 147th published capture (7ccf3372...) and the 139th post-repair
   capture (18b25a79...) as embedded constants, both re-derived here.
3. **Host-counting note**: each live 148th kit 4 driver run internally
   re-executes the unchanged 147th kit 2 driver three times (two live
   plus one tamper control), and each 147th-driver run internally
   re-executes the unchanged 139th driver three times with
   scipy/HiGHS MIP re-solves, so the two clean runs in gate [4] alone
   re-derive the 139th capture twelve times on this host, all
   byte-identical.

## Negative controls (measured live on this host before pinning)

T1: a mirror copy of the 148th kit 4 with one byte appended to its
README is rejected by the unchanged kit 4 driver with rc=1 on exactly
gate 0.2 (own manifest sha256). T2: a tampered 147th kit 2 mirror
(README byte appended) is rejected with rc=1 on exactly gates
1.3/1.8/3.1/3.2/3.4/3.5/5.T1 - the tamper propagates fail-closed
through the manifest, blob-pin, live-run and internal-tamper-control
layers. T2b: a tampered 139th payload (`witness_size` 20 -> 21 in
output/published/spectrum_q3.json, the same rewrite as the kit 4
driver's own internal T1) is rejected with rc=1 on exactly gates
2.3/2.6/3.1/3.2/3.4/3.5/4.1. T3: fail-closed self-checks - each
wrong-pin variant (all-zero sha256, all-zero/f sha1) fails the same
check expression that produces the PASS results.

## Files

| Path | Role |
|---|---|
| `scripts/verify-148th-kit4-second-host-one-hundred-fifty-seventh-host.py` | offline verification driver (checks [0]-[6], negative controls T1-T3; embeds the sha256/git-blob-sha1 pins of the 148th kit 4 payload and the two chain-fact pins) |
| `output/second-host-verification.txt` | the driver's output (fixed-point runs byte-identical; sha256 d87939e41ca7a0150d5fdeba9714b3bb4777456f371cbcffbc003284a42938bb) |
| `MANIFEST-sha256` | sha256 of every payload file |

## Reproduction

```sh
# 1. mirror the 148th kit 4, the 147th kit 2 and the repaired 139th
#    kit from main with the connector (get_file_contents, recursive)
# 2. run this kit's driver against the mirrors (scipy/HiGHS required)
. /home/user/skills/data-analysis/python/library/activate.sh && \
  python3 scripts/verify-148th-kit4-second-host-one-hundred-fifty-seventh-host.py \
      <mirror-of-148th-kit4> <mirror-of-147th-kit2> <mirror-of-139th-kit>
```

One live run of the 148th kit 4 driver takes ~113 s on this host class
(python 3.12.14, scipy 1.16.2, the same class as the 147th/148th/149th
hosts), so this driver takes ~10.5 minutes (two clean kit 4 runs, one
extra 147th-driver run, three tamper runs); run it detached and poll.

## Epistemic statement

This kit audits reproducibility of a W(3,q) incidence-counting and
ILP-feasibility experiment, the payload repair of its publishing kit,
the second-host verification of that repair, and the second-host
verification of that verification. It performs no game-theoretic
measurement and makes no claim about any verdict. The standard 11x11
empty board, 19 roots, two-stone root {60,27}, third move {100,108},
S2 and all closure classes remain UNKNOWN at every point.
