"""Stress-test the moment identity on many random and structured sets."""
import random
from pathlib import Path
def load(path):
    toks = Path(path).read_text(encoding="utf-8").split()
    np_, nl = int(toks[0]), int(toks[1]); vals = list(map(int, toks[2:])); per = len(vals)//nl
    return np_, [vals[i*per:(i+1)*per] for i in range(nl)]
def check(q, np_, lines, sets):
    r = q+1; v = np_; bad = 0
    for name, C in sets:
        C = set(C)
        kL = [len(C & set(L)) for L in lines]
        E = sum(k*(k-1)//2 for k in kL); X = sum(k-1 for k in kL)
        e = [0]*v
        for li, L in enumerate(lines):
            el = kL[li]-1
            if el:
                for p in L: e[p] += el
        T = sum(x*(x-1)//2 for x in e)
        pred = r*len(C)*(len(C)-1)//2 - (q+1)*q//2*(v-len(C)) - r*r*X + 2*q*E
        if T != pred:
            bad += 1; print(f"  q={q} {name}: MISMATCH T={T} pred={pred}")
    print(f"q={q}: {len(sets)-bad}/{len(sets)} exact")
    return bad
for q, path in [(5, "research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt"),
                (7, "research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt")]:
    np_, lines = load(path)
    rng = random.Random(99)
    sets = [(f"rand{k}", rng.sample(range(np_), k)) for k in [1,2,3,7,11,19,28,29,40,53,55,78,104,127,155] if k <= np_]
    sets += [("full", list(range(np_))), ("empty", [])]
    # structured: a line, a pencil, the 29-witness style (only for q=5), a spread if available
    sets.append(("line", lines[0]))
    adj = [set() for _ in range(np_)]
    for L in lines:
        for a in L:
            for b in L:
                if a != b: adj[a].add(b)
    sets.append(("pencil", [0] + sorted(adj[0])))
    for k in range(1, 12):
        sets.append((f"rand2_{k}", rng.sample(range(np_), min(k*3, np_))))
    check(q, np_, lines, sets)
