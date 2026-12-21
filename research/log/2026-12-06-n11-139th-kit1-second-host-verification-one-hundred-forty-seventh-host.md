# 2026-12-06 n11 long-term lane, 147th host, kit 2: second-host verification of the 139th host kit 1 (w3q-both-sides-spectrum, K1716/K1717) and its in-place payload repair

Session: 147th host execution (renumbered from 146th after the parallel
session took that number at 06:32Z; both namespaces verified empty).
Kit 1 of this session (closeout-window structural audit of
(2f90acb9, a630ca6c], 139 commits, FAILURES: 0) was published earlier in
the same session at commit 572b55bd. This entry covers kit 2.

## What was done

1. **Target identification.** The carried-over gap "139th kit 1 (w3q
   spectrum MIP, HiGHS required) second-host" resolves to
   `research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host`
   (published at 21533e19, 2026-12-05T21:18:21Z). scipy 1.16.2 with the
   HiGHS-backed `milp` is available via the bundled data-analysis
   environment (pip installs are forbidden in this sandbox; the bundle
   satisfies the HiGHS requirement).

2. **Finding F1 (payload defect).** The kit's MANIFEST-sha256 lists 32
   payload files but only 30 exist on main: the GitHub stats API caps at
   30 files per commit (the publishing commit shows exactly 30), and the
   two never-pushed payloads are
   `scripts/published/__pycache__/spectrum_mip.cpython-312.pyc` and
   `scripts/published/output/objects_and_structure.json` (both 404 at
   21533e19 and at HEAD). The kit's offline driver demands manifest/file
   set equality (gate 0.1), so the kit was not executable from main
   alone. Same defect class as the 139th kit 2 MANIFEST repaired by the
   143rd host (44740513).

3. **Mirror + unchanged driver, pre-repair.** A 32-file mirror (30
   payloads + MANIFEST + published capture; 30/30 sha256 match) run with
   the unchanged driver: **35/36 gates PASS, single FAIL = 0.1**, two
   runs byte-identical (md5 a19fbeb1ad79efc336e12411dd768660). All
   substance re-executes on this host: selftests q=2,3,5,7 (orbits
   15/40/156/400), q=2 re-solve ({1,2}/{1,2}, K1716), q=3/q=5 spectra
   equal published (statuses/sizes/histograms/witness_ok), published
   q=7 2-cover audit byte-identical and deterministic, analyse.py
   structural equality, the 139th's new q=7 no-symmetry witness verified
   from coordinates (optimal, {2:400}, overlap 22/100), controls T1-T4.

4. **Repair decomposition, measured.** Restoring the objects file from
   the on-main rerun artifact (the MANIFEST's own pin b28e881d... equals
   the rerun artifact's sha256, so the content is determined by the kit)
   flips 0.1 to PASS; the sole remaining FAIL is the pyc sha256: a fresh
   byte-compile under python 3.12.14 hashes 10489948... vs pinned
   05645f07... (build artifact, embedded mtime, permanently
   unverifiable, and never imported by the driver).

5. **In-place repair (commit 105e91b0).** Two files changed in the 139th
   kit dir: the objects file restored byte-exact (git blob sha1
   5ba2d2b9d971dd96b84ecec3ae6a87525e3a9905) and MANIFEST-sha256 32 ->
   31 entries (exactly the pyc line removed; repaired MANIFEST sha256
   af37ee00..., blob sha1 9241f77c482c508aec0f5c2443bcee54b6866096).
   Fetch-back verified both files. Post-repair the unchanged driver runs
   from main alone: ALL GATES PASS, rc=0, three runs byte-identical
   (md5 ea6b03ee7d4be087179df56ae666bf80), ~13 s per run. The repair
   commit message says "36/37 gates" for the pre-repair run; the correct
   count is 35 of 36 (the driver has 36 checks) - recorded in the kit
   README.

6. **Third-host reproduction.** The 139th host's published driver capture
   and this host's post-repair live run are byte-identical except one
   detail line ("32 entries" vs "31 entries" at gate 0.1): all 36 gate
   results of the publishing host are reproduced by a third host.

7. **External tamper control.** witness_size 20 -> 21 in the published
   q=3 spectrum is rejected by the unchanged 139th driver on exactly four
   gates (0.2/1.9/3.q3/3.4q3), rc=1.

8. **This kit's driver** (offline, self-contained, embeds the pre-repair
   32-entry MANIFEST as a pinned constant): 27 checks, ALL GATES PASS,
   two runs byte-identical (md5 791976aa4637a2e1c0ef154cb3e8bcd0), ~36 s
   per run (includes two live 139th-driver runs plus the tamper run).

## Publication

- Repair commit: 105e91b0 (139th kit dir, 2 files).
- This kit: `research/experiments/n11-139th-kit1-second-host-verification-one-hundred-forty-seventh-host/`
  (README.md, MANIFEST-sha256, 4 run captures, driver, driver output) +
  this log, single commit.
- Session total: kit 1 (572b55bd) + repair (105e91b0) + kit 2 (this
  commit).

## Hazards

- HEAD moved during the session (14c627ca -> 33dea4eb, math lane,
  different namespaces, no conflicts); re-fetched before each push.
- run_typescript 60 s budget: mirror fetch split into three programs.
- The 139th kit's heavy q=7 MIP configs were not re-run (kit records
  timeout@280s for the symmetry-break on its host class; the
  no-symmetry witness is re-verified from coordinates by the driver).
  q=7 point m=3 remains published-undecided.

## Epistemic statement

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2, and every closure class (12643, 13758, 14103,
16513 included) are UNKNOWN at all times. No verdict is consumed, all
rows are adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping. This kit audits
reproducibility of a W(3,q) incidence-counting and ILP-feasibility
experiment and repairs payload completeness of its publishing kit; no
game-theoretic measurement is made or claimed.

Generated by Mistral Vibe.
