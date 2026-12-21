# n11-pinhz-b34-pp2regen-xcheck-0132z-20261216

- lane: 長期レーン 0132z session (2026-12-16, autonomous run)
- target: b34 reclaim kit `research/experiments/n11-pinhorizon34-side-2345z-20261216/` (published on main)
- relation to prior xchecks:
  - 0215z published `n11-pinhz-b34-xcheck-0215z-20261216` (609 checks, current-state). This kit independently reproduces its X0-X4 layers and adds two things 0215z did not have: a **point-in-time post-b33 X5** (0215z's X5 was current-state, i.e. post-b34/b35/30M) and **X6, an independent regeneration measurement of the disclosed r61005 pp2 file-loss event**.
  - 30M side xcheck kit published by 08136158/ed1f15f7/d0d33166/c22af88e (818 checks) already third-party-verified the 30M claim rows; this kit does not re-verify 30M raws beyond the X5 partition check.

## Verdict

```
X0a 79 + X0b 55 + X0c 21 + X1 457 + X2 66 + X3X4 21 + X5 43 + X6 5
= 747 checks BAD=0 FINDINGS 0
```

The b34 reclaim kit is independently reproducible from its published contents plus the pinned fleet assets. No inconsistency with the published claims was found.

## Headline result: X6 (independent regeneration of the lost pp2)

The b34 session disclosed that r61005's pp2 out/err raws were lost after measurement (file-loss event; the kit's MANIFEST carries the sha256 and the verifier hard-errors on missing non-empty outputs, so the kit itself already refused to pass without them). 0215z's xcheck verified the *regenerated* raws' internal consistency but never re-measured independently. This session closed that gap:

- binary: pinned fleet `host_bin` sha256 `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb` (copied to a work dir; knowledge mount is noexec)
- input: the kit's own `input/r61005.input.csv`, keys verbatim from the pinned probe worklist (sha256 `202992f5...`, 63,759 lines)
- exact pass command from the published driver `measure_pinhz34.sh` (see `scripts/x6_regen_command.sh`):
  `nice -n 19 host_bin --n=11 --memo=22 --only=5 --exact-order=count --exact-replay=r61005.input.csv --exact-replay-budget=15000000`
- result: regenerated `output/x6/r61005.15000000.pp2.out` is **byte-identical** to both the published kit raw and the bank copy:
  sha256 `4c07f8ea361af856b81e8d89f0388f27d3ee37cf97ebfe060ab261d6f1805a9e`, wall_s=22 agrees, stderr empty, replay-done line present, gate fields 4-8 match partner r742's lane raws.
- runtime: 22.3 s single run, single core, nice 19.

This upgrades the r61005 pp2 evidence from "recovered file, internal consistency only" to "independently regenerated, byte-exact".

## Check layers

| layer | file | what it checks | checks |
|---|---|---|---|
| X0a | `output/x0a_manifest_vs_bank.log` | kit MANIFEST output entries (sha256) vs append-only bank, 79 files, no extra bank files | 79 |
| X0b | `output/x0b_published_blobs.log` | published non-empty outputs' git blob SHAs (get_file_contents prefix SHA) vs bank blob SHAs; 24 empty .err covered by X0a+verifier hard-error | 55 |
| X0c | `output/x0c_nonoutput_manifest.log` | published non-output files (README 1, input 18, scripts 2) vs MANIFEST | 21 |
| X1 | `output/x1_rerun{1,2,3}.log` + `.err` | verifier `verify_pinhz34.py` rerun 3x on an independent stage (bank 79 + freshly fetched non-output 22 = 101 files); all 3 stdout byte-identical `PINHZ34_OK checks=457 BAD=0`, all stderr empty | 457 |
| X2 | `output/x2_partner_b34.log` | 6 partner lanes' raws (r1037/r1011/r1600/r742/r1568/r1787) re-read: 4-pass consistency, third pair identity, kit gate/third node-exact vs partner, witness verbatim, done integrity | 66 |
| X3/X4 | `output/x3x4_claims.log` | fleet pins (host_bin, third_impl.js `08ea958ff59c3234...`), probe worklist pin + line verbatim + input.csv keys, claim-before-measure timestamps (d9f110ea 01:25:06Z < START 01:25:22Z; 536b151b 02:12:45Z < RECLAIM_START 02:13:23Z), 3 claim row sets pairwise disjoint | 21 |
| X5 | `output/x5_run.log` + `scripts/x5_rederive_postb33.py` | point-in-time post-b33 walk re-derivation (see below) | 43 |
| X6 | `output/x6_pp2_regen.log` + `output/x6/` + `scripts/x6_regen_command.sh` | independent pp2 regeneration, byte-exact | 5 |

