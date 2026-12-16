"""Mutation harness.  A gate that cannot fail is not a gate.

Each mutant is a small textual change to one source file.  The harness writes
it, runs the driver, and records whether anything failed.  Two precautions
come from round 124: the run uses `python -B` and the harness clears
`__pycache__` afterwards, because a mutant module that is byte-compiled can
be reloaded after the source is restored and would then poison later runs.
"""

import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

MUTANTS = [
    ("m-off-by-one", "census.py",
     "m_P = {p: len(s) - 1 for p, s in inc.items() if len(s) >= 2}",
     "m_P = {p: len(s) for p, s in inc.items() if len(s) >= 2}"),
    ("triple-if-four", "census.py",
     "        if len(s) >= 3:", "        if len(s) >= 4:"),
    ("rref-pivot-shifted", "pg3.py",
     "        r2_free = [k for k in free if k > c2]",
     "        r2_free = [k for k in free if k >= c2]"),
    ("dot-by-integer-sum", "pg3.py",
     "        acc = F.add(acc, F.mul(u[k], p[k]))",
     "        acc = acc + F.mul(u[k], p[k])"),
    ("no-spectrum-trim", "caps.py",
     "    while len(counts) > 1 and counts[-1] == 0:\n        counts.pop()",
     "    pass"),
    ("cap-is-clique", "caps.py",
     "            rest = [u for u in candidates[idx + 1:] if not adj[v][u]]",
     "            rest = [u for u in candidates[idx + 1:] if adj[v][u]]"),
    ("correlation-sign-flipped", "polarity.py",
     "                row[b * 4 + k] = F.sub(row[b * 4 + k], F.mul(plane_u[k], point_p[a]))",
     "                row[b * 4 + k] = F.add(row[b * 4 + k], F.mul(plane_u[k], point_p[a]))"),
    ("star-count-wrong", "run.py",
     'if len(v) == 3 and len(on[v[0]] & on[v[1]] & on[v[2]]) == 1),',
     'if len(v) == 3 and len(on[v[0]] & on[v[1]] & on[v[2]]) == 2),'),
    ("no-cube-root", "pg3.py",
     "    for w in range(2, F.q):",
     "    for w in range(2, 2):"),
    ("d-plus-2t", "run.py",
     '"d_plus_3t": c["m_histogram"].get(1, 0) + 3 * c["triple_points"],',
     '"d_plus_3t": c["m_histogram"].get(1, 0) + 2 * c["triple_points"],'),
]


def clear_cache():
    for root, dirs, _ in os.walk(HERE):
        for d in list(dirs):
            if d == "__pycache__":
                shutil.rmtree(os.path.join(root, d), ignore_errors=True)
                dirs.remove(d)


def run_driver():
    clear_cache()
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    try:
        proc = subprocess.run([sys.executable, "-B", "run.py"], cwd=HERE,
                              capture_output=True, text=True, env=env, timeout=60)
    except subprocess.TimeoutExpired:
        return True, None, "TIMEOUT"
    out = proc.stdout + proc.stderr
    failed = None
    for line in out.splitlines():
        if line.startswith("gates:") and "failed:" in line:
            failed = int(line.split("failed:")[1].strip().split()[0])
    crashed = proc.returncode != 0 or failed is None
    return crashed, failed, out


def main():
    base_crashed, base_failed, base_out = run_driver()
    print("baseline: crashed=%s failed=%s" % (base_crashed, base_failed))
    if base_crashed or base_failed:
        print(base_out[-2000:])
        raise SystemExit("baseline is not clean; the harness proves nothing")

    records = []
    for name, path, old, new in MUTANTS:
        full = os.path.join(HERE, path)
        with open(full, encoding="utf-8", newline="") as fh:
            original = fh.read()
        if old not in original:
            records.append({"mutant": name, "file": path, "status": "PATTERN-MISSING"})
            print("%-28s PATTERN MISSING in %s" % (name, path))
            continue
        try:
            with open(full, "w", encoding="utf-8", newline="") as fh:
                fh.write(original.replace(old, new, 1))
            crashed, failed, out = run_driver()
            if crashed:
                status = "killed-crash"
            elif failed:
                status = "killed-gate"
            else:
                status = "SURVIVED"
            gate = ""
            for line in out.splitlines():
                if line.strip().startswith("FAILED"):
                    gate = line.strip()[:110]
                    break
            records.append({"mutant": name, "file": path, "status": status,
                            "failed_gates": failed, "example": gate})
            print("%-28s %-14s %s" % (name, status, gate))
        finally:
            with open(full, "w", encoding="utf-8", newline="") as fh:
                fh.write(original)
            clear_cache()

    survived = [r for r in records if r["status"] == "SURVIVED"]
    with open(os.path.join(HERE, "output", "mutants.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"records": records, "survived": len(survived),
                   "total": len(records)}, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("\n%d mutants, %d killed, %d survived"
          % (len(records), len(records) - len(survived), len(survived)))
    return records


if __name__ == "__main__":
    main()
