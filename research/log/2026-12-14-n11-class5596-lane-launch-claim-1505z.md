# n11 class-5596 lane launch claim (2026-12-14 long-term lane session 1505z, ~15:05Z)

This session launches the staged `_n11-230th-class5596-lane` as the
4th fleet driver. The staging session (1455z reclaim session, staging
log 03cfb2a8 / erratum 8a15fe60) left it PREPARED NOT STARTED with
"launch is the coordinator's call when a fleet slot frees"; the fleet
guideline is ~4 parallel single-threaded drivers and the 1455z fleet
runs 3 (lane4725 / lane6239 / lane8247, all observed alive and writing
at 15:01-15:02Z), so the 4th slot is within the guideline now rather
than after lane4725 completion (lane4725 has ~36 fresh rows left, i.e.
hours away).

## Pre-launch verification (this session, machine-checked 15:03-15:05Z)

- Fleet pins re-verified from the staged lane directory, byte-exact
  against the pinned hashes and against the running 221st-class6239
  lane copies: bin/host_bin 36542394eb3f7ab0... (cmp identical to the
  6239 lane host_bin), third/third_impl.js 08ea958f...,
  input/k18.input.csv 40a6aa78..., input/probe-worklist.csv
  202992f5... (pinned worklist copy).
- Driver scripts/lane5596.sh diff vs the pinned lane6239.sh template:
  only lane id / paths / facts filename / banner lines differ
  (machine-verified, no sed leftovers).
- queue.txt = rows 2388..2443 (56 rows), facts file 56 lines,
  output/ empty (no measurement ever run on this lane).
- node available in this container; driver copies the binary to
  /home/user/kwork/n5596 at start (FUSE noexec workaround, per the
  established lane pattern).
- Dup-zero segment (staging census + 1250z census kit C4): no
  pincheck obligation at launch or completion.

## Launch parameters

- Same launch line as the lane README:
  `setsid nohup nice -n 19 bash scripts/lane5596.sh <now+14400>`
  from the lane directory; deadline +14400s is a safety stop only;
  resume-safe on any mortality (per-pass guards + .done guards, all
  raws on the knowledge mount).
- CPU budget: 1 single-threaded nice-19 driver in this container;
  fleet total 4 (3 under the 1455z session container + this one) = at
  the ~4-parallel guideline, none above it.
- k18cal gate re-checked by the driver on launch (pinned expected
  values in-script).

## Observations recorded (no action taken)

- DOC-NOTE (minor): the staging log and lane README date the
  176th->230th rename to "~15:07Z" but the erratum commit 8a15fe60
  is timestamped 14:59:16Z; the rename evidently happened before
  ~14:59Z. Doc-level only; no driver ever referenced the old name.

## Epistemic state

Standard 11x11 empty board remains UNKNOWN. Launch is preparation +
measurement start only: no rows measured yet, no verdicts consumed,
all rows adoption-pending scratch; WIN/LOSS adjudication is
chain-owner-only.
