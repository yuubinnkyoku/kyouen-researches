import subprocess, itertools, re, sys
exe=r".\adaptive_pairing.exe"
def run(args):
    r=subprocess.run([exe]+args,capture_output=True,text=True)
    return r.stdout+r.stderr
n=4
mismatch=0; found=[]
for a,b in itertools.combinations(range(16),2):
    root=f"{a},{b}"
    f=run(["find",f"--n={n}",f"--root={root}","--partnerMode=1"])
    st="FOUND" if "status=FOUND" in f else "UNSAT" if "status=UNSAT" in f else "UNKNOWN"
    br=run(["brute",f"--n={n}",f"--root={root}","--stopFirst=1"])
    m=re.search(r"solutions=(\d+)",br); sols=int(m.group(1)) if m else -1
    brute_found = sols>0
    if (st=="FOUND")!=brute_found:
        mismatch+=1; print("MISMATCH",a,b,st,sols); print(f); print(br)
    if st=="FOUND":
        found.append((a,b,f.strip().splitlines()[-1] if f.strip() else ""))
print(f"n={n} roots checked=120 mismatches={mismatch} found_roots={len(found)}")
for a,b,line in found: print("FOUND root",a,b,line)
