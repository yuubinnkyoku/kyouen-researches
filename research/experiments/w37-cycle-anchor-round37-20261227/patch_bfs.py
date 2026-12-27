p='scratch/cycle-anchor-round37/orbit_bfs.cpp'
s=open(p,encoding='ascii').read()
s=s.replace('#include <bits/stdc++.h>','#include <bits/stdc++.h>\n#include <omp.h>')
# remove useless early enumeration block
start=s.index('  size_t enumCount=0;')
end=s.index('  vector<uint64_t> rootsFound;')
s=s[:start]+s[end:]
open(p,'w',encoding='ascii').write(s)
