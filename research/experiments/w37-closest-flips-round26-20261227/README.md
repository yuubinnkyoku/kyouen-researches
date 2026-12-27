# closest-flips-round26 (scratch only; no tracked edits, no commits)

Round26 task-122: closest-pair component flips among the tracked B-fixed known 10080 2-covers of W(3,7).

## Headline

**Exhaustive negative for this direction.** All `C(10080,2) = 50,798,160` unordered pairs of distinct
known10080 masks were enumerated with C++ bitsets and their signed difference `d = t - s` was decomposed
under line-incidence connectivity. **Every pair has a single connected component** (the whole support),
under both:

1. the all-support intersection graph (any two support lines sharing a point are adjacent), and
2. the finer cross-sign intersection graph (only opposite-sign support lines sharing a point are adjacent).

Because `s,t` are B-fixed, the unique component is automatically B-stable; flipping it gives
`s XOR supp(d) = t` (from `s`) or `s` (from `t`), both literal known10080 covers. There are **zero
non-B-stable components and zero non-known candidate covers produced**. `spwalk` was therefore not
needed (it was compiled from tracked `spwalk.c` and the tracked transvection table hash matched).
No new cover, no new orbit, no walk-resistant candidate.

## Exact counts

| quantity | value |
|---|---|
| known masks (tracked `orbit_closure.json["mask_hex"]`, verified equals `S_known.npy`) | 10080 distinct, size100, loads `{2:400}`, all B-fixed |
| unordered distinct pairs | 50,798,160 = `C(10080,2)` |
| pairs scanned, all-support `fastdecomp` | 50,798,160 |
| connected / disconnected, all-support | **50,798,160 / 0** |
| non-B-stable pairs / components, all-support | **0 / 0** |
| pairs scanned, cross-sign `fastcross` | 50,798,160 |
| connected / disconnected, cross-sign | **50,798,160 / 0** |
| non-B-stable pairs / components, cross-sign | **0 / 0** |
| candidate flips emitted | **0** |
| max overlap (closest pairs), min symmetric difference | **76**, distance 48 (`a = 100-overlap = 24`) |
| unordered pairs at overlap 76 | 5712 |
| min overlap / max symmetric difference | 1 / 198 (`a=99`) |

Overlap levels with nonzero pair counts are 1..76 except 66,69,70,71,73,74,75 (zero pairs); the complete
distribution is in [histogram.txt](histogram.txt) (top: 76:5712, 72:12096, 68:1512, 67:2688, 65:1344,
64:10080, 63:2688, 62:2688, 61:2688, 60:22512, ...). Support size is always `2*(100-overlap)` and the
single component has that full size.

## Why connected implies no component flip

Let `d = t - s` be `+1` on `P=t\\s` and `-1` on `M=s\\t`, zero elsewhere. Since both `s,t` are 2-covers,
`N d = 0`, i.e. at every point the number of incident plus lines equals the number of incident minus lines.

* All-support graph: at a point, all incident support lines are pairwise adjacent, so each point's support
  lines lie in one component. Hence every component `C` satisfies `N d_C = 0` (balanced signed trade).
* Cross-sign graph: at a point with any support line, there is at least one line of each sign, and every
  plus line is adjacent to every minus line through that point. Again all incident support lines lie in one
  component, so each cross-sign component is also balanced.

If the graph is connected, `C = supp(d)` is the only nonempty component (and the only union of components
is empty or full). Flipping `d_C = d` from `s` replaces `M` by `P`, giving exactly `t`; flipping from `t`
gives `s`. Also `d` is B-invariant (s,t are B-fixed, `line_perm_B` is an involution), and B preserves signs.
A connected support is mapped to itself, hence `d_C` is B-stable and every such flip is B-fixed.
No nontrivial component choice exists for any known pair.

## Evidence / verification

* `pairs.cpp` -> `pairs.exe`: overlap histogram and nearest-pair dump; total pair count matches `C(10080,2)`.
* `fastdecomp.cpp` -> `fastdecomp.exe`: all-support bitset BFS decomposition. Outputs [fast_ge45.txt](fast_ge45.txt),
  [fast_lt45.txt](fast_lt45.txt); all-support total=50,798,160, connected=50,798,160, disconnected=0,
  nonstable_pairs=0, nonstable_comps=0. (Runtime 1.56 s for overlaps >=45, 31.61 s for overlaps <=44.)
* `fastcross.cpp` -> `fastcross.exe`: same scan with opposite-sign-only adjacency. Outputs
  [cross_ge45.txt](cross_ge45.txt), [cross_lt45.txt](cross_lt45.txt); same totals, all connected.
* Earlier independent `analyze.exe` (uint8 BFS, fixed arrays) for overlaps >=45 gave the same result:
  every pair one stable component (signatures `48S`, `56S`, ..., `198S`; files `ov*_summary.txt`).
* `verify.py`: separate Python integer-bitset implementation on `S_known.npy`/`H.npy`/`N.npy`:
  - 400 uniform random distinct pairs: both graphs connected;
  - 60 targeted low-overlap pairs (overlaps 1..8, including extremes): both connected;
  - all 5712 nearest overlap-76 pairs: both graphs connected, B-stable, flip==t, loads of flipped cover `{2:400}`.
* [nearest_ov76.tsv](nearest_ov76.tsv): all 5712 nearest pairs; [ov76_details.tsv](ov76_details.tsv) first30 with component stats.
* `build_assets.py`: builds `known10080.bin`, `H400.bin`, `N400.bin`, `line_perm_B.bin` and checks
  S_known/match/loads/B-fixedness. `spwalk.exe` compiled from tracked `src/spwalk.c`; transvection table
  tracked `w37-cegar-asym-round19-20261226/out/transvections.bin` SHA256
  `864964C94B0E574B616F2F30A38A2EFD46E6E2F4C83568874EBF8989300417B1` matches the documented expected hash.

## Limits / honest scope

* Result is exhaustive for pairs among the literal 10080 cited B-fixed masks, under both component
  definitions above. Sampling was only an independent sanity check; exhaustiveness is the C++ full scan.
* It does **not** rule out arbitrary conformal sub-trades inside a connected signed difference that are not
  unions of incidence components, nor non-B-fixed covers outside this B-fixed census. It says nothing about
  other cover families or m=4 covers.
* "Connected under cross-sign adjacency" is stronger than needed for the literal all-support proposal; both
  were checked and both are connected for every pair, so no adjacency-definition loophole yields a flip.

See [REPORT.md](REPORT.md), [results.json](results.json) for structured summary.
