# n11 16513 dup-pins in-repo closure (1630z Dec 13, third-party session)

Third-party (no lane owned, nothing written to any lane dir) in-repo
closure of the four cross-class duplicate-key pins registered by the
class-16513 lane completion kit
(`research/experiments/n11-16513-lane-completion-1050z-20261213/`,
takeover session 1050z Dec-13). Every check is re-derived from
published repo materials only (GitHub API transport, pinned by git
blob SHA-1 against the directory listings of main); no lane container,
no engine re-run, no mount-local state.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (including 16513,
34263, 34197) UNKNOWN at all times. No verdict is consumed by this
closure; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only; nodes/wall_s are df-pn bookkeeping,
not win/loss distance.**

## Result: CLOSURE_OK=282 CLOSURE_BAD=0 (2 runs byte-identical)

## Pins closed

| pin | partner side | grounding |
|-----|--------------|-----------|
| r668 == r1136 (class 34263, 205th SHV pin) | 173rd-host segment kit 1128-1180 | full per-row raws BOTH sides (gate 4/4 pp + third A/B) |
| r703 == r1137 (class 34263, 205th SHV pin) | 173rd-host segment kit 1128-1180 | full per-row raws BOTH sides |
| r659 == r3013 (class 34197, fwd anchor) | closeout preverify kit + closeout reparse kit + inflight dupkey-scan | record level (see below) |
| r696 == r3014 (class 34197, fwd anchor) | closeout preverify kit + closeout reparse kit + inflight dupkey-scan | record level |

- r668/r703 (SHV pins): both sides have complete in-repo raws
  (gate 4-pass batteries node-exact, third A/B pairs node-identical
  clean). Pairs agree on key, legal, gate verdict+nodes, third
  verdict+nodes, ttHits, quads, and ttOverwrites (same 15M cap:
  r668/r1136 ttOverwrites=2,413,231; r703/r1137 ttOverwrites=211,137).
- r659/r696 (fwd anchors): the 16513 kit README records them as
  "forward anchors for the future class-34197 lane ... that lane must
  reproduce them node-exact". The class-34197 lane in fact closed on
  Dec-9 (closeout preverify 0625z + reparse 0650z), i.e. BEFORE the
  16513 lane completed (Dec-13); the anchor obligation is therefore
  already discharged, and this kit machine-verifies the discharge:
  r3013 reproduces r659 node-exact (gate WIN(1) @6,674,221 @15M,
  third WIN(1) @7,828,962 @15M) and r3014 reproduces r696 node-exact
  (gate WIN(1) @10,959,714, third WIN(1) @13,066,851), keys equal
  (1153202980657299457:67108864 / 1152921505680588801:67109120).
  Grounding asymmetry (honest record): the 34197 per-row raws are NOT
  in the repo (the closeout snapshot lists them by size only), so the
  34197 side is grounded in three independent in-repo verification
  records: the owner closeout preverify output (S3/S4/S5), the
  second-session from-scratch reparse output (Q3/Q4/Q8, independent
  implementation), and the third-party inflight dupkey-scan. All
  three agree with the 16513 side's full raws.
- 131st-premeasure cross-check: the four rows' third values also match
  the 131st premeasure CSV (independent session), including
  ttOverwrites/ttHits field equality with the lane thirds.
- pincheck_16513.py PINS constants and the pincheck-16513.txt
  transcript PASS lines all match the raw-derived values.

## Erratum group (machine-determined, recorded not repaired)

- E1: the 16513 kit README §3 prints "r668 gate+third PASS
  (1 @5,638,072 / ...)" — typo. True gate nodes 5,638,052 (raws, CSV,
  pincheck constant, transcript, and the 34263 partner side all say
  5638052; "5638072" appears nowhere in any kit record).
- E2: the same README's r659 fwd anchor "WIN @7,828,962/9,842,426" is
  wrong on both numbers relative to the gate/third format used for
  the r696 anchor: the first number is the THIRD value (7,828,962),
  and 9,842,426 matches no r659 record in the repo (repo-wide code
  search: the digit string occurs only in an unrelated math kit's
  JSON). True anchor: gate @6,674,221 / third @7,828,962.
- E3: pincheck_16513.py's docstring says "gate 1 @6,674,215" for the
  r659 fwd anchor — docstring-only typo; the PINS constant is 6674221
  and every record agrees on 6,674,221.
- F3: the 16513 kit's MANIFEST-sha256 README.md entry is stale
  (931fb745... vs the published README's actual sha256
  60afb758...; git blob b187a480...). All other locally-checkable
  MANIFEST entries match. Same defect class as the 0800z 20423-xcheck
  kit's stale README entry (FINDING-2 of the 1615z session log);
  likely a README edit after manifest generation. Cosmetic,
  non-verdict.
- OBS: the README's "future class-34197 lane" phrasing predates the
  34197 closeout (lane launched Dec-7, 34197 closed Dec-9, 16513
  completed Dec-13); the anchors are now discharged (verified here).

## Method

From-scratch parser (`scripts/dup_pins_closure_16513.py`, independent
implementation; no reuse of any prior kit script) re-derives every
claim from the pinned local copies:

- S0: git blob SHA-1 of all 24 consumed files vs the GitHub
  directory listings of main (transport pinning).
- S1: 16513 side, rows 659/668/696/703: CSV + facts + gate 4/4
  node-exact + third A/B node-identical clean + 131st premeasure
  (incl. ttHits/ttOverwrites) + pincheck transcript + PINS constants.
- S2: 34263 side, rows 1136/1137: same battery + input csv key/legal.
- S3: 34197 side, rows 3013/3014: closeout S3/S4/S5 lines, reparse
  Q3/Q4/Q8 lines, dupkey-scan PASS lines, snapshot file-size entries.
- S4: pair closures (key/legal/verdict/nodes equality; ttOverwrites,
  ttHits, quads equality for the same-cap SHV pairs).
- S5: erratum group machine-determination (E1/E2/E3/F3/OBS).

check.py / build.py were not run (no repo checkout in sandbox;
convention disclosure as in prior kits). User's computer unreachable
(scheduled task run); the 4137/4725 lane containers are likewise
unreachable this session.

## Files

- `scripts/dup_pins_closure_16513.py` — from-scratch closure checker.
- `output/closure-transcript.txt` — run 1 (CLOSURE_OK=282 BAD=0).
- `output/closure-transcript-run2.txt` — run 2, byte-identical to run 1.
- `MANIFEST-sha256` — pins of all files in this kit.
