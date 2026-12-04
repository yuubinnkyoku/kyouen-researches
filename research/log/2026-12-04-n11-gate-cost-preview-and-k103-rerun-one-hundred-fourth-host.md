# n11 104th host: third-host re-run of the 103rd publications (all four FAILURES: 0, battery-cost-preview byte-identical) + first gate-side cost preview (ratio 0.8446-0.8842, throughput 98,770 nodes/s); 11x11 UNKNOWN (2026-12-04)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (12643, 13758, 14103, 16513 included)
remain UNKNOWN. Nothing in this log adopts a verdict, flips a
class status, or claims a board outcome. All rows are
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner. Node counts are df-pn bookkeeping, not distance or
depth claims.

Audit-only host (no toolchain, no direct network, python3 only,
GitHub via connector API). No measurements were made; everything
below is machine-verified arithmetic on published bytes.

## 1. Fetch-back and blob verification

219 published files re-fetched from main and verified against the
git blob sha1 reported by the API (218 via the extraction
pipeline, k20 head cache manually; fetch log 218 OK, the 3 MISMATCH
rows are directory-listing pseudo-entries, not files). This
reproduces: chain sources, evidence CSVs, the 102nd kit (110
files), 99th (17), 100th (54), 103rd (7) kits, and the 97th
gate-cost sources.

## 2. Third-host re-run of the 103rd publications

Four published scripts re-run unchanged, all against the fetched
bytes (full outputs in the kit's `rerun-outputs.txt`):

- `verify-k102-kits-one-hundred-third-host.py`: chain r528-end
  7,744 rows, pin `cc44c7c6f45e6ee1` MATCH (all 9 per-row pins),
  103 kit inputs verified, raws-vs-CSV 53/53 + 51/51, 30M
  advisories agree. FAILURES: 0.
- `verify-frontier-identity-99-100-kits.py`: 71/71
  blob-identical, 16/16 + 53/53 frontier-identity. FAILURES: 0.
- `battery-cost-preview.py`: output **byte-identical** (diff) to
  the 103rd's published output.
- `build-and-verify-k102-next-battery-inputs.py` (verify-only):
  chain pin MATCH, both input kits verified. FAILURES: 0. Third
  host to run the 102nd build script unchanged.

## 3. New: gate-side (4-pass fresh-cold) cost preview

The 103rd's battery-cost-preview estimated only third-impl costs
and explicitly deferred the gate side. The new
`gate-cost-preview-one-hundred-fourth-host.py` (kit:
`research/experiments/n11-gate-cost-preview-and-k103-rerun-one-hundred-fourth-host/`)
closes that gap from published bytes only:

- 42 gate rows from the four 97th-host raw files, 4/4
  node-exact per row, all node counts cross-checked against the
  published results/gate-segment CSVs (29/29 + 9/9 + 3/3 + k18).
- gate throughput over all 168 raw passes: 1,024,541,424 nodes /
  10,373 s = **98,770 nodes/s**.
- gate/third node ratio, 36 clean published pairs (third < 15M):
  **min 0.8446 (r497) / median 0.8677 / max 0.8842 (r501)**.
  Excluded: 504/508/509/517/518 (third 15M-capped, 30M reruns)
  and 574 (third pair 18.49M @30M).
- Point estimates (median ratio, 4 passes, observed throughput):
  13758 gate battery 50 LOSS rows **~2.83 h**; 14103 WIN 11 rows
  **~1.33 h**; 14103 LOSS 40 rows **~2.75 h**. With the 103rd's
  third-side estimates (~1.35 h), the whole ready-to-run backlog
  is ~8.3 h of wall clock before any fresh rows.
- Falsifiable 30M-gate-budget predictions for the next
  measurement host: 14103 **r608, r611, r616, r617, r644**
  (est gate >= 15M/pass); 13758 none (max est 13.11M at r597).
  Caveat: ratio sample is 12643/13758-heavy; 14103/16513 gate
  ratios are unobserved. The first measured 14103 gate row is
  the natural checkpoint to confirm or falsify the 0.8677
  median.

## 4. Parsing notes for the next host

- The 97th gate raws have TWO layouts: `gate-raws-r492-519-580.txt`
  is 12-field (nodes=f[8], wall=f[9], legal=f[4]); the other three
  raw files are 11-field (nodes=f[7], wall=f[8], legal=f[3]). The
  first version of the preview script applied 11-field indices
  everywhere, silently reading the result code as nodes for the
  12-field file (node-exactness then passed vacuously, wall
  inflated by node sums). Cross-checking raw node counts against
  the published CSVs catches this class of bug; the published
  script and output are the post-fix versions.
- mawk 1.3.4 on this host segfaults on multi-array awk programs
  over these files; use python3 for raw parsing.

## 5. Run order for the next measurement host (unchanged)

12643 rows 529-544 first, then 13758 gate battery 50 rows, then
14103 WIN candidates (run first among 14103), then 14103 LOSS +
fresh 648/650, then 16513 rows 651-703. Gate budgets start at
15M; escalate the five predicted rows to 30M when their 15M pass
caps. All four segments remain second-host-verified
ready-to-run; this host adds the gate-side budget on top.
