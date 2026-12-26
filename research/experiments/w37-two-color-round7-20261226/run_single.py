"""Anchored single-colour tabu: fix a known 2-cover R (=X), search 100 lines from its
300-line complement for a valid 2-cover Y.  I(Y)=400 <=> Y is a 2-cover and disjoint
from R.  Uses tracked round5 ls.c copied read-only into this scratch dir (gcc -O3).
"""
import os, sys, json, time, subprocess, argparse, re, glob, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import geom

ap = argparse.ArgumentParser()
ap.add_argument('--seconds', type=float, default=35.0)
ap.add_argument('--concurrency', type=int, default=14)
ap.add_argument('--tag', default='single_anchor_tabu')
ap.add_argument('--only', default='all', help='all | round5 | names-substring')
ap.add_argument('--tenure-list', default='8,12,16,20')
args = ap.parse_args()
OUT = os.path.join(HERE, 'output', args.tag)
os.makedirs(OUT, exist_ok=True)
excl_dir = os.path.join(OUT, 'excl'); os.makedirs(excl_dir, exist_ok=True)
lines = [tuple(map(int, l.split())) for l in open(os.path.join(HERE, 'lines.txt'))]
_, _, y0, A = geom.incidence()
recs = geom.known_covers()
keys = list(recs)
tens = [int(x) for x in args.tenure_list.split(',')]

# build jobs
jobs = []
for i, S in enumerate(keys):
    rid = recs[S]['id']; prof = recs[S]['profile']
    if args.only == 'round5' and recs[S]['source'] != 'round5':
        continue
    elif args.only not in ('all', 'round5') and args.only not in rid:
        continue
    exf = os.path.join(excl_dir, 'a%02d.txt' % i)
    with open(exf, 'w') as f:
        f.write('\n'.join(map(str, sorted(S))) + '\n')
    ten = tens[i % len(tens)]
    seed = 1000 + i * 37
    prefix = os.path.join(OUT, 'a%02d_%s' % (i, re.sub(r'[^A-Za-z0-9_]', '_', rid)[:28]))
    jobs.append(dict(i=i, rid=rid, profile=prof, exf=exf, ten=ten, seed=seed, prefix=prefix, src=recs[S]['source']))

exe = os.path.join(HERE, 'ls_single.exe')
inst = os.path.join(HERE, 'instance.txt')
running = []
results = []

def finalize(job, rc):
    rec = dict(job, rc=rc)
    prefix = job['prefix']
    logp = prefix + '.log'
    txt = ''
    if os.path.exists(logp):
        txt = open(logp, errors='replace').read()
    found = 'FOUND mode=tabu' in txt
    rec['found_flag'] = found
    # bestI from last output
    bests = [int(x) for x in re.findall(r'bestI=(\d+)', txt)]
    last_best = None
    if bests: last_best = bests[-1]
    if found:
        cand = prefix + '_candidate.txt'
        if os.path.exists(cand):
            Sx = list(keys[job['i']])
            vals = [int(l.strip()) for l in open(cand) if l.strip() and not l.startswith('#')]
            Y = vals[:100]
            ok, chk = geom.check_state(lines, Sx, Y, verbose=True)
            rec.update(verify_ok=bool(ok), verify=chk, Y=Y, X=Sx, I=400,
                       profile_Y=geom.profile_name(geom.profile(lines, Y)),
                       overlaps_Y0=[len(set(Sx) & set(y0)), len(set(Y) & set(y0))],
                       sha_Y=geom.sha(Y), sha_X=geom.sha(Sx))
            if ok:
                rec['candidate_file'] = cand
                with open(os.path.join(HERE, 'CANDIDATES.jsonl'), 'a') as cf:
                    cf.write(json.dumps(dict(kind='disjoint_pair_from_anchor', **rec)) + '\n')
                print('!!! VERIFIED DISJOINT PAIR anchor=%s Y_profile=%s' % (job['rid'], rec['profile_Y']), flush=True)
    else:
        # parse done line
        for ln in reversed(txt.splitlines()):
            if ln.startswith('done mode=tabu') or ln.startswith('FOUND'):
                rec['summary_line'] = ln; break
        bf = prefix + '_best.txt'
        if os.path.exists(bf):
            try:
                hdr = open(bf).readline().strip()
                rec['best_header'] = hdr
                Y = [int(l.strip()) for l in open(bf) if l.strip() and not l.startswith('#')][:100]
                E, lx, ly = geom.energy(lines, list(keys[job['i']]), Y)
                rec['recomputed_energy_Xvalid_plus_Y'] = E
                rec['recomputed_I_Y'] = sum(v*(v-1)//2 for v in [0]*0 or [0])  # placeholder
                Iy = sum(v*(v-1)//2 for v in [sum(1 for li in Y if p in lines[li]) for p in range(400)])
                rec['recomputed_I_Y'] = Iy
                rec['sizes'] = [100, len(Y)]
            except Exception as e:
                rec['parse_err'] = repr(e)
    return rec

t0 = time.time()
next_j = 0
while next_j < len(jobs) or running:
    while next_j < len(jobs) and len(running) < args.concurrency:
        job = jobs[next_j]; next_j += 1
        cmd = [exe, '--mode', 'tabu', '--instance', inst, '--exclude', job['exf'], '--prefix', job['prefix'],
               '--seconds', str(args.seconds), '--tenure', str(job['ten']), '--restart', '3000', '--seed', str(job['seed'])]
        f = open(job['prefix'] + '.log', 'w')
        p = subprocess.Popen(cmd, stdout=f, stderr=subprocess.STDOUT)
        job['_p'] = p; job['_f'] = f
        running.append(job)
    time.sleep(0.3)
    still = []
    for job in running:
        if job['_p'].poll() is None:
            still.append(job)
        else:
            job['_f'].close()
            rec = finalize(job, job['_p'].returncode)
            results.append(rec)
            b = rec.get('recomputed_I_Y', rec.get('I'))
            print('%-62s I=%s E=%s found=%s' % (job['rid'][:40] + '/ten' + str(job['ten']), b, rec.get('recomputed_energy_Xvalid_plus_Y'), rec['found_flag']), flush=True)
    running = still
    if time.time() - t0 > 3600:
        for job in running: job['_p'].kill()
        break
for job in running:
    rec = finalize(job, job['_p'].poll()); results.append(rec)

json.dump([{k: v for k, v in r.items() if k not in ('_p', '_f')} for r in results], open(os.path.join(OUT, 'results.json'), 'w'), indent=1)
best = sorted([r for r in results], key=lambda r: r.get('recomputed_I_Y', 10**9))
print('TOTAL', len(results), 'verified', sum(1 for r in results if r.get('verify_ok')), 'wall', round(time.time() - t0, 1))
from collections import Counter
print('I_Y distribution', Counter(r.get('recomputed_I_Y') for r in results))
for r in best[:12]:
    print('  best:', r['rid'], r['profile'], 'ten', r['ten'], 'I_Y', r.get('recomputed_I_Y'), 'E_total', r.get('recomputed_energy_Xvalid_plus_Y'), 'hdr', r.get('best_header'))
