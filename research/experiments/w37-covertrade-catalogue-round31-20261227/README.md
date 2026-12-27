# covertrade-catalogue-round31 (task-147; scratch only)

Explicit **ordinary incidence-trade catalogue** from differences of the tracked
literal `known10080` B-fixed 2-covers of W(3,7).  One witness `(s,t)` is given
for each of the **69 nonzero overlap values** of K3522 / round26.  This is an
explicit representative catalogue of already-counted pair differences, not a
new orbit/cover/trade-family discovery.  No tracked edits, no commits.

## Headline numbers

| quantity | value |
|---|---:|
| known masks re-parsed from tracked `orbit_closure.json` | 10080 distinct, size 100, loads `{2:400}`, all B-fixed |
| unordered distinct pairs re-enumerated | 50,798,160 = C(10080,2) |
| overlap histogram | matches tracked round26 `histogram.txt` exactly; nonzero 1..76 except 66,69,70,71,73,74,75 (69 values) |
| explicit witnesses | **69** = one lexicographically first pair per nonzero overlap, 69 distinct endpoints |
| trade volume `a = |P| = |N| = 100-overlap` | 24..99 on the available levels |
| volumes present | 24, 28, 32, 33, 35..99 (69 values) |
| volumes missing in 24..99 | 25,26,27,29,30,31,34 (their overlaps 75,74,73,71,70,69,66 have count 0) |
| overlap 1 → volume 99 | pair `(9,2251)`, 2688 pairs |
| overlap 76 → volume 24 | pair `(0,2)`, 5712 pairs |
| overlap ≤65 → volume ≥35 | **65 overlap values / 65 volume values, 50,776,152 pairs = 99.9566756%** of all pairs |
| overlap >65 (volumes ≤34) | 4 values (67,68,72,76), 22,008 pairs = 0.0433244% |
| all-support support graph connected | **69/69** single component of `2a` lines |
| cross-sign incidence graph connected | **69/69** single component of `2a` lines |
| B-stable `s`, `t`, `P`, `N` | **69/69** |
| `common.verify` equal-incidence/disjoint trade certificate | **69/69 ok** |
| partial-spread witnesses (both sides pairwise skew, `m2=0`) | **2**: volumes **32** (overlap68, pairs1512) and **24** (overlap76, pairs5712) |
| nonpartial/general witnesses (`m2>0`) | **67**: volumes 28,33,35..99 |
| exact coincidence with tracked explicit a24/a25/a28 sides | **0** among the selected witnesses |

## Files

| file | role |
|---|---|
| `witnesses.tsv` | flat 69-row catalogue: overlap, volume, pair_count, endpoints, P/N hex masks and lists, SHA-256 hashes, load histogram, partial/general class, internal/cross/total intersection counts, connectivity, gamma degree histograms, checks |
| `witnesses.json` | same 69 witnesses structured, with full conventions, input hashes, `common.verify` fields and per-witness checks |
| `results.json` | complete machine-readable summary: asset checks, full overlap/volume histogram, counts, classification, known-trade comparison, timings, witnesses |
| `verification.json` | independent re-verification verdict, checks, library versions and SHA-256 of the three main output files |
| `build_catalogue.py` | generator: canonical geometry/common verification, full float32 Gram overlap census, lex-first witness selection, per-witness certificates, writes the three deliverables |
| `verify_witnesses.py` | independent clean-room re-verifier: rebuilds geometry via `wplane.build(7)`, cross-checks quotient/common and tracked `N/H`, recomputes incidence and every pairwise line intersection manually, uses NetworkX for both connectivity graphs, recomputes all hashes, checks TSV↔JSON sync, writes `verification.json` only |
| `build.log`, `verify.log` | stdout of the final runs |
| `REPORT.md` | narrative result, definitions, proof/validation evidence, compact 69-row table, coincidences, limits |

Total directory size < 0.7 MB (well below 100 MB).

## Witness convention

* Lines are 0..399 in tracked canonical `quotient.geometry(7)` order; tracked
  `N.npy`/`H.npy` are verified identical to canonical incidence/intersection.
* A mask has bit `l` = line `l`; `mask_hex` is the tracked 100-lowercase-hex
  integer representation (same format as `orbit_closure.json["mask_hex"]`).
* For overlap `c = |s∩t|`, the signed difference `d=t-s` is represented by
  **`P = t\s` (plus side)** and **`N = s\t` (minus side)**.  Both lists are
  ascending line indices; both are disjoint subsets of the literal covers
  `t` and `s`; each has `a=100-c` distinct lines.
* For each nonzero overlap the chosen witness is the **lexicographically first**
  unordered pair `(s_index,t_index)` with `s_index<t_index` attaining it in a
  full scan of all 50,798,160 pairs.
* Hashes:
  * `mask_sha256 = SHA256(mask.to_bytes(50,"little"))` for the 400-bit mask;
  * `lines_sha256 = SHA256(ascii(" ".join(str(l) for l in ascending_lines)))`
    with no trailing space/newline;
  * `PN_binary_sha256 = SHA256(P_little_endian_50bytes || N_little_endian_50bytes)`.

## Reproduce (from repository root)

```powershell
python scratch/covertrade-catalogue-round31/build_catalogue.py
python scratch/covertrade-catalogue-round31/verify_witnesses.py
```

Final run: build 13.7 s, independent verify 15.5 s (Python 3.12.13, NumPy
2.5.1, NetworkX 3.7).  `results.json` contains a UTC generation timestamp, so a
rerun changes its file hash; rerun the verifier afterwards to refresh
`verification.json`.  All other witness data/hashes are deterministic.

Read `REPORT.md` for the mathematics, validation route and limits.
