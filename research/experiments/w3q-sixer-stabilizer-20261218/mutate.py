"""Mutation harness: a control run with no mutation must pass before any kill counts."""
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
FILES = ("run.py", "sixer.py", "shapes.py", "orbits.py", "determine.py", "incidence.py", "census.py", "test_sixer.py")

MUTANTS = [
    # NOTE: "meet == 1" (inverting skewness) turns the sixers into 6-cliques of the meet
    # graph and makes double_sixes quadratic in a large set, so the suite runs for many
    # minutes.  "meet == 2" is the same idea (no pair is skew) and stays cheap.
    ("skewness test never matches", "sixer.py",
     "    return meet[i][j] == 0", "    return meet[i][j] == 2"),
    # this is the bug that actually happened while building the round: the classical
    # double six meets all but one, not exactly one, so the wrong rule gives 0 double sixes
    ("double six matching rule uses 'exactly one' instead of 'all but one'", "sixer.py",
     "                if len(hits) != 5:", "                if len(hits) != 1:"),
    ("fixes() always agrees", "sixer.py",
     "    return image(perm, subset) == frozenset(subset)", "    return True"),
    ("A5 basis vector breaks the sum-zero condition", "run.py",
     "        v[i + 1] = -1", "        v[i + 1] = -2"),
    ("element order forced to one", "sixer.py",
     "    return total", "    return 1"),
    ("class key forgets the trace", "sixer.py",
     "        key = (element_order(g), cycle_type(g), oracle.trace(g))",
     "        key = (element_order(g), cycle_type(g))"),
    # the bug that actually happened: the Frobenius exponent must be the BASE field order
    ("Frobenius exponent uses the extension field order", "orbits.py",
     "    return shapes.normalise(F, tuple(F.pow(c, q) for c in P))",
     "    return shapes.normalise(F, tuple(F.pow(c, F.q) for c in P))"),
    ("power sums stop after three terms", "determine.py",
     "        ps = power_sums(rep, 7, oracle)", "        ps = power_sums(rep, 3, oracle)"),
    ("tritangent planes use skew instead of meeting pairs", "incidence.py",
     "                if meet[i][k] == 1 and meet[j][k] == 1:",
     "                if meet[i][k] == 0 and meet[j][k] == 0:"),
    ("fixed object test uses any instead of all", "incidence.py",
     "        if all(perm[x] in o for x in o):", "        if any(perm[x] in o for x in o):"),
    ("the order-8 witness drops its z^3 term", "census.py",
     "((0, 0, 3, 0), 1), ((0, 1, 0, 2), 1)", "((0, 1, 0, 2), 1)"),
    ("singular test uses any of the partials instead of all", "census.py",
     "        if all(eval_terms(F, p, pt) == F.zero for p in ps):",
     "        if any(eval_terms(F, p, pt) == F.zero for p in ps):"),
    ("the F_2 general-position test drops the conic condition", "census.py",
     "            if shapes.conic_det(F, ps) != 0:\n                gp += 1",
     "            gp += 1"),
]


def run_suite(workdir):
    try:
        proc = subprocess.run([sys.executable, "-m", "unittest", "test_sixer"],
                              cwd=workdir, capture_output=True, text=True, timeout=420)
    except subprocess.TimeoutExpired:
        # a timeout is reported separately: it is not the same evidence as a failed test
        return None, "TIMEOUT"
    out = (proc.stdout or "") + (proc.stderr or "")
    return proc.returncode == 0, out


def main():
    experiments = os.path.dirname(HERE)
    control_dir = tempfile.mkdtemp(prefix="mut138-control-", dir=experiments)
    try:
        for name in FILES:
            shutil.copy2(os.path.join(HERE, name), os.path.join(control_dir, name))
        os.makedirs(os.path.join(control_dir, "output"), exist_ok=True)
        shutil.copy2(os.path.join(OUT, "model.json"), os.path.join(control_dir, "output", "model.json"))
        ok, out = run_suite(control_dir)
        control_passed = ok
        print("control passed:", control_passed)
        if not control_passed:
            # A failing control means the copies are broken (for example a missing import),
            # so every later "kill" would be vacuous.  Refuse to report any verdicts.
            print(out[-3000:])
            raise SystemExit("CONTROL FAILED: no mutation verdicts are meaningful")
    finally:
        shutil.rmtree(control_dir, ignore_errors=True)

    results = []
    for name, fname, old, new in MUTANTS:
        work = tempfile.mkdtemp(prefix="mut138-", dir=experiments)
        try:
            for f in FILES:
                shutil.copy2(os.path.join(HERE, f), os.path.join(work, f))
            os.makedirs(os.path.join(work, "output"), exist_ok=True)
            shutil.copy2(os.path.join(OUT, "model.json"), os.path.join(work, "output", "model.json"))
            path = os.path.join(work, fname)
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
            if old not in text:
                results.append({"name": name, "verdict": "not-applied",
                                "detail": "pattern absent in %s" % fname})
                print("NOT APPLIED:", name)
                continue
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text.replace(old, new, 1))
            ok, out = run_suite(work)
            verdict = "timeout" if ok is None else ("survived" if ok else "killed")
            first = ""
            for line in out.splitlines():
                if line.startswith(("FAIL:", "ERROR:")):
                    first = line.strip()
                    break
            results.append({"name": name, "verdict": verdict, "detail": first})
            print(verdict.upper(), "|", name, "|", first[:90])
        finally:
            shutil.rmtree(work, ignore_errors=True)

    killed = sum(1 for r in results if r["verdict"] == "killed")
    survived = sum(1 for r in results if r["verdict"] == "survived")
    model = {"control_passed": control_passed, "count": len(results),
             "killed": killed, "survived": survived, "mutants": results}
    with open(os.path.join(OUT, "mutants.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(model, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("killed %d survived %d of %d" % (killed, survived, len(results)))


if __name__ == "__main__":
    main()
