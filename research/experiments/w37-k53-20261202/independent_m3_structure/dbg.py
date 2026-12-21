import model as M
brd = M.board(5); ch = M.Chart(brd)
allc = set()
for d,U in ch.dirs:
    for C in ch.cosets(d):
        allc.add(frozenset(ch.of[c] for c in C))
chartlines = {frozenset(brd["lines"][li]) for li in brd["iso_idx"] if ch.omicron not in brd["lines"][li]}
print(len(allc), len(chartlines), allc == chartlines, len(allc - chartlines), len(chartlines - allc))
