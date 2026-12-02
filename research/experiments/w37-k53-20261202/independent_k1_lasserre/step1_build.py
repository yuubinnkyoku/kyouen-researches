"""Step 1: build + verify the graph for q=3,5,7 and confirm the Fourier machinery
reproduces the known spectra."""
import json
import numpy as np
from graph_lib import (gmul, ginv, build_graph, classes, char, rho, rho_block,
                       spectrum_from_blocks, verify_geometry)

out = {}
for q in (3, 5, 7):
    T = gmul(q)
    inv = ginv(q, T)
    A = build_graph(q, T, inv)
    n = q ** 3
    d = int(A.sum(axis=1)[0])
    assert (A.sum(axis=1) == d).all(), "not regular"
    e, D1, S, D2 = classes(q)
    # homomorphism check  rho(g)rho(h) = rho(gh)  on a random sample
    rng = np.random.default_rng(0)
    hombad = 0.0
    for _ in range(40):
        g = tuple(int(x) for x in rng.integers(0, q, 3))
        h = tuple(int(x) for x in rng.integers(0, q, 3))
        gh = (int(T[(g[0] * q + g[1]) * q + g[2], (h[0] * q + h[1]) * q + h[2]]) // (q * q),
              (int(T[(g[0] * q + g[1]) * q + g[2], (h[0] * q + h[1]) * q + h[2]]) // q) % q,
              int(T[(g[0] * q + g[1]) * q + g[2], (h[0] * q + h[1]) * q + h[2]]) % q)
        for m in range(1, q):
            hombad = max(hombad, np.abs(rho(q, m, *g) @ rho(q, m, *h) - rho(q, m, *gh)).max())
    # orthogonality: sum over the whole group vanishes
    allg = [(t, u1, u2) for t in range(q) for u1 in range(q) for u2 in range(q)]
    orth = max(np.abs(rho_block(q, m, allg)).max() for m in range(1, q))
    bad, edges_geo, edges_cay = verify_geometry(q, A)
    vals, blocks = spectrum_from_blocks(q)
    spec = np.array([v for _, v in vals])
    specnum = np.linalg.eigvalsh(A.astype(float))
    out[q] = dict(n=n, d=d, edges=int(A.sum() // 2), geom_mismatch=bad,
                  geom_edges=edges_geo, hom_max_err=float(hombad),
                  orth_max_abs=float(orth),
                  block_hermiticity=[float(b[2]) for b in blocks],
                  spec_from_blocks_vs_numeric=float(np.abs(np.sort(spec) - specnum).max()),
                  per_block_eigs=[[round(float(v), 9) for v in b[1]] for b in blocks],
                  spectrum_exact_hist=_hist(specnum) if False else None)
    print(q, out[q]['n'], 'd=', d, 'edges=', out[q]['edges'],
          'geom mismatch=', bad, 'hom err=%.2e' % hombad, 'orth=%.2e' % orth,
          'spec match=%.2e' % out[q]['spec_from_blocks_vs_numeric'])
    print('   per-block eigenvalues:', [sorted(round(float(v), 6) for v in b[1]) for b in blocks])

with open('step1_build.json', 'w') as f:
    json.dump({str(k): v for k, v in out.items()}, f, indent=1)
print('OK')
