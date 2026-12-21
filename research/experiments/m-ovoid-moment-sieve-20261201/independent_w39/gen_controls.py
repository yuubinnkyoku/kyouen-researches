import json
jobs=[]
for m,seeds,steps in [(1,[0,1,2,3,4,5,6,7],2000000),(5,[0,1,2,3,4,5,6,7],2000000)]:
    for s in seeds:
        jobs.append({"name":f"ctl_m{m}_{s}","args":["search.exe","board.txt",str(m),str(s),"1",str(steps),f"ctl_m{m}_{s}.log",f"ctl_m{m}_{s}.bin"],"env":{}})
json.dump({"jobs":jobs},open("jobs_ctl.json","w"),indent=1)
print(len(jobs))