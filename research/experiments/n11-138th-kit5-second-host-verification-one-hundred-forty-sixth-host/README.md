# n11 146th host kit 1: second-host verification of the 138th host kit 5 (audit-only)

## Summary

The 146th long-term-lane execution, first kit of the session. This
kit provides the second-host coverage of the 138th host kit 5
(`n11-136th-kit3-second-host-verification-one-hundred-thirty-eighth-host`,
the heaviest kit that remained without second-host coverage), which
itself was the second-host verification of the 136th host kit 3 (the
second-host verification of the 132nd kit, the session-closeout chain
audit of the window (a4303bed, 82cd61b6], 38 commits / 808
path-instances, 257 embedded git-blob pins). The 143rd host gate-lane
log listed the 138th kit 5 and the 139th kit 1 as the remaining
second-host gaps; this kit closes the 138th kit 5. With it, all five
138th host kits have second-host coverage.

Audit-only profile (node + python3 only, no git binary, GitHub via
the connector API). No measurements; machine-verified arithmetic on
published bytes and re-collected connector facts only. Standard 11x11
empty board: UNKNOWN at every point of this kit. All rows
adoption-pending; no verdict consumed; WIN/LOSS adjudication belongs
to the chain owner; nodes/wall_s are df-pn bookkeeping.

## Verified facts (all 38 gates PASS, driver 2 runs byte-identical)

- **[0] Payload integrity**: the 138th kit 5's 4 published files
  (README, output, script, session log) re-fetched from main on this
  host are sha256-exact against its published MANIFEST-sha256 (4/4);
  the published output carries sha256 2da02889....
- **[1] Re-execution of the 138th verifier**: re-run unchanged twice
  on this host, rc=0 both, runs byte-identical and byte-identical to
  the published output/second-host-verification.txt.
- **[2] Downstream payload**: the 136th kit 3's 6 published files
  (README, the run1/run2 captures, the published output, the kit
  script, the session log) are sha256-exact against its own MANIFEST
  and against the PAYLOAD_SHA256 pins embedded in the 138th verifier
  (importlib, no transcription; 6/6 both ways); the two run captures
  carry the same sha256.
- **[3] Mirror reconstruction**: the 132nd kit's 5 published files
  re-fetched from main on this host are git-blob-sha1-exact against
  the 5 PINS132 embedded in the 138th verifier (5/5); the 132nd
  script, loaded as a module from the mirror, embeds 257 unique pins
  and all 257 verify sha1-exact at the repo root through the 132nd
  script's own verify_pins (live, bad=0). The 257 paths were
  re-fetched on this host through the connector (byte-exact).
