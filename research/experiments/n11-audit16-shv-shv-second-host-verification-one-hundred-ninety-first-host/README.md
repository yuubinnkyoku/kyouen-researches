# Second-host verification of the 187th host kit (audit-16 SHV second-host verification) (191st host, nominal at build time)

Independent second-host verification of
`research/experiments/n11-audit16-shv-second-host-verification-one-hundred-eighty-seventh-host/`
(the 187th host kit, 6 files) — the first SHV-of-SHV-of-SHV in the
n11 chain. That kit second-host-verified the 181st kit (which itself
second-host-verified the 179th closeout window structural audit 16:
window (19129fa5, fb394c58], 7 commits, 64 changed paths, full blob
census). Verification chain: 179th audit -> 181st SHV -> 187th
SHV-of-SHV -> this kit, the fourth host of the audit-16
re-derivation chain. This kit re-verifies the 187th mirror pins
(three mirrors: the 187th kit itself plus its two runtime inputs),
its unmodified driver reruns, its tamper controls, and — the new
layer — re-derives the audit-16 window live from main with an
independent host, session, fetch, and SHA-1 implementation.
Verification-only: no measurement, no verdict consumption; the
standard 11x11 empty board remains UNKNOWN.

## What this host did (2026-12-07 ~13:1x-13:5xZ)

1. **Mirror fetch with zero manual transcription**: all 6 files of
   the 187th kit, all 5 files of the 181st kit, and all 6 files of
   the 179th kit were fetched from live main via the connector with
   per-file banner git blob sha1 verification during fetch; 17/17
   git blob sha1 exact, 17/17 sha256 pins recomputed locally match
   the pins embedded in the 187th driver (its own M181/M179 tables)
   and the 187th kit's MANIFEST (5/5) plus the MANIFEST itself.
2. **Unmodified 187th-driver reruns**: the mirrored 187th driver ran
   3 times against the mirrored 181st and 179th kits: rc=0,
   byte-identical, md5 `2b4ef88d92247dec30efccd7b37e23d3`, and
   byte-identical with the 187th published capture (sha256
   `63908fa4bf80081a6c3789d0275b00e5030740aea375f441c036d15f442f9a86`,
   29 lines, 21 PASS).
3. **187th-driver tamper controls re-measured live**: T1 fires
   exactly {1.1, 1.2}, T2 {2.1, 2.2, 3.1, 3.3}, T3 {5.3, 5.4}, T4
   {1.1, 1.2, 3.1, 3.3}, T5 fail-closes at {0.4}; all rc=1 —
   exactly the sets published in the 187th README.
4. **Independent live re-derivation of the audit-16 window** (the
   new layer; not a replay of the 187th session's collection; the
   hook the 187th kit explicitly left for a fourth host):
   - `list_commits` from fb394c58 back: exactly 7 commits before
     the boundary 19129fa5, same shas/order as the 187th dataset
     window.
   - `get_commit` for all 7 commits: dates, message first lines,
     stats, and all 64 per-file (filename, status, additions,
     deletions) records re-derived — commits canonical digest
     `a3ec0663fb76c94d318a98a0ad94f91d1e7456664b47a0c35ba7d2b6a77da82d`
     == the 187th pin == the 181st dataset digest.
   - `get_file_contents` at the 7 pinned commit SHAs for all 64
     changed paths (resumable batches; one batch hit the sandbox
     time budget mid-census and was re-run idempotently): census
     canonical digest
     `24fcf3860916e9a0c9a78715f0dfb3776b415c2333051923c015693ee01d59f6`
     == the 187th pin == the 181st dataset digest; totals
     7 commits / 64 paths / +4800 / -7 / 239,945 census bytes /
     60 added / 4 modified all match; blob self-consistency
     (myBlob == bannerBlob) 64/64; added-file lineCount ==
     per-file additions 60/60.
   - This kit's own re-derivation data ships as
     `output/audit16-shv-shv-reverification-data.json` (same record
     shape as the 187th/181st datasets, so a fifth host can
     compare directly).

## Result

**ALL 22 GATES PASS** (`output/shv-shv-verification.txt`, 3 runs
byte-identical, rc=0). The 187th kit's verification of the 181st
kit and the underlying audit-16 window facts are independently
confirmed on a second host with a fresh live re-derivation — the
audit-16 chain (179th -> 181st -> 187th -> 191st) is now
four-host-deep with full digest agreement at every link.

## Verification kit

- `scripts/verify-audit16-shv-shv-second-host-191st.py <mirror-187-dir>
  <mirror-181-dir> <mirror-179-dir>`: 22 gates, offline,
  fail-closed. All three mirror dirs must be fetched fresh from
  live main by the running host. 3 runs byte-identical, rc=0.
- Own negative controls (measured before this README was pinned;
  T2/T3/T4 stage tampered mirror copies on disk so the subprocess
  layer sees them, T1/T5 are in-memory): T1 (mirror-187 README +1
  byte) fires {1.1, 1.2}; T2 (staged mirror-187 reverification data
  +1 newline) is caught by the 187th driver's own manifest intake
  and fires {4.1, 4.3}; T3 (staged mirror-181 capture +1 byte)
  fires {2.1, 2.2, 4.1, 4.3}; T4 (staged mirror-179 dataset +1
  newline) fires {3.1, 3.2, 4.1, 4.3}; T5 (own reverification
  census byte bump) fires {6.3, 6.4}. All fail-closed.

## Honest limits

- The mirror pins and the live re-derivation were collected from
  live main at this session's fetch time; the git blob sha
  comparison verifies content integrity of the fetched text
  end-to-end but does not re-derive shas from a git checkout on
  this host (no repo clone; standing disclosure).
- The census re-fetch reads each changed path at its commit's ref
  via the connector; paths that no longer exist at main would
  still be readable at the pinned commit SHAs, so the census is
  robust to later deletion but depends on the connector's
  historical-ref serving (disclosed).
- One census batch hit the sandbox 60 s time budget mid-run
  (12 of 64 items fetched, progress not yet persisted); the batch
  was re-run idempotently and the final census is complete and
  digest-exact. Disclosed as an experiment fact.
- The 187th kit's own honest limits carry over unchanged.
- check.py/build.py not run on this host (no repo clone; standing
  disclosure).

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}: all closure classes remain UNKNOWN
at all times. No verdicts consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner only. This kit performs no measurement; nodes/wall_s
figures in the audited commits are df-pn bookkeeping owned by
their lanes.
