"""Launch detached round48 workers and record PIDs. Writes only scratch/noblock-round48."""
import os, sys, json, time, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable
JOBS = [
    dict(label='idx16_c195_both_proof', idx=16, solver='cadical195', cnf='idx16_both.cnf', tlim=2600.0, cpu=8),
    dict(label='idx18_c195_both_proof', idx=18, solver='cadical195', cnf='idx18_both.cnf', tlim=2600.0, cpu=10),
    dict(label='idx16_c300_both_proof', idx=16, solver='cadical300', cnf='idx16_both.cnf', tlim=2600.0, cpu=12),
    dict(label='idx18_c300_both_proof', idx=18, solver='cadical300', cnf='idx18_both.cnf', tlim=2600.0, cpu=14),
]
def main():
    os.makedirs(os.path.join(HERE, 'runs'), exist_ok=True)
    DETACHED_PROCESS = 0x00000008
    CREATE_NEW_PROCESS_GROUP = 0x00000200
    CREATE_BREAKAWAY_FROM_JOB = 0x01000000
    pids = {}
    flags = DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP | CREATE_BREAKAWAY_FROM_JOB
    for j in JOBS:
        logp = os.path.join(HERE, 'runs', j['label'] + '.console.log')
        out = open(logp, 'wb')
        cmd = [PY, os.path.join(HERE, 'worker.py'), '--label', j['label'], '--idx', str(j['idx']),
               '--solver', j['solver'], '--cnf', j['cnf'], '--proof', '1', '--tlim', str(j['tlim']), '--cpu', str(j['cpu'])]
        try:
            p = subprocess.Popen(cmd, stdout=out, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                                 close_fds=True, creationflags=flags, cwd=HERE)
        except OSError:
            flags = DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP
            p = subprocess.Popen(cmd, stdout=out, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                                 close_fds=True, creationflags=flags, cwd=HERE)
        pids[j['label']] = dict(pid=p.pid, **j)
        print('launched', j['label'], 'pid', p.pid, 'log', logp, flush=True)
    with open(os.path.join(HERE, 'pids.json'), 'w') as f:
        json.dump(pids, f, indent=1)
if __name__ == '__main__':
    main()
