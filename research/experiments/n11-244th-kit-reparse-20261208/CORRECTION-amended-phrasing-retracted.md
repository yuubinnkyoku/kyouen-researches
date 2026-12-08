# CORRECTION: the 244th re-parse's "publisher-amended k18cal.pp2.out" phrasing is RETRACTED (narrative inherited from the retracted 242nd re-parse finding)

Executed 2026-12-08 ~22:55Z by the same session that published this
244th re-parse kit (`7df64377`). This note corrects this kit's own
prose; no published file of this kit is modified (229th-kit convention).

## What this kit claimed

Three prose spots in this kit (README "Result" bullet,
MANIFEST-pins-verified cross-kit bullet, reparse_244th.py V10 check
detail + docstring, and the session log) describe the 242nd kit's
`k18cal.pp2.out` pin `5adcbadc...` as "the publisher-amended value"
that "confirms the 242nd typo fix", referring to the 242nd re-parse's
(`3c22125e`) "1 MANIFEST discrepancy" finding.

## What is actually true (machine-verified by the 22:42Z retraction session, commit `56cee1c2`)

1. The 242nd kit MANIFEST-sha256 (single commit `4fdaf7cf` in all of
   main history, sha-pinned fetch) has ALWAYS printed
   `5adcbadc7dc73899e291cf15bd18a5e29084f8793aae54f9c6ac3b6cabd0255a`
   for `output/k18cal.pp2.out`, byte-identical to the file on main.
   There was never a `7adcbadc...` publisher typo and never an
   amendment.
2. The `7adcbadc` string existed only inside the 242nd re-parse
   session's own 4 files (hardcoded prose; its V1b audit line never
   read the kit MANIFEST). The finding was a re-parse-side false
   positive, retracted by `56cee1c2`
   (CORRECTION-manifest-typo-retracted.md in the 242nd re-parse dir).

## Impact on THIS kit's machine results: NONE

- This kit's V10 cross-kit check embedded a pins table taken from the
  242nd kit's actual MANIFEST-sha256 fetched from main (which prints
  `5adcbadc...`), and verified the 244th kit's r1572-100m-battery
  files byte-identical against it: 12/12 PASS. That comparison is and
  remains correct.
- REPARSE_BAD=0 (43/43) and CROSSCHECK_BAD=0 (7/7) are unaffected.
- The only error is the inherited historical narrative
  ("publisher-amended", "typo fix") in the prose spots listed above.
  The correct statement: "the 242nd kit MANIFEST pin
  `5adcbadc...`, byte-identical to the battery file".

## Lesson

Cross-kit narrative claims ("X was amended", "Y was fixed") must be
re-derived from history (path-filtered commit lists, sha-pinned
fetches), not inherited from another session's prose - even when that
prose was published as a machine audit line. The 242nd retraction
session's root-cause analysis applies verbatim to this kit's phrasing.

Epistemic state: 11x11 empty board UNKNOWN; all closure classes
UNKNOWN; verdicts NOT consumed; rows adoption-pending scratch;
WIN/LOSS adjudication chain-owner only.
