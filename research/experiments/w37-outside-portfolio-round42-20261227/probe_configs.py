import pysolvers,subprocess,sys,json
print([x for x in dir(pysolvers) if 'cadical300' in x or 'cadical195' in x][:80])
cands195=[
 {'seed':1,'restart':1,'restartint':1,'restartmargin':5,'walk':1,'warm':1},
 {'seed':2,'restartint':4,'restartmargin':15},
 {'seed':3,'lucky':1,'otfs':1,'shrink':1,'chrono':1,'chronoalways':1},
 {'seed':4,'inprocessing':1,'elim':1,'probe':1,'vivify':1,'subsume':1,'sweep':1,'congruence':1,'backbone':1,'factor':1,'ternary':1,'transred':1},
 {'seed':5,'inprocessing':0,'elim':0,'probe':0,'vivify':0,'subsume':0,'sweep':0,'congruence':0,'backbone':0,'factor':0,'ternary':0,'transred':0},
 {'seed':6,'rephase':1,'rephaseint':100,'stabilize':1,'reluctant':1,'score':1,'bumpreasons':1,'target':1,'compact':1},
 {'seed':7,'lucky':0,'walk':0,'otfs':0,'shrink':0,'inprocessing':1},
 {'seed':8,'elim':1,'elimrounds':10,'elimclslim':1000,'elimocclim':10000,'probe':1,'proberounds':10,'probeeffort':1,'subsume':1,'subsumeint':10,'vivify':1,'vivifyonce':1,'sweep':1,'sweepeffort':1},
]
cands300=[
 {'seed':1,'restart':1,'restartint':1,'restartmargin':5,'walk':1,'warm':1},
 {'seed':2,'lucky':1,'otfs':1,'shrink':1,'chrono':1,'chronoalways':1},
 {'seed':3,'inprocessing':1,'elim':1,'probe':1,'vivify':1,'subsume':1,'sweep':1,'congruence':1,'backbone':1,'factor':1,'ternary':1,'transred':1},
 {'seed':4,'inprocessing':0,'elim':0,'probe':0,'vivify':0,'subsume':0,'sweep':0,'congruence':0,'backbone':0,'factor':0,'ternary':0,'transred':0},
 {'seed':5,'rephase':1,'rephaseint':100,'stabilize':1,'reluctant':1,'score':1,'bumpreasons':1,'target':1,'compact':1},
]
prog='from pysat.solvers import {C}\nimport sys,json\ncfg=json.loads(sys.argv[1])\ns={C}(use_timer=True)\ns.configure(cfg)\nfor c in [[1,2],[-1,2],[1,-2],[-1,-2]]:\n assert s.add_clause(c) is not False\nprint("RES",s.solve())\n'
for C,cands in [('Cadical195',cands195),('Cadical300',cands300)]:
    for i,cfg in enumerate(cands):
        try:
            r=subprocess.run([sys.executable,'-c',prog.format(C=C),json.dumps(cfg)],capture_output=True,text=True,timeout=10)
            out=(r.stdout+r.stderr).strip().replace('\n',' | ')
            print(C,i,'rc',r.returncode,out[:280], 'CFG',cfg)
        except Exception as e: print(C,i,'ERR',repr(e))
