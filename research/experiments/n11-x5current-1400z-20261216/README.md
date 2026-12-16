# n11 X5 current snapshot (1400z, 2026-12-16)

Session instance: started 13:32Z (parallel with the 1330z instance that
published the gateesc xcheck kit); kit labelled 1400z (publication window) to
avoid directory collision. Fresh whole-mount walk at **13:52Z** (6,882 marker
lines, sha256 f9fd4d88…), diffed against the published 1240z walk (12:33Z
state, sha256 c0de406c…, fetched from main and re-verified this session).

Derivation logic: published `x5current_1240z.py` (1155z session) with
path-only diffs (walk filenames, PREV walk, summary string, session label) —
`scripts/x5current_1400z.py` sha256 b4569714….

## Result: X5CURRENT1400Z_OK checks=28 BAD=0 — 3 runs byte-identical (9874924c…)

**Forward-side open set UNCHANGED at 4 qualifying groups / 0 exclusions:**

| far row | class | partner | same-cap pin |
|---------|-------|---------|--------------|
| r4772 | 12914 | r3073 | 15M (gate 2 @2,846,165 / third pair 2 @3,234,635) |
| r11063 | 6475 | r3064 | 15M (gate 2 @2,073,229 / third 2 @2,331,248) |
| r12981 | 7305 | r3065 | 15M (gate 2 @3,180,906 / third 2 @3,668,036) |
| r17433 | 9435 | r3067 | 15M (gate 2 @3,184,828 / third 2 @3,637,048) |

(all four born from 10237 lane rows r3060..r3076; partner pins from the
published 1240z kit.)

**Key negative observation**: despite **+97 new markers** since the 12:33Z
walk (all attributed: 8247 lane +27, 6239 +18, 4725 +18, 10237 +16, 8816 +16,
gateesc bank +2; **0 gone, 0 unattributed**), **no new forward-side obligation
was born** — the new completions of the five resumed lanes did not create any
new dup-group far rows. The open set is stable at 4; the only events that can
change it are future first measurements (r1717 mechanism) or measurement of
the 4 far rows themselves.

Structural invariants all hold: worklist pin 202992f5… (63,758 rows), 3,597
dup groups, r634/r2026 groups closed, r26286 measured. Variant marker list
now includes r3310/r3326 gate.esc.done (1250z battery bank) alongside the
third esc.done variants.

## Fleet state at walk time (13:52Z, read-only observation)

8247 (222nd) r2604 in progress; 8816 (184th) r2636 third done 13:39Z; 10237
(223rd) r3085 done 13:32Z, silent after 13:32:50Z (resume-2 claimed by
another session, c5f469ba 13:56:48Z); 4725 (175th) r2378 gate 13:37Z; 6239
(221st) r2483 third 13:38Z.

## Reproduction

Stage `evidence/walk-index-1352z.txt` (and optionally the published 1240z
walk as `walk-index-1240z.txt` for the D-diff layer) next to
`scripts/x5current_1400z.py`; run it 3x. Output: `SUMMARY X5CURRENT1400Z_OK
checks=28 BAD=0`, byte-identical across runs (walk-index is a frozen snapshot,
so reruns are deterministic).

## Epistemic state

11x11 empty board UNKNOWN (unchanged). Verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is chain-owner-only. The
4 far rows carry same-cap 15M qualifying reproduction obligations for any
future first measurement. check.py/build.py not run (no repo checkout;
convention disclosed). PC unreachable (scheduled task run; mount used
read-only).
