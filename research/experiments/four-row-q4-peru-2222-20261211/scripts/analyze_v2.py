#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""classes_v2_wN.json の構造解析（修正版 v2 ダンプ用）。"""
import json, sys, collections

W = int(sys.argv[1]) if len(sys.argv) > 1 else 6
cls = json.load(open("classes_v2_w%d.json" % W))
out = []
out.append("total active classes: %d" % len(cls))

z = [c for c in cls if c["eqpairs"] == 0]
out.append("\n[1] eqpairs=0 actives: %d (%.1f%% of classes)" % (len(z), 100*len(z)/len(cls)))
out.append("  by span: %s" % dict(sorted(collections.Counter(c["span"] for c in z).items())))
zmin = min((c["span"] for c in z), default=None)
out.append("  min span: %s" % zmin)
if zmin is not None:
    zminc = [c for c in z if c["span"] == zmin]
    out.append("  span-%d classes: %d" % (zmin, len(zminc)))
    for c in zminc[:6]:
        out.append("    %s sums=%s atoms=%s perU2=%s perU3=%s perU4=%s minK=%s"
                    % (c["rows"], c["sums"], c["atypes"], c["perU2"], c["perU3"], c["perU4"], c["minK"]))

s2 = [c for c in cls if c["span"] == 2]
out.append("\n[2] span-2 actives: %d  eqpairs dist: %s  eqpairs=0: %d"
           % (len(s2), dict(sorted(collections.Counter(c["eqpairs"] for c in s2).items())),
              sum(1 for c in s2 if c["eqpairs"] == 0)))

p1111 = [c for c in cls if c["atypes"][0] == 0 and c["atypes"][1] == 0 and c["atypes"][2] >= 3]
out.append("\n[3] chordless+2111less classes (0,0,>=3): %d" % len(p1111))
for c in p1111[:10]:
    out.append("    %s span=%d sums=%s perU2=%s perU3=%s perU4=%s" %
               (c["rows"], c["span"], c["sums"], c["perU2"], c["perU3"], c["perU4"]))

g = max(cls, key=lambda c: sum(c["atypes"]))
out.append("\n[4] max-atom class: %s atoms=%s sums=%s perU2=%s perU3=%s perU4=%s minK=%s"
           % (g["rows"], g["atypes"], g["sums"], g["perU2"], g["perU3"], g["perU4"], g["minK"]))

byK = collections.Counter(c["minK"] for c in cls)
out.append("\n[5] classes by minK: %s" % dict(sorted(byK.items(), key=lambda x: (x[0] is None, x[0]))))
paironly = [c for c in cls if sum(c["perU2"]) > 0 and sum(c["perU3"]) == 0 and sum(c["perU4"]) == 0]
out.append("  pair-only actives: %d" % len(paironly))
for c in paironly[:8]:
    out.append("    %s atoms=%s perU2=%s" % (c["rows"], c["atypes"], c["perU2"]))

q4only = [c for c in cls if sum(c["perU2"]) == 0 and sum(c["perU3"]) == 0]
out.append("\n[6] quad-only actives: %d" % len(q4only))
for c in q4only[:8]:
    out.append("    %s atoms=%s perU4=%s" % (c["rows"], c["atypes"], c["perU4"]))

by3 = collections.Counter(tuple(c["perU3"]) for c in cls)
out.append("\n[7] distinct perU3 vectors: %d  (top5: %s)" % (len(by3), by3.most_common(5)))

byeq = collections.Counter(c["eqpairs"] for c in cls)
out.append("\n[8] classes by eqpairs: %s" % dict(sorted(byeq.items())))
byat = collections.Counter(tuple(c["atypes"]) for c in cls)
out.append("  distinct atom-type triples: %d" % len(byat))

t6 = [c for c in cls if c["eqpairs"] == 6]
out.append("\n[9] all-equal-sum classes (eqpairs=6): %d" % len(t6))
for c in t6[:14]:
    out.append("    %s span=%d atoms=%s perU3=%s perU4=%s" %
               (c["rows"], c["span"], c["atypes"], c["perU3"], c["perU4"]))

text = "\n".join(out)
print(text)
open("analysis_v2_w%d.log" % W, "w").write(text)
