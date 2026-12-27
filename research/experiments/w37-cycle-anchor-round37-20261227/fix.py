import re
p='scratch/cycle-anchor-round37/phase1.py'
s=open(p,encoding='utf-8').read()
s=s.replace("def check_cover(m,label):\n    assert m.bit_count()==100", "def check_cover(m,label):\n    orig=m\n    assert m.bit_count()==100")
s=s.replace("    assert all((adj[a]&m).bit_count()==8 for a in vs),('degree',label)", "    degs=[(adj[a]&orig).bit_count() for a in vs]\n    assert all(d==8 for d in degs),('degree',label,min(degs),max(degs))")
s=s.replace("def tri_in_S(vs):\n    S=sum(1<<v for v in vs)\n    return sum((adj[v]&S).bit_count() for v in vs)//6  # each triangle 3 edges*", "def tri_in_S(vs):\n    S=sum(1<<v for v in vs)\n    # count edges among selected neighbors of each selected vertex; /3\n    wedges=0\n    for v in vs:\n        nb=adj[v]&S\n        x=nb\n        while x:\n            lb=x&-x; u=lb.bit_length()-1; x^=lb\n            wedges+=(adj[u]&nb).bit_count()\n    assert wedges%6==0\n    return wedges//6")
open(p,'w',encoding='utf-8').write(s)
