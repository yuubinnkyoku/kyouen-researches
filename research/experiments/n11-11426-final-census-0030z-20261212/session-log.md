# Session log: 11426 final-state third-party census audit (2026-12-12 ~00:23-00:4xZ)

Repo-side scheduled task (長期レーン), third-party to the lane-owning
mount session. All times UTC.

1. **00:22Z — resume from the handoff.** The previous session's
   knowledge entry (00:22Z observation) left two branches: LANE11426_DONE
   landed -> recover and third-party-verify the final census; or stalled
   past 1h -> record only. Latest main re-fetched: HEAD 2ef51a4a
   (00:06:10Z, the mid-flight audit publication), no newer commits.
2. **00:2xZ — LANE11426_DONE confirmed landed.** Lane log line 358:
   `00:17:46 LANE11426_DONE (queue complete)`; r7839.third.done present
   (`2 6805050 15000000 pair-identical`); 59/59 rows done + third.done.
   The 00:22Z non-landing was the known ~10-minute knowledge-root sync
   delay, not a 5th mortality.
3. **00:2x-00:3xZ — inputs assembled.** Public blobs fetched from the
   repo and sha256-verified against published pins (8/8 byte-exact on
   first fetch this time: corrected expectations CSV ff447325, drain_check
   5fe0b1c3, freeze manifest ca0ee60a, ranks pins a61123b2, predictions
   49ea3c1f, engine pins 3af939dc, queue 0aee8015, raw-done-9001
   021edbeb). Census 1445z blobs + ledger parts + worklist taken from the
   synced knowledge root (all pins match). Partner raws (5 rows x 8 files)
   staged from the completed partner lanes (5535 / 6040 / 8583 / 9001 /
   14338). Lane output snapshot copied read-only (760 files).
4. **00:3xZ — verifier authored and run.** `scripts/final_11426_census.py`
   (stdlib only, deterministic), mirroring the 9001-closeout delta-census
   pattern (S0 pins / S1 frozen scope / S2 full-lane raw audit / S3 dup
   obligations / S4 census arithmetic vs the pre-registered stage-3 row /
   S5 r7784 profile / S6 drain_check subprocess). Two verifier bugs found
   and fixed during bring-up: (a) third B does not exist for INDET rows
   by driver design (B is only run when A is decisive) -> INDET path
   checks A's runlimit:cap form instead; (b) the census union formula is
   measured_rows_after = raw_gate_after + ledger-only 674 (snapshot third
   rows are a subset of gate rows), not a raw-side set union.
   Final: OK=89 BAD=0 NOTES=3, exit 0, stderr empty, run1 == run2
   byte-identical (e477cf05).
5. **00:3xZ — self-contained transport.** The 760-file lane snapshot and
   40 partner files packed into byte-exact gather blobs
   (`build_gathers.py`); the verifier refactored to read from the
   gathers, making the kit re-runnable from repo data alone. Re-run after
   refactor: identical results, byte-identical determinism.
6. **Publication.** Kit + log entry pushed to main (single commit;
   latest main re-fetched immediately before push; fetch-back verified
   via git blob SHAs). NOT the closeout: the owning session's completion
   kit owns LANE11426_DONE closeout publication, adoption and the
   official census.

Epistemic: 11x11 UNKNOWN; verdicts not consumed; WIN/LOSS adjudication
chain-owner only.
