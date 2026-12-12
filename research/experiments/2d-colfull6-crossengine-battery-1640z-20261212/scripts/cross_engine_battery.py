#!/usr/bin/env python3
# cross_engine_battery.py — colfull6 noflip vs colfull6 sym vs colprof5
# cross-engine agreement on T=3a instances (for even b: exact halving rule).
# For T=3a on a columns, every valid placement has exactly 3 per column
# (<=3 forced by the [4]-quad ban, pigeonhole), so colprof5's profile space
# equals colfull's column-full space: verdicts must agree across engines.
import subprocess, json, time

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, cwd='/home/user/colfull6')
    return r.stdout.strip().split('\n')[0]

def parse(line):
    parts = line.split()
    # "(a,b) colfull6[mode] T=t: STATUS nodes=N sumPruned=S ..." or colprof5 format
    status = None
    nodes = None
    for i, p in enumerate(parts):
        if p in ('SAT', 'UNSAT', 'TIMEOUT') and p not in ('T=9:',):
            if p.endswith(':'): p = p[:-1]
            status = p
        if p.startswith('nodes='):
            nodes = int(p[6:])
    return status, nodes

INSTANCES = [(3, 7), (4, 8), (3, 9), (4, 9), (5, 10)]
fails = 0
t0 = time.time()
for (a, b) in INSTANCES:
    T = 3 * a
    l_nf = run(['node', 'colfull6.js', str(a), str(b), '120', '/tmp/x.json', 'noflip'])
    st_nf, n_nf = parse(l_nf)
    l_sym = run(['node', 'colfull6.js', str(a), str(b), '120', '/tmp/x.json', 'sym'])
    st_sym, n_sym = parse(l_sym)
    l_cp = run(['node', 'colprof5.js', str(a), str(b), str(T), '120', '/tmp/x.json'])
    st_cp, n_cp = parse(l_cp)
    verdict_ok = st_nf == st_sym == st_cp and st_nf != 'TIMEOUT'
    if b % 2 == 0:
        half_ok = (n_sym == (n_nf + 1) // 2)
        rule = f"halving {'OK' if half_ok else 'FAIL'} ({n_nf}+1)/2={ (n_nf+1)//2 } vs {n_sym}"
        if not half_ok: fails += 1
    else:
        rule = 'b odd (no exact halving rule)'
    if not verdict_ok: fails += 1
    print(f"({a},{b})@{T}: noflip={st_nf}({n_nf}n) sym={st_sym}({n_sym}n) colprof5={st_cp}({n_cp}n) "
          f"{'AGREE' if verdict_ok else 'DISAGREE'} {rule} [{time.time()-t0:.0f}s]", flush=True)
print(f"==== CROSS-ENGINE: {len(INSTANCES)} instances, {fails} fails ====")
