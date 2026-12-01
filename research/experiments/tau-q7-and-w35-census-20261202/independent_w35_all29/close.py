import json
p=json.load(open("final_tally.json"))
S=p["S_total"]; om={k:v for k,v in p["omega"].items()}
sizes={tuple(map(int,k.strip("()").split(","))):v for k,v in p["orbit_sizes"].items()}
pairs6=0; pairs4=0
# per-rep mult is uniform per rep (verified by brute force): 6 for the "6-set" reps, 4 for the "90-set" reps
for rep,o in om.items():
    t=tuple(map(int,rep.strip("()").split(",")))
    if o==0: continue
    pairs=o*sizes[t]
    if o==6: pairs6+=pairs
    else: pairs4+=pairs
print("S (pairs) =",S," pairs from mult-6 reps =",pairs6," pairs from mult-4 reps =",pairs4)
print("distinct sets = %d/6 + %d/4 = %d + %d = %d"%(pairs6,pairs4,pairs6//6,pairs4//4,pairs6//6+pairs4//4))
print()
print("class split: 39000 mult-6 class-A + 7800 mult-4 class-A = %d  (pencil census class A = 46800)"%(39000+7800))
print("             class-B = 15600/4 = %d                          (pencil census class B = 3900)"%(15600//4))
print("TOTAL =",39000+7800+3900)
