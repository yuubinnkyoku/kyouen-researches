"""Assemble the K(s) ladder of W(3,3) from the recorded artifacts.

K(s) = max |S| with |S ∩ L| <= s for every line.  The counting ceiling is
s*(q^2+1) = 10s, and it is attained exactly when some set meets every line in
exactly s points.  The values are read from the artifacts of the three earlier
experiments and cross-checked here; s=2 is the new hemisystem computation.
"""

from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]


def load(rel: str):
    return json.loads((BASE.parents[2] / rel).read_text(encoding="utf-8"))


s1 = load("research/experiments/w33-ovoid-20261201/output/w33_s1_spectrum.json")
s3 = load("research/experiments/w33-blocking-20261201/output/w33_blocking_family.json")
hemi = json.loads((BASE / "output" / "w33_hemisystem.json").read_text(encoding="utf-8"))

assert s1["maximal_by_size"] == {"4": 90, "7": 2880}, s1["maximal_by_size"]
assert int(s3["K"]) == 29 and int(s3["count_maximum_line_free"]) == 360
assert hemi["exact_t"]["2"]["count"] == 432

ladder = {
    "0": {"ceiling": 0, "K": 0, "attained": True, "count": 1,
          "witness": "empty set", "source": "trivial"},
    "1": {"ceiling": 10, "K": 7, "attained": False,
          "count": s1["maximal_by_size"]["7"],
          "witness": "partial ovoid of size 7",
          "source": "research/experiments/w33-ovoid-20261201/output/w33_s1_spectrum.json"},
    "2": {"ceiling": 20, "K": 20, "attained": True,
          "count": hemi["exact_t"]["2"]["count"],
          "witness": "hemisystem (every line exactly 2)",
          "source": "research/experiments/w33-hemisystem-20261201/output/w33_hemisystem.json"},
    "3": {"ceiling": 30, "K": 29, "attained": False,
          "count": int(s3["count_maximum_line_free"]),
          "witness": "complement of a minimum blocking set of size 11",
          "source": "research/experiments/w33-blocking-20261201/output/w33_blocking_family.json"},
    "4": {"ceiling": 40, "K": 40, "attained": True, "count": 1,
          "witness": "the whole point set", "source": "trivial"},
}

for s, row in ladder.items():
    assert row["ceiling"] == 10 * int(s)
    assert row["attained"] == (row["K"] == row["ceiling"])
    print(f"s={s}: ceiling {row['ceiling']:2d}, K={row['K']:2d}, "
          f"attained {row['attained']!s:5s}, count {row['count']}")

result = {
    "board": {"name": "W(3,3)", "points": 40, "lines": 40, "line_size": 4,
              "q": 3, "ceiling_formula": "s*(q^2+1) = 10s"},
    "ladder": ladder,
    "deficit_note": "s=1 needs an ovoid of 10 points, s=3 needs a 30-point set whose "
                    "complement is an ovoid of 10 points; no ovoid exists, so both "
                    "ceilings fail while the middle one (s=2, a hemisystem) is attained",
}
(BASE / "output" / "w33_ladder.json").write_text(
    json.dumps(result, indent=1, sort_keys=True) + "\n", encoding="utf-8"
)
print("wrote", BASE / "output" / "w33_ladder.json")
