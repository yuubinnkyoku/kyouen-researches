import json
jobs=[]
for s in range(400,408):
    jobs.append({"name":f"ctl_m4_{s}","args":["search.exe","board.txt","4",str(s),"1","5000000",f"ctl_m4_{s}.log",f"ctl_m4_{s}.bin"],"env":{}})
json.dump({"jobs":jobs},open("jobs_m4.json","w"),indent=1)
print(len(jobs))