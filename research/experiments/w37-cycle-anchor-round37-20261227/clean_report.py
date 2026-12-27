from pathlib import Path
p=Path('scratch/cycle-anchor-round37/REPORT.md'); s=p.read_text()
s=s.replace('Note: earlier quick counts in fast_counts_fixed.py are superseded because of counting-formula bugs; corrected constants are from brute_c4.py and test_invariance.py.','Note: earlier buggy counting-script outputs were deleted; corrected constants are independently from brute_c4.py (divided by4 because each C4 is counted at its4 vertices) and trace formula test_invariance.py (412,342,292).')
p.write_text(s)
