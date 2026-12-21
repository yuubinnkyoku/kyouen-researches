import time, sys
import gqcore as G

labels, blocks = G.build_W(5)
info, bop = G.verify_board('W35', labels, blocks, 5)
v = len(labels)
print('v,b,k,r', info['v'], info['b'], info['k'], info['r'], flush=True)
budget = float(sys.argv[1]) if len(sys.argv) > 1 else 40.0
ts = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [1, 2, 3]
for t in ts:
    t0 = time.time()
    st = G.enum_cis(v, blocks, bop, 6, t, cap=100000, collect_limit=2,
                    deadline=time.time() + budget)
    print('t=%d count=%d complete=%s nodes=%d secs=%.2f cap=%s dl=%s' % (
        t, st['count'], st['complete'], st['nodes'], time.time() - t0,
        st['hit_cap'], st['hit_deadline']), flush=True)
