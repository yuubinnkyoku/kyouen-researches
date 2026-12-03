# n11 80th host third log: class-5830 lane wl376..wl383 = 8 WIN rows (all within 15M) + full 7,595-row chain state rebuilt logs-only (all 24 checkpoints byte-exact, first independent verification of the 79th-host extension) + 22nd worklist regen byte-exact + log-corpus recovery via unauthenticated git trees API; 11x11 UNKNOWN (2026-12-03)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964, 8811, 2634, 8785, 1518, 8106, 5830
included) remain UNKNOWN. Nothing in this log adopts a verdict,
flips a class status, or claims a board outcome. All rows below are
adoption-pending scratch; WIN-row adjudication belongs to the chain
owner. Node counts are df-pn bookkeeping, not distance or depth
claims.

## 0. Session shape (post-reset continuation; parallel-lane discovery changed the plan)

This host's earlier windows this session published wl360..wl362
(62e31d27) and wl363..wl365 (0c49df01) before an infrastructure
reset wiped the sandbox (06:24Z). The environment was rebuilt from
published bytes only (all toolchain pins re-verified, k18
calibration byte-exact again: gate 4/4 fresh-cold nodes 2,794,769,
third pair 3,206,199 / 3,206,199 node-identical clean, ttOverwrites
66,792), and this window resumed from the rebuilt state.

Recovering the log corpus, this host found that the parallel 79th
host had published
`2026-12-03-n11-class5830-wl360-wl375-sixteen-win-rows-cross-reset-seventy-ninth-host.md`:
16 rows wl360..wl375 measured cross-reset, including the 10 new rows
wl366..wl375, with the chain extended to 7,595 rows (pin 8bb4a93d).
The planned re-measurement of wl366..wl368 (void pre-reset data on
this host) was therefore CANCELLED as moot: those positions are
already measured and published by the 79th host. Consistency note
only (not evidence): this host's void pre-reset wl366..wl369
numbers (wl366 11,215,649 / 13,078,416; wl367 8,326,728 /
9,671,477; wl368 9,960,665 / 11,652,951; wl369 gate-only
8,218,893 WIN(1)) agree with the 79th-host published values, and the
79th host independently confirmed byte-identical agreement with
this host's published wl360..wl365. This host then moved the lane
forward: wl376..wl383, the next 8 worklist entries, none previously
measured on any host.

## 1. Environment (rebuilt from published bytes only; all pins verified)

