# n11 block dup-key raws sweep (1615z, 2026-12-13)

Fleet-wide duplicate-key agreement sweep for the
18683/19299/20417/20423/20418/16686/16901/19749 block: all 22 registered
C5 pairs of the block-pin-registry xcheck (0920z, 2026-12-12) are
re-derived on BOTH sides from published in-repo raws only, and checked
for agreement. Result: 22/22 pairs agree, 1290 OK / 0 BAD, two
independent runs byte-identical (rc=0).

## Why this matters now

The 0920z registry verified its 22 C5 pairs against a mix of raw and
prose-tier values; 9 of its 19 registered rows were prose-tier at the
time (r1973, r1994, r1995, r835, r842, r862, r894, r912, r14's
neighbors). Since then every involved row has become raw-grounded in
the repo, so the whole pair set can be verified mechanically from
raws, with no prose and no mount-local state:

| rows | in-repo raw source |
|---|---|
| 6675, 6677, 6706, 6715, 6907, 6909 | 18683 full-livecheck kit (1215z, 2026-12-12), per-row raws under input/lane18683/output and input/lane20423/output |
| 6701 | 19299 groundwork r6701 valuepin kit (0630z), input/ per-row raws |
| 6717, 6723 | 0800z newrows kit input/partners (plus GW0700 kit and 0920z registry kit as independent byte-identical copies) |
| 6927 | 0800z newrows kit input/lane20423 per-row raws |
| 6936, 6942, 6951, 6952 | 20423 completion xcheck kit (0800z) input/lane20423-new per-row raws |
| 6791, 6793, 6810, 6822, 6832, 6837, 6838 | 19299 lane completion kit (0758z) consolidated raws |
| 6849, 6851, 6869, 6876, 6884, 6894, 6896 | 20417 lane completion kit (0815z) consolidated raws |
| 1964, 1973, 1994, 1995 | 16686 segment battery kit (217th host) consolidated raws |
| 835, 842, 860, 862 | 16901 segment battery kit (158th host) consolidated raws |
| 888, 894, 912, 914 | 19749 segment battery kit (155th host) consolidated raws |
| 8225, 8232, 8248, 8252 | 20418 lane completion kit (1410z) consolidated raws |

## What is checked

- S0: every used file verified against its kit's MANIFEST-sha256.
- S1: per-row derivation from primary raws: key (key_lo:key_hi), legal
  count, 4-pass node-exact gate battery at cap 15M, third A/B pair at
  the kit-recorded cap (verdict, nodes, clean, pair-identical).
- S2: pair agreement across sides: key, legal, gate result+nodes,
  third verdict+nodes, ttOverwrites signature. Cross-cap pairs
  (partner third at 15M vs 20418-side third at 30M) are NOTEd under the
  noderatio-v3 cross-cap determinism observation; on all 4 such pairs
  the nodes AND ttOverwrites signatures are identical.
- S3: block-pin-registry (0920z) registry.csv cross-reference for all
  19 registered rows.
- S4: kit results-CSV cross-reference for all 8 kits (the 20423 kit
  CSV is additionally checked against its own raw-third and against
  the per-row raws from three other kits).
- S5: pincheck_20423.py (6 pins) and pincheck_20418.py (7 pins)
  constants match the raw-derived values on both sides of each pin.
- S6: cross-copy byte-identity for per-row raws published in more than
  one kit (r6715: 3 copies, r6717/r6723: 3 copies each, r6701: 2
  copies for 5 of 8 files) and value-agreement of the 0800z partners
  copies of r1994/r1995/r835/r842/r912/r914 with their segment-kit
  consolidated derivations.

## Result

- DUPKEY_SWEEP_OK=1290 BAD=0, exit 0.
- 22/22 pairs raw-grounded on both sides and agreeing on key, legal,
  gate result+nodes, third verdict+nodes, and ttOverwrites signature.
- Two runs byte-identical (deterministic re-derivation).
- The 9 formerly prose-tier registry rows are now raw-grounded (segment
  kits + partners copies), so the registry's prose tier is fully
  discharged for this block.

## Repo-side findings (pre-existing, recorded not repaired)

- FINDING-1: the 20423 lane completion kit (1000z) MANIFEST-sha256
  lists output/raw-gate-passes.txt and input/lane-output-gather-20423.txt,
  but neither file exists in the repository (verified against the
  GitHub tree listing of main at 86871606, 2026-12-13; re-checkable on
  any clone). This sweep does not use them: 20423-side gate batteries
  are re-derived from per-row raws in the 1215z livecheck kit and the
  two 0800z xcheck kits, and the 20423 kit's own results CSV and
  raw-third are used only as cross-references (all agree). Owner-side
  repair would be to publish the two files or regenerate the manifest.
- FINDING-2: the 20423 completion xcheck kit (0800z) MANIFEST-sha256
  entry for README.md (aae38db4...) does not match the published file
  (2851bcf8..., 5345 bytes, matching the tree-listing size). Stale
  manifest entry; cosmetic; the README is not used as evidence here.

## Files

- scripts/dupkey_sweep_block.py: the sweep (usage:
  `python3 dupkey_sweep_block.py <mirror_root>`; expects the kit
  layout described in the script header; exit 0 iff all OK/BAD checks
  pass).
- output/dupkey-sweep-transcript.txt: run 1 transcript.
- output/dupkey-sweep-transcript-run2.txt: run 2 transcript
  (byte-identical to run 1).

## Epistemic state

Standard 11x11 empty board remains UNKNOWN. No verdicts are consumed;
result=1/2 rows are adoption-pending scratch battery values; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn ledger counts, not
distances. This kit verifies measurement-record agreement across
published kits; it does not re-run any search and does not adjudicate
any position.

Session: 1535z long-lane continuation (this is the session's second
kit; the first, n11-20418-remaining4pins-inrepo-closure-1535z-20261213,
closed the remaining 4 class-20418 pins in-repo). Scheduled task; the
user's computer was not reachable (no lane container access).
