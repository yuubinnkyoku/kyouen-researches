"""Write the canonical round-122 artifact and its digest.

The artifact carries no timings, so two runs must be byte identical.  Coverage is
complete at q = 2, 3 and capped at q = 4, 5 for the two expensive pair censuses;
the caps are recorded in the artifact itself.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import spreadmodel as SM

LIMITS = {
    2: (None, None),
    3: (None, None),
    4: (500, 600),
    5: (500, 600),
}


def main():
    SM.GATES["passed"] = 0
    SM.GATES["failed"] = 0
    SM.GATES["failures"] = []
    boards = []
    for q in sorted(LIMITS):
        regulus, quadric = LIMITS[q]
        sys.stderr.write("q=%d\n" % q)
        sys.stderr.flush()
        boards.append(SM.census(q, regulus_limit=regulus, quadric_limit=quadric))
    payload = {"boards": boards,
               "forced": {str(q): SM.forced_distribution(q) for q in sorted(LIMITS)},
               "gates": SM.GATES}
    body = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    digest = hashlib.sha256(body.encode()).hexdigest()
    text = json.dumps(payload, sort_keys=True, indent=1, ensure_ascii=False)
    out = os.path.join(HERE, "output")
    if not os.path.isdir(out):
        os.makedirs(out)
    with open(os.path.join(out, "model.json"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    with open(os.path.join(out, "model.digest"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(digest + "\n")
    print("digest %s" % digest)
    print("gates %d passed %d failed" % (SM.GATES["passed"], SM.GATES["failed"]))
    for failure in SM.GATES["failures"]:
        print("FAILED %s %s" % (failure["gate"], failure["detail"]))
    return 0 if not SM.GATES["failed"] else 1


if __name__ == "__main__":
    sys.exit(main())
