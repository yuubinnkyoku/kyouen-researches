# claim (0450z, 2026-12-22): class-6419 battery takeover-resume (rank 99, u60 band)

- Death evidence: the 0155z session's last 6419 publication was ck12 at
  03:56:44Z (41690caf, key 223087 LOSS(2) two-impl @15M; 16 done markers
  published, 0 WIN). Silence since then is ~60 minutes and the 0155z hourly
  slot ended long ago; the 0350z session already took over the same dead
  session's 6397 battery (e1f746dd, judged dead on the same silence). 6419
  is the designated next takeover candidate in the 0350z handoff.
- Claims listing re-checked at stake time (04:55Z): no other 6419 claim
  exists; no 0450z long-lane battery claim exists.
- Plan: re-stage the published kit n11-6419-battery-0155z-20261222 from
  main (13 kit files + 16 done markers + 2 k18cal raws, git-blob-sha
  byte-exact; the remaining per-key raws are re-fetched from main at
  closure time per the 6397 takeover convention), k18cal rr bracket, then
  resume measurement from the next unmeasured key in published priority
  order (done markers auto-skip).
- Lost in-flight at death: 213836 (heaviest key, legal=110, expected to
  need the 30M battery) and any other unmarked key are re-measured fresh;
  no unpublished result is trusted.
- Protocol unchanged: STOP_AT_WIN=1, maxpar=2 (within the ~4-parallel
  guideline; this host runs this battery alone). Per-key raws published at
  every key completion / small batch; a WIN child's raws published
  immediately at the stop marker before any supplementary measurement.
- Dual-driver avoidance: if a parallel session is found already measuring
  class 6419, this session yields immediately.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
