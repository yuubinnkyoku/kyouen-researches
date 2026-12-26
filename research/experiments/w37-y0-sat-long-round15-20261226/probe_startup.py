"""Start each non-CaDiCaL solver config without a budget for 8 s, then kill it.
Reports whether it stayed alive (good) or exited/errored (bad) and any partial output."""
import json, subprocess, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
ids = ["P05_glucose42_pp_rndseed17", "P06_maplechrono_pp_rndperm", "P09_glucose4_pp_rndperm",
       "P11_glucose42_po_rndseed29", "P13_mergesat3_pp_rndperm", "P14_lingeling_pp_rndperm",
       "P15_glucose4_po_rndperm", "P16_maplechrono_po_default", "P18_minisat22_pp_rndperm",
       "P08_cadical153_pp_default", "P12_cadical300_pp_seed_permphase"]
procs = {}
for jid in ids:
    out = HERE / "calib" / f"probe_{jid}.out"
    err = HERE / "calib" / f"probe_{jid}.err"
    rp = HERE / "calib" / f"probe_{jid}.json"
    if rp.exists(): rp.unlink()
    fo = open(out, "w", encoding="utf-8"); fe = open(err, "w", encoding="utf-8")
    p = subprocess.Popen([sys.executable, str(HERE / "solve_one.py"), "--id", jid, "--out", str(rp)], stdout=fo, stderr=fe)
    procs[jid] = (p, fo, fe, rp, time.time(), out, err)
while procs:
    for jid, (p, fo, fe, rp, t0, out, err) in list(procs.items()):
        if p.poll() is not None or time.time() - t0 > 8.5:
            alive = p.poll() is None
            if alive:
                p.kill(); p.wait()
            fo.close(); fe.close()
            o = out.read_text(encoding="utf-8", errors="replace")[-500:]
            e = err.read_text(encoding="utf-8", errors="replace")[-700:]
            r = json.loads(rp.read_text()) if rp.exists() else None
            status = (r or {}).get("status", "RUNNING>8s" if alive else f"EXIT rc={p.returncode}")
            print(f"{jid:34s} {status:14s} wall={(r or {}).get('solve_wall_s')} out={o[:250]!r} err={e[:350]!r}", flush=True)
            del procs[jid]
    time.sleep(0.1)
