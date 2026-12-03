# n11 r438-end chain increment kit - NINETIETH HOST (2026-12-03)

Read-only audit artifact. Publishes, for the first time as a single
machine-checkable file, **all 438 chain rows added by the lane hosts after
k314-end** (k315..k651, wl338..wl385, r386..r438), extracted from the 83
publication logs of the 51st..88th hosts, together with every published
checkpoint pin. Any host can now rebuild the r438-end chain cache
byte-exact from published bytes only, without fetching 16 MB graphs or
trusting any single host's local state.

11x11 empty board: **UNKNOWN**. Nothing in this kit adopts a verdict,
flips a class status, or claims a board outcome. All 438 rows are
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner. Node counts are df-pn bookkeeping, not distance.

## Files

- `scen/chain-r438-end-increment-rows.json` sha256
  `9d9beae34e07edb6070a5a58b6cb09793935bcea769906510bfc3915bb476d7d`
  (438 rows, trailing newline included). Format: array of
  `[label, [lo, hi, result, nodes]]` in ladder order; labels are the lane
  labels used by the publication logs (k315..k651 chain lane,
  wl338..wl385 class-5830 win lane, r386..r438 class-16131 lane).
  result: 1 = WIN, 2 = LOSS (chain encoding). k648/k649 are
  content-identical no-ops (they re-state the k489/k490 rows); the replay
  script verifies this instead of inserting.
- `scen/checkpoint-pins.json` sha256
  `27a0082e597afefb3e94627ad760dacf77d21e30d974a9bd96d79a99f4e8e0b4`
  (450 labels, trailing newline included). Format: `{"<label>-end":
  [["<sha256 or prefix>", "<source log filename>"], ...]}`. Every
  end-of-label state pin published in the 51st..88th host logs, with the
  log each pin value was extracted from.
- `reaudit/scripts/replay-r438-end-ninetieth.py` sha256
  `aee1aaaa8dcaa51df1a31f4c70fa8810c076298a43a766aafd92390a0f6ade91`.
  Self-contained replay (python3, stdlib only).

## Reproduction (run from the repo root)

```
python3 research/experiments/n11-r438-end-chain-increment-kit-ninetieth-host/reaudit/scripts/replay-r438-end-ninetieth.py
```

Inputs (all published repo files, pins asserted by the script):

1. k20 head cache `research/experiments/n11-k20-415108-15m-adoption-20261129/output/merged/merged-exact-s5-chain-plus-k20-415108-15m-20261129.cache` (sha256 `a6dfdd15...`, 6,928 rows),
2. the 55th-kit increment `research/experiments/n11-k314-end-refresh-worklist-fifty-fifth-host/scen/chain-k314-end-increment-rows.json` (294 rows, k21..k314),
3. this kit's 438-row increment.

Serialization rule (unchanged, 55th kit): file = header line + rows
sorted by (len(lo), lo, len(hi), hi), '\n'-joined, trailing newline;
row `s5verdict,{lo},{hi},5,{result},{nodes}`; chain key (lo, hi).

## Verified on this host (all from published bytes, one pass)

- k314-end `81bd431e9f74403fe8847dd038274678a7657e937ada4638d4e42b745cd03a26` (7,222 rows) byte-exact.
- r434-end `1ba11d8e2b8f8bdc531770b09ae9e6580bac2b6eb3c80bd2b1960e362035f876` (7,654 rows) byte-exact (matches the 87th-host audit anchor; 432 inserts past k314-end).
- **r438-end `ebc95cf639f5b5e60593657477df268c2fe8b273bcdd910f076880c2bdcef9e4` (7,658 rows) byte-exact**, identical to the 88th-host pin and the 87th-host second-log independent recomputation. 436 inserts + 2 verified no-ops past k314-end, zero conflicts.
- Insert positions of r435..r438 match the 88th-host log's published neighbours (r435 between `1153202979584606208,16640`/`,65792`; r436 between `,33554688`/`,536870916`; r437 between `,34896609280`/`1153202979584606209,536870912`; r438 between `,288`/`,8448`).
- **Checkpoint pin verification: 429 of 438 ladder labels carry at least one published pin; 429/429 matched, 0 FAIL.** 9 labels have no published pin (k648..k651, r429..r433; their host logs pinned only neighbouring labels).
- 33 labels carry additional pins that match no state; all are accounted for:
  - 24 = the known superseded hypothetical pins of the 69th-host second/third logs (k553..k576), whose corrected values are among the matched pins;
  - 8 = superseded hypothetical pins of the 82nd-host second log (r392..r399), superseded by the 81st/82nd convergence values;
  - 1 = `k578`: the 80th-host log contains `eebd2588` once alongside the correct `eebd6258` (digit transposition typo inside that single log; 10 other sources, including two occurrences in the same log, carry the correct value).

## Machine facts for the next hosts (derived from the rebuilt r438-end state)

- Worklist rows 439 `4035225266258182176:0` and 440 `10412885288434008064:128` (class 5687) are in the chain: LOSS, nodes 1,633,710 / 4,387,291 (exact match with the 87th audit and the 89th-host facts CSV).
- Worklist rows 441..445 (`4035225266123964449:0`, `1189513251579233280:128`, `4035225266123966496:0`, `1189513251579232768:128`, `4035225266128158752:0`) are absent from the r438-end state: the frontier is row 441, as the 88th/89th hosts published.
- Cross-class duplicates already in the chain (89th-host claim, independently confirmed here): row 451 key = wl348 `4035788216077385760:0` WIN 6,047,572; row 489 key = wl383 `3495356260792926208:128` WIN 2,715,037.
- class-16131 tally r386..r438, machine-derived from the 438 rows: **26 WIN / 27 LOSS** (53 rows), matching the 88th-host log. WIN rows: r386,r387,r389,r394,r398,r399,r400,r401,r402,r403,r405,r410,r411,r413,r414,r416,r420,r423,r424,r425,r426,r427,r435,r436,r437,r438.
- The r435..r438 keys are absent from the r434-end state (checked), consistent with the 87th-host second log's pre-measurement absence check.

## Provenance of the 438 rows

Extracted from the 51st..88th host publication logs (83 log files fetched
through the connector; the 87th-host second log added after its
publication). Format-aware extraction (annotated rows, tables, prose
blocks, slash lists, chain rows), each row carrying its source log(s);
the r392 nodes value uses the published correction 6,926,588 (81st-host
prose typo 6,926,584). Merged row set: zero conflicts across all sources.
