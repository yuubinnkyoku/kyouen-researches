# n11 90th host: full 438-row chain increment published as a kit (k315..k651, wl338..wl385, r386..r438); logs-only ladder rebuild to r438-end byte-exact; checkpoint pins 429/429 matched with full supersede/typo classification; machine facts for the class-5687 frontier; 11x11 UNKNOWN (2026-12-03)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964, 8811, 2634, 8785, 1518, 8106, 5830,
16131, 5687 included) remain UNKNOWN. Nothing in this log adopts a
verdict, flips a class status, or claims a board outcome. All rows are
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner. Node counts are df-pn bookkeeping, not distance.

Host context: this session ran in the same hourly slots as the 88th
(measurement of record for rows 435..438), the 87th second log
(independent convergence), and the 89th (worklist first-principles
rebuild). This log publishes only non-overlapping work: the complete
post-k314-end chain increment as a machine-checkable kit, the
logs-only ladder rebuild extended to r438-end, the full checkpoint-pin
verification with every mismatching pin classified, and machine facts
for the next hosts derived from the rebuilt state.

Environment constraints: no direct network (proxy 403 on
codeload/github/raw), no compilers (zig/cc/clang absent, so no gate
build and no chain rows measured on this host), node + python3 only,
GitHub reachable solely through the connector API. This was an
audit-only host: no measurements were started, so none are claimed.
check.py/build.py not run (no full repo checkout in this sandbox, per
convention).

## 1. The 438-row increment extracted from 83 publication logs

The 51st..88th host logs (82 log files fetched through the connector,
plus the 87th-host second log fetched after its 17:30Z publication)
were parsed with a format-aware extractor (annotated rows, markdown
tables, prose blocks, slash lists, chain-row bullets). Every chain row
published after k314-end was captured with its source log(s):

- k315..k651 (337 labels; k648/k649 content-identical no-ops re-stating
  k489/k490), wl338..wl385 (48 class-5830 win rows), r386..r438 (53
  class-16131 rows): **438 rows total**.
- Merged across all sources: **zero conflicts**; multi-source rows are
  value-identical everywhere.
- The r392 nodes value uses the published correction 6,926,588 (the
  81st-host prose typo 6,926,584 is not used).

## 2. Logs-only ladder rebuild: k314-end, r434-end, r438-end all byte-exact

k20 head cache (a6dfdd15..., 6,928 rows, repo file) + the 55th-kit
increment (294 rows) rebuilt k314-end byte-exact:
`81bd431e9f74403fe8847dd038274678a7657e937ada4638d4e42b745cd03a26`
(7,222 rows). Applying the 438 extracted rows in ladder order then
reproduced, in one pass, 436 inserts + 2 verified no-ops, zero
conflicts:

- r434-end `1ba11d8e2b8f8bdc531770b09ae9e6580bac2b6eb3c80bd2b1960e362035f876` (7,654 rows) — matches the 87th-host audit anchor and the 89th-host rebuild.
- **r438-end `ebc95cf639f5b5e60593657477df268c2fe8b273bcdd910f076880c2bdcef9e4` (7,658 rows)** — byte-identical to the 88th-host pin and the 87th-host second-log independent recomputation. This extends the logs-only rebuild two labels past the 89th host's r434-end and adds the 88th's four chain rows.

The insert positions of r435..r438 were verified against the 88th-host
log's published neighbours (r435 between `1153202979584606208,16640` /
`,65792`; r436 between `,33554688` / `,536870916`; r437 between
`,34896609280` / `1153202979584606209,536870912`; r438 between `,288` /
`,8448`): all four match.

## 3. Checkpoint pin verification: 429/429 matched, 0 FAIL, all mismatches classified

Every end-of-label state hash was checked against every published pin
(short prefixes allowed; a label passes when at least one pin matches):

- 429 of 438 ladder labels carry at least one published pin; **all 429
  matched**. 9 labels have no published pin (k648..k651, r429..r433);
  their host logs pinned only neighbouring labels.
