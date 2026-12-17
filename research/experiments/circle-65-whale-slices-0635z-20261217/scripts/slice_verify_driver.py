#!/usr/bin/env python3
"""slice_verify_driver.py — run the published independent verifier (xr65_verify.py,
verbatim import) over the deviation-point slice decomposition of the two whale
cases of the n=65 campaign (k3 idx 153, k2 idx 421), comparing per-slice against
the engine slice table (engine-slices-*.jsonl produced by slice65.js slice66on65
--devall, itself anchored to the published run66on65.jsonl totals).

Decomposition (first-deviation partition of the DFS tree):
  deviate@d = prefix [1]*d + [0]   (d = 0..nE-1): leaves whose first kept
              free vector (in descending-flo order) is at position d
  chain     = prefix [1]*nE: the all-exclude path; in the *unsliced* run this
              path is centroid-pruned before its leaf (chain x-sum != TX),
              so published totals = sum over deviate@d only. The slice-mode
              prefix application bypasses pruning, hence chain leaves=1.
Resumable: one JSON line per slice appended to the log; slices already present
are skipped. Time budget: stop cleanly before WALL seconds elapse.
"""
import json, sys, time
sys.path.insert(0, '.')
import xr65_verify as X

def main():
    idx = int(sys.argv[1])
    wall = float(sys.argv[2]) if len(sys.argv) > 2 else 270.0
    eng_path = f"engine-slices-{idx}.jsonl"
    log_path = f"verifier-slices-{idx}.jsonl"
    eng = {}
    for line in open(eng_path):
        r = json.loads(line)
        eng[r['d'] if not r.get('deviate') is False else r['d']] = r
    # engine rows: deviate rows have 'deviate': True and d in 0..149; chain row 'deviate': False, d=150
    eng_by_d = {r['d']: r for r in (json.loads(l) for l in open(eng_path))}
    done = set()
    try:
        for line in open(log_path):
            if line.strip():
                done.add(json.loads(line)['d'])
    except FileNotFoundError:
        pass
    k, ex = X.CASES[idx]
    nF = len(X.DOM) - len(ex)
    need = 66 - len(ex)
    nE = nF - need
    assert nE == 150, nE
    t_start = time.time()
    out = open(log_path, 'a')
    n_ok = n_bad = n_skip = 0
    for d in list(range(0, nE + 1)):
        if d in done:
            n_skip += 1
            continue
        est = eng_by_d[d]['nodes'] / 1_900_000  # conservative nodes/s estimate
        if time.time() - t_start + est > wall:
            print(f"[window end] idx={idx} done this run: ok={n_ok} bad={n_bad} skip={n_skip} remaining={nE+1-len(done)-n_ok-n_bad} next_d={d} est={est:.0f}s")
            return
        prefix = [1]*d + ([0] if d < nE else [])
        t0 = time.time()
        st = X.closure_indep(ex, k, prefix=prefix, frac_audit=3)
        dt = time.time() - t0
        e = eng_by_d[d]
        ok = (st['leaves'] == e['leaves'] and st['closed'] == e['closed']
              and st['cyclic'] == e['cyclic'] and st['frac_agree'] == st['frac_checked'])
        rec = {'idx': idx, 'd': d, 'chain': d == nE,
               'leaves': st['leaves'], 'closed': st['closed'], 'cyclic': st['cyclic'],
               'nodes': st['nodes'], 'frac_checked': st['frac_checked'],
               'frac_agree': st['frac_agree'],
               'eng_leaves': e['leaves'], 'eng_closed': e['closed'], 'eng_cyclic': e['cyclic'],
               'match': ok, 'seconds': round(dt, 2)}
        out.write(json.dumps(rec) + "\n")
        out.flush()
        if ok: n_ok += 1
        else:
            n_bad += 1
            print("MISMATCH", json.dumps(rec))
    print(f"[complete] idx={idx} ok={n_ok} bad={n_bad} skip={n_skip}")
    # final sum check
    dev = [json.loads(l) for l in open(log_path)]
    dev = [r for r in dev if not r['chain']]
    tot_l = sum(r['leaves'] for r in dev); tot_c = sum(r['closed'] for r in dev)
    tot_cy = sum(r['cyclic'] for r in dev)
    recs = {}
    for line in open("run66on65.jsonl"):
        if line.strip():
            r = json.loads(line); recs[r['idx']] = r
    pub = recs[idx]
    print(f"[sum] deviate slices: leaves={tot_l} closed={tot_c} cyclic={tot_cy}")
    print(f"[sum] published idx={idx}: leaves={pub['leaves']} closed={pub['closed']} cyclic={pub['cyclic']}")
    print(f"[sum] MATCH: {tot_l == pub['leaves'] and tot_c == pub['closed'] and tot_cy == pub['cyclic']}")

if __name__ == '__main__':
    main()
