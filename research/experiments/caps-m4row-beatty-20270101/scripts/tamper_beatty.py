#!/usr/bin/env python3
"""Tamper tests for verify_beatty.py: each tampered variant of the kit data must
make the verifier FAIL (exit 1). 11 tampers; success = 11/11 detected."""
import json, os, shutil, subprocess, sys, tempfile

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def run_verify(kitdir):
    r = subprocess.run([sys.executable, os.path.join(kitdir, "scripts", "verify_beatty.py")],
                      capture_output=True, text=True, timeout=300)
    return r.returncode, (r.stdout + r.stderr)

def tamper(name, fn):
    tmp = tempfile.mkdtemp(prefix="beatty-tamper-")
    kit = os.path.join(tmp, "kit")
    shutil.copytree(KIT, kit)
    data_p = os.path.join(kit, "output", "beatty_data.json")
    ext_p = os.path.join(kit, "output", "beatty_extract.json")
    fn(data_p, ext_p)
    rc, out = run_verify(kit)
    detected = rc != 0
    print(f"{'DETECTED' if detected else 'MISSED  '} {name}"
          + ("" if detected else "  <<< TAMPER NOT CAUGHT"))
    shutil.rmtree(tmp, ignore_errors=True)
    return detected

def load(p): return json.load(open(p))
def dump(p, o): json.dump(o, open(p, "w"), indent=1)

def t1(data_p, ext_p):  # transcribed dip 166 -> formula value
    d = load(data_p); [r.update(k_frontier=r["k_frontier"]+1) for r in d["transcribed"]["ext_v2"] if r["j"] == 166]; dump(data_p, d)

def t2(data_p, ext_p):  # fresh dip recheck 173 -> formula value
    d = load(data_p)
    for r in d["rerun"]:
        if r["kind"] == "recheck" and r["j"] == 173: r["k_frontier"] += 1
    dump(data_p, d)

def t3(data_p, ext_p):  # fresh scan 401 -> off by one
    d = load(data_p)
    for r in d["rerun"]:
        if r["kind"] == "scan" and r["j"] == 401: r["k_frontier"] -= 1
    dump(data_p, d)

def t4(data_p, ext_p):  # drop a v=1 recheck
    d = load(data_p)
    d["rerun"] = [r for r in d["rerun"] if not (r["kind"] == "recheck" and r["j"] == 201 and r["v"] == 1)]
    dump(data_p, d)

def t5(data_p, ext_p):  # 1215z table: one k off by one
    d = load(data_p)
    d["table_1215z"] = [(j, k + (1 if j == 200 else 0)) for j, k in d["table_1215z"]]
    dump(data_p, d)

def t6(data_p, ext_p):  # follow-up table: drop an entry
    d = load(data_p)
    d["table_1215z_followup"] = [x for x in d["table_1215z_followup"] if x[0] != 372]
    dump(data_p, d)

def t7(data_p, ext_p):  # transcribed pred scan 319 -> off by one
    d = load(data_p)
    for r in d["transcribed"]["pred_scans"]:
        if r["j"] == 319: r["k_frontier"] -= 1
    dump(data_p, d)

def t8(data_p, ext_p):  # mech verdict summary: 16 -> 15 slip scans
    d = load(data_p)
    d["transcribed"]["mech_slip"]["n"] = 15
    dump(data_p, d)

def t9(data_p, ext_p):  # dip mech: P-flip moved (fake Q-interference)
    d = load(data_p)
    for r in d["rerun"]:
        if r["kind"] == "mech" and r["j"] == 166:
            r["k_pflip"] = r["k_pred"]; r["agree"] = False; r["dip_is_Q_interference"] = True
    dump(data_p, d)

def t10(data_p, ext_p):  # extract: deep census v=2 bump 16 -> formula value
    e = load(ext_p)
    e["deep_frontier"]["2"]["16"] += 1
    dump(ext_p, e)

def t11(data_p, ext_p):  # extract: staircase v=1 one A_i off by one
    e = load(ext_p)
    tab = e["columns_staircase"]["1"]
    e["columns_staircase"]["1"] = [[i, A + (1 if i == 30 else 0)] for i, A in tab]
    dump(ext_p, e)

def main():
    tampers = [("dip166-transcribed", t1), ("dip173-recheck", t2),
               ("scan401-value", t3), ("drop-recheck201", t4),
               ("table1215z-k", t5), ("followup-drop", t6),
               ("pred319-value", t7), ("mech-summary", t8),
               ("dipmech-pflip", t9), ("extract-deep-v2", t10),
               ("extract-staircase", t11)]
    results = [tamper(n, f) for n, f in tampers]
    print(f"\n{sum(results)}/{len(results)} tampers detected")
    return 0 if all(results) else 1

if __name__ == "__main__":
    sys.exit(main())
