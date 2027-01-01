# 2027-01-01 21:05Z: n11-12243 battery TAKEOVER8 evidence (1930z long-term lane)

Takeover8 evidence for the stake at log-2027-01-01-2100z-12243-takeover8-stake.md
(commit f1deb58d). All work on a fresh-cold bridge of the published kit.

## Bridge

- Full re-fetch of the published kit at main (post-stake HEAD):
  output/raw 317 files, scripts 8, input 16, root files 19.
- Verification: every file's locally computed git blob SHA matches the
  directory-listing SHA from the GitHub API at fetch time:
  **360/360 OK, 0 bad, 0 missing** (python hashlib blob-sha1 check).
- Engine pins re-verified against the measure/k18cal script constants:
  jsreplay.js sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df,
  third_impl.js sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.

## Fixed audit

audit_12243.py over the bridged tree (audit-first re-parse of the 48
published done keys): **done-keys=48 PASS=48 FAIL=0**. Remaining 15 keys
confirmed: 364405 342815 414387 414284 413619 411887 408666 148406
402015 393825 382480 367896 347118 6721 54559.

## k18cal START bracket (21:03:13Z, this host)

- gate pp1/pp2 @15M: node-exact pin `88,0,15000000,2,2794769` on both
  passes (wall_s ~14 per pass).
- third @15M: pin `third,k18cal,5,88,88,2,3206199,1825665`,
  ttOverwrites=66792, clean, wall_s 10.35.
- Rows appended to output/raw/raw-k18cal-gate.txt /
  raw-k18cal-third.txt (published in this commit).

## Runner plan

Runner r14 (resume-safe, done-marker skip-grep via measure_one_12243.sh,
per-key publish-as-you-go). Host speed: gate ~14 s/pass @15M, third
~10 s @15M. STOP_AT_WIN honored (0 WIN rows in the 48 done keys so far).

Epistemic state: takeover evidence, NOT an adjudication. 11x11 empty
board UNKNOWN. Verdicts NOT consumed. WIN/LOSS adjudication is the chain
owner's exclusive right. All rows adoption-pending scratch.
