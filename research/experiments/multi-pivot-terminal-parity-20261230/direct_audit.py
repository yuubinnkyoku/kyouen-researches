import random,json
from itertools import combinations
from certifier import make,check,bits
from verify import oracle,minimal
rng=random.Random(20261230)
count=0;certs=0;direct=0;witness=None
for n in range(1,10):
    pair=[a|b for a,b in combinations(bits((1<<n)-1),2)]
    triples=[a|b|c for a,b,c in combinations(bits((1<<n)-1),3)]
    samples=[tuple(e for j,e in enumerate(pair) if m>>j&1) for m in range(1<<len(pair))] if n<=5 else []
    for _ in range(400):
        p=rng.uniform(0.05,0.65);q=rng.uniform(0.01,0.3)
        samples.append(minimal([e for e in pair if rng.random()<p]+[e for e in triples if rng.random()<q]))
    for es in samples:
        count+=1
        c=make(n,es)
        if c is None:continue
        certs+=1;g,T,_=oracle(n,es)
        assert all((t.bit_count()%2)^bool(t&c['z'])==c['b'] for t in T)
        assert check(n,es,c)==bool(g)
        if c['form']=='direct':
            direct+=1;assert make(n,es,'clique') is None
            if witness is None:witness={'n':n,'es':es,'terminals':T,'sg':g,'certificate':c}
print(json.dumps({'cases':count,'certified':certs,'direct_added':direct,'witness':witness},indent=2))
