# y23 universal proof: C12r deep blocks E/F/G (z=83..92) PASS + z=93 OOM ceiling confirmed (2026-12-26 22:16Z, long-lane)

## What was run
Three further C12r deep-grid extension blocks, same geometry as published runC12Block (x=23..120, R=0..x+z+24):
- Block E: z=83..85, engine makePackedCanonical(120,23,86,229) 13.64MiB packed.
- Block F: z=86..90, engine makePackedCanonical(120,23,91,234) 14.74miB packed.
- Block G: z=91..92, engine makePackedCanonical(120,23,93,236) 15.20MiB packed + single-token engine trimmed to VM=91 (0.48MiB).
- Attempted block z=93: MemoryLimitError at allocation (H alone 15.42MiB + single 0.50MiB = 16,693,467 bytes vs 16,777,216 cap). Sandbox ceiling for this engine family is now CONFIRMED at z=92.

## Results (all gates PASS)
- E: 53,067 pts bad 0 (per-z 17,591/17,689/17,787 = 7007+98*(z+25) exact), merge 17,160 bad 0, tail 294 bad 0, sum 38,133.
- F: 90,405 pts bad 0 (per-z 17,885..18,277 exact), merge 32,880 bad 0, tail 490 bad 0, sum 65,005.
- G: 36,848 pts bad 0 (per-z 18,375/18,473 exact), merge 14,720 bad 0, tail 196 bad 0, sum 26,537.
- C12r sandbox coverage total: z=0..92, 1,298,745 pts, all bad 0 (A/B/C from preflight + D/E/F/G from this session).

## Process notes (honest record)
- Block F first run self-gated on another hand-arithmetic slip in a gate constant (33,880 vs correct 32,880 merge count); the engine measurement was already exactly correct. Gate constants in the published verifier are arithmetic-derived.
- Per-block sums recorded for cross-run byte-identity checks.

## Status
- Remaining C12 (z=93..120) is native-machine-only. K1258 stays OBSERVED. 11x11 empty-board outcome: UNKNOWN.