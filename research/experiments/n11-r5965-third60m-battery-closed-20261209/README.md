# r5965 third-60M battery -- CLOSED kit (2026-12-09)

Class **14170** (178th lane), row `r5965`. Two-impl-open row
(gate-decided WIN(1), third INDET at 30M). This battery resolves it:
**two-impl WIN(1) closure**.

## Result

- third: **WIN(1) @ 30,369,928 @ 60M cap**, A/B pair node-identical
  (walls 258.39 / 408.70 s), clean, quads=95670,
  ttOverwrites=26,175,624, memoPower=22
- gate (14170 lane, reference): **WIN(1) @ 25,162,746 @ 30M**, 4/4
  node-exact (decided 11:37:38Z)
- two-impl agreement: gate WIN(1) == third WIN(1)
- key `1152921504606847008:68736253954`, legal 104, unique in the
  pinned worklist (no dup partner)

## Prereg and disclosure

- Prereg `research/log/2026-12-09-n11-r5965-third60m-battery-prereg-1145z.md`
  (commit `8ffcb938`, pushed **2026-12-09T11:44:21Z**) strictly
  BEFORE launch (START 11:44:24Z). Prediction: WIN(1) pair-identical
  at 60M if decisive; held exactly.
- Verify script published BEFORE completion (commit `60021c5c`),
  script-first policy.
- One complete generation (pid 1661); no kills, no resets during
  the run. No nice (1-core cgroup constraint, erratum b5f22cac).

## Layout

- `input/` — `r5965.input.csv` (target row)
- `output/` — battery log (one complete generation), third A/B raws
  + benign stderr sidecars (UNDICI env-proxy warning only)
- `scripts/` — `third60m_r5965.sh` (exact driver script),
  `third_impl.js` (fleet pin `08ea958f...`)
- `MANIFEST-sha256` — pins every kit file byte-exact
- `verify-r5965-60m.py` — independent full verification (V1-V7);
  run twice, outputs byte-identical (`output/verify-output.txt`,
  `output/verify-output-run2.txt`)

## Status

- r5965: **closed WIN(1)** at 60M, two-impl.
- 11x11 empty board: **UNKNOWN**. Verdicts NOT consumed; WIN/LOSS
  adjudication chain-owner only.
