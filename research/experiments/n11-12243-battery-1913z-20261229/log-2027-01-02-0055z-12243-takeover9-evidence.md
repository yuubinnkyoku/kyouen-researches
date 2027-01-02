# 2027-01-02 00:55Z: n11-12243 battery TAKEOVER9 evidence (0030z long-term lane)

Bridge evidence for the takeover9 stake (62b0c444). Full rebuild from
main @ 9a2e1f7e (no pre-stake local state reused; fresh sandbox).

## Bridge: 227/227 files byte-exact vs git blob SHAs

Re-fetched from main and git-blob-SHA-1 verified byte-exact:
- 12 scripts/docs: README.md, MANIFEST-sha256, all 8 scripts/
  (audit_12243.py, build_verdict_12243.py, jsreplay.js,
  k18cal_12243.sh, measure_one_12243.sh, merge_raw_12243.sh,
  parallel_slice_12243.sh, third_impl.js), input/keys-12243.txt,
  input/k18.csv. 12/12 blob SHA match.
- 53 done keys x 4 per-key raws (done/gate/legal/third): 212/212
  blob SHA match.
- raw-k18cal-gate.txt, raw-k18cal-third.txt (pre-append state),
  audit-ck43-2125z.log: 3/3 blob SHA match.
Total 227/227 OK, 0 mismatch. Engine sha256 pins:
jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
OK, third_impl.js
08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998 OK
(the same pins measure_one_12243.sh enforces at runtime).
Kit MANIFEST-sha256 spot-check: 27/27 of the fetched covered files
match; the 17 uncovered entries are historical logs not refetched
(this session touches none of them) plus the two append-only
raw-k18cal files whose published state predates this session's
START bracket (updated rows pushed in this commit).

## Fixed audit: 53/53 PASS FAIL=0

audit_12243.py over the bridged tree: AUDIT done-keys=53 PASS=53
FAIL=0, REMAINING 10 keys: 411887 408666 148406 402015 393825
382480 367896 347118 6721 54559. Row-for-row identical to the
published audit-ck43-2125z.log (diff clean). Saved as
output/raw/audit-takeover9-0030z.log.

## k18cal START bracket: PASS

- gate pp1/pp2 @15M: `k18cal,15000000,pp1,replay,0,5,88,0,15000000,2,2794769,...`
  and pp2 identical - 2/2 node-exact 2,794,769, result=2 (14s each).
- third @15M: `third,k18cal,5,88,88,2,3206199,1825665,...,clean,quads=95670,ttOverwrites=66792,memoPower=22`
  - pins matched (3,206,199 / 1,825,665 / ttOv 66,792).
Rows appended to raw-k18cal-gate.txt / raw-k18cal-third.txt
(published in this commit, append-only junction clean: previous
tail was the takeover8-era rows).

## Drive plan

Per-call measure_one_12243.sh rounds (maxpar 2, skip-grep resume),
publish-as-you-go ck44+ in published priority order: 411887 408666
148406 402015 393825 382480 367896 347118 6721 54559.
STOP_AT_WIN honored by the caller's launch loop.

Epistemic state: 11x11 empty board UNKNOWN. Verdicts NOT consumed.
WIN/LOSS adjudication is the chain owner's exclusive right. All
rows adoption-pending scratch.
