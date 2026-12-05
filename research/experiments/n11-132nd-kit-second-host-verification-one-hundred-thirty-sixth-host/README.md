# n11 136th host kit 3: second-host verification of the 132nd kit (session-closeout chain audit of the window (a4303bed, 82cd61b6])

Experiment date: 2026-12-05. Long-term lane, 136th host execution, third
kit of the session (after the 134th-kit-3 second-host verification and
the (b154f8d2, 055eb25e] closeout chain audit). Audit-only profile
identical to hosts 104-135 (no compiler toolchain, no git binary, direct
network 403, node + python3 only, GitHub via the connector API; cgroup
1-core CPU quota and ~1 GB memory limit). No measurements were made in
this kit and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Target

The 132nd host's session-closeout chain audit kit (namespace
`n11-session-closeout-chain-audit-one-hundred-thirty-second-host`,
commit ad043942): a 941-line script embedding 257 git-blob-sha1 pins,
a 38-commit RECOL of the window (a4303bed, 82cd61b6], DATES,
RAW_NULLS, DELETIONS, the three 130th-kit closures and the empty-blob
incident record, which re-executes the 130th kit 1 script (itself a
cascade over the 126th script) before printing its 98-line verdict.
Its audit content was single-host until this kit: the 132nd script
is now re-executed unchanged on a second host.

## Work

- Mirror rebuilt from the connector byte-exactly: all 257 pinned
  paths of the 132nd script plus the 132nd kit's own five published
  files (script, output, audit log, README, session log), each
  git-blob-sha1-verified locally before any check ran (257/257 and
  5/5 exact; one fetch of the 262 was interrupted by the sandbox
  time budget and was re-fetched, all shas identical on retry).
- The published 132nd script re-executed UNCHANGED twice on this
  host (both rc=0, ~121 s per run, dominated by the 130th->126th
  cascade): both captures byte-identical to its published output
  (md5 `97a2de1d0ca8e73a6a67e34673c108b3`, 98 lines) and to each
  other. The kit verifier adds one more fresh unchanged re-run
  from the repo tree (rc=0, byte-identical again): the script
  thereby has four byte-identical executions across two hosts.
- Kit verifier (offline, deterministic, layers [0]-[3] with
  negative controls) run three times: all rc=0, FAILURES: 0,
  stdout byte-identical (md5 `1fd7d3a7fd8d572f443a474299671c35`,
  30 lines).

## Layers

- **[0] Input integrity**: the 132nd kit's five published files are
  git-blob-sha1-exact (5/5 pins); the script loaded as a module (no
  transcription) embeds 257 unique pins, all 257 sha1-exact at the
  repo root; its structural constants recount (38-commit RECOL
  ending at 82cd61b6, exclusive start a4303bed, 3 window kit
  commits, 3x5 130th-kit published files, measurement commit
  92db738d with 896 adds and 11 win rows, incident part02 247144
  bytes / 2122 lines, K18_NODES 3206199); its own recount baseline
  is clean (808 paths, 38/38 addsSum == stats.additions, 0 absent,
  raw-null match, page sums ok).
- **[1] Unchanged re-execution recount**: the two captures
  published as this kit's run1/run2 outputs are byte-identical to
  each other and to the 132nd published output; the verifier's own
  fresh re-run from the repo tree is rc=0 and byte-identical again.
- **[2] Prose-vs-data**: the 132nd kit's published prose claims
  (README + session log) recount from its published bytes: script
  md5 `5b2e329371f3eb4524466688200b8f23` / 941 lines, output md5
  `97a2de1d0ca8e73a6a67e34673c108b3` / 98 lines with FAILURES: 0,
  README 12260 bytes stating 257 pins and both md5s, session log
  blob sha1 `92db8417e013...` stating both md5s.
- **[3] Negative controls**: a tampered blob pin is detected by the
  132nd script's own verify_pins on a synthetic tree (bad==1; the
  end-to-end rc=1 path re-runs the ~2-minute cascade by design and
  is not repeated here); a missing blob pin raises FileNotFoundError
  in the same verify_pins (detection by crash, matching the
  script's fail-hard pin policy); a tampered capture byte breaks
  both the byte-identity and the md5 guard; no-op replace guards
  hold.

## Provenance

All 262 files (257 script pins + the 132nd kit's five published
files) were fetched byte-exact via the connector (get_file_contents)
at the pre-publication HEAD and git-blob-sha1-verified locally
before any check ran. The verifier reads only the repo tree at run
time; no network is used at run time. Re-running the verifier takes
~2 minutes (one fresh 132nd-script re-execution) and requires the
257 pinned paths to be present and exact under the repo root.

## Reproduce

```
python3 research/experiments/n11-132nd-kit-second-host-verification-one-hundred-thirty-sixth-host/scripts/verify-132-second-host-one-hundred-thirty-sixth-host.py <repo-root>
```

Expected: rc=0, `FAILURES: 0`, stdout byte-identical to
`output/second-host-verification.txt` (md5
`1fd7d3a7fd8d572f443a474299671c35`, 30 lines).
