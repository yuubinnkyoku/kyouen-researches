"""Driver: build every certificate and write the artifact.

Usage:  python run.py [--write]

Without --write it prints the table and the artifact hash; with --write it
also writes output/morse.json.  The artifact is canonical JSON (sorted keys,
sorted pair lists) so two runs are byte-identical.
"""

import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import morse  # noqa: E402


def hexpair(a, b):
    return "%x:%x" % (a, b)


def analyse_board(name):
    levels, m_levels = morse.board_complexes(name)
    payload = {}
    certificates = {}
    for tag, lv, betti in (("delta", levels, morse.EXPECTED_BETTI[name]),
                           ("M", m_levels, morse.EXPECTED_M_BETTI[name])):
        budget = morse.budget_for(sum(len(level) for level in lv))
        report, low = morse.certificate(lv, betti,
                                        augment_budget=budget["augment"])
        # The certificate is re-checked from the face list alone before it is
        # allowed into the artifact.
        again = morse.verify_certificate(lv, sorted(low.items()))
        assert again["critical"] == report["critical"], (name, tag)
        assert again["pairs"] == report["pairs"], (name, tag)
        report["budget"] = budget
        payload[tag] = report
        if report["perfect"]:
            certificates[tag] = [hexpair(a, b) for a, b in sorted(low.items())]
        trials = 12 if sum(len(l) for l in lv) <= 50_000 else 3
        # Counts survivors that passed the gates, not trials; see the
        # docstring of permutation_crosscheck.
        payload[tag]["relabellings_trials"] = trials
        payload[tag]["relabellings_checked"] = morse.permutation_crosscheck(
            lv, betti, trials=trials)
    return payload, certificates


def main(argv):
    boards = {}
    certificates = {}
    for name in morse.BOARD_ORDER:
        payload, certs = analyse_board(name)
        boards[name] = payload
        if certs:
            certificates[name] = certs
    artifact = {
        "artifact": "cap-complex-morse",
        "round": 65,
        "theorem": ("acyclic matching with critical cells in at most one "
                    "positive degree => wedge of spheres"),
        "boards": boards,
        "certificates": certificates,
    }
    blob = json.dumps(artifact, sort_keys=True, indent=1) + "\n"
    digest = hashlib.sha256(blob.encode()).hexdigest()
    print("sha256", digest)
    for name in morse.BOARD_ORDER:
        for tag in ("delta", "M"):
            r = boards[name][tag]
            print("%-9s %-5s f=%s crit=%s betti=%s perfect=%s"
                  % (name, tag, r["f_vector"], r["critical"], r["betti"],
                     r["perfect"]))
    if "--write" in argv:
        out = os.path.join(HERE, "output", "morse.json")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(blob)
        print("wrote", out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