## X5: point-in-time post-b33 re-derivation (complementary to 0215z's current-state X5)

`scripts/x5_rederive_postb33.py` rebuilds the open-group/far-row classification from a filesystem walk restricted to assets that existed at the post-b33 point in time, then checks the b34 selection against it:

- walk: 3,274 std `r*.done` + 3 r6687 variants = 3,277 done; third files 3,129; esc 13; open 26 groups / 30 far rows
- qualifying: 16 groups / 17 rows = 15M 9g/9r + 30M 7g/8r
- exclusions (10): cross-cap 8 {r740, r1020, r1033, r1632, r1749, r1768, r2037, r2055} + r634 gate-only + r2026 indef-third
- b34's 6 rows are exactly the top-6 cheapest qualifying 15M rows by partner gate nodes (11,138,285 / 11,337,927 / 11,526,355 / 11,566,423 / 11,579,026 / 11,598,999), keys and legal fields consistent, far classes UNSTAGED in all 6
- every 30M qualifying row costs more than every 15M qualifying row
- the three published claims (b34 6 rows + b35 3 rows + 30M 8 rows) partition the 17 qualifying rows exactly, pairwise disjoint

Note on the walk index: the raw walk listing (16,951 lines, 1.5 MB) is deliberately NOT part of this kit (size). It was produced with:

```
find /home/user/knowledge/kyouen-research/_n11* -maxdepth 4 \
  \( -name 'r*.done' -o -name 'r*.pp1.out' -o -name 'r*.third.A.*' -o -name 'r*.third.B.*' \) \
  | grep -v -e <b34 bank> -e <b35 bank> -e <30M bank> -e <b36 banks> -e <this xcheck dir>
```

(excluding the b34/b35/30M/b36 banks and this xcheck dir, which postdate the post-b33 point). The count and the exclusion list are asserted in `output/x5_run.log` (checks A-*, B-*).

## evidence/ (kit contents beyond logs)

- `evidence/local-bank-blobs.txt`: the append-only bank's 79 output files with git blob SHA and byte size (`path<TAB>blob-sha<TAB>size`), computed locally with `git hash-object`-equivalent. This is the bank side of X0b.
- `evidence/b34kit-nonoutput/`: the 22 non-output files of the published b34 kit exactly as fetched from main this session (README 1, MANIFEST 1, input 18, scripts 2). All 21 MANIFEST-listed files re-verified against the kit MANIFEST sha256 in this dir (checked=21 BAD=0). With the bank outputs (or the published kit's output dir on main), this makes X1 reproducible without re-fetching the kit: assemble a stage as `evidence/b34kit-nonoutput/` + 79 bank outputs and run `evidence/b34kit-nonoutput/scripts/verify_pinhz34.py <stage>`.

## Epistemic state (unchanged by this kit)

- 11x11 empty board: **UNKNOWN**. This kit verifies evidence infrastructure only; it consumes no verdicts and determines no WIN/LOSS.
- result=1/2 in raws are per-row df-pn gate results under the stated caps; they are not board verdicts.
- WIN/LOSS determination remains the chain-owner's privilege.
- check.py/build.py were not run in this session (no repo checkout on this runner; disclosed per lane convention).
- The user's PC was unreachable in this session (scheduled task without desktop app); nothing on it was read or changed.

## Reproduction sketch

1. Fetch the published b34 kit from main (101 files) and the append-only bank (79 outputs).
2. X0: compare MANIFEST sha256 vs bank; compare git blob SHAs (from get_file_contents prefix) vs bank blob SHAs.
3. X1: assemble an independent stage (bank outputs + fetched non-outputs), run `scripts/verify_pinhz34.py <stage>` 3x.
4. X2: re-read the 6 partner lane dirs' raws and diff against kit outputs.
5. X3/X4: pin the fleet binary, third_impl.js, probe worklist; recheck claim timestamps from commit author dates.
6. X5: run `scripts/x5_rederive_postb33.py` (walk command above).
7. X6: run `scripts/x6_regen_command.sh` with the kit's `input/r61005.input.csv`; compare sha256 against kit and bank.
