"""Generate manifests/configs for round6 parallel search batches."""
import json, os, random, sys
SCR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(SCR, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "research", "experiments", "w37-3ovoid-plane-20261205"))
import wplane
geo = wplane.build(7)
lines = geo["iso_lines"]
through = geo["lines_through"]
cat = json.load(open(os.path.join(SCR, "catalog.json")))
Y0 = set(cat["Y0"])
cfgs = os.path.join(SCR, "configs")
os.makedirs(cfgs, exist_ok=True)

def energy(S):
    loads = [0] * 400
    for li in S:
        for p in lines[li]:
            loads[p] += 1
    return sum(l * (l - 1) // 2 for l in loads)

def write_lines(relpath, S, header=None):
    full = os.path.join(cfgs, relpath)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        if header:
            f.write("# " + header + "\n")
        f.write("\n".join(map(str, sorted(S))) + "\n")
    return os.path.join("configs", relpath).replace("\\", "/")

def write_weights(name, w):
    os.makedirs(os.path.dirname(os.path.join(cfgs, name)), exist_ok=True)
    with open(os.path.join(cfgs, name), "w") as f:
        f.write("\n".join(map(str, w)) + "\n")
    return "configs/" + name

rng = random.Random(20261226)
jobs = {}

# ---------------- E1: restricted search inside m4 covers (balanced bisection) ----------------
J = []
for j in range(24):
    if j < 16:
        src = "p5"
    elif j < 20:
        src = "p3_00"
    else:
        src = "p3_01"
    A = cat[src]
    ci = rng.randrange(len(A))
    C = A[ci]
    best = None
    for t in range(6):
        S = rng.sample(C, 100)
        I = energy(S)
        if best is None or I < best[0]:
            best = (I, sorted(S))
    I0, S = best
    init = write_lines("E1/init_p05p3_%03d.txt" % j, S, "m4half %s[%d] I=%d" % (src, ci, I0))
    ex = sorted(set(range(400)) - set(C))
    exf = write_lines("E1/excl_%03d.txt" % j, ex, "outside m4 cover")
    tenure = [8, 12, 18][j % 3]
    seed = 4100 + j
    prefix = "results/E1_m4_bisect/j%03d_src%s_ten%d" % (j, src, tenure)
    J.append({"id": "E1_%03d" % j, "log": "logs/E1/j%03d.log" % j,
              "args": ["--mode", "tabu", "--seconds", "12", "--seed", str(seed), "--prefix", prefix,
                       "--tenure", str(tenure), "--restart", "300000", "--init", init, "--exclude", exf]})
jobs["E1"] = J

# ---------------- E2: warm tabu from random halves of m4 covers, unrestricted ----------------
meta = json.load(open(os.path.join(SCR, "seed_halves_meta.json")))
J = []
pick = rng.sample(range(len(meta)), 32)
for j, mi in enumerate(pick):
    m = meta[mi]
    pure = "seeds_pure/" + os.path.basename(m["file"])
    tenure = [8, 12, 20, 30][j % 4]
    prefix = "results/E2_warm_half/h%04d_%s_ten%d" % (j, m["source"], tenure)
    J.append({"id": "E2_%02d" % j, "log": "logs/E2/j%02d.log" % j,
              "args": ["--mode", "tabu", "--seconds", "18", "--seed", str(4200 + j), "--prefix", prefix,
                       "--tenure", str(tenure), "--restart", "300000", "--init", pure]})
jobs["E2"] = J

# ---------------- E3a: iterated tabu from halves ----------------
J = []
for j in range(24):
    m = meta[rng.randrange(len(meta))]
    pure = "seeds_pure/" + os.path.basename(m["file"])
    kick = [4, 8, 14][j % 3]
    ten = [8, 12][j % 2]
    prefix = "results/E3_itabu_half/h%02d_kick%d_ten%d" % (j, kick, ten)
    J.append({"id": "E3a_%02d" % j, "log": "logs/E3/half_%02d.log" % j,
              "args": ["--mode", "itabu", "--seconds", "18", "--seed", str(4300 + j), "--prefix", prefix,
                       "--tenure", str(ten), "--restart", "8000", "--kick", str(kick), "--init", pure]})
jobs["E3a"] = J

# ---------------- E3b: iterated tabu from small perturbations of Y0 ----------------
J = []
alllines = list(range(400))
for j, (k, rep) in enumerate([(k, r) for k in (2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 25, 30) for r in range(2)]):
    S = set(Y0)
    out = [v for v in alllines if v not in S]
    for _ in range(k):
        a = rng.choice(sorted(S)); b = rng.choice(out)
        S.remove(a); S.add(b); out.remove(b); out.append(a)
    init = write_lines("E3/y0kick_k%02d_r%d.txt" % (k, rep), S, "Y0 perturbed by %d random swaps, start I=%d" % (k, energy(S)))
    kick = [2, 4, 8][j % 3]
    ten = [8, 12, 18][j % 3]
    prefix = "results/E3_itabu_y0/y0k%02d_r%d_kick%d_ten%d" % (k, rep, kick, ten)
    J.append({"id": "E3b_%02d_k%d_r%d" % (j, k, rep), "log": "logs/E3/y0_%02d_k%02d_r%d.log" % (j, k, rep),
              "args": ["--mode", "itabu", "--seconds", "20", "--seed", str(4400 + j), "--prefix", prefix,
                       "--tenure", str(ten), "--restart", "6000", "--kick", str(kick), "--init", init]})
jobs["E3b"] = J

# ---------------- E3c: iterated tabu from perturbations of selected known round5 covers ----------------
J = []
r5names = sorted(cat["round5"])
selected = ["probe_tabu_0_candidate", "general_tabu_s2000_candidate", "probe_ils_0_best", "general2_tabu_s3000_candidate", "general2_tabu_s3003_candidate"]
for j, (name, k) in enumerate([(n, k) for n in selected for k in (3, 6, 10)]):
    R = set(cat["round5"][name])
    S = set(R)
    out = [v for v in alllines if v not in S]
    for _ in range(k):
        a = rng.choice(sorted(S)); b = rng.choice(out)
        S.remove(a); S.add(b); out.remove(b); out.append(a)
    init = write_lines("E3/r5kick_%s_k%02d.txt" % (name[:16], k), S, "known r5 perturbed k=%d I=%d" % (k, energy(S)))
    prefix = "results/E3_itabu_r5/r5j%02d_kick%d" % (j, k)
    J.append({"id": "E3c_%02d" % j, "log": "logs/E3/r5_%02d.log" % j,
              "args": ["--mode", "itabu", "--seconds", "15", "--seed", str(4500 + j), "--prefix", prefix,
                       "--tenure", "12", "--restart", "5000", "--kick", str(max(3, k // 2)), "--init", init]})
jobs["E3c"] = J

# ---------------- E4: weighted penalty tabu from random starts ----------------
wy0 = write_weights("w_y0.txt", [1 if v in Y0 else 0 for v in range(400)])
J = []
for lam in (1, 2, 4, 8):
    for rep in range(4):
        prefix = "results/E4_wpen_y0/y0_lam%d_r%d" % (lam, rep)
        J.append({"id": "E4y0_lam%d_r%d" % (lam, rep), "log": "logs/E4/y0_lam%d_r%d.log" % (lam, rep),
                  "args": ["--mode", "wpen", "--seconds", "22", "--seed", str(4600 + lam * 10 + rep), "--prefix", prefix,
                           "--tenure", "12", "--restart", "30000", "--weights", wy0, "--penalty", str(lam)]})
# target individual known covers: objective I + lam * overlap(R,S)
targets = ["probe_tabu_0_candidate", "general_tabu_s2000_candidate", "probe_ils_0_best", "general2_tabu_s3000_candidate"]
for ti, name in enumerate(targets):
    R = set(cat["round5"][name])
    wt = write_weights("w_target_%d.txt" % ti, [1 if v in R else 0 for v in range(400)])
    for lam in (1, 2, 4, 8):
        for rep in range(2):
            prefix = "results/E4_wpen_target/t%d_lam%d_r%d" % (ti, lam, rep)
            J.append({"id": "E4t%d_lam%d_r%d" % (ti, lam, rep), "log": "logs/E4/t%d_lam%d_r%d.log" % (ti, lam, rep),
                      "args": ["--mode", "wpen", "--seconds", "16", "--seed", str(4700 + ti * 100 + lam * 10 + rep), "--prefix", prefix,
                               "--tenure", "12", "--restart", "30000", "--weights", wt, "--penalty", str(lam)]})
# frequency weights across all 14 known round5 covers
freq = [0] * 400
for S in cat["round5"].values():
    for v in S:
        freq[v] += 1
wf = write_weights("w_r5freq.txt", freq)
for lam in (1, 2, 3):
    for rep in range(3):
        prefix = "results/E4_wpen_freq/freq_lam%d_r%d" % (lam, rep)
        J.append({"id": "E4freq_lam%d_r%d" % (lam, rep), "log": "logs/E4/freq_lam%d_r%d.log" % (lam, rep),
                  "args": ["--mode", "wpen", "--seconds", "22", "--seed", str(4900 + lam * 10 + rep), "--prefix", prefix,
                           "--tenure", "12", "--restart", "30000", "--weights", wf, "--penalty", str(lam)]})
jobs["E4"] = J

# ---------------- E5: random restricted pools of 300 lines (exclude random 100) ----------------
J = []
for j in range(28):
    ex = sorted(rng.sample(range(400), 100))
    exf = write_lines("E5/excl_rand_%02d.txt" % j, ex, "random forbidden pool100")
    tenure = [8, 12, 20][j % 3]
    prefix = "results/E5_pool300/p%02d_ten%d" % (j, tenure)
    J.append({"id": "E5_%02d" % j, "log": "logs/E5/p%02d.log" % j,
              "args": ["--mode", "tabu", "--seconds", "20", "--seed", str(5000 + j), "--prefix", prefix,
                       "--tenure", str(tenure), "--restart", "30000", "--exclude", exf]})
jobs["E5"] = J

# ---------------- E5b: pools excluding one known round5 cover (target disjoint from known R) ----------------
J = []
for j, name in enumerate(targets + ["general_tabu_s2001_candidate", "general_tabu_s2003_candidate", "general2_tabu_s3003_candidate", "general2_tabu_s3004_candidate"]):
    R = set(cat["round5"][name])
    ex = sorted(set(range(400)) - set(R))
    exf = write_lines("E5b/excl_notin_%02d.txt" % j, ex, "forbid all lines outside R; pool=R")
    # Wait: excluding outside R restricts to pool R (must select inside R), not disjoint from R.
    # Disjoint from R requires excluding R itself.
    ex = sorted(R)
    exf = write_lines("E5b/excl_R_%02d.txt" % j, ex, "forbid R lines; target overlap0 with known R")
    for rep in range(2):
        prefix = "results/E5b_disjoint_R/R%d_r%d" % (j, rep)
        J.append({"id": "E5b_%02d_r%d" % (j, rep), "log": "logs/E5b/R%02d_r%d.log" % (j, rep),
                  "args": ["--mode", "tabu", "--seconds", "20", "--seed", str(5200 + j * 10 + rep), "--prefix", prefix,
                           "--tenure", "12", "--restart", "30000", "--exclude", exf]})
jobs["E5b"] = J

for k, v in jobs.items():
    json.dump({"jobs": v}, open(os.path.join(SCR, "manifest_%s.json" % k), "w"), indent=1)
    print(k, len(v), "jobs")
