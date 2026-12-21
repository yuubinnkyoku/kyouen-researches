# n11 103rd host (audit-only): independent second-host verification of the 102nd host's next-battery input kits - all four next-battery segments now second-host-verified

Date: 2026-12-04. Host: 103rd long-term-lane execution, audit-only
(no compiler toolchain, direct network 403, python3 only, GitHub via
the connector API). No new measurements; everything below is
machine-verified from published bytes only. Session started from main
`ab69ff47` (102nd host addendum); fast-lane commits (w137 relocation,
w139 registration) landed during the session, no n11-lane commits
interleaved.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS adjudication
belongs to the chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this host did

The 102nd host published ready-to-run input kits for the two frontier
segments that had none (class 13758 gate battery, 50 premeasure-LOSS
rows; class 14103 battery 598-650, 53 rows). That publication was
single-host verified. This host independently verifies it, following
the 101st-host precedent (which verified the 99th and 100th kits).
After this, **all four next-battery segments (12643 rows 529-544,
13758 rows 545-597, 14103 rows 598-650, 16513 rows 651-703) have
published, second-host-verified, ready-to-run inputs.**

## Verification (two layers, FAILURES: 0 in every section)

### Layer 1: unchanged cross-host replay (Section A)

The 102nd's own `build-and-verify-k102-next-battery-inputs.py` was
re-run unchanged on this host against freshly fetched published
bytes: chain rebuilt to r528-end (7,744 rows, pin `cc44c7c6...`
MATCH), both kits fully verified, FAILURES: 0. This is the first
outside-the-publishing-host replay of that script.

### Layer 2: independent implementation (Sections B-E, this host's own script)

`reaudit/scripts/verify-k102-kits-one-hundred-third-host.py`, written
independently of the 102nd script:

- **B. Independent chain rebuild with a full pin ladder**: k20 head
  (sha256 `a6dfdd15...` asserted) + all published increment/extension
  rows -> r519-end 7,735 rows (pin `a68681dc...` MATCH against the
  97th pins file) -> each of the 9 r528 extension rows individually
  pinned (r520-end .. r528-end, all MATCH) -> r528-end 7,744 rows
  sha256 `cc44c7c6...`. Stronger than the 102nd script's single
  end-pin assertion; a third host now reproduces the chain
  byte-exactly.
- **C. Per-row kit verification re-derived from evidence** (103
  inputs): input format regex, manifest sha256 + s5 index + key/legal,
  facts-CSV serving class / in_chain flag / key agreement, chain
  absence in the rebuilt pinned chain, premeasure key/legal/verdict
  agreement, coverage-map verdict_if_measured value agreement,
  byte-identity with the 99th frontier-inputs lines, premeasure-notes
  regeneration (50 + 53 lines byte-identical), cross-class duplicate
  580==628 byte-identical with equal sha256.
- **D. Negative control + coverage summary recount**: in-chain row
  520's key is detected in the rebuilt chain (detection power), no
  kit row is in-chain, the facts `in_chain_r528end` flag agrees with
  actual rebuilt-chain membership on all rows 492..528; the 99th
  coverage summary is recounted from the map (per-status
  9/3/101/1/70, per-class rows, verdict tally LOSS 91 / WIN 14) and
  agrees everywhere.
- **E. Value-level raws-vs-CSV + 30M advisories** (a layer the 102nd
  script does not check): 13758 passA/passB raws vs results CSV 53/53
  (verdict/nodes/key/legal/ttOverwrites agree; passA/passB
  node-identical; cap field consistent with the runlimit structure);
  14103 A/B raws vs the recovered CSV 51/51 (same fields, plus
  escalation structure: capped A@15M + clean A@30M exactly on the
  flagged rows); the 30M advisory numbers quoted in the 102nd
  README/log prose all match the evidence (572 near-cap 14,975,367
  nodes @15M; 597 escalated to 30M, LOSS; 14103 escalated set exactly
  {606, 608, 611, 616, 617, 618, 644}; 608 largest third 28,316,904
  nodes, WIN).

### Fetch-back integrity

All 128 fetched files (111 kit files, the 102nd log, 16 chain/evidence
sources) were verified git-blob-sha1-identical to main's directory
listings, and every one of the 111 kit files ends with its final LF -
the 102nd host's trailing-newline transport repair is confirmed at
blob level by an outside host.

## Suggested run order for the next measurement host (unchanged)

1. rows 529-544 (12643, 99th kit) - closes the 12643 segment;
2. 14103 WIN candidates (102nd kit, 11 rows) - certificate candidates;
3. 13758 gate battery (102nd kit, 50 rows);
4. 14103 LOSS + fresh 648/650 (102nd kit, 42 rows);
5. 16513 rows 651-703 (100th kit; row-651 smoke WIN(1) gate 4/4
   remains unpublished and adoption-pending).

## Disclosure

- check.py/build.py not run (sandbox has no repo-wide uv environment;
  no knowledge items changed - n11-lane convention).
- This host made no measurements and changed no chain state.
- The verify script's first draft had a pin-key mismatch
  (`r520` vs `r520-end`) that silently skipped the 9 per-row pin
  comparisons and surfaced as FAILURES: 9 with no printed FAIL line;
  fixed before publication (silent-failure lesson: a check that
  appends without printing must still be counted).

**11x11 empty board UNKNOWN. All rows adoption-pending. WIN rows
(574/582/585 gate-confirmed; the 11 premeasure WIN candidates in
14103) remain owner-pending.**
