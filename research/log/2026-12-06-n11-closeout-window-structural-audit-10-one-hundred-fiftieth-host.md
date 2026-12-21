# n11 session log: 150th host kit 2 - structural closeout chain audit of the window (3db2b139, 63976e47] (2026-12-06)

Long-term lane, 150th host execution, second kit of the session
(kit 1: second-host verification of the 148th host kit 6, commit
63976e47 - the head of this window). Audit-only: no game-theoretic
measurement, no verdict consumed.

## Scope

Closeout window fixed as (3db2b139, 63976e47]: 12 commits = 7 chain
+ 5 side arms, 2 merges (both series firsts). Fifth bound-bypass
window of the audit series, continuing the window-audit series the
149th host ran as its kits 6-10 (windows (fe859c39, 22fd58ed],
(22fd58ed, e8a6f2de], (e8a6f2de, 1ed17999], (1ed17999, 24726982],
(24726982, 3db2b139]).

## What was done

1. Collected all facts live from main via the connector API
   (sha-pinned at the head 63976e47; the main HEAD at final
   collection was the head itself): 13 get_commit records (12 window
   members + the bound), 14 sha-scoped walks (perPage=3) plus the
   ae00b2f1 perPage=4 walk, the head walk (perPage=25) and the bound
   walk (perPage=15), 2 content probes, and 5 blob pins at the head
   (the kit 1 payload: 4 experiment files + this session's kit 1
   log; API sha == local recomputation, all equal).
2. Established the window topology: chain 63976e47 -> ae00b2f1 ->
   b53564a6 -> eb50bf88 -> 8bc077af -> 7b79638f -> c24ba37a exits to
   e505fa2f (NOT the bound). NEW bypass variant: the chain exit IS
   the bound's parent (both e505fa2f). The bound 3db2b139 is reached
   only through merge 8bc077af's second side (37154dc8 ->
   3db2b139). Two merges characterized: 8bc077af = merge(first
   7b79638f, second 37154dc8, common ancestor e505fa2f), diff
   +4269/-0, 12 files == 3db2b139 (+1987, 6) + 37154dc8 (+2282, 6);
   ae00b2f1 = merge(first b53564a6, second f9c02888, common ancestor
   8bc077af), diff +2632/-0, 20 files == 509a8d22 (+609) +
   1cfcc3d5 (+612) + 68b8ae70 (+754) + f9c02888 (+657). Both content
   probes byte-identical at second parent and merge, absent at first
   parent.
3. NEW WALK PHENOMENON: walk(ae00b2f1, perPage=3) shows
   [ae00b2f1, b53564a6, eb50bf88] - the second parent f9c02888
   (09:16:46Z) is date-ordered below eb50bf88 (09:26:29Z) and sits at
   position 3 of the perPage=4 walk. Recorded as
   second_merge_walk_perPage4 and gated with the explicit date-order
   explanation.
4. NEW STATS PHENOMENON (b): b53564a6's API commit-level stats
   (+6950/-12) are irreproducible from the API's own per-file data
   (+6130/-0 visible, one stat-less file
   orbinc_q7_4a_points.txt). Measured all 31 blobs (30 files at
   b53564a6 + the parent README at eb50bf88), verifying each
   download byte-exact against its git blob sha1: TRUE diffstat
   +6189/-0 (README 82 -> 131 lines, +49/-0 single hunk; all 29
   added files' measured line counts equal the API per-file
   additions, including the stat-less file at 59 lines). The API
   stats are inflated by +761/-12. The dataset records both the
   API-stats-based window aggregates (adds 20536, dels 14) and the
   true-measured totals (19775 / 2); the driver re-derives the whole
   measurement and gates it.
5. Built the offline driver (28 gates, 17 negative controls), ran it
   3 times byte-identical (capture sha256
   723ef53c6023138de2955225af02a28977a4665b95d9cb7e91e1bad1be5769c2),
   all gates PASS, 17/17 negative controls detected. Dataset sha256
   0f7bac57651f2a0289d5f19e9d7a8e97842513486c2f32697a8a002acc0cbcd8
   pinned in the driver; MANIFEST-sha256 covers the 3 payload
   files.
6. Continuity: the bound record equals the kit 10 dataset's head
   record field-for-field (pinned as KIT10_HEAD_RECORD); the kit 10
   dataset sha256 at the head is recorded.

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes remain
UNKNOWN at every point of this kit. This kit is a structural audit of
the repository closeout chain only; it performs no game-theoretic
measurement and makes no claim about any verdict. 11x11 substance
work (two-stone root closure, coordinator certificate candidates)
remains the chain owner's lane.

## Next

The next window audit starts at (63976e47, <next head>] once further
kits are pushed; the second-host gap of the 149th host kits 6-10
(the 149th host verified the 148th host's kits, but nobody has
second-host-verified the 149th host's own window-audit kits 6-10
captures) remains open for any host to close.

## Post-push repair (same session)

The kit 2 push commit 01d3d992 carried a TRUNCATED driver blob: the
sandbox file-read helper silently truncated the 83,710-byte driver at
63,838 chars (1,593 of 2,101 lines, cutting inside anomaly_ok), and
the byte-comparison fetch-back compared the same truncated text on
both sides, so it reported equality. Detected by recomputing the git
blob sha1 locally (d79d801d... != API cef7a640...) and diffing a
re-download against the local file. The shipped MANIFEST-sha256 was
computed from the complete local file, so the truncation was caught
as a manifest mismatch, not silently accepted. Repaired in a
follow-up commit by re-reading the driver in line chunks (roundtrip
verified byte-identical, 83,710 bytes) and pushing the complete file
plus this note. Lesson recorded for all hosts: chunked reads with
was_truncated handling for any payload above ~60KB, and always
verify the git blob sha1 of every pushed file against a local
recompute, not just a text equality of one read.
