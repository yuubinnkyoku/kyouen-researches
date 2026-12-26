# neardefect-gen2-round11 (task-45)

Scratch-only, untracked round11 study of the split defect of the gen2 new m4 covers
(and all round9 new m4 covers). No tracked file was edited and no commit was made.

## Files

- `export_geom.py` – exports tracked `wplane.build(7)["iso_lines"]` to `geom.txt` and
  normalises the tracked gen2/round9 masks to `masks_gen2.txt` (11524) / `masks_r9.txt` (1670).
- `sa_defect.c` – multithreaded C simulated-annealing search. `fixed` mode: H subset C,
  |H|=100, swap moves, E=sum_p max(load_p-2,0), D=2E exactly. `free` mode is implemented
  (single-line flips on D=sum|load-2|) but was NOT run in this timebox.
- `sa_defect.exe` – compiled with `gcc -O3 -march=native -fopenmp ... -lm`.
- `analyze_bin.py` – independent Python re-verification of every saved coloring against
  `geom.txt`, plus joining gen2 with the tracked profile statuses.
- `r9_quick.bin`, `gen2_quick.bin` – binary records (436 bytes each, little endian:
  `<Iii5IHH200H` = idx,E,D,hist[5],nsel,pad,H[200] uint16 global line ids).
- `r9_quick_low.json`, `gen2_quick_low.json` – all records with E<=30 (including selected H).
- `results_summary.json`, this README, `REPORT.md`.

## Reproduce

```powershell
python scratch/neardefect-gen2-round11/export_geom.py
gcc -O3 -march=native -fopenmp -o scratch/neardefect-gen2-round11/sa_defect.exe scratch/neardefect-gen2-round11/sa_defect.c -lm
scratch/neardefect-gen2-round11/sa_defect.exe scratch/neardefect-gen2-round11/geom.txt scratch/neardefect-gen2-round11/masks_r9.txt scratch/neardefect-gen2-round11/r9_quick.bin fixed 500000 2 2.5 0.08 20261226 16 1
scratch/neardefect-gen2-round11/sa_defect.exe scratch/neardefect-gen2-round11/geom.txt scratch/neardefect-gen2-round11/masks_gen2.txt scratch/neardefect-gen2-round11/gen2_quick.bin fixed 500000 2 2.5 0.08 20261227 16 1
python scratch/neardefect-gen2-round11/analyze_bin.py scratch/neardefect-gen2-round11/r9_quick.bin --which r9 --out scratch/neardefect-gen2-round11/r9_quick_low.json
python scratch/neardefect-gen2-round11/analyze_bin.py scratch/neardefect-gen2-round11/gen2_quick.bin --which gen2 --out scratch/neardefect-gen2-round11/gen2_quick_low.json
```

Only ~7.7 MB, self-contained inside scratch; all inputs read from tracked experiments.
