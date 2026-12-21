# r5964 third-60M battery -- CLOSED kit (2026-12-09)

Class **14170** (178th lane), row `r5964`; dupkey partner `r5853`
(class 14165, 176th lane) shares the key
`1152921504606847008:68719542274` (legal 104), so this decisive pair
closes the key's third side for **both rows**.

## Result

- third: **LOSS(2) @ 33,381,208 @ 60M cap**, A/B pair node-identical
  (walls 453.24 / 432.90 s), clean, quads=95670,
  ttOverwrites=29,186,904, memoPower=22
- gate (14170 lane, reference): **LOSS(2) @ 28,217,209 @ 30M**, 4/4
  node-exact (first measured 11:09:08Z)
- two-impl agreement: gate LOSS(2) == third LOSS(2) (third/gate node
  ratio 1.183, family-consistent)

## Prereg, reverse prereg and disclosure

- Prereg `research/log/2026-12-09-n11-r5964-third60m-battery-prereg-1119z.md`
  (commit `a3f1dac6`, pushed **2026-12-09T11:17:18Z**) strictly
  BEFORE the first launch (gen-1 START 11:17:32Z). Prediction:
  LOSS(2) pair-identical at 60M if decisive; held exactly.
- **Gen-1 kill (disclosed)**: gen-1 ran the nice-19 script version
  and was killed by the ~11:22Z environment reset with ZERO output
  (no verdict lines). The corrected nice-free script was pushed
  (commit `b5f22cac`, 11:24:59Z, erratum) BEFORE the gen-2 relaunch
  (START 11:25:04Z). The published log carries both START lines
  honestly; only gen-2 produced output.
- Verify script published BEFORE completion (commit `f8520e2f`,
  11:29Z), script-first policy.
- Reverse prereg `41902921` (11:16Z, before the 14165 driver reaches
  r5853) predicts r5853 reproduces r5964's in-lane values byte-exact;
  machine-check script published (commit `f181dcc5`). r5853's own
  closure additionally requires that check; this battery does not
  bypass it.

## Layout

- `input/` — `r5964.input.csv` (target row)
- `output/` — battery log (2 START generations, disclosed), third
  A/B raws + benign stderr sidecars (UNDICI env-proxy warning only)
- `scripts/` — `third60m_r5964.sh` (exact corrected driver script),
  `third_impl.js` (fleet pin `08ea958f...`)
- `MANIFEST-sha256` — pins every kit file byte-exact
- `verify-r5964-60m.py` — independent full verification (V1-V7);
  run twice, outputs byte-identical (`output/verify-output.txt`,
  `output/verify-output-run2.txt`)

## Status

- r5964: **closed LOSS(2)** at 60M, two-impl. r5853: third side
  closed by this kit (same key); gate reproduction check pending per
  reverse prereg 41902921 when the 14165 driver reaches the row.
- 11x11 empty board: **UNKNOWN**. Verdicts NOT consumed; WIN/LOSS
  adjudication chain-owner only.
