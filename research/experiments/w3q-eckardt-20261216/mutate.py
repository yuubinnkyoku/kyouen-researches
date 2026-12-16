"""Mutation harness.  A gate that cannot fail is not a gate.

Two precautions, both learned the hard way.

* Round 124: a mutant module that is byte-compiled is reloaded after the source
  is restored, so the run uses `python -B`, sets PYTHONDONTWRITEBYTECODE, and
  clears `__pycache__` before every run.
* Round 125: the harness itself was killed while a mutant was applied, and the
  mutant then sat in the working tree through several "successful" runs.  So
  the sources are snapshotted into `pristine/` before the first mutation, any
  `pristine/` found at startup is restored first, and the whole loop is inside
  try/finally.  The last step re-runs the driver and fails loudly if the tree
  is not clean again.
"""

import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PRISTINE = os.path.join(HERE, "pristine")
SOURCES = ["pg3.py", "census.py", "caps.py", "polarity.py", "run.py"]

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
     "if len(v) == 3 and len(on[v[0]] & on[v[1]] & on[v[2]]) == 1),",
     "if len(v) == 3 and len(on[v[0]] & on[v[1]] & on[v[2]]) == 2),"),
    ("d-plus-2t", "run.py",
     '"d_plus_3t": c["m_histogram"].get(1, 0) + 3 * c["triple_points"],',
     '"d_plus_3t": c["m_histogram"].get(1, 0) + 2 * c["triple_points"],'),
    ("ten-meetings-becomes-eleven", "census.py",
     "        if common:", "        if common or len(lines_on[a]) > 99:"),
]


def clear_cache():
    for root, dirs, _ in os.walk(HERE):
        for d in list(dirs):
            if d == "__pycache__":
                shutil.rmtree(os.path.join(root, d), ignore_errors=True)
                dirs.remove(d)


def restore_from_pristine():
    """Undo a mutant left behind by a killed run."""
    if not os.path.isdir(PRISTINE):
        return False
    for name in SOURCES:
        src = os.path.join(PRISTINE, name)
        if os.path.isfile(src):
            shutil.copyfile(src, os.path.join(HERE, name))
    shutil.rmtree(PRISTINE, ignore_errors=True)
    clear_cache()
    return True


def snapshot():
    os.makedirs(PRISTINE, exist_ok=True)
    for name in SOURCES:
        shutil.copyfile(os.path.join(HERE, name), os.path.join(PRISTINE, name))


def run_driver():
    clear_cache()
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    try:
        proc = subprocess.run([sys.executable, "-B", "run.py"], cwd=HERE,
                              capture_output=True, text=True, env=env, timeout=120)
    except subprocess.TimeoutExpired:
        return True, None, "TIMEOUT"
    out = proc.stdout + proc.stderr
    failed = None
    for line in out.splitlines():
        if line.startswith("gates:") and "failed:" in line:
            failed = int(line.split("failed:")[1].strip().split()[0])
    return (proc.returncode != 0 or failed is None), failed, out


def main():
    if restore_from_pristine():
        print("recovered from a previous run's leftover mutant")
    snapshot()
    records = []
    try:
        base_crashed, base_failed, base_out = run_driver()
        print("baseline: crashed=%s failed=%s" % (base_crashed, base_failed), flush=True)
        if base_crashed or base_failed:
            print(base_out[-1500:])
            raise SystemExit("baseline is not clean; the harness proves nothing")

        for name, path, old, new in MUTANTS:
            full = os.path.join(HERE, path)
            with open(full, encoding="utf-8", newline="") as fh:
                original = fh.read()
            if old not in original:
                records.append({"mutant": name, "file": path, "status": "PATTERN-MISSING"})
                print("%-30s PATTERN MISSING" % name, flush=True)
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
                example = ""
                for line in out.splitlines():
                    if line.strip().startswith("FAILED"):
                        example = line.strip()[:100]
                        break
                if out == "TIMEOUT":
                    example = "exceeded 120s"
                records.append({"mutant": name, "file": path, "status": status,
                                "failed_gates": failed, "example": example})
                print("%-30s %-14s %s" % (name, status, example), flush=True)
            finally:
                with open(full, "w", encoding="utf-8", newline="") as fh:
                    fh.write(original)
                clear_cache()
    finally:
        for name in SOURCES:
            shutil.copyfile(os.path.join(PRISTINE, name), os.path.join(HERE, name))
        shutil.rmtree(PRISTINE, ignore_errors=True)
        clear_cache()

    crashed, failed, _ = run_driver()
    clean = (not crashed) and failed == 0
    survived = [r for r in records if r["status"] == "SURVIVED"]
    out = {"records": records, "survived": len(survived), "total": len(records),
           "tree_clean_afterwards": clean}
    with open(os.path.join(HERE, "output", "mutants.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("\n%d mutants, %d killed, %d survived; tree clean afterwards: %s"
          % (len(records), len(records) - len(survived), len(survived), clean))
    return records


if __name__ == "__main__":
    main()
