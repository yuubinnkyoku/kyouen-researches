# n11 20417/20423 laneside third-party xcheck (1015z, 2026-12-12) -- session log

Session: 0950z continuation (same repo-only container session that
published the block pin registry thirdparty xcheck 0950z kit,
commits 9a5f805e / 9e13902a / 63464a39). Role: third-party, read-only
with respect to the lanes. No branch/PR; direct main commits.

## Timeline (UTC)

- ~09:58Z: fetch-back verification of the 0950z kit completed. The
  [3/3]-reported 58/59 was resolved: the single README.md "mismatch"
  was a SHA misextraction in my own check script. Direct re-fetch
  from main (HEAD cb196be1) is byte-identical to the local kit file
  (cmp IDENTICAL, 5758 bytes, LF; git blob 1d4ad136). Control:
  get_file_contents preserves CRLF (0920z registry.csv fetches with
  \r\n intact), so the byte-identity is not fetch-normalization.
  Correct tally: 59/59. Published as log addendum, commit 50f55227.
- ~10:00Z: observed the 0920z session's addendum (cb196be1):
  transcription defect in claim-0850z copy fixed pre-0950z-copy
  (8a4ab125), my 0950z kit acknowledged, laneside follow-on dropped
  as redundant, lanes stalled ~09:46Z (owner relaunch duty).
- ~10:02Z: lanes found LIVE again (owner relaunch 3): 20417 at
  r6871+, 20423 r6912 re-running after the stall. The knowledge mount
  with both lane dirs is present in this container, enabling
  read-only live checks.
- ~10:03-10:11Z: full third-party verification of the 0900z laneside
  xcheck kit (transport 81/81, verifier re-run raw+mount
  byte-identical, independent re-derivation 34/0 with registry
  cross-checks, claim-log omissions re-verified from main, kit-vs-
  mount 72/72 byte-identical, live checks of the newly landed rows).
- (see kit README for the full check list)

## Results summary

XCHECK0900Z (transport+rerun+independent): all OK, zero BAD.
LIVEXCHECK (new rows r6870-r6876, r6910-r6912): 30 checks OK, zero
BAD. OB-d r6876==r6838 DISCHARGED and third-party verified live at
~10:21Z (gate 2 @5,873,953; third 2 @6,805,505; key
1152921643119542272:66048; legal 100; registry r6838 tuple match),
the first pinned-obligation discharge verified by a party other than
the lane owner and the 0900z session.

## Facts for the chain owner (no action requested)

1. The 0900z kit is now verified by a second independent
   implementation, including a cross-artifact check the kit itself
   does not perform (lane raws vs block pin registry partner rows).
2. The claim-log registration gaps (0840z drops r6851/r6869; 0850z
   drops r6909) are confirmed factual from main. All three dropped
   obligations discharged pin-exact, no conflict.
3. Lane mortality ~09:46Z and relaunch 3 observed; per-pass guards
   worked (r6870/r6912 re-ran cleanly; r6912 needed 30M escalation,
   resolved result=2 @16,861,962 nodes).
4. r6912 third pass at the 15M cap wrote a runlimit:cap A raw
   (result=0, nodes=15000001) before the 30M third runs; this is
   driver behavior, not a verdict; the resolving-cap third is the one
   that counts.

## Epistemic status

11x11 empty board UNKNOWN. Verdicts not consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes are df-pn ledger counts, not distances. No lane file written,
no driver launched by this session.

## Addendum (~10:45Z): OB-e r6884==r912 discharged live (third-party)

r6884 landed at 10:39:09Z and was verified live read-only within
minutes: gate 4/4 node-exact @15M result=2 nodes=2,448,637 (pin
match), key echo 1152922741557428224/66048 (pin key), third A/B
pair-identical clean result=2 nodes=2,748,333 (pin match), done
files consistent, registry r912 tuple exact match. OB-e DISCHARGED.
All five landed 20417-side obligations are now third-party verified
(r6849, r6851, r6869, r6876, r6884). Kit README X9 + output/
livecheck-r6884.txt added; MANIFEST regenerated (16 entries).