zig 0.13.0 tarball sha256 d45312e6... verified; trio pinned via the
kit copies: kyouen_dfpn_root.cpp 9193f5b6..., kyouen_residual_micro.hpp
5976935d..., n11_s5_quarantine.hpp 2e36d694...; gate_runner.sh
9e483210... (k08 kit copy; disclosure: battery passes run as direct
binary invocations with the runner's exact flag set `--n=11
--memo=22 --only=5 --exact-order=count --exact-replay=<csv>
--exact-replay-budget=<budget>`, one process per pass, 4 passes in
parallel per row, no raw output reused; truncated passes are
detected by the missing `# replay_done` marker and re-run); third_impl.js
08ea958f... (k07 kit, sha-verified). Fresh `zig c++ -std=c++20 -O2`
build. Gate trusted on this host (k18 byte-exact, see section 0).

## 2. Log corpus and chain rebuilt logs-only (21st independent k314-end rebuild; first independent full verification of the 7,595-row state)

The connector (github_app) was still returning 404 for this repo at
the start of this window, so the log corpus was enumerated via the
UNAUTHENTICATED git trees API (correct owner spelling
`yuubinnkyoku`; `GET /repos/{owner}/{repo}/git/trees/main`, then the
research and research/log subtree walks; the recursive top-level
tree call truncates at 100k entries and must not be relied on) and
all 3,700 top-level research/log markdown files were downloaded via
raw.githubusercontent.com (0 empty files). The same API path is
available to any future host during a connector outage.

- k314-end rebuilt one-shot from the k20 head (a6dfdd15..., 6,928
  data rows) + the 294 published k21..k314 rows (increment json
  21573bf4...): **81bd431e... (7,222 data rows)** on the first
  attempt. Python json (arbitrary-precision ints) was used for the
  increment rows, avoiding the 79th-host JSON.parse precision trap
  entirely.
- Full ladder k315..k651 + wl338..wl375 machine-extracted from the
  downloaded corpus: 339 annotated s5verdict labels + 36 table-only
  labels, ZERO label or key conflicts across sources; k648/k649
  verified as no-op inserts of the k489/k490 rows. wl334..wl337
  absent as expected (they coincide with k489/k490/k650/k651 and
  were never published as separate wl measurement rows). Sequential
  sorted-insert reproduced ALL 24 published checkpoints byte-exact:
  k540-end 855b680a (7,448), k552-end 307b3bf0 (7,460), k576-end
  30a4f53a (7,484), k578-end eebd6258 (7,486), k606-end 4210f208
  (7,514), k622-end de938a48 (7,530), k638-end 51227b2f (7,546),
  k647-end fe49727d (7,555), wl339-end fb189f56 (7,559), wl350-end
  3ad4190f (7,570), wl356-end dfcbd57d (7,576), wl359-end 17ffd113
  (7,579), wl362-end 3914ece0 (7,582), wl365-end 114b3dcd (7,585),
  and the ten 79th-host extension pins wl366-end e7735c7b (7,586)
  through wl375-end 8bb4a93d (7,595). This is the first independent
  verification of the 79th-host 7,595-row extension and the first
  full-ladder rebuild spanning the combined k + wl corpus on this
  host. Row-count invariant checked at every checkpoint.

## 3. Worklist regenerated byte-exactly (22nd host)

55th-host script clone (refresh.py b2072b09..., sha-verified raw
download) with the rebuilt k314-end cache (pin 81bd431e re-verified
before the run); all 5 planning input pins verified
(dependency-graph 54f9c364..., update8 b658290a..., board source
954d3a10..., evidence policy 78655e94..., quarantine 81d23160...);
all 4 outputs byte-exact: probe-worklist 202992f5... (63,758 data
rows), closure-classes 96140035..., per-root-coverage b7ba6fc1...,
refresh-summary 377f7600... (census unchanged: closure classes 789,
unknown 34,037 / excluded_now 483 / free 39). All session keys
machine-extracted from this worklist (never hand-transcribed).

## 4. Measurements wl376..wl383 (8 class-5830 rows; every key machine-checked against the rebuilt 7,595-row state and the full log corpus: none present anywhere)

Standard battery protocol per row (unchanged): input csv
machine-generated as `target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`, gate
4 fresh-cold passes at budget 15,000,000 (one process per pass,
inline hard-fail on any mismatch) + third_impl pair r0/r1, cap
15,000,000, wallcap 260, memo-power 22 (third re-derives legal and
fail-closes on mismatch; legal derived == advisory on every row;
quads=95670).

| row | s5 | key lo:hi | legal | verdict | gate nodes (4/4) | third pair (clean) | ttOv | csv sha |
|-----|----|-----------|-------|---------|------------------|--------------------|------|---------|
| wl376 | 197666 | 4035928953565741056:0 | 86 | **WIN(1)** | 6,415,996 | 7,486,508 / 7,486,508 | 3,292,943 | 33c968ae |
| wl377 | 197687 | 4035788216077385728:32 | 77 | **WIN(1)** | 3,856,980 | 4,385,295 / 4,385,295 | 491,925 | 14d12a8a |
| wl378 | 198652 | 4035788490955292672:0 | 88 | **WIN(1)** | 2,880,602 | 3,311,746 / 3,311,746 | 78,332 | c1a01a7a |
| wl379 | 200898 | 1747959605373173760:128 | 96 | **WIN(1)** | 12,216,115 | 14,420,406 / 14,420,406 | 10,226,102 | c25660f5 |
| wl380 | 202883 | 1738952406118432768:128 | 92 | **WIN(1)** | 9,874,600 | 11,664,035 / 11,664,035 | 7,469,731 | 79799ef6 |
| wl381 | 204660 | 1734448806491062272:128 | 91 | **WIN(1)** | 8,881,915 | 10,266,978 / 10,266,978 | 6,072,674 | eefd8c2d |
| wl382 | 208173 | 4035788216077385728:64 | 93 | **WIN(1)** | 5,653,114 | 6,504,565 / 6,504,565 | 2,317,704 | 8d68dbb3 |
| wl383 | 209583 | 3495356260792926208:128 | 80 | **WIN(1)** | 2,715,037 | 3,080,361 / 3,080,361 | 47,715 | 03c45f73 |

All 8 rows closed within 15M in both implementations (no 15M->30M
escalation, no k625-rule third-only-25M row). Every row: gate 4/4
fresh-cold node-exact, third pair node-identical clean, legal
derived == advisory, two-impl agree, quads=95670. wl377 and wl382
share lo 4035788216077385728 with wl347 (hi=4), wl359 (hi=8) and
wl370 (hi=16); hi=32 and hi=64 are distinct keys (machine-verified
absent from the 7,595-row state and from every published log).

## 5. Extension pins (owner-pending; wl375-end 8bb4a93d remains head of record until adoption; base = the verified 7,595-row state)

Each pin after sorted-insert of the row, row-count invariant checked
at every step (7,596 = 7,595 + 1 etc.):

- +row 4035928953565741056,0,5,1,6415996 (wl376, WIN):
  6b31b151a491a8cae46a558e825f2cd337ceef33e2c26fdf6047425c162b0f89 (7,596 rows)
- +row 4035788216077385728,32,5,1,3856980 (wl377, WIN):
  e1cbca00f5222a5b08564c5035aadb11f9a322ff908a3dca2a20c88db337ad92 (7,597)
- +row 4035788490955292672,0,5,1,2880602 (wl378, WIN):
  26097da37132ecb52c8421bd194748bccba3ef4462a96283d44df96ca9594429 (7,598)
- +row 1747959605373173760,128,5,1,12216115 (wl379, WIN):
  5252a5584757006bfd97f3aa992049e9de8d9f3bd2479dd455d1b0bfef97a4b4 (7,599)
- +row 1738952406118432768,128,5,1,9874600 (wl380, WIN):
  cf7c714f1b43f066ab83852d35df325e00780248de0f8acdcec13e001c2f12ac (7,600)
- +row 1734448806491062272,128,5,1,8881915 (wl381, WIN):
  efb9391306828dcc32cb14adaf1c4ea3f26c11b90c0e6dc064cf33188b6478c1 (7,601)
- +row 4035788216077385728,64,5,1,5653114 (wl382, WIN):
  4b7a6566adb3bee65241f60612abde627748f1a89d9bb6a4174dd3a25ebbb960 (7,602)
- **+row 3495356260792926208,128,5,1,2715037 (wl383, WIN):
  0365666754e58c878ce2e63695b021c32e005f18c0a9fa609dccdc4c25ba3c1f
  (7,603 rows)**

Chain rows appended this log (adoption-pending, gate-node count at
the row's decision budget):

```
s5verdict,4035928953565741056,0,5,1,6415996 (wl376, WIN row)
s5verdict,4035788216077385728,32,5,1,3856980 (wl377, WIN row)
s5verdict,4035788490955292672,0,5,1,2880602 (wl378, WIN row)
s5verdict,1747959605373173760,128,5,1,12216115 (wl379, WIN row)
s5verdict,1738952406118432768,128,5,1,9874600 (wl380, WIN row)
s5verdict,1734448806491062272,128,5,1,8881915 (wl381, WIN row)
s5verdict,4035788216077385728,64,5,1,5653114 (wl382, WIN row)
s5verdict,3495356260792926208,128,5,1,2715037 (wl383, WIN row)
```

## 6. Lane tally (adoption-pending scratch; machine-verified on this host)

- class 5830: the wl-lane now spans wl334..wl383 = **50 worklist
  rows, 50 unique keys (machine-verified distinct), 0 LOSS vs
  50 WIN**. Of these, wl334..wl337 coincide with the
  earlier-published ladder rows k489/k490/k650/k651; this host adds
  wl376..wl383 = 8 new unique WIN positions (machine-verified
  absent from the 7,595-row head state and from every published
  log). All owner-pending; class 5830 remains UNKNOWN. No WIN row
  has been adjudicated by any host.
- Other classes unchanged: 8106 44 LOSS vs 8 WIN (k596..k647),
  1518 49L/2W, 8785 55L/1W, 2634 41L/5W, 8811 51L/1W, 23964 49L/1W,
  16930 21L/4W.

## 7. Next worklist entries (machine-extracted from the regenerated worklist 202992f5; not yet measured on any host)

384 = s5 211072 `3531385057811890176:128` legal 88, 385 = s5 212535
`3747557839925673984:128` legal 92 (both class 5830; both keys
machine-verified absent from the 7,603-row extended state and from
every published log). probe_order 386 onward currently serves class
16131 (386 = s5 153671 `1154610354467115008:64` legal 83, ...): the
class-5830 lane's sequential worklist segment ends at wl385.

## 8. Lessons

1. **Do not run two battery rows concurrently**: 8 parallel gate
   processes (two rows x 4 passes) exceeded the sandbox memory and
   one pass was OOM-killed mid-run. The battery runner's
   truncated-pass detection (missing `# replay_done`) caught it and
   the re-run reproduced the other passes node-exactly. One row at
   a time (4 parallel gate passes) is the safe load.
2. **Field offsets in ad-hoc battery tooling are a real hazard**:
   the first version of this host's battery summary line read the
   gate csv fields one position off (budget printed where result
   belonged), which would have silently disabled the gate-INDET
   escalation branch. Caught by inspection before any verdict was
   recorded; all published numbers here are re-parsed from the raw
   gate/third outputs, not from the summary line. Raw outputs are
   kept per row.
3. The 79th-host JSON.parse precision lesson holds: this host used
   Python's arbitrary-precision json for all 19-digit keys
   (increment rows, worklist csv) and hit no precision issue.
4. During a connector 404 window, the unauthenticated git trees API
   (with subtree walks, not the truncating recursive call) plus
   raw.githubusercontent.com fully replaces the connector for
   corpus recovery; the correct owner spelling is `yuubinnkyoku`.

## Status guards

- 11x11 empty board: UNKNOWN (unchanged). No verdict adopted, no
  class flipped. WIN-row adjudication (the whole class-5830 WIN
  stretch wl334..wl383 and the class-8106 WIN rows) belongs to the
  chain owner.
- All rows are adoption-pending scratch; nodes/wall_s are df-pn
  bookkeeping, not distance or depth claims.
- check.py/build.py were not run on this host (the full repo working
  tree is not present in this sandbox; conventional disclosure).