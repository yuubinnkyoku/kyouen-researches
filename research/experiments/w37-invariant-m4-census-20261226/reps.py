"""Matrix representatives for the m=4 invariant cover census (same as K3310)."""
from __future__ import annotations


def flat(rows):
    return [x % 7 for row in rows for x in row]


REPS = [
    ("A_inner_diag_a", flat([[1, 0, 0, 0], [0, 6, 0, 0], [0, 0, 1, 0], [0, 0, 0, 6]])),
    ("A_inner_diag_b", flat([[6, 0, 0, 0], [0, 1, 0, 0], [0, 0, 6, 0], [0, 0, 0, 1]])),
    ("B_pseudo", [0, 0, 6, 0, 0, 0, 0, 6, 1, 0, 0, 0, 0, 1, 0, 0]),
    ("C_outer", flat([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 6, 0], [0, 0, 0, 6]])),
    ("D_class4", [0, 0, 0, 1, 0, 0, 6, 0, 0, 1, 0, 0, 6, 0, 0, 0]),
    ("p3_00", flat([[2, 0, 0, 0], [0, 2, 0, 0], [0, 0, 4, 0], [0, 0, 0, 4]])),
    ("p3_01", flat([[1, 0, 0, 0], [0, 2, 0, 0], [0, 0, 1, 0], [0, 0, 0, 4]])),
    ("p5_02", flat([[0, 0, 6, 1], [6, 6, 0, 6], [1, 0, 0, 0], [1, 1, 0, 0]])),
]
BY_NAME = dict(REPS)
PRIME_TARGETS = ["B_pseudo", "p3_00", "p3_01", "p5_02"]
INVOLUTIONS = ["A_inner_diag_a", "A_inner_diag_b", "C_outer", "D_class4"]
