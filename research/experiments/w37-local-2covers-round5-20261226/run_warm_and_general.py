"""Warm-start restricted tabu from penalty residual I=408, plus fresh general tabu."""
import os
import subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
procs = []
for i in range(8):
    seed = 8000 + i
    tenure = [8, 10, 12, 14, 16, 20, 24, 12][i]
    pref = f"runs/warm408_tabu_s{seed}"
    log = open(pref + ".log", "w")
    args = [r".\ls.exe", "--mode", "tabu", "--seconds", "150", "--seed", str(seed),
            "--prefix", pref, "--exclude", "seed_Y0.txt",
            "--init", "runs/pen_q3_s7004_lam8_t12_bestJ.txt",
            "--tenure", str(tenure), "--restart", "12000"]
    procs.append((pref, subprocess.Popen(args, stdout=log, stderr=subprocess.STDOUT), log))
for i in range(8):
    seed = 3000 + i
    tenure = [6, 8, 10, 12, 14, 16, 20, 24][i]
    pref = f"runs/general2_tabu_s{seed}"
    log = open(pref + ".log", "w")
    args = [r".\ls.exe", "--mode", "tabu", "--seconds", "90", "--seed", str(seed),
            "--prefix", pref, "--tenure", str(tenure), "--restart", "30000"]
    procs.append((pref, subprocess.Popen(args, stdout=log, stderr=subprocess.STDOUT), log))
print("launched", len(procs), flush=True)
for pref, p, log in procs:
    rc = p.wait(); log.close()
    lines = [l.strip() for l in open(pref + ".log") if l.strip()]
    found = [l for l in lines if l.startswith("FOUND")]
    print("FINISHED", pref, "rc", rc, "FOUND" if found else "", found[-1] if found else "",
          "tail", lines[-1] if lines else "", flush=True)
