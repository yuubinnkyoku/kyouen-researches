# 2026-12-13 n11 16513 dup-pins in-repo closure (1630z long-lane session, third kit)

Session: 1535z long-lane continuation (standard 11x11 weak-solve
lane). Third kit of the session, after the remaining-4 class-20418
pins closure (1535z kit, commit df9f3698) and the block dup-key raws
sweep (1615z kit, commit bc66fca3).

**Standard 11x11 empty board: UNKNOWN.** No verdict consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication chain-owner
only; nodes are df-pn bookkeeping, not win/loss distance.

## What was done

In-repo closure of the four cross-class dup pins registered by the
class-16513 lane completion kit (1050z), from published repo
materials only:

- 205th SHV pins r668==r1136, r703==r1137 (class 34263): both sides
  fully raw-grounded in-repo (16513 lane completion kit raws vs the
  173rd-host 34263 segment kit raws). Key, legal, gate verdict+nodes
  (4/4 node-exact both sides), third verdict+nodes (A/B
  node-identical clean both sides), ttHits, quads and ttOverwrites
  all equal (same 15M cap).
- Fwd anchors r659==r3013, r696==r3014 (class 34197): discovered this
  session that the "future class-34197 lane" the 16513 README points
  its anchors at had in fact already closed on Dec-9, so the anchor
  obligations are already discharged. Verified the discharge in-repo:
  r3013/r3014 (closeout preverify S3/S4/S5 + independent reparse
  Q3/Q4/Q8 + third-party dupkey-scan, three independent in-repo
  records; per-row raws not in repo, snapshot lists sizes only)
  reproduce r659/r696 node-exact (gate 6,674,221 / third 7,828,962;
  gate 10,959,714 / third 13,066,851), keys equal.
- 131st premeasure cross-check of all four rows' thirds, including
  ttHits/ttOverwrites field equality with the lane thirds.
- pincheck_16513.py PINS constants + pincheck-16513.txt transcript
  PASS lines all match the raw-derived values.

Result: CLOSURE_OK=282 CLOSURE_BAD=0, two runs byte-identical, all 24
consumed files transport-pinned by git blob SHA-1 against main's
directory listings.

## Erratum group (machine-determined, recorded not repaired)

- E1: 16513 README §3 "r668 gate+third PASS (1 @5,638,072 / ...)":
  typo, true gate 5,638,052 ("5638072" in no kit record).
- E2: 16513 README §3 r659 fwd anchor "WIN @7,828,962/9,842,426":
  wrong on both numbers vs the gate/third format used for r696; first
  number is the THIRD value, and 9,842,426 matches no r659 record
  repo-wide (occurs only in an unrelated math kit JSON). True anchor
  gate @6,674,221 / third @7,828,962.
- E3: pincheck_16513.py docstring "gate 1 @6,674,215": docstring-only
  typo; PINS constant 6674221 is correct.
- F3: 16513 kit MANIFEST-sha256 README.md entry stale (931fb745...
  vs actual 60afb758...); all other locally-checkable entries match.
  Same class as the 0800z 20423-xcheck stale README entry
  (FINDING-2 of the 1615z log).
- OBS: the README's "future class-34197 lane" phrasing predates the
  34197 closeout; anchors now discharged (verified here).

## Not done this session (lane containers unreachable)

- 4137 lane (deadline 21:04Z) and 4725 lane driver-state recovery:
  scheduled task runs without the desktop app, no lane container
  access. Next session: recover state, run complete_4137.sh if
  finished, pincheck r2317==r350, completion kit.
- FINDING-1 (20423 kit missing gather/raw-gate-passes publication)
  still owner-side open; partial mitigation candidate (raw-done
  snapshot .done cross-check) not attempted this session.

## Files

Kit: `research/experiments/n11-16513-dup-pins-inrepo-closure-1630z-20261213/`
(README, MANIFEST-sha256, scripts/dup_pins_closure_16513.py,
output/closure-transcript.txt, output/closure-transcript-run2.txt).
