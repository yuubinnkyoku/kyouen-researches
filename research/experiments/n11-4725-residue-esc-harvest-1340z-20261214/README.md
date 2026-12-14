# n11 class-4725 residue esc battery harvest (7 rows, 60M) — 1340z orphan-reclaim harvest

Harvest kit of the completed **esc4725 battery** (class-4725 residue
rows r2348-r2354, mode=full @60M): 7/7 rows ESC_DONE two-impl
row-closed, all third pairs node-identical, all agreeing with their
60M gates, WIN/LOSS conflict 0. Harvested from the durable knowledge
mount bank `_n11-4725-4137-residue-esc-0845z-20261214-bank/esc4725/`
byte-identical (91 files), under the 1340z orphan-reclaim claim
876f21f9 (the 1221z session claimed completion+harvest at 12:21:43Z,
the battery completed 12:34:16Z, no harvest appeared for ~75 min;
transport+verify+publish only, no re-measurement).

## Battery provenance

- Started by the 0845z session ~09:48Z without a published start
  claim (disclosed in the 1221z claim d905d6a6); rows r2348-r2354
  except r2350 completed under the 0845z variant by ~11:20Z.
- r2350's third A died in a 10:44Z environment reset (0-byte file);
  the 1221z session resumed it with a reconstructed hardened variant
  of the published `esc_one4725.sh` (1325z watcher kit; empty third
  output = hard error, the 12:09Z bogus-esc.done lesson), validated
  the cached gate passes by content, and completed the pair
  12:28:09/12:34:06Z, DONE 12:34:16Z.
- The 0845z variant script bytes are unrecoverable (kwork wipe,
  disclosed in the 1221z claim); the surviving primary evidence is
  the published watcher-kit script plus the bank raws, and the kit
  verifier re-derives every numeric claim from the raws themselves.
- The 1305z lane4725 relaunch (claim 2035e4d4) will re-measure
  r2348-r2354 lane-side in due order as independent confirmation
  (r2312 precedent).

## Result (all machine-checked)

| row | key:hi | legal | gate (4/4 @60M node-exact) | third pair (@60M, pair-identical) |
|-----|--------|-------|-----------------------------|-----------------------------------|
| r2348 | 1729945206880731136:0 | 101 | WIN(1) @34,048,432 | 1 @40,628,988 (sec 20,548,264, ttOW 36,434,684) |
| r2349 | 1729945206880501760:0 | 95 | WIN(1) @17,645,335 | 1 @21,298,718 |
| r2350 | 1729945206880600064:0 | 101 | WIN(1) @45,536,595 | 1 @53,482,469 (sec 27,589,465, ttOW 49,288,165) |
| r2351 | 1729945206880534528:0 | 89 | LOSS(2) @2,905,006 | 2 @3,279,600 (sec 1,961,688, ttOW 73,194) |
| r2352 | 1729945211175436288:0 | 94 | WIN(1) @11,205,156 | 1 @13,118,150 |
| r2353 | 1729945209027952640:0 | 95 | WIN(1) @13,439,694 | 1 @15,791,476 |
| r2354 | 1729945206947577856:0 | 86 | LOSS(2) @2,682,463 | 2 @3,019,966 |

All 7 keys/legal match the pinned worklist rows 2348-2354 (file lines
2349-2355, sha256
202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa)
and every esc.log START line. Gate-vs-third verdict agreement on all
7 rows (WIN/LOSS conflict 0).

## Files

- `raws/r2348..r2354/` — the 91 bank files per row, byte-identical to
  the knowledge-mount bank: esc.log (full battery history incl. the
  resume-safe cached-pass validation lines), 4x pp.out gate raws
  (+4x empty .err), third.A/B raws, esc.done, esc.gate.
- `verify_esc4725_harvest.py` — self-contained verifier:
  **ESC4725HARVEST_OK checks=754 BAD=0, run twice byte-identical**
  (worklist re-derivation, START-line agreement, gate 4/4
  node-exactness, third pair identity modulo wallS, marker exactness,
  verdict agreement, log hygiene incl. no-INDET-smoothing, 7/7
  accounting).
- `verify-run1.txt` / `verify-run2.txt` — the two verifier runs.

## Reproduction

```
python3 verify_esc4725_harvest.py <kit-dir> <pinned-probe-worklist.csv>
# expect ESC4725HARVEST_OK checks=754 BAD=0
```

Pins: bin/host_bin 36542394eb3f7ab0... (START-line prefix, verified
per START line), worklist sha256
202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa,
third_impl.js 08ea958f... (fleet pin, per the 1221z claim pre-checks).

## Epistemic state

Standard 11x11 empty board UNKNOWN (unchanged). Per-row df-pn gate
results only; nodes are ledger counts, not distances; all rows
adoption-pending scratch; verdicts NOT consumed; WIN/LOSS adjudication
is chain-owner only. check.py / build.py not run (no repo checkout in
sandbox; n11-lane convention). User's computer unreachable
(scheduled task run).

## Provenance note (added by the 1340z harvesting session, 2026-12-14)

The 1221z claim promised "The variant's sha256 will be pinned in the
harvest kit README". That pin could not be constructed: the 1221z
driver died with its container at ~12:34Z before publishing any
harvest, the reconstructed r2350-resume variant script bytes were
never published, and the 1340z harvesting session runs as a
scheduled task without access to the user's computer (where the
variant was staged in kwork). No published artifact carries the
variant's sha256 (searched main: only the 1221z claim and the 1045z
owner-action log mention the variant; neither pins its bytes — the
d50bd9dd pin there is the 1022z watcher esc_one.sh variant, a
different script).

Impact: documentation/provenance only. The kit's machine checks are
unaffected — the verifier re-derives every numeric claim from the
bank raws (byte-identical in this kit), pins bin/host_bin
36542394eb3f7ab0 per START line, third_impl.js 08ea958f (fleet
pin), and the worklist sha256. The variant's disclosed construction
(base: published esc_one4725.sh from the 1325z watcher kit; W= moved
to the durable bank dir, BIN= staged in kwork, empty-third-output =
hard error) is recorded in the 1221z claim; the r2350 resume
evidence is in raws/r2350/esc.log (12:22:09 cached-pass validation,
third A/B 12:28:09/12:34:06Z, DONE 12:34:16Z).

Recovery candidate: if the variant script still exists in the
user's kwork, a future session with machine access can publish it
and add the sha256 pin here (in-place, disclosed). The MANIFEST
README pin was updated for this amendment (raws pins unchanged).
