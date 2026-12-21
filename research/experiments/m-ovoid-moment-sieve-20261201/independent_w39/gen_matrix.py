"""Generate a tuning matrix for m=2 controls (tabu variants)."""
import json

configs = {
    "base": {},
    "nokick": {"KICK_MIN": 0, "KICK_MAX": 0},
    "kick1": {"KICK_MIN": 1, "KICK_MAX": 3},
    "ten4": {"TEN_MIN": 4, "TEN_MAX": 10},
    "ten20": {"TEN_MIN": 15, "TEN_MAX": 40},
    "stag": {"STAG_MIN": 3000, "STAG_MAX": 8000},
    "restart": {"RESTART_MODE": 1, "STAG_MIN": 2000, "STAG_MAX": 4000},
    "pbest": {"PERTURB_BEST": 1, "STAG_MIN": 150, "STAG_MAX": 300,
              "KICK_MIN": 4, "KICK_MAX": 10},
}
seeds = [100, 101, 102, 103]
steps = 3000000
jobs = []
for name, env in configs.items():
    for s in seeds:
        jobs.append({
            "name": f"tune_m2_{name}_{s}",
            "args": ["search.exe", "board.txt", "2", str(s), "1", str(steps),
                     f"tune_m2_{name}_{s}.log", f"tune_m2_{name}_{s}.bin"],
            "env": env,
        })
json.dump({"jobs": jobs}, open("jobs_m2.json", "w"), indent=1)
print(len(jobs), "jobs")
