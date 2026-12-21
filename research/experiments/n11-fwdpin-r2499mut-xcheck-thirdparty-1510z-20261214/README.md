# n11 fwdpin + r2499-mutual third-party xcheck (2026-12-14 long-term lane session 1505z, ~15:15Z)

Independent third-party verification of the two 1425z-session n11
side kits on main:

- A) `research/experiments/n11-forwardpin-side-1405z-20261214`
  (commit 7557f1ba): forward dup pins r3550==r2504 (class-6372
  unstaged / partner class-7791) and r7149==r2549 (class-9330
  unstaged / partner class-7791), side-measured by the 1230z session.
- B) `research/experiments/n11-r2499-mutual-side-1425z-20261214`
  (commit 2f5b50b8): r2499==r2560 mutual dup pair, r2499 side
  (lane6239 last row / partner lane8247 r2560).

## XCHECK PASS: XCHECK1505Z_OK checks=319 BAD=0

Two runs byte-identical (`output/xcheck-run1.txt` /
`output/xcheck-run2.txt`). Negative test: a single-node mutation of
`r3550.done` in a scratch copy yields BAD=3 (transport sha256 +
done-marker + gate cross-check), confirming the checks bite.

## What was independently verified (zero import from the published verifiers)

- **T transport**: all fetched kit files sha256-verified against each
  kit's MANIFEST-sha256 (38/38 fwdpin, 22/22 r2499mut; the 8+4 empty
  `.err` files verified via the empty-string sha256 pin, MCP cannot
  fetch 0-byte files).
- **W worklist re-derivation**: the pinned worklist copy
  (sha256 202992f5434aeeaa..., re-hashed) is parsed from scratch;
  each dup key (1152921780575272960:128 / :262144 /
  1152922947715858432:128) enumerates to EXACTLY the claimed 2-row
  group with matching s5_index/legal/serving_class; the kits'
  worklist-lines files are verbatim worklist rows; the input.csv
  files are the exact worklist derivation
  `target,0,5,lo,hi,legal,0,0,0,0,0`.
- **G gate**: 4 fresh-cold passes per row re-parsed from the raw
  .out files; 4/4 node-exact on replay fields 4-8; budget 15M and
  key lo/hi in every pass re-checked against the worklist;
  gate.fields4-8 files and .done markers agree.
- **P third pair**: A/B node-identical on fields 1-8,10- with
  wallS actually differing (independent runs), result/nodes/clean
  and third.done markers agree; caps 30M (fwdpin, matching partner
  lane7791 thirds) and 15M (r2499mut, matching partner lane8247
  third) as documented.
- **X cross-context**: partner values re-read independently from
  the lane mounts (_n11-224th-class7791-lane r2504/r2549,
  _n11-222nd-class8247-lane r2560): kit third lines match partner
  third lines on every field except row id and wallS; witness files
  byte-identical to the partner lane raws; partner gate .done
  markers match the kit gate values. WIN/LOSS conflict 0.
- **B bank**: knowledge-mount bank copies
  (_n11-forwardpin-side-1405z-20261214-bank 27 files,
  _n11-r2499-mutual-side-1425z-20261214-bank 14 files)
  byte-identical to the kit output files.
- **O ordering**: claim commits f2b7bf15 (14:08:04Z) and 7c68acfb
  (14:23:56Z) precede the first FWDPIN_START (14:08:43Z) and
  R2499MUT_START (14:24:35Z) in measure.log (timestamps fetched
  from list_commits at xcheck time and pinned in the script).
- **L log hygiene**: the disclosed two-invocation incident patterns
  are exactly what the logs show (fwdpin: second invocation SKIPs
  r3550 done; r2499mut: second invocation re-logs the gate line);
  no PAIR_MISMATCH / NOT_NODE_EXACT lines.
- **S script hygiene**: both measure scripts pin the host_bin /
  third_impl sha256 at runtime, run nice 19, use the documented
  third caps, and are free of stale row/lane labels (grep-tested
  against 6+ wrong tokens each).

Published verifiers were also re-run in this container:
`FWDPIN_OK checks=138 BAD=0` and `R2499MUT_OK checks=77 BAD=0`, each
2x byte-identical and byte-equal to the published verify-run1/2.txt.

## Verdict

Both dup groups re-confirmed FULLY-VERIFIED (two-implementation,
two-context, now plus independent third-party xcheck). No FINDING,
no DOC-NOTE on either kit. The future lane batteries of classes
6372 / 9330 / 6239(r2499) remain the third independent context per
the kits' own obligations.

## Epistemic state

Standard 11x11 empty board remains UNKNOWN. Per-row df-pn gate
results only; nodes are ledger counts, not distances; all rows
adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
adjudication chain-owner only. check.py/build.py not run (no repo
checkout in sandbox; n11-lane convention). User's computer
unreachable (scheduled task run).
