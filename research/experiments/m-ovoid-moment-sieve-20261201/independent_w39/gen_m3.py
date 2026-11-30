import json
jobs=[]
for k in range(16):
    seeds=list(range(8*k,8*k+8))
    jobs.append({"name":f"m3_p{k:02d}",
                 "args":["search.exe","board.txt","3",str(seeds[0]),str(len(seeds)),"6000000",f"m3_p{k:02d}.log",f"m3_p{k:02d}.bin"],
                 "env":{}})
json.dump({"jobs":jobs},open("jobs_m3.json","w"),indent=1)
print(len(jobs),"procs")