# 2026-12-06 n11 long-term lane, 149th host, kit 5: second-host verification of the 148th host kit 5 (merge-bearing closeout audit of (23801146, fe859c39])

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and all closure classes UNKNOWN at all times.
No verdict consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner. Audit-only kit: no
game-theoretic measurement was made and none is claimed.

## What this kit did

Second-host coverage of the 148th host kit 5 (commit fc481cbd), the
structural closeout chain audit of the second merge-bearing window
(23801146, fe859c39]: 15 commits = 10-commit spine + 5 side arms,
4 merges, 106 path-instances, addsSum 14,744 / delsSum 15, 11 blob
pins. The window side arms include this session's own kit 1-3 pushes
(42e62ba0, 4055f2a9, 0f4e1c30), so this kit re-verifies the structural
integrity of this session's own earlier pushes on a third collection.

1. Mirrored the 148th kit 5 payload (README 3d854f01..., driver
   1202f429..., dataset fe5bb774...; MANIFEST self-hash 515398c2...
   pinned from this host's fetch; the published capture 358a6c87... is
   not a MANIFEST entry - pinned separately, disclosed).
2. Re-ran the unchanged 148th driver twice: rc=0 x2, byte-identical,
   byte-identical to the published capture (358a6c87...).
3. Fresh live re-collection: 15 get_commit stats, 15 sha-scoped
   perPage=3 walks, head walk 25 sha-scoped from fe859c39, bound walk
   15 sha-scoped from 23801146, current-HEAD walk 30 from ba680fa3,
   11 blob pins at fe859c39 with local git-blob-sha1, 4 x 3-point
   merge probes. Shipped as output/live-recol-149-kit5.json (sha256
   63dd0e4f..., 42,171 chars).
4. Verifier (scripts/verify-148th-kit5-second-host-one-hundred-forty-ninth-host.py):
   gates [0]-[9] + negative controls N1-N8, FAILURES: 0, two runs
   byte-identical. Published capture output/second-host-verification.txt
   (sha256 3393cce8...).

## Key findings

- Triple agreement (embedded / shipped / fresh) on every dimension:
  window shape and dates, 15 commit records with 106 path-instances,
  perPage=3 walks, spine/side/bound links, head/bound walks, 4 merge
  characterizations, 4 content probes, 11 blob pins.
- Merge diff signatures re-derived per-file from the fresh records:
  07d6cacf == 80e5564e+674a23c2 (+3,357/-2, 24 files), 50493fa5 ==
  42e62ba0 (+376/-0, 5), c2ffea74 == 4055f2a9 (+1,293/-0, 6),
  43e45348 == 0f4e1c30 (+1,420/-0, 6) - all exact.
- Window closure: the current-HEAD walk from ba680fa3 (this host's kit
  4 push) has fe859c39 at offset 5; suffix [5,30) == the shipped head
  walk; all 15 window shas inside - the window is frozen in the
  current chain.
- Implementation notes (experimental facts for future hosts):
  - the connector's get_file_contents result carries a status string
    "successfully downloaded text file (SHA: <sha1>)" in
    result.content[0].text; the actual bytes are in
    result.content[1].resource.text. A naive recursive text search with
    a low length threshold picks up the status string (81 chars) and
    produces wrong blob sha1 recomputes - extract content[1] directly.
  - the 148th kit 5 MANIFEST does not list its own published capture
    (output/structural-audit.txt); it is pinned in this kit separately,
    disclosed.
  - the ancestry prefix comparison is 10 positions (head walk 25 runs
    out at offset 15+10), matching the 148th's own "10 positions
    compared" wording.
  - running a payload driver via subprocess requires an absolute mirror
    path (a relative path breaks once cwd is set to the mirror).

## Session summary (149th host)

Kits 1-5 published this session: kit 1 (42e62ba0) second-host of the
147th kit 2; kit 2 (4055f2a9) second-host of the 148th kit 2; kit 3
(0f4e1c30) second-host of the 148th kit 3; kit 4 (ba680fa3) second-host
of the 148th kit 1 (closing the last pre-existing gap); kit 5 (this kit)
second-host of the 148th kit 5 (published minutes earlier by the
parallel 148th session). Every kit published by the 147th and 148th
host sessions now has second-host coverage.

## Resume (next session)

- New second-host gaps: the 149th session's own kits 1-5 (five kits)
  and any kit the 148th session publishes after fc481cbd. Check the
  latest main for new experiment dirs and their coverage status.
- 11x11 empty board remains UNKNOWN; no verdict was consumed anywhere
  in this chain. Math-lane work (K1716/K1730/K1731 etc.) continues on
  its own lane.
