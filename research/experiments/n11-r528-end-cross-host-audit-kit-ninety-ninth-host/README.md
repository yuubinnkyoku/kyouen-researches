# n11 r528-end cross-host audit + coverage map r528end (99th host, 2026-12-04)

Audit-only host (no compiler, no direct network; GitHub via the
connector API only, all inputs fetched as published bytes). Four
verification passes over the 97th host's r528-end chain extension
kit (class-12643 rows 520..528, all LOSS(2), commit `870f1702`),
plus an updated segment coverage map and ready-to-run inputs for
the next measurement host.

Standard 11x11 empty board: **UNKNOWN**. Nothing in this kit
adopts a verdict, flips a class status, or claims a board
outcome. All rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner. Node counts are df-pn
bookkeeping, not distance or depth claims.

## 1. Unchanged cross-host replay (first outside the publishing host)

`replay-r528-end-ninetyseventh.py` (unchanged, from the 97th kit)
was run against inputs fetched via the connector API: the k20
head cache (290,436 B, sha256 `a6dfdd15...` verified before the
run), the 55th/90th/91st/94th/95th/97th increment and extension
row json files, the two 94th-host logs, and the full r528 kit
(95 files). Result: **ALL PINS MATCH**.

- k20 head -> k314-end -> r434/438/445/452/464/491/519-end all
  byte-exact (r519-end `a68681dc...`, 7,735 rows)
- r520-end `d7199b26...` (7,736) ... r528-end `cc44c7c6...`
  (7,744) all byte-exact, verdict 2, gate nodes as published
- facts CSV (492-703): 212 rows, in-chain 37 MATCH
- frontier 529 (`1188967893811856384:4` legal 88)
- remaining census 12643:16 / 13758:53 / 14103:53 / 16513:53

## 2. Raw-level consistency audit (`verify-r528-raws-ninetyninth.py`)

All checks from the published raw bytes, 0 failures:

- input manifest: 9 sha256 OK
- gate battery: 9 rows x 4 passes, 4/4 node-exact per row on
  (legal, is_or, budget, result, nodes); keys match the row keys;
  wall_s ranges match the results CSV
- third impl: 9 fresh pairs, node-identical inside each pair on
  every field except wall; reason clean on all 18 passes
- consolidated `gate-raws-520-528.txt` / `third-raws-520-528.txt`
  are exact multisets of the 36 / 18 individual raws
- results CSV: legal, budget, verdict, gate nodes, wall range,
  third nodes pair, third ttOv pair all MATCH the raws
- `scen/chain-r528-end-extension-rows.json`: 9 rows MATCH

## 3. Cross-host corroboration audit (`verify-r528-vs-premeasure-ninetyninth.py`)

The 97th kit claims its third pairs are node-identical to the
recovered concurrent-session premeasure pairs (dead session
2026-12-03 23:12, published in the r519-end kit). Verified
against `premeasure-12643-raws.txt` and
`premeasure-12643-492-529-recovered.csv`:

- premeasure A/B pairs 520..528: node-identical, clean
- r528 third pairs vs premeasure pairs: 9 rows x all fields
  (row, legal, legal2, result, nodes, ttHits, lo, hi, reason,
  tail incl. ttOverwrites) node-identical
- recovered CSV rows 520..528: verdict/nodes/ttHits/ttOverwrites
  MATCH the raws, pair_status pair-identical

So rows 520..528 are now **two-host, two-implementation
confirmed LOSS(2)** (root-impl gate 4/4 + third-impl pair x2
sessions), all in-chain and pinned.

## 4. Coverage map at r528end + next-battery inputs

`build-coverage-r528end-ninetyninth.py` cross-checks the r528end
facts CSV against the 98th host's r519end coverage map (184 rows,
static fields all agree) and moves rows 520..528 from
`premeasure_pair` to `gate_confirmed_loss_in_chain`. Also
verified: the r528end facts CSV equals the r519end facts CSV plus
exactly the 520..528 in-chain flag flips (all prior rows
unchanged, 212 rows).

Per-status at r528end (rows 520..703): 9 gate_confirmed_loss_in_chain,
3 gate_confirmed_win_unpinned (574/582/585), 101 premeasure_pair,
1 premeasure_single_pass (529), 70 none. Unpinned measured
verdicts: 91 LOSS + 14 WIN (the 14 WIN are 11 premeasure 14103
rows + the 3 gate-confirmed 13758 rows; all adoption-pending).

Outputs:

- `output/coverage-map-520-703-r528end.csv` (184 rows)
- `output/coverage-summary-r528end.json`
- `output/next-battery-inputs-529-544/` - exact-replay input
  CSVs for the frontier segment (529 re-pair + 530..544 fresh,
  16 rows, closes the class-12643 worklist segment) + sha256
  manifest, format identical to the 97th kit's `input/`
- `output/frontier-inputs-529-703.csv` - all 175 remaining rows
  (12643:16, 13758:53, 14103:53, 16513:53), one `target,...` line
  per row in the same format; split per row for fresh-cold gate
  passes (e.g. `split -l 1`)

Priority for the next measurement host (frontier order):
1. rows 529..544 (class 12643; 529 needs a re-pair, 530..544
   fresh) - closes the 12643 segment
2. class 13758: gate battery for the 50 premeasure-LOSS rows;
   574/582/585 gate-confirmed WIN (pins deferred until the
   ladder reaches them); 597 is the promotion candidate
   (15M INDET -> 30M clean 15,109,428, gate confirmation pending)
3. class 14103: 11 WIN candidates (608@30M largest third);
   648/650 have no premeasure
4. class 16513: 651..703 completely untouched

## Environment notes (honest bookkeeping)

- k18 calibration and gate/third binaries could NOT be re-run on
  this host (no compiler); this is a logs-only + raws-only audit.
- All bytes were fetched through the connector API text
  extraction; the k20 head cache sha256 was verified against the
  published pin before use, and every replay pin assertion is a
  byte-level sha256 comparison, so extraction fidelity is
  covered by the pins themselves.
- check.py/build.py not run (no knowledge items changed; no
  repo-wide checkout on this host; n11-lane convention).

11x11 UNKNOWN.
