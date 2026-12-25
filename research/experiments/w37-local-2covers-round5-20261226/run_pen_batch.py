"""Launch a bounded parallel batch of overlap-penalty tabu runs."""
import subprocess
import sys
import os
import time

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

# args: batch_name seconds seeds_csv (warm|random) [(lam,tenure),...]
name = sys.argv[1]
seconds = int(sys.argv[2])
seeds = [int(x) for x in sys.argv[3].split(",")]
warm = sys.argv[4]
params = []
for tok in sys.argv[5:]:
    lam, ten = tok.split(":")
    params.append((int(lam), int(ten)))
procs = []
for i, seed in enumerate(seeds):
    lam, ten = params[i % len(params)]
    pref = f"runs/pen_{name}_s{seed}_lam{lam}_t{ten}"
    log = open(pref + ".log", "w")
    args = [r".\ls.exe", "--mode", "pen", "--seconds", str(seconds),
            "--seed", str(seed), "--prefix", pref, "--y0file", "seed_Y0.txt",
            "--penalty", str(lam), "--tenure", str(ten), "--restart", "12000"]
    if warm == "warm":
        args += ["--init", "seed_orbit8.txt"]
    procs.append((pref, subprocess.Popen(args, stdout=log, stderr=subprocess.STDOUT), log))
print("launched", len(procs), flush=True)
for pref, p, log in procs:
    rc = p.wait()
    log.close()
    lines = [l.strip() for l in open(pref + ".log") if l.strip()]
    valids = [l for l in lines if l.startswith("VALID")]
    tail = lines[-1] if lines else ""
    print("FINISHED", pref, "rc", rc, "VALID_COUNT", len(valids),
          "last_valid", valids[-1] if valids else None, "tail", tail, flush=True)
