# asym-random-round18 (task-82, scratch only)

Unseeded random-multistart tabu/annealing hunt for W(3,7) line-side 2-covers
outside the known pseudo Sp-orbit. New C walker `randwalk2.c` adds
random-restart tabu (`rtabu`) to tracked round14 `randwalk.c`; every start is
an independent uniformly random 100-line subset (no known cover seed).

**Result:** completed runs gave **298 raw E0 rows -> 297 distinct valid
2-covers**. Profiles **H_A 206, H_B 50, Y0_type 41** (no new profile); Y0
overlap 12–40; none literally in known1428 or known10080. Every one of
**297/297** hit `known10080` under a random Sp-transvection walk (2M cap;
steps 12–103,407, median 9,224), and **297/297 terminal masks were verified
literally in known10080**. Thus all sampled hits belong to the existing pseudo
orbit; zero walk-resistant/asymmetric candidates arose, so no Aut run was
needed.

Main production runs: 3 x 1536 tasks x 1 s, 16 OpenMP threads, tenure 8–12,
restart cap 0.25 s -> 199 distinct hits (75+67+57), ~100 s wall each. All 21
completed `rtabu` runs: 20,691 restarts, 278 hit restarts (1.34%), 6592
planned core-s, 0.0422 hits/core-s. All 297 masks independently validated as
100 distinct lines with all 400 point loads exactly 2.

See [REPORT.md](REPORT.md) for methods, tables, evidence and limits;
[results_summary.json](results_summary.json) for machine-readable totals,
per-run rates and per-mask profile/walk-terminal records. No tracked file was
edited, no commit was made, and all files are new under this scratch
directory. Binaries were removed after runs; rebuild with gcc as described in
REPORT.md.
