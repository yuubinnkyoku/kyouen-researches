import os, sys, json, collections
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import base_model as M
import newcuts_model as N
import refined_model as R

idents = json.load(open(os.path.join(HERE, 'line_local_identities.json'), encoding='utf-8'))
ID = {(i['j'], i['jtype'], i['pointclass']): i for i in idents}
# classification
typ={}; ev={j:pr for pr,js in M.E_var.items() for j in js}
for j in range(372):
    if j in M.pvar: typ[j]='PAIR'
    elif j in ev: typ[j]='E0' if ev[j] in M.O6 else 'Eo'
    elif j in M.MM_var.values(): typ[j]='MM'
    elif j in M.ZVars: typ[j]='Z'
    else: typ[j]='S'
inv_typ=collections.defaultdict(list)
for j,t in typ.items(): inv_typ[t].append(j)
for t in inv_typ: inv_typ[t]=sorted(inv_typ[t])
# MMp points: D2 deg7
deg={p:sum(1 for j in range(372) if p in M.h1[j] or p in M.h2[j]) for p in range(400)}
MMp=set(p for p in M.D2 if deg[p]==7)
print('MMp points',len(MMp))
# each MMp on unique MM line
pt2mm={}
for p in MMp:
    js=[j for j in inv_typ['MM'] if p in M.h2[j]]
    assert len(js)==1,(p,js)
    pt2mm[p]=js[0]
# neighbor sets from identities
nb={}
for j in inv_typ['MM']:
    i=ID[(j,'MM','MMp')]
    w={int(k):v for k,v in i['w'].items()}
    assert w[j]==4 and sorted(i['pts'])==sorted(p for p in M.h2[j] if p in MMp)
    S=sorted(k for k,v in w.items() if typ[k]=='S'); Z=sorted(k for k,v in w.items() if typ[k]=='Z'); E=sorted(k for k,v in w.items() if typ[k]=='Eo')
    assert len(S)==8 and len(Z)==8 and len(E)==8 and all(w[k]==1 for k in S+Z+E), (j,len(S),len(Z),len(E))
    assert sum(w.values())==28 and set(w)==set([j]+S+Z+E)
    nb[j]=dict(E=E,S=S,Z=Z)
print('all 36 MM identities have neighbor triples (Eo8,S8,Z8) each weight1; pts equal MMp cap h2[j]')
MA=sorted(set(a for a,b in M.MM_var)); MB=sorted(set(b for a,b in M.MM_var))
print('rows',MA); print('cols',MB)
# footprints of Eo,S,Z lines on MM cells/rows/cols
foot={}
for l in inv_typ['Eo']+inv_typ['S']+inv_typ['Z']:
    pts=[p for p in M.h2[l] if p in MMp]
    cells=collections.Counter()
    for p in pts:
        j=pt2mm[p]
        # find cell
        cell=[k for k,v in M.MM_var.items() if v==j][0]
        cells[cell]+=1
    # each point maps to distinct cell?
    foot[l]=cells
# print examples per type
for t in ['Eo','S','Z']:
    print('---',t,'footprints on MM grid: number of MMp pts per cell; incidence pattern')
    shapes=collections.Counter()
    for l in inv_typ[t]:
        sh=tuple(sorted((a,b,n) for (a,b),n in foot[l].items()))
        rows=collections.Counter(a for (a,b),n in foot[l].items() for _ in range(n))
        cols=collections.Counter(b for (a,b),n in foot[l].items() for _ in range(n))
        shapes[(tuple(sorted(rows.items())),tuple(sorted(cols.items())))] +=1
    # summarize unique (rows multiset, cols multiset)
    for k,v in shapes.items(): print(' ',v,'x rows',k[0],'cols',k[1])
    # count max per cell
    print('  max pts in one cell',max(max(foot[l].values()) for l in inv_typ[t]),'min distinct cells',min(len(foot[l]) for l in inv_typ[t]))
# check each Eo/S/Z line has all its MMp points distinct cells? print exceptions
for t in ['Eo','S','Z']:
    bad=0
    for l in inv_typ[t]:
        if max(foot[l].values())>1: bad+=1
    print(t,'lines with >=2 MMp pts in same MM cell',bad)
# row and column footprints: for each line counts per row/col
for t in ['Eo','S','Z']:
    rc=collections.Counter()
    for l in inv_typ[t]:
        rows=tuple(sorted(collections.Counter(a for (a,b),n in foot[l].items() for _ in range(n)).items()))
        cols=tuple(sorted(collections.Counter(b for (a,b),n in foot[l].items() for _ in range(n)).items()))
        rc[(rows,cols)]+=1
    print('===',t,'distinct row/col footprint patterns:',len(rc))
    for k,v in sorted(rc.items(), key=lambda kv:-kv[1])[:20]:
        print(' ',v,'x',k)
# MM identities grouped by row: coefficient on each Eo/S/Z line
print('\nRow-equation weights: for each row a, coefficient (=number of pts of line whose MM cell row=a) distribution')
rowsets={}
for a in MA:
    coef=collections.Counter()
    for b in MB:
        j=M.MM_var[(a,b)]
        for k in nb[j]['E']+nb[j]['S']+nb[j]['Z']: coef[k]+=1
    # verify against footprint rows
    for l,c in coef.items():
        rows=collections.Counter()
        for (aa,bb),n in foot[l].items(): rows[aa]+=n
        assert rows[a]==c,(a,l,c,rows[a])
    rowsets[a]=coef
    h=collections.Counter((typ[l],c) for l,c in coef.items())
    print(' row',a,'nlines',len(coef),'weight hist',dict(sorted(h.items())),'max',max(coef.values()),'sum',sum(coef.values()))
print('Column-equation weights:')
colscoef={}
for b in MB:
    coef=collections.Counter()
    for a in MA:
        j=M.MM_var[(a,b)]
        for k in nb[j]['E']+nb[j]['S']+nb[j]['Z']: coef[k]+=1
    for l,c in coef.items():
        cols=collections.Counter()
        for (aa,bb),n in foot[l].items(): cols[bb]+=n
        assert cols[b]==c
    colscoef[b]=coef
    h=collections.Counter((typ[l],c) for l,c in coef.items())
    print(' col',b,'nlines',len(coef),'weight hist',dict(sorted(h.items())),'max',max(coef.values()),'sum',sum(coef.values()))
# footprint of each line over rows/cols, print per type distinct pattern membership
json.dump(dict(nb={str(j):v for j,v in nb.items()},foot={str(l):{f'{a}:{b}':n for (a,b),n in c.items()} for l,c in foot.items()},rows={str(a):dict(rowsets[a]) for a in MA},cols={str(b):dict(colscoef[b]) for b in MB}), open(os.path.join(HERE,'mm_footprints.json'),'w'), indent=1)
