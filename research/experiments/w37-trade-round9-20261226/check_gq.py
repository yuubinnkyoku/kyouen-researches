import sys,time
sys.path.insert(0,"scratch/trade-round9")
from pattern_trade import get_geom
t0=time.time()
pts,lines,through=get_geom()
# 1) no line outside p meets two lines through p; count common neighbours of adjacent lines
sets=[set(L) for L in lines]
bad=0
for p in range(400):
    lp=through[p]
    for i in range(8):
        for j in range(i+1,8):
            a,b=lp[i],lp[j]
            common=[m for m in range(400) if m not in (a,b) and (sets[m]&sets[a]) and (sets[m]&sets[b])]
            if set(common)!=set(lp)-{a,b}: bad+=1
print("adjacent-pair common-neighbour checks bad=",bad,"time",round(time.time()-t0,2))
