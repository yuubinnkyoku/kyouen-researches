"""K(4) = 200 for W(3,7): the union of two disjoint 2-ovoids is a 4-ovoid."""
import json
from pathlib import Path
base = Path("research/experiments/w37-k53-20261202")
# board
toks = Path("research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt").read_text().split()
np_, nl = int(toks[0]), int(toks[1]); vals = list(map(int, toks[2:])); per = len(vals)//nl
LINES = [vals[i*per:(i+1)*per] for i in range(nl)]
print("board:", np_, "points", nl, "lines, per line", per)
part_txt = (base / "independent_m3_partitions" / "partition_2ovoids.txt")
print("partition file exists:", part_txt.exists())
raw = part_txt.read_text()
print(raw[:200].replace("\n", " | "))
