# 2026-12-23 registry addendum-8 (1050z long-lane session)

Session: 1050z long-lane (11x11, u62 band). Self-label 1050z.

## Context

The 1050z session took the orphaned 6653 battery (sibling silent
69 min after ck56 09:57:52Z; orphan call correct — no further foreign
6653 commits), rebuilt the kit, ran k18cal START PASS 11:06:53Z and
the fixed audit 57/57 PASS, resumed the runner (r5, 11:07:05Z),
closed the battery 62/62 at 11:25:53Z (all LOSS(2), no WIN child;
ck57-ck61 published with per-key pre-fetch and fetch-back 5/5 MATCH
each), and published the closure (verdict CSV 62 rows 0 mismatches,
fixed audit 62/62 PASS, k18cal END PASS 11:27:59Z; commit 9bcb6d1158).

## Addendum-8

- Delta: the 6653 closure rows (62, all LOSS(2)). Registered per the
  29828/16246 closure convention (closure rows enter the registry at
  the next addendum).
- Baseline: addendum-7 post-state reproduced on this host from the 10
  published chain files (git blob sha1 verified byte-exact after CRLF
  restoration — the API text extraction normalizes CRLF to LF; 8 of
  11 files are stored CRLF in git): 2,182 pair-unique / 2,132 kids /
  101 WIN / 110 kits, 10 in-chain dups 0 conflicts. The CRLF-restored
  addendum5/6 input copies independently match the sha256 hard gates
  of the published build_addendum7.py (d8a8aebabd.../9a2452806c...).
- Builder: build_addendum8.py (stage 1, self-contained, hard gates,
  2-run byte-identical determinism); stage2_verify_addendum8.py
  (in-repo full-chain re-derivation, hard gates) PASS on byte-exact
  local copies. Post-state 2,244 / 2,194 / 101 / 111.
- Scope: closure-scoped. In-flight rows of the other active batteries
  (4933 12, 6126 8, 6536 34, 6538 4, 7626 19, 7118 19, 7710 3 at
  publication time, plus post-addendum-7 progress of 4508/34337/
  32892/34138) deferred to addendum-9 (disclosed; the addendum-9
  builder reconstructs the union from published files, so nothing is
  lost or double-counted). The 6126 closure plan's "addendum-8"
  reference becomes addendum-9+.
- Epistemic state: 11x11 empty board UNKNOWN (unchanged), verdicts
  NOT consumed, all rows adoption-pending scratch.

## Lessons

- (a) The API text extraction normalizes CRLF to LF: 8 of the 11
  chain CSVs are stored CRLF in git, and byte-exact copies require
  CRLF restoration verified by recomputing the git blob sha1
  ("blob <size>\0" + content). LF-only verification would have
  silently published non-byte-exact input copies.
- (b) The node exit-hang (see the 6653 battery log section 12) is an
  environment-level hazard for any long runner: a node process can
  hang AFTER flushing complete output (undici EnvHttpProxyAgent
  event-loop keepalive). Detection: expected next artifact missing
  + /proc/<pid>/cmdline; fix: kill the pid (resume-safe artifacts
  make this lossless).
