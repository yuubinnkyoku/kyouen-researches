# 2026-12-06 n11 157th host kit 2: second-host verification of the 150th host kit 1 (the SH verification of the 148th kit 6 / 149th kit 1 / 147th kit 2 / repaired 139th kit 1 nested chain) published

Experiment dir: `research/experiments/n11-150th-kit1-second-host-verification-one-hundred-fifty-seventh-host/`
(push commit: see below; 5 files: README.md, MANIFEST-sha256, scripts/verify-150th-kit1-second-host-one-hundred-fifty-seventh-host.py, output/second-host-verification.txt, this log).

## What this kit is

Continuing the 157th session's gap-closing work (kit 1 closed the last
open gap of the 148th host kits 1-10), this kit second-host-verifies the
150th host kit 1 (published at commit 63976e47, 2026-12-06T10:09:34Z),
which had verified the 148th host kit 6 (the create-then-repair pair
5ec13ec2 + 7696dafb) and thereby closed the 148th kits 6-10 gap. The
150th kit 1 sits on the deepest nested verification chain in the repo:
139th kit 1 (w3q-both-sides-spectrum, K1716/K1717, payload repair
105e91b0) -> 147th kit 2 -> 149th kit 1 -> 148th kit 6 -> 150th kit 1.
After this kit, the remaining unverified kits of the 147th-150th web
are the 150th kit 2 (closeout window audit (3db2b139, 63976e47]) and
the 154th/155th host kits.

## What was done

1. **Mirrors**: five payloads mirrored from main (150th kit 1: 4
   files; 148th kit 6: 4 files; 149th kit 1: 4 files; repaired 139th
   kit: 33 files; 147th kit 2: 8 files), every sha256 and git blob
   sha1 pin embedded in the unchanged 150th driver source re-derived
   and matched; connector banner blob shas matched at fetch time.
2. **Unchanged re-run of the 150th kit 1 driver**: one external
   verification run plus two in-driver runs, all rc=0 and
   byte-identical with the 150th host's published capture (sha256
   49dac98c26f7cbe4fe362d9757ce73d507476d1ebbabbd4b988c4e2fbd663abb),
   22 gate lines ALL PASS, ~230 s per run (python 3.12.14, scipy
   1.16.2). Each run internally re-executes the nested chain
   (148th driver x2 -> 149th driver x2 -> 147th driver x3 -> 139th
   driver x3 with scipy/HiGHS MIP re-solves), so this host is the
   second host to reproduce the 150th capture, the third for the
   148th kit 6 capture, the fourth for the 149th kit 1 capture, the
   fifth for the 147th capture, and the sixth host generation to
   re-derive the 139th post-repair capture byte-exactly.
3. **Negative controls measured live before pinning**: T2b (149th
   kit 1 driver with a syntax error appended, the same rewrite as the
   150th driver's own T1) rejected live with rc=1 on exactly
   {2.1, 2.2, 3.1, 3.2, 3.3} at 2.4 s - the tampered driver fails at
   parse so the nested spawns abort in milliseconds; T1 (tampered
   150th mirror README) and T2 (tampered 148th kit 6 mirror README)
   are direct-expression controls over the driver's own gate
   0.2/1.2/1.3 expressions, a disclosed design judgment (the live
   variants would each cost a full ~230 s nested-chain run; the
   150th driver's internal T1 is itself re-executed live inside the
   clean runs).
4. **Kit driver**: 25 gates. [0] own manifest; [1] the 150th kit 1
   mirror sha256 + git-blob pins; [2] the four input mirrors
   re-derived against the PIN_* constants embedded in the unchanged
   150th driver source; [3] two live unchanged 150th-driver runs
   (rc=0, determinism, byte-identity with the published capture, 22
   gate lines); [4] chain facts (148th kit 6 capture prefix in the
   live output; 149th/147th captures re-derived from the mirrors;
   the 139th post-repair capture transitively pinned); [5] the
   measured controls T1/T2/T2b + fail-closed wrong-pin self-checks.
5. **Fixed point**: capture sha256
   d772ebd63954ac748e148f2abacfe1df2361e277adcfea4742a97a7aaf4f0738,
   reached via the two-stage bootstrap; three runs of the final
   driver state byte-identical (bootstrap run + fixed-point runs 2
   and 3). Driver runtime ~8 minutes per run, executed detached
   (setsid nohup + polling), one command per run.

## Implementation notes

1. The 150th driver takes four mirror args and resolves its own kit
   dir from its script path; the first T2b measurement attempt passed
   the wrong argument count (rc=2 usage error) and was corrected
   before any result was recorded.
2. The 150th capture carries the 148th kit 6 capture only as a 16-hex
   prefix (its gate 3.2 detail) and the 149th kit 1 capture only as a
   PASS-line fact; the chain-fact layer therefore combines
   output-prefix checks with direct mirror re-derivation, the same
   nesting disclosure the 150th driver itself uses.
3. Environment reset of the previous kit (run 4 killed) did not recur
   during this kit's runs.

## Parallel-run situation

Kit 1 of this session was pushed at 9633f565 on top of the dimcirc
lane's merge commit 0cbb1dd2 (K1782/K1783 work); no n11 lane conflicts,
namespace and log duplicates checked before this kit's push. HEAD
re-checked immediately before the push.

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

1. The 150th host kit 2 (closeout window audit (3db2b139, 63976e47])
   is now the only unverified kit of the 150th session.
2. The 154th host kits 1-6 and the 155th host kits 1-3 have no
   second-host verification yet (154th kit 5/6 verified the 151st
   kits 1/2, 155th kits 1-3 verified the 151st kit 3, 150th kits 5/6
   and 149th kit 5).
3. The next closeout window audit target is (337bffb8, new HEAD].
4. The 152nd/153rd host measurement batteries (class-10968/16901/19749)
   are measurement-lane publications, not part of this audit chain.
