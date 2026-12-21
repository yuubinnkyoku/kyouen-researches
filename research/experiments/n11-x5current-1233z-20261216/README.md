# n11 X5 current open-set re-derivation at the 12:36Z walk (1230z, 2026-12-16)

**Overlap disclosure**: the 1155z session published the same
headline finding first (`n11-x5current-1240z-20261216`, commits
04238b19/1087e74c, walk at 12:33Z, X5CURRENT1240Z_OK 28/0). This kit
was assembled independently (walk at 12:36Z, different code with
dynamic expectations and the 4-born + 2-unborn reconciliation
against the 10237 lane claim disclosure) and is retained as an
independent corroboration vantage per the 0840z/0855z precedent:
all shared facts agree (same 4 qualifying groups, same partner
pins, zero exclusions, same structural invariants). Non-overlapping
layers of this kit: the 3-minutes-later walk snapshot (+4 markers
vs their walk, attributed to the live 4725/6239 resumes) and the
explicit reconciliation of the 10237 lane's 6 disclosed forward dups
as 4 born + 2 unborn (partners r3093/r3101 beyond the frozen
frontier).

Fresh whole-mount marker walk (2026-12-16 ~12:36-12:38Z, this
session) and dynamic re-derivation of the post-b33 pin-horizon
forward-side obligation set, continuing the X5 closeout chain
(0419z unified xcheck -> 0840z X5-harvest addendum -> 0855z X5
corroboration -> 0910z x5_empty_closeout -> 1155z x5current-1240z).
Adapted from the published `x5_empty_closeout.py` (0910z session)
with DYNAMIC expectations: the 0930z baseline (open set EMPTY after
the r26286 battery) is re-derived, and new items born by
post-0930Z lane activity are enumerated and classified instead of
hardcoded.

## Result

**X5CURRENT1233Z_OK checks=15 BAD=0**, 3 runs byte-identical
(sha256 36d15f5e...), rc=0, stderr empty. Run logs:
`output/x5-run{1,2,3}.txt`; walk snapshot `output/walk-index-1233z.txt`
(7,378 lines: r-pattern 6,789 = std 3,485 + third 3,281 + esc 13 +
variant 10; non-r .done 589).

### Forward-side open set at 12:36Z: exactly 4 qualifying items, 0 exclusions

All four were BORN by the 223rd class-10237 lane (launched 11:05Z,
claim 2e2cc975) completing rows r3060..r3076 before its driver died
~11:50Z (frozen-audited by the 1200z kit). Each far row is an
unmeasured larger-id dup of a measured partner (r1717 mechanism) and
carries a same-cap 15M qualifying pin obligation:

| far row | class | partner | key | legal | gate pin @15M | third pin @15M |
|---------|-------|---------|-----|-------|---------------|-----------------|
| r11063 | 6475 | r3064 | 1152921504607444992:128 | 82 | 2 @2,073,229 | 2 @2,331,248 pair-identical |
| r12981 | 7305 | r3065 | 1152921779485351936:0 | 90 | 2 @3,180,906 | 2 @3,668,036 pair-identical |
| r17433 | 9435 | r3067 | 1152921504607444992:262144 | 92 | 2 @3,184,828 | 2 @3,637,048 pair-identical |
| r4772 | 12914 | r3073 | 1152921504607445024:0 | 78 | 2 @2,846,165 | 2 @3,234,635 pair-identical |

Reconciliation with the 10237 lane's own claim disclosure (6 forward
dups): 4 born (partners measured) + 2 unborn (r3093=r63237,
r3101=r18018; partners beyond the frozen frontier r3077, unmeasured
at walk time -> no obligation yet). Exact match, no other open
items, no baseline regression: r634 group, r2026 group and the
r3293/r26286 pair all remain closed (both sides measured).

## Notes

- The walk is a snapshot; the 4725/6239 lanes (resumed 12:06Z /
  12:18Z by the 1200z session) and any future 8816/10237/8247
  resumes can birth further items (the 8816 lane's disclosed forward
  dups r2651=r5494 / r2667=r12397 and the 10237 lane's r3093/r3101
  pairs are the known pending ones). The open set must be
  re-derived each session.
- Partner caps are derived from mount raws via walk paths (gate
  pp1.out presence + third.done status), the same lane-certified
  rule as the published X5 scripts.

## Reproduction

```
python3 scripts/x5_current_1233z.py     # against the knowledge mount
```

Deterministic given the frozen walk snapshot and the (stable,
driver-dead) partner raws: 3 runs byte-identical.

## Epistemic state

Standard 11x11 empty board UNKNOWN. All rows adoption-pending
scratch; verdicts NOT consumed; WIN/LOSS adjudication is
chain-owner only; result=1/2 is a per-row df-pn engine result, not a
board verdict; nodes are ledger counts, not distances. check.py /
build.py not run (no repo checkout; n11-lane convention). Scheduled
task; user's computer not reachable.

Session: 1230z long-term lane.
