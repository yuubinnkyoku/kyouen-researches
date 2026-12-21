"""Mutation test for the gate suite.

Each mutant is applied to a throwaway copy of this directory and the driver is run
there, so the committed artifact is never touched.  A mutant is killed when some
gate fails or the driver dies; a surviving mutant is either a gap in the gates or
an equivalent mutation, and the report says which.
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

MUTANTS = [
    ("law.py", "PAIRS = 135", "PAIRS = 134",
     "the meeting-pair count, which fixes m_2 and the coverage count"),
    ("law.py", "LINES = 27", "LINES = 26",
     "the line count, which fixes the first moment"),
    ("law.py", "return (q - 10) ** 2 + 9 - e", "return (q - 10) ** 2 + 9 + e",
     "the sign of e in the uncovered count"),
    ("law.py", "return (q - 10) ** 2 + 9\n", "return (q - 10) ** 2 + 8\n",
     "the constant 9, i.e. where the covering fields sit"),
    ("law.py", "return max(0, 9 * (9 - q))", "return max(0, 9 * (8 - q))",
     "the lower bound on the Eckardt number"),
    ("cubic.py", "hist = Counter(mult[pt] for pt in X)",
     "hist = Counter(mult[pt] for pt in X if mult[pt] > 0)",
     "counting points of X on no line (the defect this round hit)"),
    ("pg3.py", "for i, j in itertools.combinations(range(4), 2):",
     "for i, j in list(itertools.combinations(range(4), 2))[:-1]:",
     "one pivot pattern of the line enumeration"),
    ("cubic.py", "d[key] = F.sub(d.get(key, F.zero), three)",
     "d[key] = F.add(d.get(key, F.zero), three)",
     "the sign of the Clebsch cross term"),
]


def run_mutant(path, old, new, timeout=280):
    tmp = tempfile.mkdtemp(prefix="mut-")
    dst = os.path.join(tmp, "exp")
    try:
        shutil.copytree(HERE, dst,
                        ignore=shutil.ignore_patterns("output", "__pycache__",
                                                      "*.pyc"))
        os.makedirs(os.path.join(dst, "output"), exist_ok=True)
        target = os.path.join(dst, path)
        with open(target, encoding="utf-8") as fh:
            src = fh.read()
        if src.count(old) != 1:
            return "bad-mutation", "pattern occurs %d times" % src.count(old)
        with open(target, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(src.replace(old, new))
        proc = subprocess.run([sys.executable, "run.py"], cwd=dst,
                              capture_output=True, text=True, timeout=timeout)
        if proc.returncode != 0:
            tail = (proc.stdout + proc.stderr).strip().splitlines()
            interesting = [ln for ln in tail
                           if "FAIL" in ln or "Error" in ln or "assert" in ln.lower()]
            return "killed", (interesting[0] if interesting else
                              (tail[-1] if tail else "no output"))
        return "survived", ""
    except subprocess.TimeoutExpired:
        return "killed", "timeout"
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    rows = []
    for path, old, new, what in MUTANTS:
        verdict, detail = run_mutant(path, old, new)
        rows.append({"file": path, "mutation": "%s -> %s" % (old, new),
                     "what": what, "verdict": verdict, "detail": detail})
        print("%-10s %-14s %s" % (verdict, path, what), flush=True)
        if detail:
            print("           ", detail[:160], flush=True)
    out = os.path.join(HERE, "output")
    os.makedirs(out, exist_ok=True)
    target = os.path.join(out, "mutants.json")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"mutants": rows,
                   "killed": sum(1 for r in rows if r["verdict"] == "killed"),
                   "total": len(rows)}, fh, indent=1, sort_keys=True)
        fh.write("\n")
    killed = sum(1 for r in rows if r["verdict"] == "killed")
    print("\n%d/%d killed" % (killed, len(rows)))
    bad = [r for r in rows if r["verdict"] != "killed"]
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
