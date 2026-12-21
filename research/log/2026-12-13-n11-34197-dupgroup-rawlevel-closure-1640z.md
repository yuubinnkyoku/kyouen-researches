# 2026-12-13 n11 34197 dup-group raw-level closure (1640z long-lane session, fourth kit)

Session: 1535z long-lane continuation (standard 11x11 weak-solve
lane). Fourth kit of the session, after the remaining-4 class-20418
pins closure (1535z, df9f3698), the block dup-key raws sweep (1615z,
bc66fca3), and the 16513 dup-pins closure (1630z, 12ee2774).

**Standard 11x11 empty board: UNKNOWN.** No verdict consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes are df-pn bookkeeping, not win/loss distance.

## What was done

Raw-level in-repo closure of the complete class-34197 cross-class dup
group (all four pairs, both sides primary raws):

- r3013==r659, r3014==r696 (class 16513): upgraded from the 1630z
  kit's record-level closure to raw level. The 34197-side per-row
  lane raws (knowledge mount `_n11-217th-class34197-lane/output/`)
  are sha256-pinned by the closeout kit's in-repo hashes-manifest.txt
  (458 pins; all 24 consumed files verified), resolving the 1630z
  grounding asymmetry note.
- r3054==r1174, r3058==r1175 (class 34263): NEW closures,
  discharging the 0220z dupkey-scan's two "pending dupkey
  obligations" (both expected LOSS(2), both confirmed node-exact).
  r3058==r1175 also gets a second independent 34263-side grounding
  (162nd-lane mount raws) beyond the reparse Q8 verification.
- All four pairs agree on key/legal/gate verdict+nodes/third
  verdict+nodes AND third ttHits+ttOverwrites at the same 15M cap,
  extending the cross-lane tt-field determinism observation to the
  full group: r3013/r659 3,634,902; r3014/r696 8,872,547;
  r3054/r1174 65,186; r3058/r1175 74,944.
- Closeout S3/S4/S5 and reparse Q3/Q4/Q8 records all cross-agree with
  the raw-derived values.

Result: CLOSURE_OK=258 CLOSURE_BAD=0, two runs byte-identical. S0
pins: 16 in-repo files by git blob SHA-1 + 24 mount raws by sha256 vs
the in-repo 458-pin hashes-manifest.

## Session incident (honest record)

A sandbox environment reset occurred between the 1630z push and this
kit (~16:30Z), destroying the session's local mirror
(`/home/user/inrepo1535/`, `/home/user/kit1630/`). No evidence was
lost: both earlier kits were already published to main (fetch-back
verified), and this kit re-fetched every consumed in-repo file
(blob-pinned again) and re-pinned all mount raws by in-repo
manifests. The knowledge mount itself survived the reset.

## Files

Kit: `research/experiments/n11-34197-dupgroup-rawlevel-closure-1640z-20261213/`
(README, MANIFEST-sha256, scripts/dup_group_34197_rawlevel_closure.py,
output/closure-transcript.txt, output/closure-transcript-run2.txt).
