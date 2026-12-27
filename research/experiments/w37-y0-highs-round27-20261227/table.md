# Round27 HiGHS MILP run table

Columns: scipy fields `mip_node_count`, `mip_gap`, `mip_dual_bound` are `n/a` when SciPy returns None (timeout with no incumbent); the `HiGHS log Nodes` column is parsed from the raw solver log final report. `elastic-aux` is the optional L1-slack variant; any x it returns is NOT a 2-cover unless valid E0 is true (positive fun is only near-solution).

| tag | kind | objective | limit s | wall s | scipy status | x returned | mip_node_count | mip_gap | mip_dual_bound | HiGHS log Nodes | valid E0 |
|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---|
| elastic_420s | elastic-aux | slacks_L1_auxiliary | 420 | 420.45 | 1 | yes | 10592 | 1 | 0 | 10592 | False |
| ones_540s | direct | ones | 540 | 540.41 | 1 | no | n/a | n/a | n/a | 30789 | - |
| ones_heur_480s | direct | ones | 480 | 480.47 | 1 | no | n/a | n/a | n/a | 22889 | - |
| ones_seed1_480s | direct | ones | 480 | 480.37 | 1 | no | n/a | n/a | n/a | 25556 | - |
| smoke_zero_10s | direct | zero | 10 | 10.20 | 1 | no | n/a | n/a | n/a | 424 | - |
| weights1_540s | direct | weights1 | 540 | 540.27 | 1 | no | n/a | n/a | n/a | 27189 | - |
| weights1_par4_420s | direct | weights1 | 420 | 420.31 | 1 | no | n/a | n/a | n/a | 18959 | - |
| weights1_seed1_480s | direct | weights1 | 480 | 480.57 | 1 | no | n/a | n/a | n/a | 23190 | - |
| zero_600s | direct | zero | 600 | 600.28 | 1 | no | n/a | n/a | n/a | 43907 | - |
| zero_heur_480s | direct | zero | 480 | 480.45 | 1 | no | n/a | n/a | n/a | 26246 | - |
| zero_par4_420s | direct | zero | 420 | 420.30 | 1 | no | n/a | n/a | n/a | 28554 | - |
| zero_seed1_480s | direct | zero | 480 | 480.35 | 1 | no | n/a | n/a | n/a | 32007 | - |
| zero_seed42_480s | direct | zero | 480 | 480.34 | 1 | no | n/a | n/a | n/a | 32093 | - |
