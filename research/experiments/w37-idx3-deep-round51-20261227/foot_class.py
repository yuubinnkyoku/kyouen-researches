import os, sys, json, collections
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import base_model as M
import newcuts_model as N
import refined_model as R
F = json.load(open(os.path.join(HERE, 'mm_footprints.json'), encoding='utf-8'))
ev = {j: pr for pr, js in M.E_var.items() for j in js}
mmv = {j: ab for ab, j in M.MM_var.items()}
typ = {}
for j in range(372):
    if j in M.pvar: typ[j] = 'PAIR'
    elif j in ev: typ[j] = 'E0' if ev[j] in M.O6 else 'Eo'
    elif j in M.MM_var.values(): typ[j] = 'MM'
    elif j in M.ZVars: typ[j] = 'Z'
    else: typ[j] = 'S'
MA = sorted(set(a for a, b in M.MM_var)); MB = sorted(set(b for a, b in M.MM_var))
XR = set(a for a in MA if a[0] in N.N.XA) if hasattr(N, 'N') else set(a for a in MA if a[0] in M.XA)
YR = set(MA) - XR
XC = set(b for b in MB if b[0] in M.XB); YC = set(MB) - XC
print('row groups XR', sorted(XR), 'YR', sorted(YR))
print('col groups XC', sorted(XC), 'YC', sorted(YC))

def rowmult(l):
    return collections.Counter(a for (a, b), n in F['foot'][str(l)].items() for _ in range(n))
def colmult(l):
    return collections.Counter(b for (a, b), n in F['foot'][str(l)].items() for _ in range(n))

for t in ['Eo', 'Z', 'S']:
    js = [j for j in range(372) if typ[j] == t]
    print('\n===', t)
    groups = collections.defaultdict(list)
    for l in js:
        rm = rowmult(l); cm = colmult(l)
        rx = sum(rm[a] for a in XR); ry = sum(rm[a] for a in YR)
        cx = sum(cm[b] for b in XC); cy = sum(cm[b] for b in YC)
        if t == 'Eo':
            # identify E pair and block
            pr = ev[l]; side = 'A' if pr[0] < 6 else 'B'
            key = (side, tuple(sorted(rm.items())), rx, ry, cx, cy, 'O6' if pr in M.O6 else 'Eo')
        elif t == 'Z':
            sa = 'SA' if l in N.Z_SA else 'SB'
            key = (sa, rx, ry, cx, cy)
        else:
            own, u, target = M.sing_meta[l]
            oside = 'A' if own < 6 else 'B'; tside = 'A' if target < 6 else 'B'
            key = (oside, tside, tuple(sorted(rm.items())), rx, ry, cx, cy)
        groups[key].append(l)
    if t in ('Eo', 'E0'):
        for k, v in sorted(groups.items(), key=lambda kv: str(kv[0])):
            print(' ', len(v), k, 'ex', v[:3])
    else:
        for k, v in sorted(groups.items(), key=lambda kv: str(kv[0])):
            print(' ', len(v), k, 'ex', v[:3])
# also E0 lines footprints
print('\n=== E0 footprint row/col summaries')
groups = collections.defaultdict(list)
for l in [j for j in range(372) if typ[j] == 'E0']:
    rm = rowmult(l); cm = colmult(l)
    rx = sum(rm[a] for a in XR); cx = sum(cm[b] for b in XC); pr = ev[l]
    groups[(pr[0] < 6, tuple(sorted(rm.items())), rx, cx)].append(l)
for k, v in sorted(groups.items(), key=lambda kv: str(kv[0])): print(' ', len(v), k, 'ex', v[:3])
# MM rows/cols membership
print('\nMM cells:')
for a in MA:
    for b in MB:
        j = M.MM_var[(a, b)]
        print(' ', (a, b), 'j', j, 'rowgroup', 'X' if a in XR else 'Y', 'colgroup', 'X' if b in XC else 'Y')
