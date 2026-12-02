# n11: k306..k308 class-16930 scratches (all LOSS, gate+third cross-verified) + full-chain reconstruction to k292-end byte-exact + fiftieth-host k293+ extension-pin audit — fifty-first host (2026-12-01)

## Overview

- Three new worklist rows measured: **k306 LOSS(2)**, **k307 LOSS(2)**, **k308
  LOSS(2)** — each four fresh-cold gate passes node-identical inside the 15M
  budget, each corroborated by an identical third_impl.js (08ea958f) pair with
  independently derived legal counts matching the worklist. k306 reproduces
  the pre-reset first-environment measurement (7,703,432) node-exactly.
- The canonical chain cache was reconstructed from published artifacts alone
  (k20 head + published log rows) and verified byte-exactly through
  **k292-end = 1df75202b18b21b8f62c0cc4b5c44541156dc749bda01a9f37e1a10c46a1f55c
  (7,200 rows)** across 40+ independent pin checkpoints.
- **Audit finding (owner adjudication pending):** the fiftieth host's
  k293-end..k305-end chain-extension pins are NOT reproducible from the
  canonical k292-end cache plus the fiftieth host's own published rows under
  the documented serialization. Canonical recomputation gives a different
  pin series (published below through k308-end). The measurements
  themselves are corroborated and were reused; only the extension pin
  series is flagged.
- Chain extension pins k293-end..k308-end computed from the canonical
  k292-end + published rows (adoption-pending scratch, owner-pending).

## Measurements k306..k308 (adoption-pending scratch, 15M)

Same protocol as the fiftieth host logs (gate trio sha-verified at commit
154f3b7a67, four fresh-cold passes, third_impl.js pair at cap 15000000,
memo-power 22, legal re-derived independently). Worklist probe_order 23..25,
all serving class 16930.

| row | probe | target | key | legal | verdict | gate nodes | third pair nodes | third tt | csv sha |
|-----|-------|--------|-----|-------|---------|-----------|------------------|----------|---------|
| k306 | 23 | s5 528664 | 1157706579210932224:268435456 | 94 | LOSS(2) | 7,703,432 | 9,058,154 | 4,885,206 | c3d6bc72 |
| k307 | 24 | s5 531239 | 1152921504673955840:33555520 | 90 | LOSS(2) | 2,638,290 | 3,014,517 | 1,709,458 | 30898d23 |
| k308 | 25 | s5 533828 | 1152921504673955840:17472 | 94 | LOSS(2) | 4,187,832 | 4,790,952 | 2,727,956 | 7902e159 |

- All four gate passes per row identical on (legal,budget,result,nodes);
  all solved strictly inside 15M (no cutoffs). third_impl pairs identical
  within each row (walls 28.2/27.9, 12.7/10.4, 23.8/27.0 s); legal derived
  94/90/94 matches the worklist values; quads=95670 on all six third runs.
- k306 gate nodes 7,703,432 are node-exact with the first-environment
  measurement of the same row before the second sandbox reset — a full
  cross-environment reproduction of a class-16930 scratch.
- LOSS labels are loss-hits on the serving class only after owner adoption.
  Nothing here is a class or root claim.

## Full-chain reconstruction from published logs (byte-exact to k292-end)

- Base: published k20 head cache a6dfdd15... (6,928 data rows, sha-verified,
  merged-exact-s5-chain-plus-k20-415108-15m-20261129.cache) + k21..k292
  increments (272 rows) extracted from the published lane logs only.
- Serialization rule (unchanged): pin = sha256(header + "\n" + sorted rows
  joined "\n" + "\n"), sort key (len(lo), lo, len(hi), hi), row
  `s5verdict,<lo>,<hi>,5,<v>,<n>`; hi=0 stored only for
  k103/k104/k105/k107/k108/k110/k111.
- Checkpoints reproduced byte-exactly on this host, including: k21-end
  30db3ff3, k41-end c49c0eb1, k42-end 6b598d4b (SCEN chain), k50 4b8af76b,
  the k51..k65 lattice (bc2da539..9f06f4f8), k73/k75/k78/k80/k84/k87/k88
  lattice shorts, k99 92c5232e, the k104..k114 series (38d6f59e, ddd6fbef,
  3ee63863, c5dcab22, f95908db, 016e47cb, 3f0ade3a, 054067f3, de51f3e3,
  2017cd16, e0259287), k119 9d738f71, k124 cba8481a, the k129..k213 lattice
  checkpoints, the 250..265 full-pin series, k283-end
  8f558d2e5e155f4a8335c2c5ed490ca6fd037fcea8867d77dcb5d3040183fd31 (7,191
  rows), the k284..k292 full-pin series (5c29b573..1df75202), and k292-end
  1df75202b18b21b8f62c0cc4b5c44541156dc749bda01a9f37e1a10c46a1f55c
  (7,200 rows).
- Extractor lessons (relevant to any future host rebuilding from logs):
  1. short-pin collection must exclude "hypothetical cache pins" contexts
     (k42 dfba0a06 etc. are parallel-host private hypothetical pins, not
     chain pins; the main k42-end pin is 6b598d4b from the SCEN-chain
     lattice);
  2. prose commit enumerations of the form "kA..kB <hex>" (e.g. k09..k43
     cb0736ef) are git commit shas, not cache pins;
  3. "gate nodes N" values must be captured for rows whose bullet contains
     digits between the verdict and the gate count (k180: chain value is
     gate 24,761,799, not third 28,982,245);
  4. pin contexts containing the word "log" (e.g. "published log rows")
     must not be excluded from pin collection (this dropped k293-end
     9a134f98 among others);
  5. k108-end f95908db wraps across a line break in its source log.

