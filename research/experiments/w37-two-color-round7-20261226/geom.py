"""Self-contained W(3,7) frame-data loader, known-cover catalogue, verification.

Frame line system is read from tracked research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt.
Read-only use of tracked data; all outputs stay in scratch/two-color-round7.
"""
import os, json, glob, hashlib
import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
FRAME = os.path.join(ROOT, 'research', 'experiments', 'w37-frame-pgl-orbit-20261225', 'input', 'frame_data.txt')
HEX = os.path.join(ROOT, 'research', 'experiments', 'w37-new2covers-round6-20261226', 'candidates_round6')


def load_frame():
    with open(FRAME) as f:
        tok = f.read().split()
    it = iter(tok)
    n, nl, ny = int(next(it)), int(next(it)), int(next(it))
    assert (n, nl, ny) == (400, 400, 100)
    pts = [tuple(int(next(it)) for _ in range(4)) for _ in range(n)]
    lines = [tuple(int(next(it)) for _ in range(8)) for _ in range(nl)]
    y0 = [int(next(it)) for _ in range(ny)]
    assert not list(it)
    return pts, lines, y0


def incidence():
    pts, lines, y0 = load_frame()
    A = np.zeros((400, 400), dtype=np.int8)
    for li, L in enumerate(lines):
        for p in L:
            A[p, li] = 1
    return pts, lines, y0, A


def check_state(lines, X, Y, verbose=False):
    """Independent verification of a two-colour state (frame line indices)."""
    out = {}
    X = list(X); Y = list(Y)
    out['X_size_100'] = len(X) == 100 and len(set(X)) == 100 and all(isinstance(int(x), int) and 0 <= x < 400 for x in X)
    out['Y_size_100'] = len(Y) == 100 and len(set(Y)) == 100 and all(isinstance(int(x), int) and 0 <= x < 400 for x in Y)
    out['disjoint'] = len(set(X) & set(Y)) == 0
    lx = [0] * 400; ly = [0] * 400
    for li in X:
        for p in lines[li]:
            lx[p] += 1
    for li in Y:
        for p in lines[li]:
            ly[p] += 1
    out['X_loads_all_2'] = all(v == 2 for v in lx)
    out['Y_loads_all_2'] = all(v == 2 for v in ly)
    out['ok'] = all(out.values())
    if verbose:
        out['X_loads_hist'] = {int(k): int(v) for k, v in zip(*np.unique(lx, return_counts=True))}
        out['Y_loads_hist'] = {int(k): int(v) for k, v in zip(*np.unique(ly, return_counts=True))}
    return out['ok'], out


def energy(lines, X, Y):
    lx = [0] * 400; ly = [0] * 400
    for li in X:
        for p in lines[li]:
            lx[p] += 1
    for li in Y:
        for p in lines[li]:
            ly[p] += 1
    return sum((v - 2) ** 2 for v in lx) + sum((v - 2) ** 2 for v in ly), lx, ly


def profile(lines, S):
    """Non-adjacent common-neighbour histogram of line-intersection graph on S."""
    S = list(S)
    ss = set(S)
    lset = [frozenset(lines[li]) for li in S]
    adj = [set() for _ in range(len(S))]
    for i in range(len(S)):
        for j in range(i + 1, len(S)):
            if lset[i] & lset[j]:
                adj[i].add(j); adj[j].add(i)
    # common neighbours: lines in S intersecting both i and j
    # intersection graph adjacency; for nonadjacent pairs count |adj[i] & adj[j]|
    hist = {}
    for i in range(len(S)):
        for j in range(i + 1, len(S)):
            if j in adj[i]:
                continue
            c = len(adj[i] & adj[j])
            hist[c] = hist.get(c, 0) + 1
    return hist


KNOWN_PROFILES = {
    'H_A': {0: 2356, 1: 1664, 2: 456, 3: 72, 4: 2},
    'H_B': {0: 2296, 1: 1744, 2: 476, 3: 32, 4: 2},
    'Y0_type': {0: 2422, 1: 1592, 2: 416, 3: 104, 4: 16},
}


def profile_name(hist):
    for k, v in KNOWN_PROFILES.items():
        if {int(a): int(b) for a, b in hist.items()} == v:
            return k
    return 'OTHER'


def sha(S):
    return hashlib.sha256(','.join(str(x) for x in sorted(S)).encode()).hexdigest()


def known_covers():
    """All round-6 catalogued 2-covers plus Y0, deduplicated by sorted line tuple."""
    _, lines, y0, A = incidence()
    recs = {}
    Y0 = tuple(sorted(y0))
    recs[Y0] = {'id': 'Y0_frame', 'source': 'frame_data', 'profile': profile_name(profile(lines, Y0))}
    # round-6 summary records (some candidate files lack the _candidate suffix)
    summ = json.load(open(os.path.join(os.path.dirname(HEX), 'summary.json')))
    for d in summ:
        S = tuple(sorted(d['solution']))
        assert len(S) == 100 and len(set(S)) == 100 and all(v == 2 for v in A[:, list(S)].sum(axis=1)), d.get('candidate_id')
        assert profile_name(profile(lines, S)) == d['profile_label'], d.get('candidate_id')
        if S not in recs:
            recs[S] = {'id': d['candidate_id'], 'source': 'round6', 'profile': d['profile_label']}
    # full round-5 candidate set too, if any not in summary
    for fn in sorted(glob.glob(os.path.join(ROOT, 'research', 'experiments', 'w37-local-2covers-round5-20261226', 'candidates', '*.json'))):
        S = tuple(sorted(json.load(open(fn))['solution']))
        assert len(S) == 100 and len(set(S)) == 100 and all(v == 2 for v in A[:, list(S)].sum(axis=1)), fn
        if S not in recs:
            recs[S] = {'id': os.path.basename(fn)[:-5], 'source': 'round5', 'profile': profile_name(profile(lines, S))}
    return recs


if __name__ == '__main__':
    pts, lines, y0, A = incidence()
    # sanity of frame line system: pairwise intersections <=1
    assert all(len(set(lines[i]) & set(lines[j])) <= 1 for i in range(400) for j in range(i + 1, 400))
    assert (A.sum(axis=0) == 8).all() and (A.sum(axis=1) == 8).all()
    recs = known_covers()
    keys = list(recs)
    print('known unique covers:', len(keys))
    from collections import Counter
    print('profiles:', Counter(r['profile'] for r in recs.values()))
    print('Y0 loads:', {int(k): int(v) for k, v in zip(*np.unique(A[:, y0].sum(axis=1), return_counts=True))})
    ov = Counter()
    minpairs = []
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            k = len(set(keys[i]) & set(keys[j]))
            ov[k] += 1
            if k <= 3:
                minpairs.append((k, recs[keys[i]]['id'], recs[keys[i]]['profile'], recs[keys[j]]['id'], recs[keys[j]]['profile'], sha(keys[i])[:12], sha(keys[j])[:12]))
    print('pair overlap histogram:', dict(sorted(ov.items())))
    print('min pairs:')
    for x in sorted(minpairs):
        print(' ', x)
