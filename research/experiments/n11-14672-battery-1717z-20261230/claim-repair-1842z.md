# claim.md repair note (1842z lane, 2026-12-30 ~19:15Z)

The takeover1 stake commit 60d73657 published a corrupted claim.md: the
push pipeline replaced the intended text with a re-wrapped variant
(same byte length, prose-only deviations). Verified deviations (repo
vs intended; no numbers, hashes, or measurements differ):

1. "sit in completed" -> "sit in complete" (pre-u63 band sentence).
2. "resume path:" split across two lines as "resume" / "path:".
3. "advisory)." -> "advisory))." (extra closing paren).

Intended file sha256
83e83249f3d6e40db1d08fac8d73a32998faf4b53c5678828f3474130835b077
(6845 bytes, 141 lines). This commit republishes claim.md byte-exact
to that sha256. Transport protocol for this repair: 1500-byte chunks
with per-chunk base64 polynomial-hash verification in the publishing
sandbox before push (chunk ad required masked reversed transport;
plain re-transmission reproduced the same corruption deterministically
twice), plus post-push fetch-back verification.

All measurement facts (node counts, results, hashes, timestamps) in
the corrupted claim were byte-identical to the intended text; only the
three prose deviations above. Evidence commits 6cb8c0d9 (fetch-back
verified 10/10 blob-exact) and a9729410 (kit log + research log,
hash-verified against local after the incident) were unaffected.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain owner's
exclusive right.
