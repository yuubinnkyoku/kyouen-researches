# r5840 third-60M battery -- CLOSED kit (2026-12-09)

Class **14165** (176th lane), row `r5840`. Two-impl-open row
(gate-decided LOSS(2), third INDET at 30M). This battery resolves it:
**two-impl LOSS(2) closure**.

## Result

- third: **LOSS(2) @ 36,023,868 @ 60M cap**, A/B pair node-identical
  (walls 455.92 / 326.50 s), clean, quads=95670,
  ttOverwrites=31,829,564, memoPower=22
- gate (14165 lane, reference): **LOSS(2) @ 29,642,973 @ 30M**, 4/4
  node-exact (decided 11:39:42Z)
- two-impl agreement: gate LOSS(2) == third LOSS(2) (third/gate node
  ratio 1.214, family-consistent)
- key `1152921504606847008:65542`, legal 110, unique in the pinned
  worklist (no dup partner)

## Prereg and disclosure

- Prereg `research/log/2026-12-09-n11-r5840-third60m-battery-prereg-1150z.md`
  (commit `4737b735`, pushed **2026-12-09T11:48:42Z**) strictly
  BEFORE launch (START 11:48:45Z). Prediction: LOSS(2) pair-identical
  at 60M if decisive; held exactly.
- Verify script published BEFORE completion (commit `92509d78`),
  script-first policy.
- One complete generation (pid 2104); no kills, no resets during
  the run. No nice (1-core cgroup constraint, erratum b5f22cac).
  4th concurrent heavy process at launch (disclosed in the prereg);
  each process got ~25% of the single core.

## Layout

- `input/` — `r5840.input.csv` (target row)
- `output/` — battery log (one complete generation), third A/B raws
  + benign stderr sidecars (UNDICI env-proxy warning only)
- `scripts/` — `third60m_r5840.sh` (exact driver script),
  `third_impl.js` (fleet pin `08ea958f...`)
- `MANIFEST-sha256` — pins every kit file byte-exact
- `verify-r5840-60m.py` — independent full verification (V1-V7);
  run twice, outputs byte-identical (`output/verify-output.txt`,
  `output/verify-output-run2.txt`)

## Status

- r5840: **closed LOSS(2)** at 60M, two-impl.
- 11x11 empty board: **UNKNOWN**. Verdicts NOT consumed; WIN/LOSS
  adjudication chain-owner only.
