# 2026-12-05 n11 121st host: session closeout chain audit, window (b77e442a, 414f8f24]

121st long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements.

## What was done

Closeout chain audit of the 32-commit window (b77e442a, 414f8f24],
which contains the six kit commits 4a19f22b (119th kit 3), d993d032
(118th kit 6), 0fb6b713 (120th kit 1), 2d979183 (120th kit 2),
143e550a (120th kit 3) and 414f8f24 (120th-host kit 4, published
by a parallel lane instance mid-session). The session chain 119th
-> 121st is closed at this window; the next closeout window starts
after 414f8f24.

- Input integrity: the six window kit commits' 30 published files
  (6 kits x (namespace 4 + own session log)) are
  git-blob-sha1-exact at the repo root (30/30 pins, fetched
  byte-exact via the connector).
- Window structure recount: 32 commits / 306 paths recount from
  the embedded pagination-aware live collection with addsSum ==
  stats.additions 32/32; 2 raw-null additions entries recorded as
  0 and disclosed (974220de's K1669 knowledge item, da8a847d's
  w37 step3.log); 26 non-kit commits touch 276 paths, 0 of which
  contains 'n11'; the 6 kit commits each touch exactly their own
  namespace (4 files) plus their own session log.
- Timestamp audit: 31 of 32 strictly increasing; the one exception
  is da8a847d (K1664 lane, 2026-12-04T19:03:33Z) between d0627bf7
  (00:28:21Z) and 974220de (00:35:13Z) in list_commits chain order
  -- a late-pushed commit with a non-monotonic timestamp, recorded
  as an observed instrument fact (the connector exposes no parent
  SHAs; chain position is list_commits order, consistent with
  every prior window audit).
- Unchanged re-execution: the 120th host kits 1, 2 and 3 re-run
  twice each from the repo root, all exit 0 and byte-identical to
  their published outputs (kit 3 internally re-executes the 119th
  kit 3 twice, which internally re-executes the five (6ea5319d,
  b77e442a] window kit scripts).
- Delegation recount: the 118th kit 6 published output (md5
  616bac181a109309a41e18e67ed4170e, 49 lines, FAILURES: 0) and
  script (md5 21ab265a06c0382de59b02f1b9dfe566, 919 lines), and
  the 120th-host kit 4 that second-host-verified it (own script
  md5 cb5ee23b5f427c2a29626af9f65e7cce, 338 lines; 5 own PINS plus
  the 46-entry / 43-unique BLOBS imported from the 118th k6 module
  = 51 pins; output md5 9258e15dd0421236e35c9243814898b9, 63
  lines; FAILURES: 0, all audited prose phrases found) recount
  exactly from their pinned bytes. Neither heavy script is
  re-executed here: the RNG-chain re-execution cost is exponential,
  T(n) = 2 T(n-1) per chain level (118th k6 ~155 s per run, the
  120th kit 4 ~310 s), a disclosed deviation from the 119th kit 3
  pattern that re-executed all five of its (cheap) window kits.
- Negative controls A-E all fire (tampered re-collection entry,
  tampered pin, swapped timestamp pair, tampered published-output
  byte; no-op replace guards).

FAILURES: 0; two consecutive runs byte-identical.
Script md5 db6c7ab5f50699429e129103b7188c23 (380 lines), output md5
5ae02715081b8d3ec4a4ffcacebe5259 (56 lines).

## Incidents and lessons (disclosed)

- Workspace reset mid-session: two ~155 s executions of the 118th
  kit 6 script were launched in a single bash command, hit the
  300 s sandbox cap, and the reset wiped the workspace (the same
  failure mode the 118th host documented). The mirror was rebuilt
  byte-exact from the connector (21 scripts, 100 pinned files, the
  window kits' published files) and every pin re-verified before
  this kit was generated. Lesson: one heavy run per bash command.
- Parallel-lane collision: a parallel instance published the
  120th-host kit 4 (commit 414f8f24, 2026-12-05T03:20:40Z) while
  this host worked. The planned third-host rerun of the 118th kit
  6 was dropped as a would-be duplicate; this closeout audit of the
  window that now contains kit 4 was produced instead.
- Exponential re-execution cost observation: the RNG-chain cascade
  cost doubles per chain level (T(n) = 2 T(n-1)); 118th k6 ~155 s
  per run, 120th kit 4 ~310 s. Future closeout audits should
  delegate these by self-claim recount (as done here) or budget
  detached, split runs.

## Deferred to future hosts

- 117th kit 7 (6ea5319d) second-host rerun: needs a 119-path
  mirror.
- Measurement rows still awaiting a measurement host: 13758 gate
  battery 50, 14103 WIN 11, 14103 LOSS+fresh 648/650, 16513
  651-703.
- Next closeout window starts after 414f8f24.

**Standard 11x11 empty board: UNKNOWN.** 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping. This kit audits session-chain integrity and
published arithmetic only; no measurement was made.

## Epistemic state

- 11x11 empty board: UNKNOWN (unchanged; no measurement possible
  on this audit-only profile).
- Verification chain: hosts 104-121 all audit-only; the window
  (b77e442a, 414f8f24] is now closeout-audited on this host with
  the three cheap kits re-executed (120th kit 1/2/3 on their
  third/fourth hosts transitively) and the two heavy kits
  delegated with byte-exact pins and full self-claim recount.
- All numbers in this log are machine-recounted from pinned bytes;
  the kit script embeds every input and re-derives every check.
