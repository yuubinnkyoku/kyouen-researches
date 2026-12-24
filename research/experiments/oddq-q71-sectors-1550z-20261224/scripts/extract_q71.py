"""q >= 71 E_q extraction with the lite3/fast3 stack (1550z fastlane).

The 0830z extract_q59.py stack (GF4Lite2 + build_geometry_fast2 +
lowmem structure) peaked at 919 MB at q = 61; scaling to q = 71
(n = 25,412,081, P = L = 363,024) would exceed the ~1.04 GB memcg on
the frob tables (+203 MB) and the list-of-list line/point structures
(+2 x ~100 MB). This driver installs the lite3/fast3 stack BEFORE
importing the pipeline modules, then runs the UNCHANGED 0400z
pipeline (cprime_data.extract + cprime_core.analyze):

  1. gf4_lite3.install_lite3()      -- GF4Lite3: no frob1/frob2 tables
                                       (lazy index arithmetic, -203 MB)
  2. oddq_norm_model_fast.build_geometry_fast
        := build_geometry_fast3.build_geometry_fast3
                                     -- RREF line dedup (same insertion
                                       order) + CSR line/point structures
  3. oddq_census_q19.structure
        := oddq_census_lowmem.structure   (0830z, unchanged)

Stack equivalence is verified by verify_stack3.py (V1 field tables,
V2 geometry deep-compare, V3 full-pipeline extract JSON equality) at
q = 7, 11, 13, 19 against the published 0830z stack.

Outputs (0400z format):
    outputs/cprime_data_q{q}.json
    outputs/cprime_core_q{q}.json

Usage: python3 scripts/extract_q71.py 71 [67 ...]
"""
import sys, json, time, threading
sys.path.insert(0, 'scripts')
import oddq_norm_model as ONM
from gf4_lite3 import install_lite3
install_lite3()                     # (1) before any GF4-binding import
import oddq_norm_model_fast
import build_geometry_fast3
oddq_norm_model_fast.build_geometry_fast = build_geometry_fast3.build_geometry_fast3
import oddq_census_q19
import oddq_census_lowmem
oddq_census_q19.structure = oddq_census_lowmem.structure  # (3)
import cprime_data                  # binds lite3 field, fast3 geometry,
                                    # lowmem structure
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
    qs = [int(x) for x in sys.argv[1:]] or [71]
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
