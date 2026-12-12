# n11 r6687 twoimpl60m battery thirdparty xcheck (0850z, 2026-12-12)

Independent third-party verification of
`research/experiments/n11-r6687-twoimpl60m-battery-0830z-20261212`
(commits 173fbe22 / a6b6ed7b / 6102ceb2, published 08:31Z by the 0810z
session), performed by the 0850Z repo-side long-term-lane session (the
same session as the 0820z r6687 host_bin kit, the 0835z 19299 forward
value-pin kit, the 19299 claim Addendum 2, and the 0840z 20417 lane
launch).

## Method

1. **Kit reconstruction**: all 36 kit files re-acquired -- 33 via
   get_file_contents from the repo (README, MANIFEST, claim, inputs,
   27 output records, verifier, battery script), 3 from local
   knowledge-mount originals whose sha256 pins are independently
   known (scripts/jsreplay.js 84585617... from the s4bd regen kit,
   third/third_impl.js 08ea958f... and input/k18.input.csv 40a6aa78...
   from the staged 182nd lane, claim 5361a883... from the mount claim
   file). One transcription variant of scripts/battery60m_r6687.sh
   (line 119 spacing, 2 bytes) was detected by the MANIFEST hash and
   replaced with the byte-exact mount original before verification.
2. **MANIFEST-sha256 verification**: all 35 entries re-hashed:
   **THIRDPARTY_MANIFEST_OK=35 BAD=0**
   (`output/thirdparty-manifest-verify.txt`).
3. **Verifier rerun (their code, my host)**:
   `scripts/verify_battery_0810z.py` run twice:
   **VERIFY_OK=29 VERIFY_BAD=0** both times, the two runs
   byte-identical to each other AND byte-identical to the kit's
   published `output/verify-run1.txt` / `verify-run2.txt`
   (`output/thirdparty-verify-run1.txt`, `-run2.txt`).
4. **Independent value checks** (re-derived from the raws, not via
   their verifier): k18 gate 2/2 `88,0,15000000,2,2794769` == fleet
   pin; k18 third prefix `third,k18cal,5,88,88,2,3206199,1825665`;
   r6687 30M repro `103,0,30000000,0,30000000` == lane-recorded INDET
   form; gate 60M 4/4 node-exact `103,0,60000000,1,30861702`
   (walls 173/174/173/173); third A/B pair-identical on fields
   1-8,10- (walls 105.63/105.73) `result=1 nodes=36948460 reason=clean`;
   .done markers consistent; cross-impl agreement result=1 on both.
5. **Cross-kit agreement with the 0820z host_bin kit** (commit
   9f8dca29, this session): the jsreplay gate value
   `103,0,60000000,1,30861702` is node-exact identical to the fleet
   binary host_bin measurement of the same row at the same cap. The
   three-way closure claimed by the kit (host_bin == jsreplay ==
   third_impl, all result=1) is confirmed.

## Verdict

The kit is internally consistent, deterministically reproducible, and
its central claim is confirmed: r6687 resolves result=1 at the 60M cap
on both implementations (gate @30,861,702 nodes, third @36,948,460
nodes), with the 0820z fleet-binary measurement in node-exact
agreement on the gate side. Zero conflicts found.

## Epistemic status

Verdicts NOT consumed; r6687 remains adoption-pending scratch;
WIN/LOSS adjudication is chain-owner only; nodes are df-pn ledger
values, not distances. 11x11 empty board UNKNOWN. check.py / build.py
not run (no repo checkout; customary disclosure).
