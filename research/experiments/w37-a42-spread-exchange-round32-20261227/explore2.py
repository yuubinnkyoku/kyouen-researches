import json
from collections import Counter
S=json.load(open('research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json'))['spreads']
S0=set(S[8])
w=json.load(open('research/experiments/w37-a42-restricted-trade-round31-20261227/witness_lines.json'))
an=json.load(open('research/experiments/w37-a42-restricted-trade-round31-20261227/analytic_family.json'))
D=S0-set(w['R']); R=set(w['R'])
cA={rec['c']:set(rec['A_line_indices']) for rec in an['family']}
print('D',sorted(D)); print('analytic A sizes',{c:len(A) for c,A in cA.items()})
print('CP-SAT A==c2',set(w['A'])==cA[2],'HiGHS A==c5',set(w['highs_A'])==cA[5])
for c,A in cA.items():
    assert len(A)==42 and A.isdisjoint(S0) and A.isdisjoint(R)
    for i,T in enumerate(S):
        t=set(T)
        if t==A|D: print('c',c,'T=',i,'T\\S0==A', t-S0==A,'S0&T==D',S0&t==D)
    hits=[i for i,T in enumerate(S) if set(T)==A|D]
    print('c',c,'hits',hits,'A subset tracked spread outside:',hits)
    # any tracked spread containing A (must be exactly A+D if so because A skew)
    cont=[i for i,T in enumerate(S) if A<=set(T)]
    print('   tracked spreads containing A:',cont)
# all T partners and A sets among875 equal any analytic or superset?
part=[(i,set(T)) for i,T in enumerate(S) if 0<len(S0&set(T))==8]
print('partners',len(part))
for c,A in cA.items():
    print('c',c,'in partners?',[i for i,T in part if T-S0==A])
# check A_analytic subset of T-S0 for partners?
for c,A in cA.items():
    sup=[i for i,T in part if A<= (T-S0)]
    print('c',c,'A subset T\\S0 of partner count',len(sup),sup[:20])
