# n11-x5current-1410z-xcheck-1400z-20261216

Kit: `n11-x5current-1410z-xcheck-1400z`
Author: 1400z session, 2026-12-16. Third-party xcheck of the 1410z x5current
kit (`research/experiments/n11-x5current-1410z-20261216/`, commits
461baf77/3af184e6, published by the 1305z long-lane session), which reported
the **NEW birth of forward obligation r63237 <- partner r3093** (class 10297 vs
10237, same-cap 15M) growing the open set from 4 to 5 qualifying.

This xcheck uses the mount-free layers only, plus one asset no other session
has: the 1400z session's own published walk-index at 13:52Z
(`n11-x5current-1400z-20261216/evidence/walk-index-1352z.txt`, 346,494 B,
sha256 f9fd4d88...), which serves as an independent earlier vantage for
bounding the birth.

## Verdict: PASS, no errata

1. **X0**: 4/4 files match the 1410z kit's own MANIFEST-sha256.
2. **Birth boundary (the substantive new claim)**: in the 13:52Z walk-index
   (byte-exact against its published pin), `r3093` and `r63237` have ZERO
   occurrences, and the 4 known partners (r3064/r3065/r3067/r3073 std .done)
   are all present. Therefore the r63237<-r3093 obligation is genuinely new,
   time-bounded to (13:52Z, 14:08:09Z], consistent with the 1410z kit's claim
   that r3093 was measured at 14:07:51Z. The two snapshots are time-consistent:
   1400z@13:52Z = 4 qualifying / 0 excluded; 1410z@14:10Z = 5 qualifying /
   0 excluded. Neither snapshot contradicts the other.
3. **Marker accounting**: 1410z walk total 6,915 = 3546+3344+13+12 (arithmetic
   OK); monotone growth +33 vs the 13:52Z walk (std +16, third +17, esc/variant
   +0), plausible with the observed lane progress (8247 lane DONE 14:01:59Z,
   10237 resume-2 crossing the r3077 frontier, 8816 at r2646).
4. **Variant breakdown**: the 1410z "6 rN.third.esc.done, 2 gate.esc, 4 other"
   matches the 1400z kit's published 13:52Z variant list exactly (5 unique
   third.esc paths with r2026.third.esc.done present in 2 dirs = 6;
   r3310+r3326 gate.esc = 2; r6687.hostbin60m x2 + r6687.60m + repro = 4).
5. **Semantics**: the open-set derivation in `x5_current_1410z.py` is
   line-consistent with the 1233z/1400z lineage (forward-side only, far id >
   partner id, partner = min done member, same-cap via gate∩third cap sets,
   indef-third excluded). Worklist pin 202992f5... and 3,597 dup groups are
   the same values this session independently re-hash-verified on the mount
   at 13:5xZ (X5CURRENT1400Z_OK).
6. **Not re-verified (disclosed)**: the newborn pin content of
   `r3093.third.done` ('2','2889750','15000000','pair-identical'), the
   worklist re-hash, and walk regeneration all require mount access; PC was
   unreachable this turn. The pin is internally consistent with the README's
   quoted lane raw (`third,3093,...,2,2889750,1760734,...`, A/B node-identical).

## Files
- `scripts/x5current_1410z_xcheck_1400z.sh` — reproduction (repo checkout).
- `output/x0-1410zkit.log` — X0 re-hash.
- `output/birth-boundary.log` — the 13:52Z vantage check with hashes.
- `output/consistency.log` — arithmetic, growth, variant, semantics checks.
- `evidence/partners-in-1352z-walk.txt` — the 8 partner marker lines
  (std + third) from the 13:52Z walk-index.

## Epistemic state (unchanged)
11x11 empty board: UNKNOWN. Verdicts NOT consumed; the 5 qualifying far rows
are reproducible-pin obligations (adoption-pending scratch), not adjudicated
results. check.py/build.py not run (no repo checkout; n11-lane convention).
