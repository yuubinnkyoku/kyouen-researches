"""Unit propagation on the exact point equations with P fixed, for idx3/idx15.
Also reports residual degree structure, forced values, and which cuts are tight."""
import sys, os, json, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import base_model as M

P = set(M.TARGETS[int(sys.argv[1]) if len(sys.argv) > 1 else 3])
k = len(P)
print('P', sorted(P), 'k', k)
val = {}  # j -> 0/1
for q in range(12):
    val[M.pvar[q]] = 1 if q in P else 0
# constraints: D1 p: sum_{j:p in h1[j]} x_j =1 ; D2 p: sum_{j:p in h2[j]} x_j = 2
cons = []
for p in M.D1:
    vs = [j for j in range(372) if p in M.h1[j]]
    cons.append((p, 1, vs))
for p in M.D2:
    vs = [j for j in range(372) if p in M.h2[j]]
    cons.append((p, 2, vs))
changed = True
rounds = 0
while changed:
    changed = False; rounds += 1
    for p, d, vs in cons:
        ones = [j for j in vs if val.get(j) == 1]
        und = [j for j in vs if j not in val]
        rem = d - len(ones)
        if rem < 0: print('CONFLICT ones>d at', p)
        if rem == 0:
            for j in und:
                val[j] = 0; changed = True
        elif len(und) == rem:
            for j in und:
                val[j] = 1; changed = True
        elif len(und) < rem:
            print('CONFLICT insufficient at', p, 'rem', rem, 'und', len(und))
print('prop rounds', rounds, 'forced', len(val), 'of 372: ones', sum(val.values()), 'zeros', sum(1 for v in val.values() if v == 0))
byclass = collections.Counter()
for j in range(372):
    if j in M.pvar: cls = 'pair'
    elif j in M.svars: cls = 'singleton'
    else: cls = 'neutral'
    byclass[(cls, val.get(j, '?'))] += 1
print(byclass)
print('assigned ones by class:')
for cls, js in [('pair', M.pvar), ('singleton', sorted(M.svars)), ('neutral', sorted(M.nvars))]:
    print(cls, [j for j in js if val.get(j) == 1])
print('unassigned singletons by owner:', collections.Counter(M.sing_meta[j][0] for j in sorted(M.svars) if j not in val))

# owner-target propagation: s_j = x_j, s(own,t)=sum of 2 vars; 2*pvar + sum_t s(own,t)=2
# add owner equations as sums directly over singleton vars
owncons = []
for q in range(12):
    m = [j for j in sorted(M.svars) if M.sing_meta[j][0] == q]
    owncons.append((q, 2 - 2 * (1 if q in P else 0), m))
# rerun with owner constraints too
changed = True
while changed:
    changed = False
    for q, d, vs in owncons:
        ones = [j for j in vs if val.get(j) == 1]; und = [j for j in vs if j not in val]; rem = d - len(ones)
        if rem < 0: print('OWN CONFLICT', q, rem)
        if rem == 0:
            for j in und: val[j] = 0; changed = True
        elif len(und) == rem:
            for j in und: val[j] = 1; changed = True
        elif len(und) < rem: print('OWN INSUFF', q, rem, len(und))
print('after owner:', len(val), 'ones', sum(val.values()), 'unassigned', 372 - len(val))
byclass = collections.Counter()
for j in range(372):
    cls = 'pair' if j in M.pvar else ('singleton' if j in M.svars else 'neutral')
    byclass[(cls, val.get(j, '?'))] += 1
print(byclass)
print('ones:', sorted(j for j, v in val.items() if v == 1))
print('unassigned:', sorted(j for j in range(372) if j not in val))

# which D2 point equations become tight (all zeros forced)
print('D2 equations with all vars forced:', [(p, sum(val.get(j, 0) for j in vs)) for p, d, vs in cons if all(j in val for j in vs)][:20])
json.dump({str(j): v for j, v in val.items()}, open(os.path.join(HERE, 'prop_%d.json' % (int(sys.argv[1]) if len(sys.argv) > 1 else 3)), 'w'))
