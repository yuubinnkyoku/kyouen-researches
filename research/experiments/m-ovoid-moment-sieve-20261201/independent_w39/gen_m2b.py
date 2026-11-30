import json
jobs=[]
for s in range(200,208):
    jobs.append({"name":f"ctl2b_base_{s}","args":["search.exe","board.txt","2",str(s),"1","8000000",f"ctl2b_base_{s}.log",f"ctl2b_base_{s}.bin"],"env":{}})
for s in range(300,308):
    jobs.append({"name":f"ctl2b_ten20_{s}","args":["search.exe","board.txt","2",str(s),"1","8000000",f"ctl2b_ten20_{s}.log",f"ctl2b_ten20_{s}.bin"],"env":{"TEN_MIN":15,"TEN_MAX":40}})
json.dump({"jobs":jobs},open("jobs_m2b.json","w"),indent=1)
print(len(jobs))