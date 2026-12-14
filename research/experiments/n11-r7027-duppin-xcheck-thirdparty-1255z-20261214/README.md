# Third-party xcheck of the r7027 dup-pin side kit (1250z) — XCHECK PASS, 1 FINDING (documentation accuracy), 1 DOC-NOTE

Cross-lane third-party re-verification of
`research/experiments/n11-r7027-duppin-side-1250z-20261214`
(published 12:55:44Z, commit 2384c995, by the parallel 1230z session;
discharges the r7027==r351 backward dup pin, class-5842 partner row,
claim fd8167b3 published before measurement). This xcheck ran in the
same fresh 1230z long-term-lane sandbox that produced the 5rows-kit
xcheck (Addendum 13, a9c2e742) and the r7026 dup-pin kit xcheck
(Addendum 14, ff787379): every input was fetched from main and
re-hashed locally before any check.

## X1 transport (independent implementation)

All 21 files listed in the target kit's `MANIFEST-sha256` were fetched
from main and verified: **21/21 OK, 0 mismatch, 0 missing**. The four
0-byte `.err` files cannot be fetched via the GitHub contents API
(0-byte schema limitation, recorded in Addendum 14); they were created
locally as empty files and hash as the empty-file sha256
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855,
matching the manifest pins exactly (consistent with the "empty stderr"
claim). Re-derived inside `xcheck_r7027duppin.py` (X1) so the
published run logs carry the per-file results.

## X2 published verifier re-run

`verify_r7027_duppin.py` was executed twice against the fetched kit:
**R7027DUPPIN_OK checks=71 BAD=0, exit 0, both runs byte-identical,
and byte-identical to the published `output/verify-run1.txt` /
`verify-run2.txt`** (sha256
39f37e2ee2ec9d9462f0d4730aed6c8b3457d75c750a50d2ff53512bdd75c772).
Copies pinned here as `output/verify-rerun1.txt` / `verify-rerun2.txt`.

## X3 independent re-implementation (xcheck_r7027duppin.py, 170 checks)

Written from scratch; does NOT reuse `verify_r7027_duppin.py` code.
**XCHECK_R7027DUPPIN_OK checks=170 BAD=0, run twice byte-identical**
(sha256 6d24df88bf67bb528f706de9056f0d7fe0770f9d64b2959c8dc93d2f2b10692a).
Re-derives the full discharge from the kit files plus two independent
published primary sources (pinned under `reference/`):

- X1 transport: 21 manifest sha256 checks.
- X2 dup key re-derived from the PINNED probe worklist (lane mount
  `probe-worklist.csv`, sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa):
  lines 352 (r351) / 7028 (r7027) both carry s5_index 153617, key
  1729945206864740352:128, legal 92; serving classes 5830 / 5842; the
  kit's worklist excerpt is byte-identical to both pinned lines and
  header.
- X3 input CSV: exact 11-field bytes, lo/hi/legal from worklist
  line 7028.
- X4 gate battery: per-pass field-by-field (id, stones=5, legal=92,
  is_or=0, budget=15000000, result=1, nodes=10602098, numeric wall_s,
  dup key, `# replay_done rows=1`, empty stderr), 4/4 node-exact,
  fields4-8 == `92,0,15000000,1,10602098`.
- X5 third pair: A and B each checked field-by-field (row=7027,
  stones=5, legal 92/92, result=1, nodes=12400367, secondary
  6762508, key, clean, quads=95670, ttOverwrites=8206063,
  memoPower=22); **A/B differ ONLY in wallS** (diff fields == [8],
  i.e. field 9 1-based).
- X6 markers: `r7027.done`, `r7027.third.done`,
  `r7027.gate.fields4-8` exact bytes.
- X7 measure.log hygiene: START line with bin/third pin prefixes and
  pid, timestamps monotonic, **START 12:51:35Z strictly after the
  claim publication fd8167b3 (12:51:17Z)**, gate/third/DONE lines
  carry the ledger values, no HARD_ERROR/FINDING/NOT_NODE_EXACT/
  PAIR_MISMATCH/PIN_FAIL/INDET tokens.
