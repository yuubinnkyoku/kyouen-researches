# r1449 third-60M battery -- CLOSED kit (2026-12-09)

Class **5160** (167th lane), row `r1449`. After the r1399 erratum
(b5f22cac: r1399 was already closed by the 224th kit baf9aa52),
r1449 was class 5160's **only two-impl-open row**. This battery
resolves it: **two-impl WIN(1) closure**, completing two-impl closure
for the entire class (55/55 rows).

## Result

- third: **WIN(1) @ 31,830,372 @ 60M cap**, A/B pair node-identical
  (walls 409.84 / 415.72 s), clean, quads=95670,
  ttOverwrites=27,636,068, memoPower=22
- gate (5160 lane, reference): **WIN(1) @ 26,964,405 @ 30M**, 4/4
  node-exact
- two-impl agreement: gate WIN(1) == third WIN(1)
- key `1747396724139229184:65536`, legal 102, unique in the pinned
  worklist (no dup partner)

## Prereg and disclosure

- Prereg/erratum `research/log/2026-12-09-n11-r1449-battery-erratum-r1399-already-closed-1126z.md`
  (commit `b5f22cac`, pushed **2026-12-09T11:24:59Z**) strictly
  BEFORE launch (START 11:25:02Z). Prediction: WIN(1) pair-identical
  at 60M if decisive; held exactly.
- Verify script published BEFORE completion (commit `f8520e2f`,
  11:29Z), script-first policy.
- Superseded battery disclosure: the 10:50Z r1399+r1449 battery
  (prereg 20480378) ran r1399 A for 29 min (nice-starved, 28.8s CPU,
  zero output) before the ~11:22Z env reset killed it; its r1399 side
  was redundant (224th kit) and its r1449 side never started. This
  battery is the r1449 row's first 60M attempt.
- Operational note (recorded in the erratum): this sandbox is
  cgroup-capped at 1 CPU core; the corrected script runs without
  `nice` so the battery shares the core fairly with the two lane
  drivers.

## Layout

- `input/` — `r1449.input.csv` (target row)
- `output/` — battery log (one complete generation, pid 353), third
  A/B raws + benign stderr sidecars (UNDICI env-proxy warning only)
- `scripts/` — `third60m_r1449.sh` (exact driver script),
  `third_impl.js` (fleet pin `08ea958f...`)
- `MANIFEST-sha256` — pins every kit file byte-exact
- `verify-r1449-60m.py` — independent full verification (V1-V7);
  run twice, outputs byte-identical (`output/verify-output.txt`,
  `output/verify-output-run2.txt`)

## Status

- r1449: **closed WIN(1)** at 60M, two-impl. Class 5160: 55/55 rows
  two-impl resolved (54 in-lane + r1399 via 224th kit + r1449 via
  this battery).
- 11x11 empty board: **UNKNOWN**. Verdicts NOT consumed; WIN/LOSS
  adjudication chain-owner only.
