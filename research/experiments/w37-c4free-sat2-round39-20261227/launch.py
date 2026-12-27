#!/usr/bin/env python3
"""Launch SAT portfolio wave in parallel subprocesses and wait."""
import subprocess, sys, json, time
from pathlib import Path
H=Path(__file__).resolve().parent
def main():
    plan=json.loads(Path(sys.argv[1]).read_text())
    run_time=float(sys.argv[2]) if len(sys.argv)>2 else 1200
    procs=[]
    for j in plan:
        tag,name,cnf,seed,phase=j['tag'],j['solver'],j['cnf'],j['seed'],j.get('phase','default')
        lim=j.get('limit',run_time)
        cmd=[sys.executable,str(H/'run_on.py'),tag,name,cnf,str(seed),phase,str(lim)]
        so=open(H/'logs'/f'{tag}.out','w',encoding='utf-8'); se=open(H/'logs'/f'{tag}.err','w',encoding='utf-8')
        p=subprocess.Popen(cmd,stdout=so,stderr=se,cwd=str(H))
        procs.append((j,p,so,se)); print('launched',tag,'pid',p.pid,flush=True)
        time.sleep(0.3)
    t0=time.time()
    for j,p,so,se in procs:
        try:
            rc=p.wait(timeout=max(1,j.get('limit',run_time)+60-(time.time()-t0)))
        except subprocess.TimeoutExpired:
            p.kill(); rc='killed-parent'
        so.close(); se.close()
        print('finished',j['tag'],'rc',rc,'elapsed',round(time.time()-t0,1),flush=True)
        rp=H/'results'/f"{j['tag']}.json"
        if rp.exists():
            try:
                r=json.loads(rp.read_text()); print(' status',r.get('status'),'elapsed_s',r.get('elapsed_s'),flush=True)
            except Exception as e: print(' result-read-error',e,flush=True)
        else: print(' NO_RESULT_FILE',flush=True)
    print('WAVE_DONE',flush=True)
if __name__=='__main__': main()
