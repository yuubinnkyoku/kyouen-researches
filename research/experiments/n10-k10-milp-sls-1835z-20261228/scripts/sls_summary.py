import json, glob, collections
summary = {}
for f in sorted(glob.glob('output/sls_batch_k*.jsonl')):
    k = f.split('_k')[-1].split('.')[0]
    runs = [json.loads(l) for l in open(f) if l.strip()]
    bests = [r['best'] for r in runs]
    zeros = sum(1 for b in bests if b == 0)
    dist = dict(sorted(collections.Counter(bests).items()))
    one_sets = sorted(r['bestSet'] for r in runs if r['best'] == 1)
    summary[k] = dict(n_runs=len(runs), zero_conflict=zeros, best=min(bests),
                      dist={str(a): b for a, b in dist.items()},
                      total_moves=sum(r['iters'] for r in runs),
                      total_accepted=sum(r['acc'] for r in runs),
                      one_conflict_sets=one_sets,
                      ms_total=sum(r['ms'] for r in runs))
json.dump(summary, open('output/sls_summary.json', 'w'), indent=1)
for k, s in sorted(summary.items()):
    print(k, 'runs', s['n_runs'], 'zero', s['zero_conflict'], 'best', s['best'],
          'dist', s['dist'], 'moves', s['total_moves'])
    for st in s['one_conflict_sets']:
        print('  E=1:', st)
