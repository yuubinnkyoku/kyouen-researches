#!/usr/bin/env python3
"""make_comparison.py -- normalized (wall_s-stripped) diff, published ck29
raws vs this fresh-cold same-lane re-measure. 916580 precedent format."""
import sys

REF = "input/reference-ck29-published"
NEW = "output/raw"

def norm_replay(path):
    rows = []
    for line in open(path):
        line = line.rstrip("\n")
        f = line.split(",")
        if len(f) >= 4 and f[3] == "replay":
            rows.append(",".join(f[:11] + f[12:]))  # strip wall_s (field 12)
    return rows

def norm_third(path):
    rows = []
    for line in open(path):
        line = line.rstrip("\n")
        f = line.split(",")
        if len(f) >= 4 and f[3] == "third":
            rows.append(",".join(f[:11] + f[12:]))  # strip wall_s (field 12, 0-based 11)
    return rows

def norm_legal(path):
    line = open(path).read().strip()
    f = line.split(",")
    return ",".join(f[:8] + f[9:])  # strip wall_s (field 9)

out = []
out.append("comparison.txt - normalized (wall_s-stripped) diffs, published ck29 raws vs this fresh-cold same-lane re-measure")
out.append("")
g_old, g_new = norm_replay(REF + "/gate-760030.txt"), norm_replay(NEW + "/gate-760030.txt")
out.append("gate-760030.txt (replay rows, fields 1-11,13-14):")
out.append("IDENTICAL" if g_old == g_new else "DIFFERENT\n-published:\n" + "\n".join(g_old) + "\n-remeasure:\n" + "\n".join(g_new))
out.append("")
t_old, t_new = norm_third(REF + "/third-760030.txt"), norm_third(NEW + "/third-760030.txt")
out.append("third-760030.txt (third rows, fields 1-11,13-):")
out.append("IDENTICAL" if t_old == t_new else "DIFFERENT\n-published:\n" + "\n".join(t_old) + "\n-remeasure:\n" + "\n".join(t_new))
out.append("")
l_old, l_new = norm_legal(REF + "/legal-760030.txt"), norm_legal(NEW + "/legal-760030.txt")
out.append("legal-760030.txt (fields 1-8,10-):")
out.append("IDENTICAL" if l_old == l_new else "DIFFERENT\n-published: " + l_old + "\n-remeasure: " + l_new)
out.append("")
out.append("done-760030.txt:")
out.append("published: " + open(REF + "/done-760030.txt").read().strip())
out.append("remeasure: " + open(NEW + "/done-760030.txt").read().strip())
d_old = open(REF + "/done-760030.txt").read().strip().rsplit(" ", 1)[0]
d_new = open(NEW + "/done-760030.txt").read().strip().rsplit(" ", 1)[0]
out.append("(identical except timestamp)" if d_old == d_new else "(DIFFERENT beyond timestamp)")
out.append("")
print("\n".join(out))