- **[4] Live re-execution of the 136th kit 3 verifier (stronger than
  the 138th kit's recorded fact)**: the 136th kit 3 script re-run
  unchanged with the freshly fetched mirror as <repo_root> exits 0
  twice (~2 min per run, each dominated by a fresh unchanged
  re-execution of the 132nd script, itself a cascade over the
  130th->126th scripts); the runs are byte-identical to each other
  and to the published output/second-host-verification.txt (sha256
  5b558130...), so every embedded gate of the published kit (input
  integrity incl. the 257 pins, unchanged re-execution recount,
  prose-vs-data, negative controls) re-PASSes on a third host, and
  the 132nd script gains fresh byte-identical executions on a
  fourth host.
- **[5] Live RECOL equality**: this host's own live re-collection of
  the window (a4303bed, 82cd61b6] (independent list_commits walk from
  82cd61b6 back to the exclusive bound + one get_commit per commit,
  detail=stats, perPage=100, ff13e50b in 5 pages; shipped raw as
  output/live-recol-146.json) is IDENTICAL to the LIVE_RECOL embedded
  in the 138th verifier (importlib, no transcription): 38/38 shas in
  the same chronological order, 38/38 committer dates, 38/38
  stats.additions, deletions after absent->0, and 808/808
  path-instances equal in (path, additions) and in order including
  the single raw-null (bc03e55007, census_m8_s16.part02); author ==
  committer dates for all 38 commits (no author-date normalization
  needed in this window; the check is non-vacuous).
- **[6] Arithmetic re-derivation** from this host's live collection:
  addsSum == stats.additions 38/38, window addsSum 242176, delsSum 27
  (7b30ae4a:24 + 712228f1:3), 2 commits with real deletions,
  timestamps strictly increasing, first commit 92db738d, last commit
  the right bound 82cd61b6.
- **[7] Pagination facts re-verified live**: ff13e50b carries 431
  files / 431 additions; this host's perPage=30 pagination reproduces
  the PAGINATION30 embedded in the 138th verifier for all five
  multi-page commits (18fda0e7 [30,12]=42, e7f4e4c1 [30,22]=52,
  e3afa497 [30,0]=30 with the empty-second-page quirk, be38d403
  [30,30,7]=67, ff13e50b [30 x 14, 11]=431); the perPage=100
  pagination of ff13e50b is [100, 100, 100, 100, 31].
- **[8] Negative controls**: tampered copies of the 138th verifier (a
  bumped stats.additions 896->897, a dropped path-instance, a
  tampered payload pin, a tampered pins132 mirror pin, a tampered
  pagination list, a filled raw-null) all exit rc=1.

## Honesty

- The session suffered a full environment reset after the first
  complete verification pass (all gates had passed except one
  driver-constant typo already fixed); the working tree was lost and
  every layer was rebuilt from main on this host: payload re-fetch,
  257-path mirror re-fetch (byte-exact through the connector), a
  fresh live re-collection (identical to the first one in every
  field), and fresh driver runs. The reset is visible in the session
  log; the published kit under verification was never at fault.
- The first driver run (before the reset) had one FAIL (gate 0.2):
  the driver's own embedded published-output sha256 constant was
  mistyped (a dropped hex char). The constant was corrected against
  the published MANIFEST bytes; the corrected driver passes all
  gates.
- The 257-path mirror fetch on this host first went through a raw
  URL fetcher that proved NOT byte-exact: it strips trailing
  newlines and hard-wraps lines at 2000 characters (diagnosed by
  blob-sha1 mismatches at exactly the 2000-char boundary; 203/241
  files failed the pin check). All 257 paths were then re-fetched
  through the connector get_file_contents (byte-exact, proven by
  the 132nd script's own verify_pins, bad=0). The raw-URL fetcher
  must not be used for mirror reconstruction.
- The first live re-collection pass collected ff13e50b with a
  single perPage=100 page (100 of 431 files); the pagination hazard
  was caught by the path-instance count (477 vs 808) and the commit
  was re-collected in 5 pages. All other commits fit in one page.
- A background process started with plain `nohup ... &` is killed
  with the tool call (process group teardown, 0 bytes output);
  `setsid` detachment survives across calls and was used for all
  driver runs.
- The re-execution facts are live facts of this host's runs; the
  driver itself is offline and deterministic.

## Contents

- `README.md` (this file)
- `MANIFEST-sha256` (repo-relative, sha256 of the 4 kit payload files
  plus the session log; the MANIFEST itself is not listed)
- `output/second-host-verification.txt` (driver run, 2 runs
  byte-identical)
- `output/live-recol-146.json` (this host's raw live re-collection:
  38 commits with author and committer dates, stats and full file
  lists, the ff13e50b perPage=100 pagination, and the five perPage=30
  pagination facts)
- `scripts/verify-138th-kit5-second-host-one-hundred-forty-sixth-host.py`
  (offline deterministic driver; usage: `python3 <script> <repo_root>`
  where repo_root mirrors main's layout of the 138th kit 5, the 136th
  kit 3 (6 payload files incl. the run captures), the 132nd kit (5
  files) and the 257 paths pinned by the 132nd script, with their
  session logs)

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes (12643,
13758, 14103, 16513 included) remain UNKNOWN at every point of this
kit. This kit audits session-chain integrity and published
arithmetic only; no measurement was made and no verdict was consumed.
All rows are adoption-pending scratch; WIN/LOSS adjudication belongs
to the chain owner.