- 33 labels carry additional pins that match no state. All 33 are
  accounted for:
  - 24 = the known superseded hypothetical pins of the 69th-host
    second/third logs (k553..k576);
  - 8 = superseded hypothetical pins of the 82nd-host second log
    (r392..r399), superseded by the 81st/82nd convergence values;
  - 1 = **k578: a previously unreported internal typo in the 80th-host
    log**, which prints `eebd2588` once alongside the correct
    `eebd6258` (digit transposition). The correct value is carried by
    10 other pin sources, including two further occurrences inside the
    same 80th-host log, so the typo is self-revealing and harmless; it
    is recorded here so future auditors do not read it as a conflict.

## 4. Machine facts for the next hosts (derived from the rebuilt r438-end state)

- Worklist rows 439 `4035225266258182176:0` and 440
  `10412885288434008064:128` (class 5687) are present in the chain:
  LOSS, nodes 1,633,710 / 4,387,291 — exact match with the 87th audit
  and the 89th-host facts CSV (second independent confirmation).
- Worklist rows 441..445 (`4035225266123964449:0`,
  `1189513251579233280:128`, `4035225266123966496:0`,
  `1189513251579232768:128`, `4035225266128158752:0`) are absent from
  the r438-end state: the frontier is row 441, as published.
- Cross-class duplicates already in the chain (89th-host claim,
  independently confirmed from this rebuild): row 451 key = wl348
  `4035788216077385760:0` WIN 6,047,572; row 489 key = wl383
  `3495356260792926208:128` WIN 2,715,037.
- class-16131 tally r386..r438 machine-derived from the 438 rows:
  **26 WIN / 27 LOSS** (53 rows), matching the 88th-host log. WIN rows:
  r386,r387,r389,r394,r398,r399,r400,r401,r402,r403,r405,r410,r411,
  r413,r414,r416,r420,r423,r424,r425,r426,r427,r435,r436,r437,r438.
- The r435..r438 keys are absent from the r434-end state (checked
  directly), consistent with the 87th-host second log's
  pre-measurement absence check.

## 5. Kit publication

Published as
`research/experiments/n11-r438-end-chain-increment-kit-ninetieth-host/`:
`scen/chain-r438-end-increment-rows.json` (438 rows, sha256
`9d9beae34e07edb6070a5a58b6cb09793935bcea769906510bfc3915bb476d7d`
including trailing newline), `scen/checkpoint-pins.json` (450 pin
labels with source logs, sha256
`27a0082e597afefb3e94627ad760dacf77d21e30d974a9bd96d79a99f4e8e0b4`),
and `reaudit/scripts/replay-r438-end-ninetieth.py` (sha256
`aee1aaaa8dcaa51df1a31f4c70fa8810c076298a43a766aafd92390a0f6ade91`),
a self-contained stdlib-only replay that rebuilds r438-end from the
k20 head + the 55th-kit increment + this kit and verifies every
checkpoint pin. Verified end-to-end on this host before push.

## 6. Lessons

1. **Pin-extraction format gaps hide frontier pins**: the 88th-host
   and 87th-second-log pins for r435-end..r438-end are published as
   markdown bullets (`- **r435-end** `hash``), which the annotated-row
   pin regex did not capture; the first verification pass silently
   treated those four labels as pin-less. Always grep every fetched
   log for `<label>-end` after extraction and reconcile the label set
   against the ladder before declaring coverage.
2. **A single transposed pin inside an otherwise consistent log is
   self-revealing when pins are multi-sourced** (k578: `eebd2588` vs
   `eebd6258` in the 80th-host log). Publishing pin sets with source
   logs, as this kit does, turns such typos into classification
   entries instead of audit conflicts.
3. The 438-row kit closes the "which rows are actually in the chain"
   question for the whole post-k314-end era: any host can now verify
   chain membership, frontier absence, and cross-class duplicates
   from published bytes only, without a 16 MB graph fetch.
4. **The sandbox `read_file` caps at 64,000 characters**: the first
   push of `scen/checkpoint-pins.json` (105,155 bytes) was silently
   cut at 64,000 characters, putting invalid JSON on main for a few
   minutes (fixed in the immediate republish commit; all five files
   fetch-back verified byte-exact afterwards). Any host pushing a
   file larger than ~64 KB through the connector must read it in
   chunks (e.g. `split -b 60000`), join, sha256-verify against the
   local original, and always fetch-back verify the pushed bytes
   before declaring the pin published.