- X8 driver disclosure: BIN pin
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
  third pin
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998,
  15M gate budget / third cap, third args from the pinned worklist
  row, empty-output HARD_ERROR hardening (1215z lesson), nice 19,
  foreground (no nohup, no background lines).
- X9 chain-row consistency: r351 chain row
  `s5verdict,1729945206864740352,128,5,1,10602098` key/stones/
  result/gate-nodes agree with the kit gate values; extension pin
  b05bcbd5f7cfb1804846ec599caa5d3a1e8d5a8e4ac8d9ab5b5e90266d8e8087
  shape-checked (primary-source corroborated).

The ARMED r351 ledger values were independently corroborated by this
session directly from the 78th host primary log on main
(`research/log/2026-12-03-n11-class5830-wl351-wl356-six-win-rows-seventy-eighth-host.md`):
WIN(1), gate 10,602,098 (4/4 fresh-cold @15M), third pair
12,400,367 / 12,400,367 clean @15M, ttOverwrites 8,206,063,
cross-reset node-exact on both sides of an infra reset. The relevant
lines are pinned as `reference/r351-78th-host-ledger-excerpt.txt`.

**Result: the r7027==r351 dup group is independently confirmed
FULLY-VERIFIED at the r5947==r597 standard: zero WIN/LOSS conflicts,
zero node mismatches, both implementations, different measurement
contexts (78th host 2026-12-03 vs side kit 2026-12-14).**

## X4 FINDING (documentation accuracy; does not affect the measurement)

The claim (fd8167b3) and the kit README state that the r7027==r351
dup pair was "present in NO pincheck script or ledger found on main
(searched r7027 / r351 / the key)". **This is inaccurate.** The 92nd
host's full duplicate-key map
(`research/experiments/n11-r445-end-worklist-structure-kit-ninety-second-host/output/worklist-duplicate-key-map-r445end.csv`,
commit 27f37f90, published 2026-12-03T18:41:39Z, 11 days before the
claim) already enumerates this exact pair:

```
lo,hi,row_count,rows,in_chain_r445end,in_chain_verdict,in_chain_nodes
1729945206864740352,128,2,351:5830;7027:5842,1,1,10602098
```

The 92nd-host kit README describes this file as "the full duplicate-key
map (every worklist key that serves two or more rows)". The pair's
dup status, both row ids, both serving classes, and r351's in-chain
verdict/nodes were therefore already on main. The same "present in NO
... ledger" statement is repeated in the dup-horizon census session log
(`research/log/2026-12-14-n11-class5842-5596-dup-horizon-census-1250z.md`,
commit 153a9f12, "Discovery provenance" paragraph). The substantive work
remains valid and valuable — no pincheck script armed the pin, no
dup-obligation tracked it, and the early discharge measurement passes
every independent check above — but the "discovery" attribution
should be corrected by the chain owner to a pin-arm proposal drawn
from an existing published enumeration (the claim's own key search
would have surfaced this file). Evidence pinned as
`reference/dupkey-map-r445end-hit.txt`.

## X5 DOC-NOTE (comment-only)

`scripts/measure_r7027.sh` carries a stale header comment copied from
the r7026 driver: it says "r2328==r7027 forward dup pin ... Expected
(r2328 ledger)" and mixes r2328's third value (4,391,254) with
r351's gate value (10,602,098). The kit's actual subject is
r7027==r351 (backward pin). The functional path was verified correct
(input key/caps/row args and all recorded values match the
r7027==r351 protocol; the driver performs no expected-value comparison
itself). No impact on the measurement or the verifier.

## Epistemic state

Standard 11x11 empty board UNKNOWN (unchanged). result=1 values are
per-row df-pn gate results for one specific probe position, not board
verdicts; nodes are df-pn ledger counts, not distances; both rows
remain adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
adjudication is chain-owner only. check.py / build.py not run (no
repo checkout in this sandbox; n11-lane convention). User's computer
unreachable (scheduled task run).
