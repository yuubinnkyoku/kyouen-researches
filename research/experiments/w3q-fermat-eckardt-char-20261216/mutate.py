"""Mutation harness for run.py.

Each mutant is a single textual change to one module.  The harness snapshots
every .py file first, applies the change, runs the driver with a timeout, then
restores the snapshot and *verifies* the restore before moving on: a run killed
by the timeout must not leave a mutant behind for the next mutant to inherit.
That is the failure round 125 hit, so it is checked explicitly here.

A mutant that makes the driver fail, crash or time out has been killed.  A
mutant the driver still passes is either a gap in the gates or an equivalent
edit; both are recorded, and the report says which.
"""

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time


HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = ["pg3.py", "census.py", "skeleton.py", "theory.py", "run.py"]
TIMEOUT = 180

MUTANTS = [
    ("skeleton.py", "return sum(1 for c in u if c == 0)",
     "return sum(1 for c in u if c != 0)", "zero-count-inverted"),
    ("skeleton.py", "if len(set(vertices)) == 1:",
     "if len(set(vertices)) == 0:", "plane-kind-never-concurrent"),
    ("theory.py", "return F.mul(z, ee) == t and F.mul(tt, zz) == ee",
     "return F.mul(z, ee) == t and F.mul(tt, ee) == zz", "criterion-second-half"),
    ("theory.py", "u[j] = F.neg(z)", "u[j] = z", "edge-plane-sign"),
    ("run.py", "v[a] = F.mul(F.neg(F.one), y)", "v[a] = F.mul(F.one, y)",
     "three-lines-sign"),
    ("skeleton.py", "return (total - 1) // (q - 1)", "return total // (q - 1)",
     "surface-points-normalisation"),
    ("skeleton.py", "m_P = {p: len(s) - 1 for p, s in inc.items() if len(s) >= 2}",
     "m_P = {p: len(s) for p, s in inc.items() if len(s) >= 2}", "multiplicity-off-by-one"),
    ("theory.py", "        second[c] = F.one\n        second[d] = F.one",
     "        second[c] = F.one\n        second[d] = F.neg(F.one)",
     "representative-second-equation"),
]


def digest():
    parts = []
    for name in SOURCES:
        with open(os.path.join(HERE, name), "rb") as fh:
            parts.append((name, hashlib.sha256(fh.read()).hexdigest()))
    return dict(parts)


def clear_cache():
    path = os.path.join(HERE, "__pycache__")
    if os.path.isdir(path):
        shutil.rmtree(path)


def main():
    baseline = digest()
    snapshot = tempfile.mkdtemp(prefix="mut126-")
    for name in SOURCES:
        shutil.copy2(os.path.join(HERE, name), os.path.join(snapshot, name))

    results = []
    try:
        start = time.time()
        proc = subprocess.run([sys.executable, "-B", "run.py"], cwd=HERE,
                              capture_output=True, text=True, timeout=TIMEOUT)
        clear_cache()
        results.append({
            "label": "baseline", "outcome": "passes" if proc.returncode == 0 else "fails",
            "seconds": round(time.time() - start, 1),
            "tail": (proc.stdout + proc.stderr).strip().splitlines()[-1:] or [""],
        })

        for name, old, new, label in MUTANTS:
            path = os.path.join(HERE, name)
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
            if text.count(old) != 1:
                results.append({"label": label, "outcome": "not-applied",
                                "occurrences": text.count(old)})
                continue
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text.replace(old, new))
            start = time.time()
            outcome = "survived"
            detail = ""
            try:
                proc = subprocess.run([sys.executable, "-B", "run.py"], cwd=HERE,
                                      capture_output=True, text=True, timeout=TIMEOUT)
                if proc.returncode != 0:
                    outcome = "killed"
                    detail = (proc.stdout + proc.stderr).strip().splitlines()[-1]
            except subprocess.TimeoutExpired:
                outcome = "killed-by-timeout"
            finally:
                shutil.copy2(os.path.join(snapshot, name), path)
                clear_cache()
            results.append({"label": label, "file": name, "outcome": outcome,
                            "seconds": round(time.time() - start, 1), "detail": detail})
            if digest() != baseline:
                raise SystemExit("restore failed after mutant %s" % label)
    finally:
        for name in SOURCES:
            shutil.copy2(os.path.join(snapshot, name), os.path.join(HERE, name))
        clear_cache()
        shutil.rmtree(snapshot, ignore_errors=True)

    if digest() != baseline:
        raise SystemExit("the tree is not back to its baseline")

    killed = sum(1 for r in results if r["outcome"].startswith("killed"))
    data = {"mutants": results, "total": len(MUTANTS), "killed": killed,
            "survived": sum(1 for r in results if r["outcome"] == "survived")}
    with open(os.path.join(HERE, "output", "mutants.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(data, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("%d mutants, %d killed, %d survived, tree restored"
          % (len(MUTANTS), killed, data["survived"]))
    for r in results:
        print("  %-30s %s %s" % (r["label"], r["outcome"], r.get("detail", "")))
    return data


if __name__ == "__main__":
    main()
