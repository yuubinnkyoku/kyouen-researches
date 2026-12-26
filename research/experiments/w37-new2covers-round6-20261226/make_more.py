"""Additional manifests E6 (more warm-half tabu) and E7 (Y0 line-replacement repair)."""
import json, os, random, sys
SCR = os.path.dirname(os.path.abspath(__file__))
cfgs = os.path.join(SCR, "configs")
os.makedirs(cfgs, exist_ok=True)
cat = json.load(open(os.path.join(SCR, "catalog.json")))
Y0 = sorted(cat["Y0"])
meta = json.load(open(os.path.join(SCR, "seed_halves_meta.json")))
rng = random.Random(777126)

def write_lines(relpath, S, header=None):
    full = os.path.join(cfgs, relpath)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        if header:
            f.write("# " + header + "\n")
        f.write("\n".join(map(str, sorted(S))) + "\n")
    return os.path.join("configs", relpath).replace("\\", "/")

# E6: 56 more warm tabu runs from random halves, varied tenure/restart
J = []
for j in range(56):
    m = meta[rng.randrange(len(meta))]
    pure = "seeds_pure/" + os.path.basename(m["file"])
    ten = [6, 8, 10, 12, 16, 20, 30][j % 7]
    restart = [300000, 50000, 120000][j % 3]
    prefix = "results/E6_warm_more/j%02d_%s_ten%d_rst%d" % (j, m["source"], ten, restart)
    J.append({"id": "E6_%02d" % j, "log": "logs/E6/j%02d.log" % j,
              "args": ["--mode", "tabu", "--seconds", "20", "--seed", str(6000 + j), "--prefix", prefix,
                       "--tenure", str(ten), "--restart", str(restart), "--init", pure]})
json.dump({"jobs": J}, open(os.path.join(SCR, "manifest_E6.json"), "w"), indent=1)
print("E6", len(J))

# E7: start from Y0 with t random Y0 lines replaced by outside lines and excluded; warm tabu must repair avoiding them
J = []
outside0 = [v for v in range(400) if v not in set(Y0)]
for j, (t, rep) in enumerate([(t, r) for t in (1, 2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 30, 36) for r in range(2)]):
    drop = sorted(rng.sample(Y0, t))
    add = sorted(rng.sample(outside0, t))
    S = sorted((set(Y0) - set(drop)) | set(add))
    init = write_lines("E7/init_t%02d_r%d.txt" % (t, rep), S, "Y0 drop %d replace %d" % (t, t))
    exf = write_lines("E7/excl_t%02d_r%d.txt" % (t, rep), drop, "excluded Y0 lines")
    tenure = [8, 12, 18][j % 3]
    prefix = "results/E7_y0_replace/t%02d_r%d_ten%d" % (t, rep, tenure)
    J.append({"id": "E7_t%d_r%d" % (t, rep), "log": "logs/E7/t%02d_r%d.log" % (t, rep),
              "args": ["--mode", "tabu", "--seconds", "18", "--seed", str(7000 + j), "--prefix", prefix,
                       "--tenure", str(tenure), "--restart", "300000", "--init", init, "--exclude", exf]})
json.dump({"jobs": J}, open(os.path.join(SCR, "manifest_E7.json"), "w"), indent=1)
print("E7", len(J))
