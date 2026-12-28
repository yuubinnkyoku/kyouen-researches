import sys, os, json, collections
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import base_model as M
import newcuts_model as N
import refined_model as R
P=[0,2,6]; k=3; MMfix=7
ev={j:pr for pr,js in M.E_var.items() for j in js}
def row(*js):
    m=0
    for j in js: m^=1<<j
    return m
rows=[] # (mask,rhs)
for p in M.D1+M.D2:
    m=0
    for j in range(372):
        if p in M.h1[j] or p in M.h2[j]: m^=1<<j
    rows.append((m,M.dem[p]&1))
for q in range(12): rows.append((1<<M.pvar[q],1 if q in P else 0))
E0A=[j for pr in N.O6A for j in M.E_var[pr]]; E0B=[j for pr in N.O6B for j in M.E_var[pr]]
EoA=[j for pr in N.EoA_pairs for j in M.E_var[pr]]; EoB=[j for pr in N.EoB_pairs for j in M.E_var[pr]]
def sym(js): return (sum((1<<j) for j in js))  # wrong XOR sum if duplicates; use loop
def xor(*groups):
    m=0
    for g in groups:
        for j in g: m^=1<<j
    return m
tests={}
base=len(rows)
rows.append((xor(E0A+E0B),0)) # E0=12 even
rows.append((xor(EoA+EoB),0)) # Eo=28 even
rows.append((xor(E0A+EoA),0)) # EA18 even
rows.append((xor(E0B+EoB),0)) # EB22 even
rows.append((xor(M.ZVars),0)) # Z28 even
rows.append((xor(list(M.MM_var.values())),1)) # MM=7 odd
rows.append((xor(E0A),0)); rows.append((xor(E0B),0)) # E0A,E0B even
rows.append((xor(EoA),0)); rows.append((xor(EoB),0)) # N1,N2 imply EoB,EoA even
# generalized Gaussian elimination
piv={}
bad=[]
for idx,(m,r) in enumerate(rows):
    while m:
        b=m.bit_length()-1
        if b in piv:
            pm,pr=piv[b]; m^=pm; r^=pr
        else:
            piv[b]=(m,r); break
    else:
        if r: bad.append(idx)
print('rows',len(rows),'rank',len(piv),'inconsistent rows',bad)
# which constraints cause inconsistency: try subsets
def consistent(rows):
    piv={}
    for m,r in rows:
        while m:
            b=m.bit_length()-1
            if b in piv: pm,pr=piv[b]; m^=pm; r^=pr
            else: piv[b]=(m,r); break
        else:
            if r: return False
    return True
base_rows=rows[:base]
print('base exact+fixed consistent?',consistent(base_rows))
allrows=base_rows+rows[base:]
print('with all aggregate parity?',consistent(allrows))
# test individual extras
names=['E0 even','Eo even','EA even','EB even','Z even','MM odd','E0A even','E0B even','EoA even','EoB even']
for i,n in enumerate(names):
    print(n, consistent(base_rows+[rows[base+i]]))
# pairs with MM odd
for i,n in enumerate(names[:-1]):
    print('MM odd +',n, consistent(base_rows+[rows[base+5],rows[base+i]]))
# r48deep6/linecuts parity equations / N1 etc add full
model,x,info=R.build(P,fix_mm=MMfix,cuts='enh2+r47new+r48deep6')
extra=[]
for sp in info['refined_specs']:
    pr=tuple(sp['pr']); m=0
    for j in M.E_var[pr]: m^=1<<j  # coeff4 even ->0
    extra.append((m,sp['rhs']&1))
print('refined parity rows nonzero?',sum(1 for m,r in extra if m),[(bin(m).count('1'),r) for m,r in extra])
# linecuts mod2: weights1 vars only (own weight4 disappears)
LC=json.load(open(os.path.join(HERE,'linecuts_validation.json')))['cuts']
for c in LC:
    m=0
    for jj,v in c['w'].items():
        if v&1: m^=1<<int(jj)
    extra.append((m,8&1))
print('with refined+linecuts parity',consistent(allrows+extra))
print('base+refined+linecuts',consistent(base_rows+extra))
# print rank contributions
