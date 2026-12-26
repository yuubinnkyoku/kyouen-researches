import json
p=r'research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json'
d=json.load(open(p))
print(type(d), list(d)[:20])
for k,v in d.items():
    if isinstance(v,list): print(k,'list',len(v),type(v[0]), (v[0][:60] if isinstance(v[0],str) else v[0]))
    elif isinstance(v,dict): print(k,'dict',len(v),list(v)[:10])
    else: print(k,type(v),str(v)[:200])
print('--- modules')
for m in ['sympy','fpylll','flint','cypari2','sageall','gmpy2','numba','pandas']:
    try:
        mod=__import__(m); print(m,getattr(mod,'__version__','ok'))
    except Exception as e: print(m,'NO',type(e).__name__)
