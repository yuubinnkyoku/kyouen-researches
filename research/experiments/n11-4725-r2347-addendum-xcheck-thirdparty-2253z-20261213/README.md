# r2347 addendum third-party xcheck + FINDING C5 (stale README pin) — 2255Z long-term lane

Third-party verification of the 4725 watcher kit r2347 addendum
(commit 8a48735c, 23:06Z) on this host (sandbox, x86-64), following the
r2340/r2341 xcheck pattern.

## Result 1: r2347 row content — ALL CHECKS PASS

Verified directly from the fetched raws (no re-execution; the esc runs
themselves are the publishing lane's, the checks below are internal
consistency of the published evidence):

- gate 60M 4-pass battery: pp1..pp4 all `result=1 nodes=24922518`,
  node-exact across passes (only wall_s differs, excluded field).
- third A/B 60M pair: both `result=1 nodes=29721211`, node-identical
  (wallS 80.83 vs 84.33 excluded), clean, quads/ttOverwrites/memoPower
  identical.
- two-impl agreement: gate 1 / third 1. Row two-impl row-closed
  (gate-decided, third-agreeing) — WIN-form, consistent with the
  addendum's claim.
- esc.done (`1 29721211 60000000 esc (gate 1/24922518)`) and esc.gate
  (`1 24922518 60000000 esc`) markers consistent with the logs.
- key/legal carried on every replay and third line:
  1729945206880485376:0, legal=96, matching r2347.input.csv.
- esc.log: START/DONE lines present, no conflict markers; the second
  START shows content-validated resume (`cached:` lines) — consistent
  with the publishing lane's recorded sandbox env reset incident; the
  re-run is node-exact vs the first pass set.
- lane 15M partial raw: result=0 (INDET) at 15M budget — consistent
  with the row needing escalation.
- node ratio third/gate = 1.1925 (within the historical band, upper
  prior observation 1.2098).

## Result 2: transport pin audit — 16 OK, 1 MISMATCH (FINDING C5)

Against the kit's re-pinned MANIFEST-sha256 (61 lines):

- all 11 r2347 addendum files: pin OK.
- spot-checks of pre-existing lines (watcher.log, watcher4725.sh,
  esc_one4725.sh, r2341.third.A.90000000, r2340.esc.done): pin OK.
  (The remaining r2340/r2341 lines were byte-verified at their own
  publication addenda and the 1435z/2135z third-party checks.)
- **README.md: MISMATCH — FINDING C5 (wrong-at-publish stale pin)**.
  The MANIFEST pins README.md as 9d02fe9a..., but the README published
  in the same commit hashes to ed5163f3... (10,979 B, git blob
  a90f8e94...). The pinned value is the sha256 of the PREVIOUS README
  version (the r2341-addendum state at 860aecbb, 8,769 B, git blob
  d0fe5cd1...): the MANIFEST re-pin was computed before/without the
  README addendum text. Same defect class as FINDING C1 (1016 kit):
  wrong at publish, not a post-publish edit. The r2347 data itself is
  unaffected.

Owner action: re-pin the README.md line to ed5163f3... (or re-pin the
whole manifest after any further README change). Recorded here; not
fixed by this lane (kit belongs to the 4725 watcher lane).

## Epistemic state

11x11 empty board UNKNOWN (unchanged). No verdict consumed; WIN/LOSS
adjudication is chain-owner only. r2347 remains adoption-pending
scratch. This xcheck verifies transport integrity and internal
consistency of the published evidence; it does not re-execute the esc
runs. check.py/build.py not run (no repo checkout, scheduled-task
convention).

## Files

- `output/r2347-pin-verification.txt` — pin-by-pin results incl. the
  FINDING C5 evidence (both README versions hashed).
- `output/r2347-content-checks.txt` — the content checks of Result 1.
