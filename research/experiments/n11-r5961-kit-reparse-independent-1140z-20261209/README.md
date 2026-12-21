# n11 r5961 CLOSED-kit re-parse, INDEPENDENT IMPLEMENTATION (2026-12-09 ~11:40Z)

Kit under test: `research/experiments/n11-r5961-indef100m-battery-closed-20261209/`
(r5961 indef-100M battery CLOSED kit, commit 3ae5b24b, published 11:15:39Z).

Position relative to 21336715: that commit (11:27:35Z, parallel session)
already published a second-session re-parse whose method was
**reconstruct + re-run the kit's own verifier** (VERIFY_R5961_OK=22/BAD=0,
byte-identical to the published verify output). THIS kit is the
complementary, stronger-epistemic-class re-parse: an **independent
implementation that never executes the kit's verifier**
(`verify-r5961-100m.py` is neither imported nor run here), following the
reparse_3kit.py / reparse_5160 precedent (e9c334d9, cf96b603).

## Method

- All 22 kit files were fetched from GitHub main by this session's own
  API calls; git blob SHA1 of every file recorded in `kit-pins.txt`.
- The kit was assembled locally: 17 primary files copied from the
  knowledge-mount battery dir `_n11-r5961-indef100m-battery-20261209/`
  and 5 kit-authored files (README, MANIFEST, verify script, both verify
  outputs) written from the fetched text. Assembly proved byte-exact:
  every assembled file's git blob SHA1 equals the GitHub-reported blob
  (P1), and every mount-copied file is byte-identical to its mount
  original (P2, raw byte compare).
- `reparse_r5961.py` (this dir) then re-derives every fact from PRIMARY
  sources with its own parsers (regex replay-line parser, independent
  third-line parser), never calling the kit verifier.

## Results

- **REPARSE_R5961_OK=12 / REPARSE_R5961_BAD=0, twice, byte-identical**
  (`output/reparse-run1.txt`, `output/reparse-run2.txt`).
- P1: 22/22 kit files git-blob-verified byte-exact against this
  session's GitHub fetch (2nd transport).
- P2: 17/17 kit copies byte-identical to knowledge-mount battery
  originals.
- P3: gate 100M 4/4 node-exact LOSS(2) @33,441,202 and third A/B
  node-identical LOSS(2) @39,965,718 clean re-derived from MOUNT raws
  (ratio 1.195); ttOverwrites/quads pinned.
- P4 (stronger than the kit verifier): host_bin verified against the
  prereg's **full 64-hex sha256** pin (the kit verifier checks only a
  16-hex prefix); third_impl.js full sha256 == fleet pin.
- P5: key 1152921504606847008:68719484930 appears exactly once in the
  63,758-row pinned worklist (no dupkey partner; independent full scan);
  r5961 worklist row facts re-derived.
- P6 (stronger than the kit verifier): in-lane escalation re-derived
  from **all 8** gate pp files (4 passes x 15M/30M, all INDET) plus both
  third-A runlimit raws (the kit verifier checks only pp1 at each cap).
- P7: battery log single generation pid 895, deadline 1796823900
  (13:45Z) == prereg launch plan, full event ordering re-derived.
- P8: prereg (1bfc6cce) blob-verified (703cc653...), all pins present,
  no-verdict-prediction stated; GitHub commit date 10:40:46Z strictly
  before BATTERY_START 10:41:43Z (prereg BEFORE launch).
- P9: 5-way key/legal cross-consistency (input csv / worklist / gate
  pp / third / log) + k18 calibration fully re-derived.
- P10: driver script banner labels correct (the gen-1 cosmetic
  R5950-label sed bug is absent from the shipped script), 100M caps and
  resume/skip guards present.
- Additionally, the kit's own pinned verifier was re-run twice by this
  session as a cross-check: VERIFY_R5961_OK=22/BAD=0, both runs
  byte-identical to the published `output/verify-output.txt` (agreeing
  with 21336715's result).

## Reproducibility

`reparse_r5961.py` expects, next to itself: `kit/` (the assembled kit;
see Method) and `prereg-r5961.md` (blob-verified copy of the prereg,
git blob SHA1 703cc653133bc47f14ce74e6e731756b7e13ccec). Knowledge-mount
paths are pinned inside the script (battery dir, 14170 lane dir,
probe-worklist sha256 202992f5...).

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. 19 roots, two-stone root
{60,27}, third move {100,108}, all closure classes UNKNOWN. No verdict
consumed; r5961 remains adoption-pending scratch; WIN/LOSS adjudication
is chain-owner only; nodes/wall_s are df-pn bookkeeping, not
win/distance.
