"""Round 120 mutation harness.

Each mutation is a textual edit of the engine; a mutation is *caught* when the unit tests
fail.  A survivor means a gate does not actually pin the step.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PYTHON = sys.executable

MUTATIONS = (
    ("discriminant-drops-a-factor",
     "            out *= eigenvalues[i] - eigenvalues[j]",
     "            out *= eigenvalues[i] - eigenvalues[min(j + 1, len(eigenvalues) - 1)]"),
    ("prediction-ignores-multiplicity",
     "        if exponent:\n            out.extend([exponent] * count)",
     "        if exponent:\n            out.extend([exponent])"),
    ("valuations-power-too-small",
     "def p_valuations(matrix, prime, power=12):",
     "def p_valuations(matrix, prime, power=1):"),
    ("actual-keeps-zero-valuations",
     "        exponent = valuation(factor, prime)\n        if exponent:\n            out.append(exponent)",
     "        exponent = valuation(factor, prime)\n        out.append(exponent)"),
    ("certificate-always-true",
     "    out[\"certified\"] = all(out[key] for key in",
     "    return {\"certified\": True}\n    out[\"certified\"] = all(out[key] for key in"),
    ("rank-always-full",
     "def nullity_q(matrix):\n    return len(matrix) - rank_q(matrix)",
     "def nullity_q(matrix):\n    return 0"),
)


def run_suite(directory):
    result = subprocess.run([PYTHON, "-m", "unittest", "test_splitting"], cwd=directory,
                            capture_output=True, text=True, timeout=600)
    return result.returncode, (result.stdout + result.stderr)[-400:]


def main():
    rows = []
    for name, old, new in MUTATIONS:
        with tempfile.TemporaryDirectory() as tmp:
            work = os.path.join(tmp, "mut")
            shutil.copytree(HERE, work, ignore=shutil.ignore_patterns("__pycache__", "output"))
            os.makedirs(os.path.join(work, "output"), exist_ok=True)
            shutil.copy(os.path.join(HERE, "output", "splitting.json"),
                        os.path.join(work, "output", "splitting.json"))
            path = os.path.join(work, "splitting.py")
            source = open(path, encoding="utf-8").read()
            if old not in source:
                rows.append({"mutation": name, "status": "PATTERN-MISSING", "detail": ""})
                continue
            open(path, "w", encoding="utf-8", newline="\n").write(source.replace(old, new, 1))
            code, detail = run_suite(work)
            rows.append({"mutation": name,
                         "status": "caught" if code != 0 else "SURVIVED",
                         "detail": "" if code != 0 else detail})
    caught = sum(1 for row in rows if row["status"] == "caught")
    payload = {"mutations": len(rows), "caught": caught, "rows": rows}
    with open(os.path.join(HERE, "output", "mutation.json"), "w", encoding="utf-8",
              newline="\n") as handle:
        handle.write(json.dumps(payload, indent=1, sort_keys=True) + "\n")
    print(f"{caught}/{len(rows)} caught")
    for row in rows:
        if row["status"] != "caught":
            print("  ", row["status"], row["mutation"], row["detail"][:200])
    return 0 if caught == len(rows) else 1


if __name__ == "__main__":
    sys.exit(main())
