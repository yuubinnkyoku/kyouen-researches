"""
q = 83 extraction driver - stack4 (1630z minimal recipe, rebuilt).

The 1630z session built the full stack4 (gf4_lite4 + geometry fast4)
and extracted q = 83 in 456 s / peak 634 MB, but the ~17:18Z sandbox
reset lost all artifacts.  This driver rebuilds the MINIMAL stack4
of the 1630z resume recipe:

  fast3 geometry UNCHANGED (build_geometry_fast3, published 1550z)
  + GF4 singleton  (gf4_lite4.GF4Singleton: -380 MB / -165 s at q=83)
  + 26-bit packed log/alog (gf4_lite4.Packed26: -71 MB at q=83)

Estimated peak ~810-880 MB < the 1040 MB memcg (the full stack4 with
the lazy point_lines measured 634 MB; if this minimal variant OOMs,
the next lever is the lazy point_lines of the full fast4).

Expected (1630z measured, deterministic pipeline - a mismatch is an
implementation bug): dim ker B = 2, det E = 2^43 * 1075033^2,
det C = 4622783804356 = 2150066^2, h = 42, d = 59, ncls = 84.

Outputs (0400z format):
    outputs/cprime_data_q83.json
    outputs/cprime_core_q83.json

Usage: python3 scripts/extract_q83.py 83 [89 ...]
"""
import sys, json, time, threading
sys.path.insert(0, 'scripts')
import oddq_norm_model as ONM
from gf4_lite4 import install_lite4
install_lite4()                     # (1) before any GF4-binding import
import oddq_norm_model_fast
import build_geometry_fast3
oddq_norm_model_fast.build_geometry_fast = build_geometry_fast3.build_geometry_fast3
import oddq_census_q19
import oddq_census_lowmem
oddq_census_q19.structure = oddq_census_lowmem.structure  # (3)
import cprime_data                  # binds lite4 field, fast3 geometry,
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
    qs = [int(x) for x in sys.argv[1:]] or [83]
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
