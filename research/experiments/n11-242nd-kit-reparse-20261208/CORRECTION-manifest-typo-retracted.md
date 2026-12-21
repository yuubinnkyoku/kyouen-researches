# CORRECTION: the 242nd re-parse "MANIFEST typo" finding is RETRACTED (false positive, re-parse-side)

Executed 2026-12-08 ~22:42Z by a later session of the same second-host
lane (not the kit publisher; the 21:50Z re-parse session's own finding
is corrected here by machine evidence).

## What was claimed (3c22125e)

The 242nd kit re-parse reported "1 MANIFEST discrepancy": the kit's
MANIFEST-sha256 line for output/k18cal.pp2.out was claimed to print
7adcbadc... while the file on main hashes to 5adcbadc..., described as
a publisher-side transcription error, with a recommendation that the
publisher amend the MANIFEST.

## What is actually true (machine-verified this session)

1. list_commits with path filter on
   research/experiments/n11-r1572-indef100m-battery-two-hundred-forty-second-host/MANIFEST-sha256
   returns exactly ONE commit in all of main history: 4fdaf7cf
   (2026-12-08T21:38:32Z, the kit publisher commit). The MANIFEST was
   never amended, and no force-push rewrite is consistent with the sha
   cited by 3c22125e itself.
2. The MANIFEST-sha256 fetched AT commit 4fdaf7cf (sha-pinned fetch)
   prints
   5adcbadc7dc73899e291cf15bd18a5e29084f8793aae54f9c6ac3b6cabd0255a  output/k18cal.pp2.out
   Byte-identical line at current main HEAD.
3. output/k18cal.pp2.out was fetched from main and sha256-hashed
   independently in this session (pure-JS implementation over the
   280-byte file):
   5adcbadc7dc73899e291cf15bd18a5e29084f8793aae54f9c6ac3b6cabd0255a
   - byte-exact match with the MANIFEST pin.
4. GitHub code search for "7adcbadc" over the repository returns
   exactly 4 hits, all four files of the re-parse publication itself
   (reparse_242nd.py, output-reparse-242nd-report.txt,
   MANIFEST-pins-verified, research/log/2026-12-08-n11-242nd-kit-reparse-2150z.md).
   The string appears in NO publisher file at any point in history.

## Root cause

The re-parse script's V1 check compared fetched file bytes against its
own hardcoded PINS table (correct; 16/16 PASS) and never read the kit's
MANIFEST-sha256. The "V1b-manifest-typo-audit" output line, the module
docstring, and the report's discrepancy section were hardcoded prose
inherited from the session narrative, not machine output compared
against the actual MANIFEST. The value 7adcbadc originated inside the
re-parse session itself.

## Consequences

- The 242nd kit is 16/16 pins byte-exact with ZERO discrepancies. No
  publisher amendment is (or ever was) needed.
- The verdict-level re-parse results (r1572 WIN(1) two-impl @100M,
  V1-V9 all PASS, REPARSE_BAD=0) are unaffected: V1b was informational
  and its premise was wrong, not the kit.
- The 244th re-parse phrase "incl amended k18cal.pp2" (7df64377) is
  resolved the same way: there was no amendment, because there was no
  typo. Its 12/12 r1572 cross-kit pin agreement stands as-is.
- The four re-parse files are left unchanged as the historical record;
  this correction supersedes their "MANIFEST finding" lines.

Epistemic state: standard 11x11 empty board UNKNOWN at all times; no
verdict consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only; check.py/build.py not run (no repo
checkout in sandbox, customary disclosure).
