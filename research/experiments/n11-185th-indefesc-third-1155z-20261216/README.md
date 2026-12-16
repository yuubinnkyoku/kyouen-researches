# n11 185th class-14102 lane indef-row third-cap escalation battery (1155z, 2026-12-16)

Third-cap escalation battery (b41 protocol extension, claim 715c1da2
precedent) for the four INDEF rows left by the completed 185th
class-14102 lane (LANE14102_DONE 09:09:52Z, 56/56 rows; harvest kit
`n11-185th-lane-harvest-0910z-20261216`). Claim 5919d76d pushed
before any measurement (claim-before-measure; claim ~11:58Z,
first measurement 12:00:30Z).

## Results (all four rows resolved on the third side)

| row | key | legal | esc cap | third result | third nodes (expansion) | gate (lane raw) | cross-impl |
|-----|-----|-------|---------|--------------|------------------------|------------------|------------|
| r3294 | 1154328879490400290:0 | 100 | 40M | 2 | 32,051,811 | 2 @30M, 26,587,382 | AGREE (2==2) |
| r3333 | 1189231776602522624:64 | 87 | 40M | 1 | 31,324,089 | 1 @30M, 26,138,845 | AGREE (1==1) |
| r3310 | 1154346471676444704:0 | 91 | 60M | 1 | 42,089,949 | INDEF @30M | PENDING gate escalation |
| r3326 | 1189236174649032704:64 | 99 | 40M | 2 | 36,263,631 | INDEF @30M | PENDING gate escalation |

- All four third pairs are node-identical on fields 1-8,10- (wallS
  excluded), reason=clean, quads=95670, memoPower=22.
- r3294 and r3333 were the lane's two indef-third rows (gate decisive
  at 30M, third INDET at both 15M and 30M). Their escalated thirds
  agree with the gate verdicts at verdict level; node counts differ
  by design (third/gate ratio 1.2055 and 1.1984, inside the lane's
  observed 25-row band 1.146..1.206). The claim's predictions
  (r3294 ~30.5-32.0M, r3333 ~30.0-31.5M) were both correct.
- r3310 and r3326 were the lane's two complete-INDEF rows (gate and
  third both INDET at 30M). Their thirds now resolve (r3310 needed
  the 60M ladder step: INDET at 40M with the runlimit:cap signature
  at expansion 40,000,001, resolved at 60M; r3326 resolved directly
  at 40M). Cross-impl agreement CANNOT be certified yet: the gate
  side is still INDET at 30M. Predicted gate node counts from the
  observed ratio band: r3310 ~35.0-36.7M, r3326 ~30.1-31.6M, both
  above the 30M cap and under a 40M gate cap. A future session with
  binary access can close both rows with an indef100m-style gate
  battery (precedent `_n11-r1009-indef100m-battery-20261208`).

## Environment disclosure (why no gate pass ran here)

Every host_bin copy on the knowledge mount was dirent-only this turn
(open() ENOENT, re-verified on the 185th lane, 222nd 8247 lane,
r26286 bank and r1009 battery kit copies), so no gate pass and no
k18cal gate pass could run. The k18cal THIRD calibration pass did
run and matches the pinned prefix
`third,k18cal,5,88,88,2,3206199,1825665` exactly (output/
k18cal.third.txt; the gate-side k18cal pins are covered by the
185th lane's own k18cal raws, unchanged).

## Battery provenance

- third_impl.js sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (mount 185th lane copy re-hashed before and after staging; kit
  copy is byte-identical).
- Two launches: launch 1 (12:00:30Z) was killed by the sandbox
  tool-call boundary mid-r3294-A (no output bytes, no THIRD_DONE;
  the orphan THIRD_START line at 12:00:41 is retained in
  battery.log as the death record). Launch 2 (12:06:58Z,
  setsid-detached) ran the full battery to INDEFESC1155Z_DONE
  12:22:50Z. The 0-byte partial from launch 1 was overwritten by
  the re-run; the script is resume-safe (skips non-empty outputs).
- All outputs live in `output/` exactly as written by the battery;
  `evidence/lane-raws/` holds read-only copies of the four rows'
  185th-lane raws (.done, .third.done, third.A at 15M and 30M,
  input.csv) plus `facts-4rows.txt` (key/legal lines from the lane
  facts file). The 185th lane directory itself was never modified.

## Verification

`scripts/verify_indefesc_1155z.py` (71 checks): third pin, k18cal
prefix, per-row pair identity, esc.done derivation, output shape,
key echo vs facts, lane INDEF signatures, r3310 40M runlimit
signature, verdict-level cross-impl agreement for r3294/r3333,
ratio band, battery.log structure including the launch-1 death
record, monotonic timestamps, evidence-vs-live-mount byte identity
(SKIP if the mount is absent). Result:
**INDEFESC1155Z_OK checks=71 BAD=0**, 3 runs byte-identical
(sha256 4c84a6bc...), rc=0, stderr empty. Run logs:
output/verify-run{1,2,3}.txt.

## Reproduction

```
node third_impl.js --lo=<lo> --hi=<hi> --stones=5 --legal=<legal> \
  --row=<row> --cap=<cap>
```
with (row, lo:hi, legal, cap): (3294, 1154328879490400290:0, 100,
40000000), (3333, 1189231776602522624:64, 87, 40000000), (3310,
1154346471676444704:0, 91, 40000000 then 60000000), (3326,
1189236174649032704:64, 99, 40000000). The full battery logic is
`scripts/indefesc_third_1155z.sh`.

## Epistemic state

- The 40M/60M third caps are OUTSIDE the pinned 15M/30M lane
  protocol; this is the b41 third-cap escalation extension applied
  to lane-residue rows. The chain-owner may reject escalated thirds
  as two-impl evidence; the lane's own 15M/30M raws are unchanged.
- Verdicts are NOT consumed; all rows remain adoption-pending
  scratch; result=1/2 is a per-row engine result, not a board
  verdict. No WIN/LOSS claims are made.
- **The 11x11 empty board remains UNKNOWN.**
- check.py/build.py not run (no repo checkout; standing disclosure).
