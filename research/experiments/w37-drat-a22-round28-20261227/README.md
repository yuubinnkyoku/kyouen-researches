# Round28 a22 DRAT: all 16,807 normalized partial-spread a=22 tuples machine-checked UNSAT

Root-curated durable record. Proof bodies (xz-compressed deletion-free DRAT, ~344.7 MB) were produced/retained only in scratch and cleaned after integrity audit; this directory tracks the compact authoritative ledger, hashes, scripts, controls, summaries and root-authored reports. No prior tracked experiment was edited by the worker.

## Final result

| quantity | value |
|---|---:|
| tuples / indices | 16,807 (`0..16806`) |
| `UNSAT_VERIFIED` ledger rows | **16,807 / 16,807** |
| independent drat-trim `VERIFIED`, exit0 | **16,807 / 16,807** |
| SAT / proof failure / missing / bad attempts | **0 / 0 / 0 / 0** |
| RAT core positive rows | **0** |
| solve sum | 3,133.0025 s (mean .1864, max 35.3782 s idx9219) |
| conflicts sum | 20,124,285 (max 225,003 idx9219) |
| additions-only raw proof bytes | 1,464,129,199 |
| xz-6 compressed proof bytes | 344,657,648 |
| drat-trim time sum | 8,551.312 s (max 49.582 s idx9219) |
| all-artifact integrity rehash | checked 16,807, bad 0 |
| deterministic fresh drat-trim sample | 206 / 206 VERIFIED, bad 0, 95.48 s |

Final aggregate/integrity: `full/results_summary_all.json`. Sorted ledger: `full/results_sorted.tsv` SHA256 `c5e74b75848246bf3b27ed7e4717b304714d031a9462dc94446bd75e80b8e9ac`.

## Encoding

Generalized tracked round27 direct-selection encoder to target22. Fixed tuple K=(1,13,19,a,b,c,d,e). `x_l` over 343 lines skew to line0 encodes P\{line0}, exact cardinality **21 = a−1**; `y_l` over C12 (m=96..126) encodes N_extra, exact cardinality **14 = a−8**. Z0 56 points exact-one x line; outside336 points AMO(Xp),AMO(Yp), mutual implications (empty Yp gives unit ¬x), x/y disjoint on C12. P={line0}∪x, N=K∪y. Reports/round27 proof of the general correspondence apply verbatim with target parameter; this round's finite audits/controls validate the actual target22 CNF.

## Controls/audits

- `control_verify.log`: target24 idx7890 positive SAT (0.2968 s, 4,566 conflicts), decoded fresh P/N24 accepted by tracked `verify_found.py` (partial spread, disjoint, equal incidence, skew, hist {0:208,1:192}).
- `control_audit.log`: forced projection of tracked round25 a24 witness accepted and equals tracked sets; target23 regression bytes identical at idx16806; target22 CNF metadata across m=96..126; `CONTROL AUDIT OK 16 checks`.
- `audit_tuples.log`: geometry equals quotient geometry; crossers match tracked round24 a22 progress and round25 progress zero mismatches; all16807 tuple identities/C12 checks OK.
- `validation_round24_a22.log`: target22 CNF counts validated across all ten m values.

## Provenance and interruption recovery

Worker drat-a22-28 generated proofs from ~17:22:57 JST with 12 workers/chunks until its controlling subagent suffered a transport failure at ~17:33. The proof processes ended; **4,088 verified rows and proofs survived**. Root resumed the unmodified chunked runner in place at 17:33:23 (`full/run_root_resume.log`): remaining 12,719 rows verified in 2,116.14 s, 0 bad/missing, at 12 workers/chunks300. Final ledger 16,807 contiguous distinct rows. Root then ran `summarize.py` (all xz+raw rehashes, bad0) and fresh `reverify_sample.py` (206/206 bad0). No proof was counted unless CaDiCaL returned UNSAT and drat-trim returned exit0 + `s VERIFIED`.

## Scope

Machine-checked DRAT for all16807 exact target22 CNFs, conditional on the same trusted base as K3524: cited round22/24 normalization, mathematical soundness/completeness of the direct encoding, tuple generator, xz integrity and drat-trim checker. Not a Lean formalization, not a proof of a20/a21 DRAT or nonpartial/a≥25/Y0/new2cover statements. `results.tsv` retains per-row proof_raw_sha256/proof_xz_sha256/CNF SHA and drat statistics; proof bodies are reproducible from `encode.py`/`run_all.py` but not stored here.
