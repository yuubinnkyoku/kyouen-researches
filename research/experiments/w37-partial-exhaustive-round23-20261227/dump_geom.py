import sys
sys.path.insert(0,'.')
import common
pts,lines,through,pop=common.get_geom()
with open('scratch/partial-backtrack-round23/geom.txt','w') as f:
    for L in lines: f.write(' '.join(map(str,L))+'\n')
print('wrote geom.txt', len(lines))
