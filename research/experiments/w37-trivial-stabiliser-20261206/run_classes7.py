"""Drive classes7.exe with the prime-order representatives of K1734."""
import json
import subprocess
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "w37-odd-order-symmetry-20261206" / "output"
EXE = Path(__file__).with_name("classes7.exe")

reps = []
for c in json.load(open(SRC / "classes.json"))["classes"]:
    reps.append((c["name"], c["order"], [x for row in c["matrix"] for x in row]))
for e in json.load(open(SRC / "extra_classes.json")):
    reps.append((e["name"], e["order"], [x for row in e["matrix"] for x in row]))
reps.sort(key=lambda r: (r[1], r[0]))          # small orders first

args = []
for name, order, m in reps:
    args += [name, str(order)] + [str(x) for x in m]
print(f"{len(reps)} representatives")
res = subprocess.run([str(EXE)] + args, capture_output=True, text=True)
print(res.stdout)
print(res.stderr[-2000:] if res.stderr else "", end="")
Path("output/classes7_bfs.txt").write_text(res.stdout)
