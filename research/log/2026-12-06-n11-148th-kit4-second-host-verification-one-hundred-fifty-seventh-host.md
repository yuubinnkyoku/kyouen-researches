# 2026-12-06 n11 157th host kit 1: second-host verification of the 148th host kit 4 (the SH verification of the 147th kit 2 / w3q K1716/K1717 repair chain) published

Experiment dir: `research/experiments/n11-148th-kit4-second-host-verification-one-hundred-fifty-seventh-host/`
(push commit: see below; 5 files: README.md, MANIFEST-sha256, scripts/verify-148th-kit4-second-host-one-hundred-fifty-seventh-host.py, output/second-host-verification.txt, this log).

## What this kit is

The 156th host session's resume note listed "149th kits 1-4" as the next
unverified gap. Re-deriving the verification web from the main tree this
session showed that entry to be stale: the directories
`n11-149th-kit{1..4}-second-host-verification-one-hundred-forty-eighth-host`
exist (the 148th host kits 6-9 verified the 149th kits 1-4), and the
genuinely unverified kits in the 147th-150th web were:

- the 148th host kit 4 (the only one of the 148th kits 1-10 without a
  second-host verification of its own; it verifies the 147th kit 2,
  the SH verification + payload repair chain of the 139th kit 1
  w3q-both-sides-spectrum, K1716/K1717),
- the 150th host kits 1-2 (kit 1 verifies the 148th kit 6; kit 2 is the
  closeout window audit (3db2b139, 63976e47]),
- the 154th/155th host kits (all six).

This kit closes the first of those: the 148th host kit 4 (published at
commit fe859c39, 2026-12-06T07:59:21Z, also the head bound of the
merge-bearing window (23801146, fe859c39]) is now second-host verified.
With it, every kit of the 147th/148th/149th/150th host sessions in the
w3q K1716/K1717 verification chain has second-host coverage.

## What was done

1. **Mirrors**: the 148th kit 4 payload (5 files), the 147th kit 2
   payload (8 files) and the repaired 139th kit (33 files) mirrored
   from main via the connector; all 41 dependency files' locally
   recomputed git blob sha1 equal the live tree pins shipped inside
   the 148th kit 4 (collected at main HEAD c2ffea74...), and the
   connector banner blob shas matched at fetch time for every file.
2. **Unchanged re-runs of the 148th kit 4 driver** (scipy/HiGHS via the
   bundled data-analysis environment): 3 external runs rc=0, all
   byte-identical with each other and with the 148th host's published
   capture (sha256 e7a71a09bd5b09c09db216d4ab2c6c8d88119ddc43ab0fbcc581154ff8b874dd),
   27 gates ALL PASS, ~113 s per run.
3. **Negative controls measured live before pinning**: T1 (kit 4
   mirror README byte appended) rc=1 exactly {0.2}; T2 (147th mirror
   README byte appended) rc=1 exactly {1.3, 1.8, 3.1, 3.2, 3.4, 3.5,
   5.T1} - note 5.T1 also fails because the kit 4 driver's internal
   tamper control re-spawns the 147th driver from the tampered mirror;
   T2b (139th payload witness_size 20->21, the same rewrite as the kit
   4 driver's internal T1) rc=1 exactly {2.3, 2.6, 3.1, 3.2, 3.4,
   3.5, 4.1}.
4. **Kit driver**: 25 gates. [0] own manifest; [1] kit 4 mirror sha256 +
   git-blob pins (5 files); [2] both dependency mirrors against the
   shipped live tree pins (8 + 33 files); [3] the two chain-fact pins
   re-derived as embedded constants of the unchanged kit 4 driver
   source (147th published capture 7ccf3372..., 139th post-repair
   capture 18b25a79...); [4] two live unchanged kit 4 driver runs
   (rc=0, determinism, byte-identity with the published capture, 27
   gates); [5] one extra live unchanged 147th driver run re-deriving
   the 139th post-repair capture sha256 at full length (this host is
   the fourth host to re-derive it: 139th, 147th, 148th, 157th) plus
   the 147th-capture prefix and chain-fact PASS lines in the kit 4
   live output; [6] the three measured tamper controls re-run live
   inside the driver + fail-closed wrong-pin self-checks.
5. **Fixed point**: the driver's capture
   (sha256 d87939e41ca7a0150d5fdeba9714b3bb4777456f371cbcffbc003284a42938bb)
   was reached via the two-stage bootstrap (placeholder manifest ->
   all-pass run -> manifest re-pinned to the run output -> re-run
   byte-identical); three completed runs of the final driver state
   byte-identical (runs 2/3/5; run 1 was the pre-fix driver whose
   gates 5.1/5.2 checked for full-length shas that the kit 4 output
   only carries as a 16-hex prefix - fixed by adding the extra live
   147th-driver run, an implementation lesson recorded below; run 4
   was killed mid-flight by an execution-environment reset, see the
   hazard note). Driver runtime ~10.5 min per run, executed detached
   (setsid nohup + polling), one command per run.

## Session hazard (recorded as an experimental fact)

The execution environment was reset mid-session (remote runner
failure, the same Koyeb infra failure mode the 148th host recorded):
run 4 of the fixed-point series died in flight and /tmp was wiped.
The knowledge mount (mirrors, kit, logs) survived; the run was
relaunched from scratch on the reset environment and completed
byte-identically (run 5), so the reset cost wall time only.

## Implementation lessons (this session)

1. The kit 4 driver's stdout carries the 147th capture only as a
   16-hex prefix (its gate 3.4 detail) and the 139th post-repair
   capture only as a PASS line (its gate 4.1 checks the pin inside the
   147th driver's stdout, which it does not print). A chain-fact layer
   at this nesting level must either check prefixes/PASS lines or
   spawn the inner driver itself for full-length re-derivation; the
   first driver draft checked for full-length shas in the kit 4 output
   and failed 5.1/5.2, caught by the bootstrap run before publication.
2. The 156th resume note's gap list was stale (149th kits 1-4 are
   verified); the directory tree on main is the ground truth for the
   verification web, and each resume should re-derive the web from
   `research/experiments/` listings before picking a target.
3. Heavy driver runs (~10.5 min) run detached reliably; stdout
   buffering means progress cannot be read mid-run from the redirect
   file - poll for the rc file instead.

## Parallel-run situation

Main HEAD at session start: b7970ef6 (dimcirc round7b erratum, the
parallel dimcirc lane). No n11 lane commits since the 156th host kit 2
(53c51d82). HEAD re-checked immediately before this kit's push.

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third
move {100,108}, S2 and all closure classes (12643, 13758, 14103, 16513
included) are UNKNOWN at every point. No verdict is consumed, all rows
are adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping. This kit audits
reproducibility of a W(3,q) incidence-counting and ILP-feasibility
experiment and its nested second-host verifications; no measurement
was made. check.py/build.py not run (no repo checkout in the sandbox;
manual adherence to the SCHEMA.md / kit conventions, disclosed as
usual).

## Next resume

1. The 150th host kits 1-2 remain the unverified kits of the 150th
   session (kit 1 = SH verification of the 148th kit 6, commit
   63976e47; kit 2 = closeout window audit (3db2b139, 63976e47]).
2. The 154th host kits 1-6 and the 155th host kits 1-3 have no
   second-host verification yet.
3. The next closeout window audit target is (337bffb8, new HEAD] (the
   151st kit 1 audited (63976e47, 337bffb8]).
4. The 152nd/153rd host measurement batteries (class-10968/16901/19749)
   are measurement-lane publications, not part of this audit chain.