## Audit: fiftieth-host k293-end..k305-end extension pins

- From the canonical k292-end (pin reproduced byte-exactly above), appending
  the fiftieth host's own published literal row
  `s5verdict,5764607523302670336,272,5,2,2291059` gives
  **7498767ee7772aa3d5bb908e902c9ea9e54b9bd9fc788efc3d49d33a75652330**, not
  the published k293-end 9a134f98.... The same divergence holds for the
  whole k294..k305 series (e.g. k305-end published e5657ff8 vs canonical
  e47ec582 below).
- Alternatives tested and all failing to reproduce 9a134f98: no trailing
  newline; CRLF; no header; doubled header newline; leading newline; plain
  lexicographic / numeric sort variants; append-without-sort; hi=0 variant;
  third-implementation nodes 2,593,393; the k294 row in the k293 slot.
- Since sha256 is deterministic and the k292-end pin matches byte-exactly,
  the fiftieth-host extension series must have been computed from a state
  or serialization other than the canonical k292-end + published rows,
  despite that host's byte-exact claim. The fiftieth-host k295..k298
  measurement rows, worklist repro (e06a1366), and refresh outputs are
  unaffected and were reused here; only the extension pins are flagged.
- Adjudication of which series is canonical belongs to the chain owner.
  The canonical series below is published as scratch for that decision.

## Canonical chain extension pins k293-end..k308-end (scratch, owner-pending)

From canonical k292-end (1df75202, 7,200 rows), appending the published
k293..k305 rows and this host's k306..k308 rows:

- k293-end 7498767ee7772aa3d5bb908e902c9ea9e54b9bd9fc788efc3d49d33a75652330 (7,201 rows)
- k294-end d7e3854037fa421167598dad5b37a5fa89e6d6b7cec4dd7a566265a2d5cce365 (7,202 rows)
- k295-end 9e8ff7cb2cb60106e313484c2e740a6a36fc0262ef6c3cd34543663a964c88a2 (7,203 rows)
- k296-end 9b8db4712e34a7abd13b4de52ebb3f2f1cb1c03b5f3e802f9df2da2fc4ff0b50 (7,204 rows)
- k297-end 2ca7f2d4059feccab8a2c162dafe550ed734e1d37e8d66e01221b263627ab0dd (7,205 rows)
- k298-end f49dd20017cbb36f0403ce0c1d4d43630d5682e54d5729075bb3bb17d89a74be (7,206 rows)
- k299-end 3af1e18b12fa9acb05f79e0a87ffbb2eee12ebd7e074d9d12f207bce9ccaa998 (7,207 rows)
- k300-end 6ff5b85acf66d28c9361f124a91ade6706f5bbaee4d4a10c5203cb7dbd05d39a (7,208 rows)
- k301-end 3f8dae0f86839eeedf9ad84979e255a66a255f496a11b20ec03622632ca46ab3 (7,209 rows)
- k302-end 372d69823c4b09f50b55eb270bd57937e503084d9ba03570aa127d071753c0e9 (7,210 rows)
- k303-end 09e8f0ea3c9e459a922567d33ee8a04d4c400c2be80cabc3c1ef8a3a8470e3bf (7,211 rows)
- k304-end 31c4c4236569f88c672e6e5808422718b09f38947de7550e7b8b548fcb13fa6b (7,212 rows)
- k305-end e47ec582320de0421c47da6274216ce3a7054b3fa2b69f51f4acb94fdafe7fef (7,213 rows)
- k306-end 8d1aaddccd65e238d7cced4c4c21c8b8ceec3366343e87d7af6c8dd7ca103768 (7,214 rows)
- k307-end f6b7be0286c3865aee1682345e797beb4e0e8a7fa6386da29622ac3e3e2b7223 (7,215 rows)
- k308-end f36d16a06d6f36df442da4ba9c92cf356e035b2ee2fa769eb815865b91fd6637 (7,216 rows)

The k308-end physical cache (header + 7,216 rows + trailing newline) hashes
to exactly the k308-end pin (file sha256 == pin), re-confirming the
header-carrying-file convention.

## Status guards

- 11x11 empty-board verdict: **UNKNOWN**. No result in this log is a
  board-level claim.
- Class 16930: UNKNOWN. Class 16957: UNKNOWN. All k-numbered rows are
  adoption-pending scratch; WIN/LOSS labels are per-row win/loss-hits on
  their serving class only and become class claims only after chain-owner
  adoption. Nodes and wall_s are bookkeeping, never verdicts.
- The k293..k308 canonical-pin series is scratch pending owner
  adjudication against the fiftieth-host series.

## Next candidates

- k309+ requires worklist rows beyond probe_order 25: regenerate the
  worklist via the published k22 refresh recipe (script f306885e clone +
  reconstructed chain cache + five pinned planning inputs, ~60 s) or wait
  for owner-supplied rows. Note the refresh consumes the k283-end cache,
  which is unaffected by the extension-pin audit.
- Owner adjudication of the k293+ pin series (canonical vs fiftieth-host)
  is the highest-value next step for chain integrity.

## Environment note

Two sandbox resets occurred earlier on this lane; all critical state was
rebuilt from published artifacts (k18 calibration byte-exact, input
40a6aa78 / raw 04975a19). Background batteries survive across tool calls
only under `setsid nohup` detachment, re-confirmed this session.
