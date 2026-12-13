# Session log: cohort C manifest-repo audit, first publication (1920Z, 2026-12-13)

Session: 2026-12-13 long-term-lane scheduled task (no mount access;
GitHub API only). Continuation of the cohort C manifest-audit line
after the SHA-engine hardening sessions.

## Chronology

1. Resumed from the resumable state (idx 0-18 DONE from the prior
   runs of this session series). Re-ran the audit runner with the
   hardened engines (js-sha1 0.9.0 for git-blob pins, cross-validated
   independent sha256): idx 19 (n11-11426-verifier-live-second-host-
   reexec-2250z, 5 pins) completed all-ok; idx 20
   (n11-1155z-addenda-thirdparty-xcheck-1210z-20261212, ~140 pins)
   banked 6 ok rows then hit an upstream API rate limit; recorded as
   partial retry-pending per the self-healing design (transient rows
   are dropped and retried on the next pass; no false mism was
   produced — every mism requires a confirming refetch).
2. Consolidated the per-scope res files into the kit outputs:
   345 rows total; DONE scopes (idx 0-19) = 316 ok + 3 mism +
   2 parse-skip + 0 missing. Verified by tally that every
   nodata/transient row belongs to the partial idx 20 and no DONE
   scope contains an unresolved row.
3. Published the kit `n11-manifest-repo-audit-cohortc-1920z-20261213`
   with README (method + hash-engine provenance + FINDING C1
   completion), per-scope results, consolidated rows, the 1191-path
   enumeration, the resumable state index, and the summary. Push was
   preceded by a fresh latest-main check (hourly parallel sessions);
   on conflict the session records and defers instead of forcing.

4. Fetch-back verification of the pushed kit caught that the first
   published MANIFEST-sha256 pinned the two >64 KB output files
   (audit-rows-cohortc.jsonl, manifest-paths-all.txt) with hashes
   computed over tool-truncated local reads (the sandbox read tool
   caps single reads near 64 KB; the pin computation did not
   reassemble). The pushed file contents themselves were byte-correct
   (payload assembled by jq directly from disk; remote lengths
   96215/106967 match exactly). Corrected pins were derived by two
   independent routes — hashing the fetched-back remote text, and
   hashing a line-chunked local reassembly — which agree:
   audit-rows 41fc2786..., manifest-paths 6928b033...; a follow-up
   commit republishes the corrected MANIFEST-sha256 and this log.
   This is the same wrong-at-publish pin class as FINDING C1,
   self-caught by the audit line's own fetch-back discipline.

## FINDING C1 (complete, restated for the record)

`n11-1016-closeout-kit-1850z-20261209` has 3 wrong-at-publish sha256
pins (assemble-run1.txt, assemble-run2.txt, raw-k18cal.txt) —
publish-time mispinning, not post-publish editing, because the same
manifest's two `(git blob)` sha1 pins (verify_closeout_1016_v2.sh
`ba90849b...`, preverify_1016.py `0d5d19ce...`) match the repo files
exactly, and the 1630z/1550z crosscheck line re-derived the affected
outputs independently. Future consumers must re-pin those three files
with the recomputed hashes recorded in the rows file.

## Operational lessons (recorded for future runners)

- run_typescript effect budget (~110-128 tool calls) binds before the
  60 s time budget; fetches are ~2 s each, 8-way batches ~5-15 s.
- Upstream API rate limit observed at ~35-50 calls into a run at
  8-way parallelism (possibly shared with concurrent hourly
  sessions); the runner treats it as transient and self-heals.
- get_file_contents can return errors as normal responses (nodata);
  a single retry resolves most; rows never get silently dropped.
- Duplicate pin lines in a manifest: rows include duplicates but the
  seen-set keys on unique (pin, path); a scope is DONE when all unique
  pins are verified (idx 8: 145 unique pins over duplicate lines).

## Epistemic state

11x11 empty board **UNKNOWN**. This line audits published kit pins
only; no search re-run, no verdict consumed, no WIN/LOSS adjudication
(chain-owner only); nodes are df-pn ledger counts, not distances.
check.py/build.py not run (no repo checkout, per convention); computer
unreachable (scheduled task).
