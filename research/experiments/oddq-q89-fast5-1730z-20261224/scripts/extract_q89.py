"""
q = 89 extraction driver - fast5 stack (this session, q89 fastlane).

The minimal stack4 (extract_q83.py) OOMed at q = 89 (anon-rss 1020 MB
vs the 1040 MB memcg, outputs/extract_q89_oom_stack4.log): the
point_lines transpose (~257 MB at q = 89) does not fit next to the
GF4 tables (~408 MB) and line_flat (~257 MB).

This driver binds the fast5 stack (semantically identical, verified
by verify_fast5.py):

  fast5 geometry (build_geometry_fast5: no point_lines, key2li dict,
  array('i') structures) + census_key (tlo via key2li) +
  verify_cmat_flat (single pass) + GF4 singleton + 26-bit pack
  (unchanged from the 1730z minimal stack4).

Expected peak ~900 MB < 1040 MB memcg.  26-bit pack valid (89^4 - 1
< 2^26).  Predictions at stake (all conjectured, this is the test):
  - mod-24: 89 = 17 mod 24 (positive class) -> shadow exception?
  - E3K: h = 45, 3k | h -> k in {1, 3}:
      k=1 -> dim 2, 3 atoms of size 15, e2=[1,1],
      k=3 -> dim 6, 9 atoms of size 5, e2=[1,1,2,2,3,3],
             v2(det C) = 12, gap = 6 (first CR3-K k=3 test).
  - GF(2) P2: |S_r| = 15 -> f(S) = 0 (even, unlike q=83);
    dim > 0 -> f(M) = 0.

Usage: python3 scripts/extract_q89.py 89 [73 79 ...]
"""
import sys, json, time, threading
sys.path.insert(0, 'scripts')
import oddq_norm_model as ONM
from gf4_lite4 import install_lite4
install_lite4()                     # (1) before any GF4-binding import
import oddq_norm_model_fast
import build_geometry_fast5
oddq_norm_model_fast.build_geometry_fast = build_geometry_fast5.build_geometry_fast5
import oddq_census_q19
import oddq_census_key
oddq_census_q19.structure = oddq_census_key.structure  # (3)
import oddq_verify_flat
ONM.verify_cmat = oddq_verify_flat.verify_cmat_flat
import cprime_data                    # binds lite4 field, fast5 geometry,
                                      # key census, flat verifier
from cprime_core import analyze as core_analyze


def rss_mb():
    try:
        with open('/proc/self/status') as f:
            for line in f:
                if line.startswith('VmRSS'):
                    return int(line.split()[1]) / 1024.0
    except Exception:
        pass
    return -1.0


_peak = [0.0]
_stop = [False]


def _monitor():
    last = -1
    while not _stop[0]:
        r = rss_mb()
        if r > _peak[0]:
            _peak[0] = r
        if r - last >= 50 or r < last - 50:
            print(f"  [mon] rss={r:.0f}MB peak={_peak[0]:.0f}MB "
                  f"({time.strftime('%H:%M:%S')})", flush=True)
            last = r
        time.sleep(2)


def main():
    qs = [int(x) for x in sys.argv[1:]] or [89]
    th = threading.Thread(target=_monitor, daemon=True)
    th.start()
    for q in qs:
        t0 = time.time()
        print(f"[{time.strftime('%H:%M:%S')}] q={q}: start extract "
              f"(rss={rss_mb():.0f}MB)", flush=True)
        D = cprime_data.extract(q, verbose=True)
        print(f"[{time.strftime('%H:%M:%S')}] q={q}: extract done "
              f"({time.time()-t0:.0f}s, rss={rss_mb():.0f}MB, "
              f"peak={_peak[0]:.0f}MB)", flush=True)
        with open(f'outputs/cprime_data_q{q}.json', 'w') as f:
            json.dump(D, f)
        r = core_analyze(D)
        r['extract_time_s'] = round(time.time() - t0, 1)
        r['peak_rss_mb'] = round(_peak[0])
        print(f"q={q}: dim_ker_B={r['dim_ker_B']} detE={r['detE'][:40]}"
              f" detC={r['detC'][:40]} CR3={r['CR3_dimker_eq_v2detC']}",
              flush=True)
        with open(f'outputs/cprime_core_q{q}.json', 'w') as f:
            json.dump(r, f, indent=1)
    _stop[0] = True


if __name__ == '__main__':
    main()
